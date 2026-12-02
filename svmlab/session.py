"""Phân clip theo session code: clip tải trước buổi, nhưng chỉ biết gán clip nào khi coach công bố mã phiên.

Coach tải trước cả **pool** clip (nhiều hơn số clip mỗi nhóm cần). Đầu buổi coach đọc session code;
mỗi nhóm chạy lệnh assign với mã nhóm + session code để biết overlap clip, 6 clip riêng và 2 clip stretch.
Không có session code thì không biết clip nào sẽ được chấm, nên gán trước ở nhà không dùng được.

Chạy (học viên, đầu buổi):
    python3 -m svmlab.session assign --team N03 --code <SESSION_CODE> --pool data/clips --out submission/session.md

Chạy (coach, khi chấm):
    python3 -m svmlab.session verify --team N03 --code <SESSION_CODE> --pool data/clips \
        --after "2026-12-05 14:00" submission/cvat_export/*.xml

--pool nhận: thư mục chứa clip (lấy tên file video, sắp xếp), file .txt mỗi dòng một tên clip,
hoặc một số N (clip_01 … clip_N).

- Overlap clip chỉ phụ thuộc session code: cả lớp cùng một overlap clip để coach so chéo.
- Clip riêng và stretch phụ thuộc mã nhóm + session code.
- verify đọc tên task CVAT / tên file để biết export thuộc clip nào, và (nếu có --after) giờ tạo task trong
  phần meta của file export: task tạo trước giờ bắt đầu buổi bị đánh dấu. Giờ này nằm trong file XML nên
  sửa được; nó chỉ bắt lỗi vô ý. Rào chính là pool lớn (≥ 3 lần số clip mỗi nhóm cần) và IAA trên overlap clip.
"""
from __future__ import annotations

import argparse
import hashlib
import random
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from datetime import datetime, timezone, timedelta
from pathlib import Path

from .cvat_video import CvatFormatError, _read_bytes, parse_bytes

SEED_SALT = "day20-svm-road:"
N_PRIVATE = 6
N_STRETCH = 2
VIDEO_EXT = {".mp4", ".mov", ".avi", ".mkv"}
ICT = timezone(timedelta(hours=7))
_ID = re.compile(r"[A-Za-z0-9_-]{3,24}")


def _norm(value: str, what: str) -> str:
    v = (value or "").strip()
    if not _ID.fullmatch(v):
        raise ValueError(f"{what} không hợp lệ: {value!r} (3–24 ký tự chữ, số, _ hoặc -)")
    return v.upper()


def _hash_int(text: str) -> int:
    return int(hashlib.sha256(text.encode()).hexdigest()[:8], 16) % (2 ** 31)


def session_seed(code: str) -> int:
    return _hash_int(f"{SEED_SALT}session:{_norm(code, 'session code')}")


def team_seed(team: str, code: str) -> int:
    return _hash_int(f"{SEED_SALT}{_norm(code, 'session code')}:{_norm(team, 'mã nhóm')}")


def session_tag(code: str) -> str:
    """8 ký tự hex ghi vào bài nộp: chứng minh nhóm dùng đúng mã phiên mà không lộ mã."""
    return hashlib.sha256(f"session:{_norm(code, 'session code')}".encode()).hexdigest()[:8]


def load_pool(spec: str) -> list[str]:
    p = Path(spec)
    if p.is_dir():
        names = sorted({f.stem for f in p.iterdir() if f.suffix.lower() in VIDEO_EXT})
    elif p.is_file():
        names = sorted({ln.strip() for ln in p.read_text(encoding="utf-8").splitlines()
                        if ln.strip() and not ln.lstrip().startswith("#")})
    elif spec.strip().isdigit():
        n = int(spec)
        names = [f"clip_{k:02d}" for k in range(1, n + 1)]
    else:
        raise ValueError(f"--pool {spec!r}: không phải thư mục, file danh sách hay số clip")
    need = 1 + N_PRIVATE + N_STRETCH
    if len(names) < need:
        raise ValueError(f"pool có {len(names)} clip, cần ít nhất {need} (1 overlap + {N_PRIVATE} riêng + {N_STRETCH} stretch)")
    return names


def assign(team: str, code: str, pool: list[str]) -> dict:
    pool = sorted(set(pool))
    overlap = random.Random(session_seed(code)).choice(pool)
    rest = [c for c in pool if c != overlap]
    picked = random.Random(team_seed(team, code)).sample(rest, N_PRIVATE + N_STRETCH)
    return {"team": _norm(team, "mã nhóm"), "session_tag": session_tag(code), "seed": team_seed(team, code),
            "pool_size": len(pool), "overlap": overlap, "private": sorted(picked[:N_PRIVATE]),
            "stretch": sorted(picked[N_PRIVATE:])}


def assignment_markdown(a: dict) -> str:
    lines = ["# Phân clip theo session code", "",
             f"- Nhóm: {a['team']}", f"- Phiên: {a['session_tag']} (seed {a['seed']}, pool {a['pool_size']} clip)", "",
             "| Vai trò | Clip |", "|---|---|", f"| Overlap (mọi annotator gán độc lập) | {a['overlap']} |"]
    lines += [f"| Riêng {k} | {c} |" for k, c in enumerate(a["private"], 1)]
    lines += [f"| Stretch {k} (tùy chọn, không tính điểm) | {c} |" for k, c in enumerate(a["stretch"], 1)]
    lines += ["", "Chỉ clip trong bảng này được chấm. Export từ clip khác không tính."]
    return "\n".join(lines) + "\n"


def clip_of(text: str, clips: list[str]) -> str | None:
    """Clip có tên nằm trong `text` (không phân biệt hoa thường; clip_1 không khớp clip_10 hay clip_1a). Ưu tiên tên dài nhất."""
    low = text.lower()
    for c in sorted(clips, key=len, reverse=True):
        if re.search(rf"(?<![a-z0-9]){re.escape(c.lower())}(?![a-z0-9])", low):
            return c
    return None


def task_created(data: bytes) -> datetime | None:
    try:
        root = ET.fromstring(data)
    except ET.ParseError:
        return None
    text = (root.findtext("meta/task/created") or root.findtext("meta/job/created") or "").strip()
    if not text:
        return None
    try:
        dt = datetime.fromisoformat(text.replace(" ", "T", 1))
    except ValueError:
        return None
    return dt if dt.tzinfo else dt.replace(tzinfo=ICT)


def parse_after(text: str) -> datetime:
    dt = datetime.fromisoformat(text.strip().replace(" ", "T", 1))
    return dt if dt.tzinfo else dt.replace(tzinfo=ICT)


def verify(a: dict, files: list[str], after: datetime | None = None, pool: list[str] | None = None) -> list[dict]:
    """Dò tên clip trên cả pool (để clip_01_extra không bị nhận nhầm là clip_01), rồi mới kiểm có được phân không."""
    allowed = [a["overlap"], *a["private"], *a["stretch"]]
    names = sorted(set(pool or []) | set(allowed))
    rows = []
    for f in files:
        row = {"file": Path(f).name, "clip": None, "role": None, "created": None, "problems": []}
        try:
            data = _read_bytes(Path(f))
            video = parse_bytes(data, Path(f).name)
        except (OSError, CvatFormatError, zipfile.BadZipFile, OverflowError) as exc:
            row["problems"].append(f"không đọc được ({exc})")
            rows.append(row)
            continue
        found = clip_of(video.name, names) or clip_of(Path(f).stem, names)
        clip = found if found in allowed else None
        row["clip"] = clip
        if clip is None:
            row["problems"].append(f"task '{video.name}' không thuộc clip được phân"
                                   + (f" ({found} không có trong session.md)" if found else ""))
        else:
            row["role"] = ("overlap" if clip == a["overlap"] else "riêng" if clip in a["private"] else "stretch")
        created = task_created(data)
        if created:
            row["created"] = created.astimezone(ICT).strftime("%Y-%m-%d %H:%M ICT")
        if after is not None:
            if created is None:
                row["problems"].append("file không có giờ tạo task (meta/task/created)")
            elif created < after:
                row["problems"].append(f"task tạo lúc {row['created']}, trước giờ bắt đầu buổi")
        rows.append(row)
    return rows


def missing_clips(a: dict, rows: list[dict]) -> list[str]:
    """Clip bắt buộc (overlap + riêng) chưa có export nào."""
    used = {r["clip"] for r in rows if r["clip"]}
    return [c for c in [a["overlap"], *a["private"]] if c not in used]


def verify_markdown(a: dict, rows: list[dict]) -> str:
    lines = [f"# Kiểm clip theo phiên {a['session_tag']}: nhóm {a['team']}", "",
             "| File | Clip | Vai trò | Task tạo lúc | Vấn đề |", "|---|---|---|---|---|"]
    for r in rows:
        lines.append(f"| {r['file']} | {r['clip'] or '—'} | {r['role'] or '—'} | {r['created'] or '—'} | "
                     f"{'; '.join(r['problems']) or 'ok'} |")
    missing = missing_clips(a, rows)
    lines += ["", f"Clip bắt buộc chưa có export: {', '.join(missing) if missing else 'không'}."]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Phân clip theo mã nhóm + session code, và kiểm export đúng clip.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("assign", "verify"):
        s = sub.add_parser(name)
        s.add_argument("--team", required=True, help="mã nhóm, vd. N03")
        s.add_argument("--code", required=True, help="session code coach công bố đầu buổi")
        s.add_argument("--pool", required=True, help="thư mục clip, file danh sách, hoặc số clip N")
        s.add_argument("--out")
    sub.choices["verify"].add_argument("--after", help="giờ bắt đầu buổi, vd. '2026-12-05 14:00' (mặc định giờ VN)")
    sub.choices["verify"].add_argument("files", nargs="+")
    args = ap.parse_args(argv)
    try:
        pool = load_pool(args.pool)
        a = assign(args.team, args.code, pool)
        if args.cmd == "assign":
            md = assignment_markdown(a)
            bad = 0
        else:
            rows = verify(a, args.files, parse_after(args.after) if args.after else None, pool)
            md = verify_markdown(a, rows)
            bad = sum(bool(r["problems"]) for r in rows) + len(missing_clips(a, rows))
        if a["pool_size"] < 2 * (1 + N_PRIVATE + N_STRETCH):
            print(f"[CẢNH BÁO] pool chỉ {a['pool_size']} clip: gần như mọi clip đều được phân, "
                  "nên session code không ngăn được việc gán trước.", file=sys.stderr)
        if args.out:
            Path(args.out).parent.mkdir(parents=True, exist_ok=True)
            Path(args.out).write_text(md, encoding="utf-8")
            print(f"Đã ghi {args.out}")
        else:
            print(md)
    except (ValueError, OSError) as exc:
        print(f"[LỖI] {exc}", file=sys.stderr)
        return 2
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
