"""Cắt sẵn clip thật thành chuỗi ảnh dọc 1080×1920 (30 hình/giây) cho the_gioi.clip.
Chạy 1 lần:  python projects/video_ngo_doc_thuc_pham/chuan_bi_canh_that.py
Hình gốc đặt ở giữa, nền là chính hình đó phóng kín khung và làm mờ. Timelapse B. cereus: mỗi hình cách 5 phút, khoảng 87 giờ.
Nguồn: assets/CREDIT.txt."""
import shutil
import subprocess
from pathlib import Path

A = Path(__file__).resolve().parent / "assets"
# ten: (file, giây bắt đầu, độ dài, vùng cắt "w:h:x:y" của hình gốc)
CLIPS = {
    "dia_thach": ("cereus_timelapse.webm", 0.0, 35.0, "480:480:80:0"),   # khuẩn lạc B. cereus mọc trên đĩa thạch
}


def main():
    for ten, (src, t0, dur, crop) in CLIPS.items():
        d = A.parent / "build" / ("clip_" + ten)
        if d.exists():
            shutil.rmtree(d)
        d.mkdir(parents=True)
        fc = ("[0:v]fps=30,crop=%s,split[a][b];"
              "[a]scale=-2:1920,crop=1080:1920,gblur=sigma=30,eq=brightness=-0.15[bg];"
              "[b]scale=1080:-2:flags=lanczos,unsharp=5:5:0.6[fg];"
              "[bg][fg]overlay=0:(H-h)/2-140") % crop
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t0), "-t", str(dur), "-i", str(A / src),
                        "-filter_complex", fc, "-q:v", "2", str(d / "%04d.jpg")], check=True)
        print(ten, len(list(d.glob("*.jpg"))), "hình")


if __name__ == "__main__":
    main()
