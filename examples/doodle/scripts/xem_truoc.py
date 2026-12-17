"""Ảnh xem trước doodle: mỗi khung 4 mốc (15/45/75/97 %), render GPU (dừng nếu không phải NVIDIA).
    python examples/doodle/scripts/xem_truoc.py [doodle_demo] [--giay] [--ra file.png]
--giay: thêm một hàng render lại trên nền giấy (đặt NEN = "trang_nga")."""
import argparse
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

GOC = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(GOC))
from core import pipeline  # noqa: E402
from core.engine import H, W  # noqa: E402
from core.gpu_renderer import Renderer  # noqa: E402

MOC = (0.15, 0.45, 0.75, 0.97)


def nap(thu_muc):
    from core.projects import load_video
    pipeline.configure(load_video(thu_muc), thu_muc)
    return pipeline.plan()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video", nargs="?", default="doodle_demo")
    ap.add_argument("--giay", action="store_true")
    ap.add_argument("--ra", default=None)
    a = ap.parse_args()
    thu_muc = GOC / "projects" / a.video
    a.ra = a.ra or str(thu_muc / "build" / "doodle.png")
    rows = nap(thu_muc)
    f = ImageFont.truetype(str(GOC / "assets/fonts" / "BeVietnamPro-ExtraBold.ttf"), 26)
    hang = []
    with Renderer(motion_samples=3) as r:
        if "NVIDIA" not in r.device:
            raise SystemExit("Không phải GPU NVIDIA: " + r.device)
        for nen in ([None, "trang_nga"] if a.giay else [None]):
            for row in rows:
                row["fn"].__globals__["NEN"] = nen
            for row in rows:
                o = []
                for k in MOC:
                    i = min(row["frames"] - 1, int(row["frames"] * k))
                    im = Image.fromarray(np.frombuffer(bytes(r.frame(row, i)), np.uint8).reshape(H, W, 4)[:, :, :3])
                    im = im.resize((W // 3, H // 3), Image.LANCZOS)
                    ImageDraw.Draw(im).text((10, 8), "k{} {:.0f}% {}".format(row["k"], k * 100, nen or "nền kênh"),
                                            font=f, fill=(255, 60, 60))
                    o.append(np.asarray(im))
                hang.append(np.concatenate(o, 1))
    Path(a.ra).parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(np.concatenate(hang, 0)).save(a.ra)
    print("xong:", a.ra)


if __name__ == "__main__":
    main()
