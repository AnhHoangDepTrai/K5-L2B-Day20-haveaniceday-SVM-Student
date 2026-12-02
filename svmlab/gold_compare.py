"""So từng annotator với team-gold trên overlap clip, và áp quy tắc Release / Hold / Rework từ Phiếu QC 2.

Chạy:
    python3 -m svmlab.gold_compare --gold cvat_export/t3_clip01_gold.xml \
        cvat_export/t3_clip01_an.xml cvat_export/t3_clip01_binh.xml \
        --qc qc2_sheet.csv --out gold_report.md

Hai phần, chạy riêng được:
1. `--gold` + file annotator: F1 theo lớp, kappa thuộc tính, ID switch / 100 track-frame so với team-gold,
   và điểm "Kết quả nhãn" phần F1 theo đường tuyến tính của rubric (F1 0,50 → 0; 0,85 → 15).
2. `--qc`: đọc qc2_sheet.csv (mỗi dòng là một nhãn đã kiểm), đếm lỗi theo mức và ra quyết định.

Quy tắc quyết định (lab mục 7):
- có ≥ 1 lỗi nặng → ↻ Rework (lỗi nặng luôn quyết định, kể cả khi mẫu chưa đủ);
- phiếu còn dòng thiếu/sai mức lỗi hoặc thiếu label_id → sửa phiếu, chưa quyết định;
- mẫu < 60 nhãn → kiểm thêm, chưa quyết định;
- lỗi chính > 5% số nhãn kiểm → ↻ Rework;
- còn ca mơ hồ chưa được duyệt → ⏸ Hold;
- còn lại → ✓ Release.
Ký hiệu luôn đi kèm chữ, không truyền thông tin chỉ bằng màu.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

from . import agreement, taxonomy
from .cvat_video import CvatFormatError, load
from .matching import IOU_THRESHOLD, POLYLINE_MATCH_PX, compare, id_switches

MIN_SAMPLE = 60
MAJOR_LIMIT = 0.05
F1_ZERO, F1_FULL, F1_POINTS = 0.50, 0.85, 15.0

QC_COLUMNS = ["label_id", "clip", "frame", "track_id", "label", "qc_code", "severity", "rule_id",
              "ambiguous_pending", "note"]
SEVERITIES = {"nặng": "severe", "nang": "severe", "severe": "severe",
              "chính": "major", "chinh": "major", "major": "major",
              "nhẹ": "minor", "nhe": "minor", "minor": "minor"}
YES = {"1", "yes", "y", "true", "có", "co", "x"}

ICON = {"Release": "✓", "Hold": "⏸", "Rework": "↻", "Kiểm thêm": "…"}


def f1_points(f1: float | None) -> float | None:
    """Điểm phần F1 của tiêu chí Kết quả nhãn: tuyến tính 0,50 → 0, 0,85 → 15, kẹp trong [0, 15]."""
    if f1 is None:
        return None
    x = (f1 - F1_ZERO) / (F1_FULL - F1_ZERO) * F1_POINTS
    return max(0.0, min(F1_POINTS, x))


@dataclass
class QcSummary:
    n_checked: int
    severe: int
    major: int
    minor: int
    ambiguous_pending: int
    unknown_severity: list[str]

    @property
    def major_rate(self) -> float | None:
        return self.major / self.n_checked if self.n_checked else None


@dataclass
class Decision:
    verdict: str  # Release | Hold | Rework | Kiểm thêm
    reason: str

    @property
    def label(self) -> str:
        return f"{ICON[self.verdict]} {self.verdict}"


def decide(n_checked: int, severe: int, major: int, ambiguous_pending: int, invalid_rows: int = 0) -> Decision:
    """Áp quy tắc quyết định của lab. Ví dụ: 62 nhãn, 4 lỗi chính → Rework (6,5% > 5%).

    `invalid_rows`: số dòng phiếu có mã lỗi nhưng thiếu/sai mức, hoặc thiếu label_id. Chưa sửa phiếu thì
    không quyết định được (trừ khi đã có lỗi nặng), vì dòng đó có thể là lỗi nặng hoặc lỗi chính.
    """
    if severe >= 1:
        return Decision("Rework", f"có {severe} lỗi nặng")
    if invalid_rows:
        return Decision("Kiểm thêm", f"{invalid_rows} dòng phiếu QC thiếu/sai mức lỗi hoặc label_id, sửa phiếu rồi chạy lại")
    if n_checked < MIN_SAMPLE:
        return Decision("Kiểm thêm", f"mẫu mới {n_checked} nhãn, cần ≥ {MIN_SAMPLE}")
    rate = major / n_checked
    if rate > MAJOR_LIMIT:
        return Decision("Rework", f"lỗi chính {major}/{n_checked} = {_f(100 * rate, 1)}% > {100 * MAJOR_LIMIT:.0f}%")
    if ambiguous_pending:
        return Decision("Hold", f"còn {ambiguous_pending} ca mơ hồ chưa được duyệt")
    return Decision("Release", f"0 lỗi nặng, lỗi chính {_f(100 * rate, 1)}% ≤ {100 * MAJOR_LIMIT:.0f}%, không còn ca mơ hồ chờ")


def read_qc(path: str) -> QcSummary:
    """Đọc qc2_sheet.csv. Mỗi dòng là một nhãn đã kiểm; dòng không có qc_code là nhãn đạt.

    Một nhãn có nhiều lỗi thì ghi nhiều dòng cùng label_id: số nhãn kiểm đếm theo label_id khác nhau,
    mức lỗi lấy mức nặng nhất của nhãn đó.
    """
    with open(path, newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        missing = {"label_id", "severity"} - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"{path}: thiếu cột {', '.join(sorted(missing))} (xem templates/qc2_sheet.csv)")
        worst: dict[str, int] = {}
        ambiguous: set[str] = set()
        unknown: list[str] = []
        rank = {"": 0, "minor": 1, "major": 2, "severe": 3}
        for i, row in enumerate(reader, start=2):
            if not any((v or "").strip() for v in row.values() if isinstance(v, str)):
                continue  # dòng trống không phải một nhãn đã kiểm
            lid = (row.get("label_id") or "").strip()
            sev_raw = (row.get("severity") or "").strip().lower()
            code = (row.get("qc_code") or "").strip()
            sev = SEVERITIES.get(sev_raw, "")
            if not lid:
                unknown.append(f"dòng {i}: thiếu label_id")
                continue
            if code and not sev:
                unknown.append(f"dòng {i}: {code} thiếu/sai mức '{sev_raw}'")
            worst[lid] = max(worst.get(lid, 0), rank[sev] if code else 0)
            if (row.get("ambiguous_pending") or "").strip().lower() in YES:
                ambiguous.add(lid)
    counts = {r: sum(v == rank[r] for v in worst.values()) for r in ("severe", "major", "minor")}
    return QcSummary(len(worst), counts["severe"], counts["major"], counts["minor"], len(ambiguous), unknown)


def compare_to_gold(gold_path: str, paths: list[str], iou_thr: float = IOU_THRESHOLD,
                    poly_px: float = POLYLINE_MATCH_PX) -> list[dict]:
    gold = load(gold_path)
    labels = list(taxonomy.LABELS)
    rows = []
    for p in paths:
        v = load(p)
        res = compare(gold, v, None, labels, iou_thr, poly_px)
        per_class, tot = {}, [0, 0, 0]
        for label, (tp, fp, fn) in sorted(res.counts.items()):
            _, _, f1 = agreement.f1_from_counts(tp, fp, fn)
            per_class[label] = {"tp": tp, "fp": fp, "fn": fn, "f1": f1}
            tot = [tot[0] + tp, tot[1] + fp, tot[2] + fn]
        micro = agreement.f1_from_counts(*tot)[2] if sum(tot) else None
        kappas = {}
        for label, attr in taxonomy.KAPPA_ATTRIBUTES:
            ms = [m for m in res.matches if m.label == label]
            k = agreement.cohen_kappa([m.shape_a.attributes.get(attr, "") for m in ms],
                                      [m.shape_b.attributes.get(attr, "") for m in ms])
            kappas[f"{label}.{attr}"] = {"n": len(ms), "kappa": k}
        sw = id_switches(res.matches)
        rows.append({"file": p, "per_class": per_class, "micro_f1": micro, "f1_points": f1_points(micro),
                     "kappa": kappas, "id_switches": sw,
                     "id_switches_per_100": 100 * sw / len(res.matches) if res.matches else None})
    return rows


def _f(x, nd: int = 2) -> str:
    return "—" if x is None else f"{x:.{nd}f}".replace(".", ",")


def to_markdown(gold_path: str | None, rows: list[dict], qc: QcSummary | None, dec: Decision | None) -> str:
    lines = ["# So với team-gold và quyết định", ""]
    if gold_path:
        lines += [f"Team-gold: `{Path(gold_path).name}`", "",
                  "| Annotator | F1 (micro) | Điểm F1 /15 | ID switch | IDsw/100 track-frame |", "|---|---|---|---|---|"]
        for r in rows:
            lines.append(f"| {Path(r['file']).stem} | {_f(r['micro_f1'])} | {_f(r['f1_points'], 1)} | "
                         f"{r['id_switches']} | {_f(r['id_switches_per_100'])} |")
        lines += ["", "F1 theo lớp:", "", "| Annotator | Lớp | TP | FP | FN | F1 |", "|---|---|---|---|---|---|"]
        for r in rows:
            for label, c in r["per_class"].items():
                lines.append(f"| {Path(r['file']).stem} | {label} | {c['tp']} | {c['fp']} | {c['fn']} | {_f(c['f1'])} |")
        lines += ["", "Kappa thuộc tính trên cặp khớp với gold (n = số cặp):", "",
                  "| Annotator | Thuộc tính | n | kappa |", "|---|---|---|---|"]
        for r in rows:
            for name, k in r["kappa"].items():
                if k["n"]:
                    lines.append(f"| {Path(r['file']).stem} | {name} | {k['n']} | {_f(k['kappa'])} |")
        lines.append("")
    if qc and dec:
        rate = qc.major_rate
        lines += ["## Phiếu QC 2", "",
                  f"Mẫu kiểm: {qc.n_checked} nhãn (≥ {MIN_SAMPLE}) · lỗi nặng: {qc.severe} · "
                  f"lỗi chính: {qc.major} ({_f(100 * rate if rate is not None else None, 1)}%) · lỗi nhẹ: {qc.minor} · "
                  f"ca mơ hồ chờ duyệt: {qc.ambiguous_pending}", "",
                  f"**Quyết định: {dec.label}** — lý do: {dec.reason}.", ""]
        if qc.unknown_severity:
            lines += ["> Dòng phiếu chưa hợp lệ (thiếu label_id, hoặc có mã lỗi mà thiếu mức nặng / chính / nhẹ). "
                      "Sửa phiếu rồi chạy lại:", ""]
            lines += [f"> - {u}" for u in qc.unknown_severity] + [""]
        lines += ["Chép số liệu vào memo 5 dòng (templates/decision.md). Rủi ro còn lại lấy từ thẻ metadata clip.", ""]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="So với team-gold và áp quy tắc Release / Hold / Rework.")
    ap.add_argument("files", nargs="*", help="file CVAT của từng annotator trên overlap clip")
    ap.add_argument("--gold", help="file CVAT team-gold")
    ap.add_argument("--qc", help="qc2_sheet.csv")
    ap.add_argument("--out")
    ap.add_argument("--json")
    args = ap.parse_args(argv)
    if bool(args.gold) != bool(args.files):
        ap.error("--gold và file annotator phải đi cùng nhau")
    if not args.qc and not args.gold:
        ap.error("cần --gold kèm ít nhất một file annotator, hoặc --qc, hoặc cả hai")
    try:
        rows = compare_to_gold(args.gold, args.files) if args.gold and args.files else []
        qc = read_qc(args.qc) if args.qc else None
    except (CvatFormatError, ValueError, OSError) as exc:
        print(f"[LỖI] {exc}", file=sys.stderr)
        return 2
    dec = decide(qc.n_checked, qc.severe, qc.major, qc.ambiguous_pending, len(qc.unknown_severity)) if qc else None
    md = to_markdown(args.gold if rows else None, rows, qc, dec)
    if args.out:
        Path(args.out).write_text(md, encoding="utf-8")
        print(f"Đã ghi {args.out}" + (f" · {dec.label}" if dec else ""))
    else:
        print(md)
    if args.json:
        data = {"gold": rows, "qc": asdict(qc) if qc else None,
                "decision": {"verdict": dec.verdict, "reason": dec.reason} if dec else None}
        Path(args.json).write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
