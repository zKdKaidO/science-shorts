"""Cắt sẵn cảnh thật (NASA) thành chuỗi ảnh để visuals.py đọc theo thời gian.
Chạy 1 lần:  python projects/video_tau_odyssey/chuan_bi_canh_that.py
Ra: build/clip_<ten>/NNNN.jpg (dọc 1080×1920) và build/clip_chan_troi/NNNN.jpg (dải ngang 1920×450).
Nguồn từng file: assets/CREDIT.txt."""
import shutil
import subprocess
from pathlib import Path

A = Path(__file__).resolve().parent / "assets"
SRC = A / "odyssey_mars_report_2023.mp4"

# tên: (giây bắt đầu, độ dài, tâm x của vùng cắt dọc trong khung 1920 px)
CLIPS = {
    "rim": (59.9, 4.0, 1090),       # Odyssey trên rìa Sao Hỏa
    "mau_den": (37.75, 1.15, 960),  # mô hình Odyssey trên nền đen
    "mieng_ho": (42.95, 1.95, 1010),  # bay trên các miệng hố
    "nhin_xuong": (56.0, 2.6, 1050),  # tàu nhìn thẳng xuống
    "quet": (74.0, 4.6, 960),       # tàu quét bằng chùm thiết bị
}
BAND = ("chan_troi", 29.0, 5.8)     # đường chân trời do Odyssey chụp (ảnh thật THEMIS)


def run(args):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *args], check=True)


def lam_moi(d):
    if d.exists():
        shutil.rmtree(d)
    d.mkdir(parents=True)


def main():
    for ten, (t0, dur, cx) in CLIPS.items():
        d = A.parent / "build" / ("clip_" + ten)
        lam_moi(d)
        x0 = max(0, min(1920 - 608, int(cx - 304)))
        run(["-ss", str(t0), "-t", str(dur), "-i", str(SRC),
             "-vf", f"crop=608:1080:{x0}:0,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6",
             "-q:v", "2", str(d / "%04d.jpg")])
        print(ten, len(list(d.glob("*.jpg"))), "hình")
    ten, t0, dur = BAND
    d = A.parent / "build" / ("clip_" + ten)
    lam_moi(d)
    run(["-ss", str(t0), "-t", str(dur), "-i", str(SRC), "-vf", "crop=1920:440:0:300", "-q:v", "2",
         str(d / "%04d.jpg")])
    print(ten, len(list(d.glob("*.jpg"))), "hình")


if __name__ == "__main__":
    main()
