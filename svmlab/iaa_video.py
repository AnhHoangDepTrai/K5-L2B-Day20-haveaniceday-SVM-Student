"""Đo đồng thuận (IAA) giữa các annotator trên cùng một clip, từ các file CVAT for video 1.1.

Chạy:
    python3 -m svmlab.iaa_video cvat_export/t3_clip01_an.xml cvat_export/t3_clip01_binh.xml \
        cvat_export/t3_clip01_chi.xml --sample 10 --out iaa_v0.md

Chỉ số (lab Task 4): F1 theo lớp (box, polygon: IoU ≥ 0,5, Hungarian; polyline: ghép theo độ lệch),
độ lệch polyline (px), Cohen's kappa thuộc tính trên cặp đã khớp, Krippendorff α nominal gộp mọi
annotator (kèm số đơn vị, số annotator, % thô, CI 95% bootstrap seed 20), ID switch và
ID switch / 100 track-frame, flicker.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from itertools import combinations
from pathlib import Path

from . import agreement, taxonomy
from .cvat_video import CvatFormatError, Video, load
from .matching import (IOU_THRESHOLD, POLYLINE_GOOD_PX, POLYLINE_MATCH_PX, Match, compare, id_switches,
                       track_flicker)


def sample_frames(n_frames: int, n: int | None) -> list[int] | None:
    """n frame cách đều trong clip (None = mọi frame)."""
    if not n or n >= n_frames:
        return None
    step = n_frames / n
    return sorted({int(i * step + step / 2) for i in range(n)})


def _annotator_name(path: str) -> str:
    """Lấy tên annotator từ tên file team_clip_annotator.xml (phần sau dấu _ cuối)."""
    stem = Path(path).stem
    return stem.rsplit("_", 1)[-1] if "_" in stem else stem


class _UnionFind:
    def __init__(self) -> None:
        self.parent: dict = {}

    def find(self, x):
        self.parent.setdefault(x, x)
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a, b) -> None:
        self.parent[self.find(a)] = self.find(b)


def alpha_units(videos: list[Video], pair_matches: dict[tuple[int, int], list[Match]], label: str,
                attr: str, frames: list[int] | None, skipped: list | None = None) -> list[list[str | None]]:
    """Đơn vị cho α: mỗi (phần tử, frame) đã khớp giữa ít nhất hai người; người không có nhãn khớp = thiếu.

    Ghép theo cặp có thể nối hai track của cùng một người vào một cụm (A1↔B, B↔A2). Cụm như vậy không
    phải một đơn vị hợp lệ nên bị bỏ; nếu truyền `skipped`, cụm bị bỏ được ghi vào đó để báo cáo.
    """
    uf = _UnionFind()
    for (i, j), matches in pair_matches.items():
        for m in matches:
            if m.label == label:
                uf.union((i, m.frame, m.track_a), (j, m.frame, m.track_b))
    clusters: dict = {}
    for node in list(uf.parent):
        clusters.setdefault(uf.find(node), []).append(node)
    units = []
    for nodes in clusters.values():
        anns = [ann for ann, _, _ in nodes]
        if len(anns) != len(set(anns)):
            if skipped is not None:
                skipped.append(sorted(nodes))
            continue
        values: list[str | None] = [None] * len(videos)
        for ann, frame, track_id in nodes:
            shape = videos[ann].track(track_id).shapes[frame]
            values[ann] = shape.attributes.get(attr) or None
        units.append(values)
    return units


def analyse(paths: list[str], sample: int | None = None, iou_thr: float = IOU_THRESHOLD,
            poly_px: float = POLYLINE_MATCH_PX, min_run: int = 3, real_changes: dict | None = None) -> dict:
    """Tính toàn bộ chỉ số, trả về dict (dùng cho báo cáo Markdown và JSON)."""
    videos = [load(p) for p in paths]
    names = [_annotator_name(p) for p in paths]
    n_frames = max(v.n_frames for v in videos)
    frames = sample_frames(n_frames, sample)
    labels = [l for l in taxonomy.LABELS]
    out: dict = {
        "files": paths,
        "annotators": names,
        "n_frames": n_frames,
        "frames_used": frames if frames is not None else "all",
        "iou_threshold": iou_thr,
        "polyline_match_px": poly_px,
        "pairs": [],
        "alpha": [],
        "flicker": [],
        "unknown_labels": sorted({t.label for v in videos for t in v.tracks} - set(labels)),
    }
    pair_matches: dict[tuple[int, int], list[Match]] = {}
    for i, j in combinations(range(len(videos)), 2):
        res = compare(videos[i], videos[j], frames, labels, iou_thr, poly_px)
        pair_matches[(i, j)] = res.matches
        per_class = {}
        tot = [0, 0, 0]
        for label, (tp, fp, fn) in sorted(res.counts.items()):
            p, r, f1 = agreement.f1_from_counts(tp, fp, fn)
            entry = {"tp": tp, "fp": fp, "fn": fn, "precision": p, "recall": r, "f1": f1,
                     "kind": taxonomy.kind_of(label)}
            if entry["kind"] == "polyline":
                devs = [m.score for m in res.matches if m.label == label]
                entry["mean_deviation_px"] = sum(devs) / len(devs) if devs else None
                entry["share_within_5px"] = sum(d <= POLYLINE_GOOD_PX for d in devs) / len(devs) if devs else None
            per_class[label] = entry
            tot = [tot[0] + tp, tot[1] + fp, tot[2] + fn]
        kappas = {}
        for label, attr in taxonomy.KAPPA_ATTRIBUTES:
            ms = [m for m in res.matches if m.label == label]
            a = [m.shape_a.attributes.get(attr, "") for m in ms]
            b = [m.shape_b.attributes.get(attr, "") for m in ms]
            k = agreement.cohen_kappa(a, b)
            kappas[f"{label}.{attr}"] = {"n": len(ms), "kappa": k, "reading": agreement.kappa_reading(k)}
        sw = id_switches(res.matches)
        out["pairs"].append({
            "a": names[i], "b": names[j],
            "per_class": per_class,
            "micro_f1": agreement.f1_from_counts(*tot)[2],
            "kappa": kappas,
            "id_switches": sw,
            "matched_track_frames": len(res.matches),
            "id_switches_per_100": 100 * sw / len(res.matches) if res.matches else None,
        })
    for label, attr in taxonomy.KAPPA_ATTRIBUTES:
        skipped: list = []
        units = alpha_units(videos, pair_matches, label, attr, frames, skipped)
        alpha = agreement.krippendorff_alpha_nominal(units)
        ci = agreement.bootstrap_alpha_ci(units, seed=20)
        out["alpha"].append({
            "attribute": f"{label}.{attr}",
            "n_units": len([u for u in units if sum(v is not None for v in u) >= 2]),
            "n_annotators": len(videos),
            "raw_agreement": agreement.raw_agreement(units),
            "alpha": alpha,
            "ci95": list(ci) if ci else None,
            "reading": agreement.alpha_reading(alpha),
            "skipped_clusters": len(skipped),
        })
    for name, v in zip(names, videos):
        total, rows = 0, []
        for t in v.tracks:
            for attr in taxonomy.mutable_attributes(t.label):
                real = (real_changes or {}).get((name, t.id, attr))
                fl = track_flicker(t, attr, min_run, real)
                total += fl
                if fl:
                    rows.append({"track": t.id, "label": t.label, "attribute": attr, "flicker": fl})
        out["flicker"].append({"annotator": name, "flicker": total, "track_frames": v.track_frames(), "tracks": rows})
    return out


def _f(x, nd: int = 2) -> str:
    if x is None:
        return "—"
    if isinstance(x, float):
        return f"{x:.{nd}f}".replace(".", ",")
    return str(x)


def to_markdown(r: dict) -> str:
    lines = ["# Báo cáo đồng thuận (IAA)", ""]
    lines.append(f"- File: {', '.join(Path(p).name for p in r['files'])}")
    used = r["frames_used"]
    lines.append(f"- Frame dùng: {'tất cả ' + str(r['n_frames']) if used == 'all' else ', '.join(map(str, used))}")
    lines.append(f"- Ghép box/polygon khi IoU ≥ {_f(r['iou_threshold'])}; polyline khi lệch ≤ {_f(r['polyline_match_px'], 0)} px")
    if r["unknown_labels"]:
        lines.append(f"- **Lớp ngoài Road v2.0 (bị bỏ qua):** {', '.join(r['unknown_labels'])}")
    lines.append("")
    for p in r["pairs"]:
        lines += [f"## {p['a']} ↔ {p['b']}", "", "| Lớp | Kiểu | TP | FP | FN | Precision | Recall | F1 | Lệch TB (px) | ≤ 5 px |",
                  "|---|---|---|---|---|---|---|---|---|---|"]
        for label, c in p["per_class"].items():
            lines.append(f"| {label} | {c['kind']} | {c['tp']} | {c['fp']} | {c['fn']} | {_f(c['precision'])} | "
                         f"{_f(c['recall'])} | {_f(c['f1'])} | {_f(c.get('mean_deviation_px'), 1)} | "
                         f"{_f(c.get('share_within_5px'))} |")
        lines += ["", f"F1 gộp (micro): **{_f(p['micro_f1'])}**", "", "| Thuộc tính | Số cặp | Kappa | Đọc |", "|---|---|---|---|"]
        for attr, k in p["kappa"].items():
            lines.append(f"| {attr} | {k['n']} | {_f(k['kappa'])} | {k['reading']} |")
        lines += ["", f"ID switch: **{p['id_switches']}** trên {p['matched_track_frames']} track-frame đã khớp "
                      f"→ **{_f(p['id_switches_per_100'])} / 100 track-frame**", ""]
    lines += ["## Krippendorff α (nominal, gộp mọi annotator)", "",
              "| Thuộc tính | Số đơn vị | Số annotator | % thô | α | CI 95% (bootstrap, seed 20) | Đọc |", "|---|---|---|---|---|---|---|"]
    for a in r["alpha"]:
        ci = f"[{_f(a['ci95'][0], 3)}; {_f(a['ci95'][1], 3)}]" if a["ci95"] else "—"
        lines.append(f"| {a['attribute']} | {a['n_units']} | {a['n_annotators']} | {_f(a['raw_agreement'])} | "
                     f"{_f(a['alpha'], 3)} | {ci} | {a['reading']} |")
    lines += ["", "α có thể thấp dù % thô cao khi một giá trị áp đảo (vd. phần lớn đèn đỏ).", "",
              "## Flicker (thuộc tính đổi giữa frame liền kề mà không phải đổi thật)", "",
              "| Annotator | Flicker | Track-frame | Track có flicker |", "|---|---|---|---|"]
    for fl in r["flicker"]:
        detail = "; ".join(f"#{t['track']} {t['label']}.{t['attribute']}={t['flicker']}" for t in fl["tracks"]) or "—"
        lines.append(f"| {fl['annotator']} | {fl['flicker']} | {fl['track_frames']} | {detail} |")
    lines += ["", "Đổi thật được ước lượng bằng cách bỏ đoạn ngắn hơn `--min-run` frame; nếu có file `--real-changes`, dùng file đó.", ""]
    return "\n".join(lines)


def read_real_changes(path: str | None) -> dict | None:
    """CSV cột annotator,track_id,attribute,frame: các frame thuộc tính đổi thật."""
    if not path:
        return None
    out: dict = {}
    with open(path, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            key = (row["annotator"].strip(), int(row["track_id"]), row["attribute"].strip())
            out.setdefault(key, []).append(int(row["frame"]))
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Đo đồng thuận giữa các file CVAT for video 1.1 của cùng một clip.")
    ap.add_argument("files", nargs="+", help="≥ 2 file XML (tên dạng team_clip_annotator.xml)")
    ap.add_argument("--sample", type=int, default=None, help="chỉ dùng N frame cách đều (vd. 10); mặc định mọi frame")
    ap.add_argument("--iou", type=float, default=IOU_THRESHOLD)
    ap.add_argument("--polyline-px", type=float, default=POLYLINE_MATCH_PX)
    ap.add_argument("--min-run", type=int, default=3, help="đoạn ngắn hơn số frame này coi là nhấp nháy")
    ap.add_argument("--real-changes", help="CSV annotator,track_id,attribute,frame các lần đổi thật")
    ap.add_argument("--out", help="ghi báo cáo Markdown ra file")
    ap.add_argument("--json", help="ghi kết quả JSON ra file")
    args = ap.parse_args(argv)
    if len(args.files) < 2:
        ap.error("cần ít nhất 2 file")
    if args.sample is not None and args.sample <= 0:
        ap.error("--sample phải là số nguyên dương")
    try:
        r = analyse(args.files, args.sample, args.iou, args.polyline_px, args.min_run, read_real_changes(args.real_changes))
    except CvatFormatError as exc:
        print(f"[LỖI] {exc}", file=sys.stderr)
        return 2
    md = to_markdown(r)
    if args.out:
        Path(args.out).write_text(md, encoding="utf-8")
        print(f"Đã ghi {args.out}")
    else:
        print(md)
    if args.json:
        Path(args.json).write_text(json.dumps(r, ensure_ascii=False, indent=2), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
