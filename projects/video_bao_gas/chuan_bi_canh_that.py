"""Cắt sẵn clip thật (Wikimedia Commons, CC BY 3.0) thành chuỗi ảnh dọc 1080×1920 cho the_gioi.clip.
Chạy 1 lần:  python projects/video_bao_gas/chuan_bi_canh_that.py
Clip gốc 640×352: đặt hình gốc phóng 2× ở giữa, nền là chính hình đó phóng kín khung và làm mờ.
Nguồn: assets/CREDIT.txt."""
import shutil
import subprocess
from pathlib import Path

A = Path(__file__).resolve().parent / "assets"
CLIPS = {"no_an_do": ("no_binh_gas_an_do.webm", 16.4, 5.6)}   # quả cầu lửa ở giây ~17,8


def main():
    for ten, (src, t0, dur) in CLIPS.items():
        d = A.parent / "build" / ("clip_" + ten)
        if d.exists():
            shutil.rmtree(d)
        d.mkdir(parents=True)
        fc = ("[0:v]split[a][b];"
              "[a]scale=-2:1920,crop=1080:1920,gblur=sigma=28,eq=brightness=-0.12[bg];"
              "[b]scale=1600:-2:flags=lanczos,crop=1080:ih:220:0,unsharp=5:5:0.7[fg];"
              "[bg][fg]overlay=0:(H-h)/2-120")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t0), "-t", str(dur), "-i", str(A / src),
                        "-filter_complex", fc, "-q:v", "2", str(d / "%04d.jpg")], check=True)
        print(ten, len(list(d.glob("*.jpg"))), "hình")


if __name__ == "__main__":
    main()
