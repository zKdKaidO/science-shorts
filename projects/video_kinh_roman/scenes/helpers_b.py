"""Khung 5–7: quy luật của bà Leavitt · cái mốc của vũ trụ · con mắt rộng.
khungN(img, add, u, D): u = giây hoạt hình gốc (nhịp 3,5 tiếng/giây, xem script.txt)."""

import math

import numpy as np
from PIL import Image, ImageDraw

from core.engine import add_glow, blit, circle, line, polyline
from core.hoat_hinh import in_out_sine, out_back, out_cubic
from core.khong_gian import cam_path
from .. import visuals as G
from .helpers_a import khoanh, lk
from ..visuals import Rx, Ry, Rz, S, T, seg, smooth

NGUON_LEAVITT = "Ảnh: khoảng 1898, phạm vi công cộng (Wikimedia Commons)"

# =====================================================================  KHUNG 5
PD5 = G.cum(0.2, [
    "Năm [1912], nhà thiên văn [Leavitt]",
    "công bố [lời giải],",
    "nhờ loại sao tên là [Cepheid].",
    "Chúng [phồng ra] rồi [co lại],",
    "[sáng lên] rồi [mờ đi] theo nhịp.",
    "Bà nhận ra sao [càng sáng]",
    "thì nhịp [càng chậm].",
    "[Đo nhịp], ta biết sao [sáng thật] cỡ nào,",
    "rồi tính ra [khoảng cách].",
])


@G.lru_cache(maxsize=None)
def chan_dung():
    """Ảnh chân dung viền trắng, góc bo."""
    im = Image.open(G.ASSETS / "leavitt.jpg").convert("RGB")
    w, h = 700, 900
    k = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * k) + 1, int(im.height * k) + 1), Image.LANCZOS)
    x = (im.width - w) // 2
    im = im.crop((x, 0, x + w, h))
    nen = Image.new("RGBA", (w + 36, h + 36), (0, 0, 0, 0))
    dr = ImageDraw.Draw(nen)
    dr.rounded_rectangle((0, 0, w + 35, h + 35), 34, fill=(245, 243, 236, 255))
    mk = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mk).rounded_rectangle((0, 0, w - 1, h - 1), 22, fill=255)
    nen.paste(im, (18, 18), mk)
    nen.info["scale"] = 1
    return nen


def _nhip(t, P):
    """Đường sáng Cepheid: lên nhanh, xuống chậm; trả 0..1."""
    x = (t / P) % 1.0
    return smooth(x / 0.28) if x < 0.28 else 1 - smooth((x - 0.28) / 0.72)


# =====================================================================  KHUNG 6
PD6 = G.cum(0.2, [
    "Nhờ sao [Cepheid], khoảng [một trăm năm trước],",
    "Hubble chứng minh [Tiên Nữ]",
    "là [một thiên hà khác], nằm ngoài Ngân Hà.",
    "Còn khoảng cách tới [Đám Mây Magellan Lớn]",
    "nay đã đo được với [sai số] chỉ khoảng [1%].",
    "Nó thành [cái mốc] để chỉnh thước,",
    "rồi đo [ra xa hơn nữa].",
])
NGUON_TIENNU = "Ảnh tử ngoại: NASA/JPL/California Institute of Technology"
BAC = [(-1.6, 0.0, 0.0), (1.4, 1.2, -1.5), (-1.8, 2.7, -5.0), (2.0, 4.6, -9.5), (-2.0, 6.9, -15.0), (2.6, 9.6, -21.5)]


# =====================================================================  KHUNG 7
PD7 = G.cum(0.2, [
    "Roman chụp vùng này để [hiệu chuẩn],",
    "trước khi chính thức làm việc",
    "vào khoảng [đầu năm sau].",
    "Mỗi lần chụp, nó bao được vùng trời",
    "rộng gấp [ít nhất 100 lần] kính Hubble.",
    "Vậy nên hãy nhớ: một ngôi sao [nhấp nháy]",
    "có thể cho ta biết [vũ trụ rộng tới đâu].",
])
