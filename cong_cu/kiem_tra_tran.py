"""Test tràn khung cho mọi video_* (hoặc các video chỉ định):
duyệt the_chu.TRACE ở 61 mốc mỗi khung, báo mọi thẻ có mép NHÌN THẤY cách viền khung dưới LE px.

Chạy:  python cong_cu/kiem_tra_tran.py                 (mọi video)
       python cong_cu/kiem_tra_tran.py video_<ten> [--le 20]
Chỉ dùng CPU để chạy logic khung (không dựng pixel); mép thẻ tính từ kênh alpha của ảnh thẻ (bỏ bóng mờ).
"""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core import the_chu  # noqa: E402
from core.engine import H, W, Layer, size_of  # noqa: E402
from render import load_project, projects  # noqa: E402

_BBOX = {}


def visible_box(im, thresh=110):
    """Hộp chứa phần ảnh đủ đậm (alpha > thresh), theo toạ độ khung, tương đối với tâm thẻ."""
    key = id(im)
    if key not in _BBOX:
        a = np.asarray(im.getchannel("A"))
        ys, xs = np.nonzero(a > thresh)
        w, h = size_of(im)
        kx, ky = w / im.width, h / im.height
        if len(xs) == 0:
            _BBOX[key] = (im, None)
        else:
            _BBOX[key] = (im, (xs.min() * kx - w / 2, ys.min() * ky - h / 2,
                               (xs.max() + 1) * kx - w / 2, (ys.max() + 1) * ky - h / 2))
    return _BBOX[key][1]


def check(name, le=20.0):
    from core import pipeline
    config, directory = load_project(name)
    pipeline.configure(config, directory)
    loi = {}
    for row in pipeline.plan():
        for u in np.linspace(0, row["reference"], 61):
            the_chu.TRACE = []
            row["fn"](Layer(), Layer(), float(u), row["reference"])
            for x, y, w, h, im in the_chu.TRACE:
                box = visible_box(im)
                if box is None:
                    continue
                x0, y0, x1, y1 = x + box[0], y + box[1], x + box[2], y + box[3]
                m = min(x0, y0, W - x1, H - y1)
                if m < le:
                    k = (row["k"], round(x), round(y), round(x1 - x0), round(y1 - y0))
                    loi.setdefault(k, (round(float(u), 2), round(m, 1)))
    the_chu.TRACE = None
    return loi


def main(argv):
    le = 20.0
    if "--le" in argv:
        i = argv.index("--le")
        le = float(argv[i + 1])
        del argv[i:i + 2]
    names = argv or [p.name for p in projects()]
    tong = 0
    for name in names:
        loi = check(name, le)
        tong += len(loi)
        print("{}: {} thẻ tràn (mép < {} px)".format(name, len(loi), le))
        for (k, x, y, w, h), (u, m) in sorted(loi.items()):
            print("   khung {:2d}  u={:5.2f}s  tâm=({:4d},{:4d})  cỡ {}×{}  mép gần nhất {} px".format(k, u, x, y, w, h, m))
    return 1 if tong else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
