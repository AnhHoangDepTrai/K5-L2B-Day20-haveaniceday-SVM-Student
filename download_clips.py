#!/usr/bin/env python3
"""Tải đúng đoạn 10s cho từng clip được phân, dùng yt-dlp --download-sections.

Yêu cầu:
    pip install yt-dlp
    winget install Gyan.FFmpeg   (Windows)

Chạy:
    py download_clips.py
"""
import csv
import glob
import subprocess
import sys
from pathlib import Path

# Clip được phân theo submission/session.md
REQUIRED_CLIPS = [
    "clip_086",   # overlap
    "clip_024", "clip_089", "clip_174",
    "clip_198", "clip_227", "clip_421",
]
STRETCH_CLIPS = ["clip_152", "clip_289"]

CLIPS_DIR    = Path("data/clips")
METADATA_CSV = Path("clip_metadata.csv")
BUFFER_S     = 12   # tải 12s, cắt lấy 10s đầu → tránh thiếu frame


def parse_metadata() -> dict:
    result = {}
    with open(METADATA_CSV, encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            src = row["source"]
            token = src.split("|")[0].strip()   # bỏ phần sau |
            url = token.split()[-1]             # bỏ chữ "YouTube " ở đầu
            if "youtu" in url:
                result[row["clip_id"]] = {
                    "url": url,
                    "start": int(row["cut_start"]),
                }
    return result


def hms(s: int) -> str:
    return f"{s//3600:02d}:{(s%3600)//60:02d}:{s%60:02d}"


def download_clip(clip_id: str, url: str, start: int, out: Path) -> bool:
    end     = start + BUFFER_S
    section = f"*{hms(start)}-{hms(end)}"
    temp    = CLIPS_DIR / f"{clip_id}_temp.mp4"

    print(f"\n[{clip_id}]  {url}  đoạn {hms(start)}→{hms(end)}")

    # Bước 1: yt-dlp — tải đúng đoạn, chọn quality ≤720p để nhanh
    r = subprocess.run([
        "yt-dlp",
        "--download-sections", section,
        "--force-keyframes-at-cuts",
        "-f", "bestvideo[height<=720][ext=mp4]+bestaudio[ext=m4a]/best[height<=720][ext=mp4]/best[height<=720]",
        "--merge-output-format", "mp4",
        "-o", str(temp),
        "--no-playlist",
        "--quiet", "--progress",
        url,
    ])
    if r.returncode != 0 or not temp.exists():
        print(f"  ✗ yt-dlp thất bại (code {r.returncode})")
        temp.unlink(missing_ok=True)
        return False
    print(f"  ✓ Tải xong → {temp.name} ({temp.stat().st_size//1024} KB)")

    # Bước 2: ffmpeg — cắt 10s đầu, 5fps, 1280px, bỏ audio
    r2 = subprocess.run([
        "ffmpeg", "-y",
        "-ss", "0", "-t", "10",
        "-i", str(temp),
        "-vf", "fps=5,scale=1280:-2",
        "-an", "-c:v", "libx264", "-crf", "20",
        str(out),
    ], capture_output=True, text=True)

    temp.unlink(missing_ok=True)

    if r2.returncode != 0:
        print(f"  ✗ ffmpeg thất bại:\n{r2.stderr[-300:]}")
        out.unlink(missing_ok=True)
        return False

    # Bước 3: kiểm đủ 50 frame
    p = subprocess.run([
        "ffprobe", "-v", "error", "-count_frames",
        "-select_streams", "v:0",
        "-show_entries", "stream=nb_read_frames",
        "-of", "csv=p=0", str(out),
    ], capture_output=True, text=True)
    frames = p.stdout.strip()
    if frames == "50":
        print(f"  ✓ 50 frame OK → {out.name} ({out.stat().st_size//1024} KB)")
        return True
    else:
        print(f"  ⚠  {frames}/50 frame — kiểm lại timestamp")
        return False


def main() -> int:
    CLIPS_DIR.mkdir(parents=True, exist_ok=True)

    # Dọn file .part thừa từ lần chạy trước
    for f in glob.glob(str(CLIPS_DIR / "*.part")):
        Path(f).unlink()

    meta = parse_metadata()
    print(f"Đọc được {len(meta)} clip trong metadata.")

    to_download = REQUIRED_CLIPS[:]
    ans = input("Tải thêm 2 stretch clip? (y/n) [n]: ").strip().lower()
    if ans == "y":
        to_download += STRETCH_CLIPS

    ok, fail = [], []
    for cid in to_download:
        out = CLIPS_DIR / f"{cid}.mp4"
        if out.exists():
            print(f"[{cid}] Đã có ({out.stat().st_size//1024} KB), bỏ qua.")
            ok.append(cid)
            continue
        if cid not in meta:
            print(f"[{cid}] ✗ Không có trong metadata.")
            fail.append(cid)
            continue
        m = meta[cid]
        if download_clip(cid, m["url"], m["start"], out):
            ok.append(cid)
        else:
            fail.append(cid)

    print(f"\n{'='*55}")
    print(f"Xong {len(ok)}/{len(to_download)} clip.  Fail: {fail or 'không có'}")
    if fail:
        return 1

    print("\nBước tiếp theo — xác nhận phân clip:")
    print("  py -m svmlab.session assign --team haveaniceday --code D20-AI20k"
          " --pool data/pool.txt --clips-dir data/clips --out submission/session.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
