"""Cắt sẵn cảnh thật (NASA) từ assets/goc/ (file gốc nặng, không lên git) ra assets/.
Chạy 1 lần:  python projects/video_kinh_roman/chuan_bi_canh_that.py
- zoom_0..3.jpg: bốn nấc phóng quanh cụm sao NGC 1916, cắt từ ảnh 13051×7793.
- clip_nhap_nhay/: ô phóng to của video sao biến quang (bỏ chữ và thước tiếng Anh).
Nguồn từng file: assets/CREDIT.txt."""
import shutil
import subprocess
from pathlib import Path

from PIL import Image

Image.MAX_IMAGE_PIXELS = None
A = Path(__file__).resolve().parent / "assets"
GOC = A / "goc"
# (tâm x, tâm y, bề rộng) px trong ảnh gốc; nấc sau nằm trọn trong nấc trước
DICH = (7583.0, 5723.0)
DAU = (6600.0, 3650.0)
RONG = (3700.0, 1850.0, 925.0, 462.0)


def tam(w):
    k = (w - RONG[-1]) / (RONG[0] - RONG[-1])
    return DICH[0] + (DAU[0] - DICH[0]) * k, DICH[1] + (DAU[1] - DICH[1]) * k


def main():
    im = Image.open(GOC / "lmc_25.jpg").convert("RGB")
    for i, w in enumerate(RONG):
        cx, cy = tam(w)
        h = w * 16 / 9
        box = (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
        assert box[0] >= 0 and box[1] >= 0 and box[2] <= im.width and box[3] <= im.height, box
        im.crop(tuple(int(round(v)) for v in box)).resize((1620, 2880), Image.LANCZOS).save(
            A / ("zoom_%d.jpg" % i), quality=90)
    for f in ("n119.jpg", "tien_nu.jpg"):
        shutil.copy(GOC / f, A / f)
    d = A.parent / "build" / "clip_nhap_nhay"
    if d.exists():
        shutil.rmtree(d)
    d.mkdir(parents=True)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(GOC / "sao_nhap_nhay.mp4"), "-vf",
                    "crop=375:667:980:118,scale=1080:1920:flags=lanczos", "-q:v", "2", str(d / "%04d.jpg")], check=True)
    print(len(list(d.glob("*.jpg"))), "hình")


if __name__ == "__main__":
    main()
