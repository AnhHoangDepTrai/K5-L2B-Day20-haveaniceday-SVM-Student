
#!/usr/bin/env python3
"""
Tải đoạn video được phân và trích xuất đúng 20 frame JPG/clip.

Yêu cầu:
    pip install yt-dlp
    winget install Gyan.FFmpeg

Chạy:
    py download_clips.py

Đầu ra:
    data/clips/clip_086.mp4          # Video 4 giây
    data/frames/clip_086/            # 20 ảnh JPG
    data/frames/clip_086/clip_086_001.jpg
    ...
    data/frames/clip_086/clip_086_020.jpg
"""

import csv
import glob
import subprocess
import sys
from pathlib import Path

# ============================================================
# 1. CONFIGURATION
# ============================================================

REQUIRED_CLIPS = [
    "clip_086",   # overlap
    "clip_024",
    "clip_089",
    "clip_174",
    "clip_198",
    "clip_227",
    "clip_421",
]

STRETCH_CLIPS = [
    "clip_152",
    "clip_289",
]

CLIPS_DIR = Path("data/clips")
FRAMES_DIR = Path("data/frames")

METADATA_CSV = Path("clip_metadata.csv")

# Yêu cầu Task 0
CLIP_DURATION_S = 4
FPS = 5
EXPECTED_FRAMES = CLIP_DURATION_S * FPS
IMAGE_WIDTH = 1280

# Tải dư 2 giây để tránh thiếu frame do sai lệch timestamp
BUFFER_S = 6


# ============================================================
# 2. METADATA
# ============================================================

def parse_metadata() -> dict:
    result = {}

    with open(METADATA_CSV, encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            src = row["source"]
            token = src.split("|")[0].strip()
            url = token.split()[-1]

            if "youtu" in url:
                result[row["clip_id"]] = {
                    "url": url,
                    "start": int(row["cut_start"]),
                }

    return result


def hms(seconds: int) -> str:
    return (
        f"{seconds // 3600:02d}:"
        f"{(seconds % 3600) // 60:02d}:"
        f"{seconds % 60:02d}"
    )


# ============================================================
# 3. VERIFY OUTPUT
# ============================================================

def count_video_frames(video: Path) -> int:
    p = subprocess.run([
        "ffprobe",
        "-v", "error",
        "-count_frames",
        "-select_streams", "v:0",
        "-show_entries", "stream=nb_read_frames",
        "-of", "csv=p=0",
        str(video),
    ], capture_output=True, text=True)

    try:
        return int(p.stdout.strip())
    except (ValueError, TypeError):
        return 0


def verify_clip(video: Path, frame_dir: Path) -> bool:
    if not video.exists():
        return False

    frames = list(frame_dir.glob("*.jpg"))

    return (
        count_video_frames(video) == EXPECTED_FRAMES
        and len(frames) == EXPECTED_FRAMES
    )


# ============================================================
# 4. EXTRACT JPG FRAMES
# ============================================================

def extract_frames(video: Path, frame_dir: Path) -> bool:
    frame_dir.mkdir(parents=True, exist_ok=True)

    # Xóa JPG cũ để tránh đếm nhầm frame từ lần chạy trước
    for f in frame_dir.glob("*.jpg"):
        f.unlink()

    output_pattern = frame_dir / f"{video.stem}_%03d.jpg"

    cmd = [
        "ffmpeg",
        "-y",
        "-i", str(video),
        "-vf", f"fps={FPS},scale={IMAGE_WIDTH}:-2",
        "-frames:v", str(EXPECTED_FRAMES),
        "-start_number", "1",
        "-q:v", "2",
        str(output_pattern),
    ]

    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
    )

    if result.returncode != 0:
        print(f"  ✗ Lỗi trích xuất JPG:\n{result.stderr[-500:]}")
        return False

    frames = sorted(frame_dir.glob("*.jpg"))

    if len(frames) != EXPECTED_FRAMES:
        print(
            f"  ✗ Sai số frame: "
            f"{len(frames)}/{EXPECTED_FRAMES}"
        )
        return False

    print(f"  ✓ Đã trích xuất {len(frames)} JPG")

    return True


# ============================================================
# 5. DOWNLOAD AND PROCESS CLIP
# ============================================================

def download_clip(
    clip_id: str,
    url: str,
    start: int,
    out: Path,
) -> bool:

    end = start + BUFFER_S

    section = f"*{hms(start)}-{hms(end)}"

    temp = CLIPS_DIR / f"{clip_id}_temp.mp4"
    frame_dir = FRAMES_DIR / clip_id

    print(
        f"\n[{clip_id}] "
        f"{url} "
        f"đoạn {hms(start)} → {hms(end)}"
    )

    # --------------------------------------------------------
    # STEP 1: DOWNLOAD BUFFER VIDEO
    # --------------------------------------------------------

    r = subprocess.run([
        "yt-dlp",
        "--download-sections", section,
        "--force-keyframes-at-cuts",
        "-f",
        "bestvideo[height<=720][ext=mp4]+bestaudio[ext=m4a]/"
        "best[height<=720][ext=mp4]/best[height<=720]",
        "--merge-output-format", "mp4",
        "-o", str(temp),
        "--no-playlist",
        "--quiet",
        "--progress",
        url,
    ])

    if r.returncode != 0 or not temp.exists():
        print(f"  ✗ yt-dlp thất bại (code {r.returncode})")
        temp.unlink(missing_ok=True)
        return False

    print(f"  ✓ Download buffer: {temp.stat().st_size // 1024} KB")

    # --------------------------------------------------------
    # STEP 2: CUT EXACTLY 4 SECONDS, 5 FPS
    # --------------------------------------------------------

    r2 = subprocess.run([
        "ffmpeg",
        "-y",
        "-i", str(temp),
        "-t", str(CLIP_DURATION_S),
        "-vf", f"fps={FPS},scale={IMAGE_WIDTH}:-2",
        "-frames:v", str(EXPECTED_FRAMES),
        "-an",
        "-c:v", "libx264",
        "-crf", "20",
        "-pix_fmt", "yuv420p",
        str(out),
    ], capture_output=True, text=True)

    temp.unlink(missing_ok=True)

    if r2.returncode != 0:
        print(f"  ✗ FFmpeg thất bại:\n{r2.stderr[-500:]}")
        out.unlink(missing_ok=True)
        return False

    # --------------------------------------------------------
    # STEP 3: VERIFY VIDEO FRAME COUNT
    # --------------------------------------------------------

    video_frames = count_video_frames(out)

    if video_frames != EXPECTED_FRAMES:
        print(
            f"  ✗ Video có {video_frames}/"
            f"{EXPECTED_FRAMES} frame"
        )
        out.unlink(missing_ok=True)
        return False

    print(f"  ✓ Video MP4: {video_frames} frames")

    # --------------------------------------------------------
    # STEP 4: EXPORT 20 JPG
    # --------------------------------------------------------

    if not extract_frames(out, frame_dir):
        out.unlink(missing_ok=True)
        return False

    # --------------------------------------------------------
    # STEP 5: FINAL VERIFICATION
    # --------------------------------------------------------

    if verify_clip(out, frame_dir):
        print(
            f"  ✓ HOÀN THÀNH {clip_id}: "
            f"{EXPECTED_FRAMES} frames"
        )
        return True

    print(f"  ✗ Kiểm tra cuối thất bại: {clip_id}")
    return False


# ============================================================
# 6. MAIN
# ============================================================

def main() -> int:

    CLIPS_DIR.mkdir(parents=True, exist_ok=True)
    FRAMES_DIR.mkdir(parents=True, exist_ok=True)

    # Dọn file tải dở
    for f in glob.glob(str(CLIPS_DIR / "*.part")):
        Path(f).unlink(missing_ok=True)

    if not METADATA_CSV.exists():
        print(f"Không tìm thấy {METADATA_CSV}")
        return 1

    meta = parse_metadata()

    print(f"Đọc được {len(meta)} clip trong metadata.")

    to_download = REQUIRED_CLIPS[:]

    ans = input(
        "Tải thêm 2 stretch clip? (y/n) [n]: "
    ).strip().lower()

    if ans == "y":
        to_download += STRETCH_CLIPS

    ok = []
    fail = []

    for cid in to_download:

        out = CLIPS_DIR / f"{cid}.mp4"
        frame_dir = FRAMES_DIR / cid

        # Chỉ bỏ qua khi cả MP4 và 20 JPG đều hợp lệ
        if verify_clip(out, frame_dir):
            print(f"[{cid}] Đã có đủ 20 frame, bỏ qua.")
            ok.append(cid)
            continue

        # Nếu dữ liệu cũ không hợp lệ thì xóa để tải lại
        out.unlink(missing_ok=True)

        if cid not in meta:
            print(f"[{cid}] ✗ Không có trong metadata.")
            fail.append(cid)
            continue

        m = meta[cid]

        if download_clip(
            cid,
            m["url"],
            m["start"],
            out,
        ):
            ok.append(cid)
        else:
            fail.append(cid)

    # --------------------------------------------------------
    # SUMMARY
    # --------------------------------------------------------

    print("\n" + "=" * 55)
    print(f"HOÀN THÀNH: {len(ok)}/{len(to_download)} CLIP")
    print(f"THẤT BẠI: {fail or 'Không có'}")

    total_frames = sum(
        len(list((FRAMES_DIR / cid).glob("*.jpg")))
        for cid in ok
    )

    print(f"TỔNG JPG: {total_frames}")

    if fail:
        return 1

    print("\nĐầu ra:")
    print(f"  Video: {CLIPS_DIR}")
    print(f"  JPG:   {FRAMES_DIR}")

    print("\nBước tiếp theo:")
    print(
        "  py -m svmlab.session assign "
        "--team haveaniceday "
        "--code D20-AI20k "
        "--pool data/pool.txt "
        "--clips-dir data/clips "
        "--out submission/session.md"
    )

    return 0


if __name__ == "__main__":
    sys.exit(main())
