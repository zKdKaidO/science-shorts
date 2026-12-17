"""Bàn tay 2D (tuỳ chọn, MẶC ĐỊNH TẮT): một ảnh PNG có alpha + meta đầu bút, chỉ trượt theo đầu nét,
lắc nhẹ quanh đầu bút, có bóng mờ. Chưa có ảnh -> không vẽ tay.

assets/tay/meta.json: {"file": "tay.png", "dau_but": [x, y], "ti_le": 0.6, "goc": 0,
                             "nguon": "<link + giấy phép ảnh>"}
Tạo từ ảnh nền trắng: python tools/tach_tay.py <ảnh> [--dau-but X Y]"""
import json
import math
from functools import lru_cache

import numpy as np
from PIL import Image, ImageFilter

from ..engine import IMAGE, ROOT, WHITE

THU_MUC = ROOT / "assets" / "tay"


@lru_cache(maxsize=2)
def anh_tay():
    """-> (ảnh, ảnh bóng, (nx, ny), góc rad, tỉ lệ) hoặc None khi chưa có ảnh tay."""
    f = THU_MUC / "meta.json"
    if not f.exists():
        return None
    m = json.loads(f.read_text(encoding="utf-8"))
    im = Image.open(THU_MUC / m["file"]).convert("RGBA")
    a = im.getchannel("A").filter(ImageFilter.GaussianBlur(max(3, im.width // 60)))
    bong = Image.merge("RGBA", (Image.new("L", im.size, 30),) * 3 + (a,))
    return im, bong, tuple(m["dau_but"]), math.radians(m.get("goc", 0.0)), float(m["ti_le"])


def dat_tay(tay, x, y, goc=0.0, ti_le=1.0):
    """Tâm ảnh, tỉ lệ, góc sao cho ĐẦU BÚT của ảnh trùng (x, y); xoay quanh đầu bút."""
    im, _, (nx, ny), g0, s0 = tay
    s, g = s0 * ti_le, g0 + goc
    c, si = math.cos(g), math.sin(g)
    dx, dy = (nx - im.width / 2) * s, (ny - im.height / 2) * s
    return np.array([x - (c * dx - si * dy), y - (si * dx + c * dy)]), s, g


def ve_tay(img, tay, x, y, goc=0.0, ti_le=1.0, nang=0.0):
    im, bong = tay[0], tay[1]
    (cx, cy), s, g = dat_tay(tay, x, y - 12 * nang, goc, ti_le * (1 + 0.04 * nang))
    lb = (12 + 30 * nang) * ti_le
    img.put(IMAGE, cx + lb, cy + lb * 1.3, im.width / 2 * s, im.height / 2 * s, WHITE, 0.28 - 0.1 * nang,
            angle=g, image=bong)
    img.put(IMAGE, cx, cy, im.width / 2 * s, im.height / 2 * s, WHITE, 1.0, angle=g, image=im)
