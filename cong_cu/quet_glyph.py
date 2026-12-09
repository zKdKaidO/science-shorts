"""Quét glyph: chạy mọi khung của một video (61 mốc/khung, chỉ CPU), ghi lại MỌI chuỗi được vẽ bằng
PIL ImageDraw.text cùng font thật sự dùng, rồi kiểm từng ký tự bằng fonttools.
Chạy:  python cong_cu/quet_glyph.py video_<ten>"""
import sys
from pathlib import Path

import numpy as np
from PIL import ImageDraw

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from core.engine import Layer  # noqa: E402
from render import load_project  # noqa: E402

SEEN = set()
_orig = ImageDraw.ImageDraw.text


def _text(self, xy, text, fill=None, font=None, *a, **kw):
    if font is not None and hasattr(font, "path"):
        SEEN.add((str(font.path), str(text)))
    return _orig(self, xy, text, fill, font, *a, **kw)


ImageDraw.ImageDraw.text = _text


def main(name):
    from fontTools.ttLib import TTFont
    from core import pipeline
    config, directory = load_project(name)
    pipeline.configure(config, directory)
    for row in pipeline.plan():
        for u in np.linspace(0, row["reference"], 61):
            row["fn"](Layer(), Layer(), float(u), row["reference"])
    cmaps, miss = {}, {}
    for path, text in SEEN:
        cm = cmaps.setdefault(path, TTFont(path, lazy=True).getBestCmap())
        for ch in text:
            if not ch.isspace() and ord(ch) not in cm:
                miss.setdefault((Path(path).name, ch), text)
    print("{}: {} chuỗi, {} font, {} ký tự thiếu".format(name, len(SEEN), len(cmaps), len(miss)))
    for (f, ch), text in sorted(miss.items()):
        print("   thiếu {!r} (U+{:04X}) trong {} — chuỗi: {}".format(ch, ord(ch), f, text))
    return 1 if miss else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "video_demo"))
