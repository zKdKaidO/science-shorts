"""Toạ độ cảnh, primitive hoạt hình và tài nguyên dùng chung. Không có buffer khung hình trên CPU:
mọi điểm ảnh do GPU (shaders/) vẽ."""

from functools import lru_cache
from pathlib import Path
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
W, H = 1080, 1920      # khung xuất (dọc 9:16)
FPS = 60               # 60 hình/giây cho chuyển động mượt (đổi 30 nếu muốn dựng nhanh hơn)
RS = 2                 # khử răng cưa siêu lấy mẫu: GPU vẽ ở (W·RS)×(H·RS) rồi thu về W×H
F_UI, F_SB, F_B, F_MONO = (
    str(ROOT / "assets/fonts" / name)
    for name in ("Inter-Medium.otf", "Inter-SemiBold.otf", "Inter-Bold.otf", "DejaVuSansMono.ttf")
)
ACC, MUTED = (255, 196, 120), (150, 160, 200)
C_TRAIL = np.array([0.50, 0.74, 0.91])
C_HEAD = np.array([0.80, 1.08, 1.31])
# Màu proton (cam) / neutron (xanh) thống nhất cho mọi hạt nhân.
PROTON, NEUTRON = "#eaa062", "#559ed1"
PALETTES = {
    "He": (PROTON, NEUTRON),   # hạt alpha
    "Au": (PROTON, NEUTRON),   # hạt nhân vàng
    "Al": (PROTON, NEUTRON),   # hạt nhân nhôm (so sánh)
    "Rn": (PROTON, NEUTRON),   # hạt nhân radon trong nguồn phóng xạ
}
# (số nucleon, số proton) — dùng khi dựng atlas 3D trên GPU
NUCLEONS = {"He": (4, 2), "Au": (197, 79), "Al": (27, 13), "Rn": (222, 86)}
TILES = {name: index for index, name in enumerate(PALETTES)}
RECT, DISK, LINE, GLOW, NUCLEUS, IMAGE, ROD, WATER, CELL, SPHERE, FOIL, WAVE, CLOUD, BEAM = range(14)
WHITE = (1.0, 1.0, 1.0)


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def seg(t, a, b):
    return clamp((t - a) / (b - a)) if b > a else float(t >= a)


def ease_out(x):
    return 1 - (1 - x) ** 3


def ease_io(x):
    return x * x * (3 - 2 * x)


def fade_win(t, a, b, d=0.35):
    return clamp(min((t - a) / d, (b - t) / d))


def lerp2(p, q, u):
    return (p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u)


def fmt_int(n):
    return f"{n:,}".replace(",", ".")


class Cam:
    """Camera 2D: toạ độ "thế giới" = toạ độ màn hình khi zoom = 1 và tâm (540, 960)."""

    def __init__(self, cx=W / 2, cy=960.0, zoom=1.0):
        self.cx, self.cy, self.zoom = cx, cy, zoom

    def p(self, x, y=None):
        if y is None:
            x, y = x
        return (W / 2 + (x - self.cx) * self.zoom, 960.0 + (y - self.cy) * self.zoom)

    def s(self, r):
        return r * self.zoom


def cam_lerp(a, b, u):
    """Nội suy camera theo log(zoom) để zoom mượt."""
    za, zb = math.log(a.zoom), math.log(b.zoom)
    z = math.exp(za + (zb - za) * u)
    # giữ chuyển động tâm cân đối với zoom
    return Cam(a.cx + (b.cx - a.cx) * u, a.cy + (b.cy - a.cy) * u, z)


def sphere(layer, x, y, r, color, a=1.0, glassy=False):
    """Khối cầu có chiếu sáng (vẽ trên GPU). glassy=True: cầu trong mờ, sáng viền."""
    layer.put(SPHERE, x, y, r, r, color, a, z=1.0 if glassy else 0.0)


def cloud(layer, x, y, rx, ry, color, a=1.0):
    """Đám mây mật độ (electron, điện tích) mềm, trộn alpha."""
    layer.put(CLOUD, x, y, rx, ry, color, a)


def foil(layer, x, y, rx, ry, color, a=1.0, angle=0.0, sheen=0.0):
    """Tấm kim loại mỏng có ánh kim (GPU)."""
    layer.put(FOIL, x, y, rx, ry, color, a, angle, 0.0, sheen)


def wave(layer, start, end, color, amp=10.0, wavelength=26.0, a=1.0):
    """Photon dạng sóng hình sin dọc theo đoạn start→end (GPU)."""
    dx, dy = end[0] - start[0], end[1] - start[1]
    half = math.hypot(dx, dy) / 2
    layer.put(WAVE, (start[0] + end[0]) / 2, (start[1] + end[1]) / 2, half + 2, amp + 4,
              color, a, math.atan2(dy, dx), amp, wavelength)


QUADS = "quads"  # nhóm tứ giác (mặt khối 3D), vẽ bằng shaders/quad.*


class Layer:
    """Các nhóm instance theo đúng thứ tự thêm vào (thứ tự vẽ = thứ tự gọi)."""

    def __init__(self):
        self.groups = []
        self.warm = 0.0
        self.photo_alpha = 0.0
        self.mesh_jobs = []
        self.nen = None          # nền chủ đề (core/nen.py); None = nền cũ
        self.mat_na = ([], [], [], [])   # nét mặt nạ vẽ tay (core/ve_tay): 4 kênh, mỗi kênh list mảng N×12

    def ghi(self, arr, image=None):
        """Thêm nhiều bản ghi một lúc (mảng numpy N×12 cùng ảnh) — nét vẽ tay, giữ đúng thứ tự vẽ."""
        if len(arr):
            self.groups.append((image, arr))
            self.groups.append((image, []))

    def put(self, kind, x, y, rx, ry, color, a=1.0, angle=0.0, z=0.0, w=0.0, image=None):
        if a <= 0 or rx <= 0 or ry <= 0:
            return
        if not self.groups or self.groups[-1][0] is QUADS or (image is not None and self.groups[-1][0] is not image):
            self.groups.append((image, []))
        self.groups[-1][1].append((x, y, rx, ry, *color, a, kind, angle, z, w))

    def quad(self, p0, p1, p2, p3, color, a=1.0):
        """Tứ giác lồi (toạ độ màn hình), 4 đỉnh theo thứ tự vòng quanh. Tam giác: p3 = p2."""
        if a <= 0:
            return
        if not self.groups or self.groups[-1][0] is not QUADS:
            self.groups.append((QUADS, []))
        self.groups[-1][1].append((p0[0], p0[1], p1[0], p1[1], p2[0], p2[1], p3[0], p3[1], *color, a))

    def bulk(self, records):
        if len(records):
            self.groups.append((None, records))
            self.groups.append((None, []))


def draw_nucleus(img, kind, x, y, rpx, alpha=1.0, sx=1.0, sy=1.0):
    img.put(NUCLEUS, x, y, rpx * sx * 1.10, rpx * sy * 1.10, WHITE, alpha, z=TILES[kind])


PLANET = 14


def planet(layer, x, y, R, spin=0.0, texture=None, a=1.0):
    """Trái Đất: shader thủ tục (đại dương, lục địa, băng, mây, ngày-đêm, khí quyển).
    texture: ảnh equirectangular (vd. assets/earth.jpg — NASA Blue Marble, phạm vi công cộng) -> dùng ảnh thật."""
    layer.put(PLANET, x, y, R * 1.10, R * 1.10, (1.0, 1.0, 1.0), a, z=spin, w=1.0 if texture is not None else 0.0,
              image=texture)


def add_glow(layer, x, y, size, color):
    layer.put(GLOW, x, y, size / 2, size / 2, color)


def circle(layer, center, radius, color, width=0.0, a=1.0):
    layer.put(DISK, *center, radius + 1, radius + 1, color, a, z=width)


def line(layer, start, end, color, width=2, a=1.0, tapered=False):
    dx, dy = end[0] - start[0], end[1] - start[1]
    half = math.hypot(dx, dy) / 2
    r = width / 2
    layer.put(
        LINE,
        (start[0] + end[0]) / 2,
        (start[1] + end[1]) / 2,
        half + r + 1,
        r + 1,
        color,
        a,
        math.atan2(dy, dx),
        half,
        -r if tapered else r,
    )


def polyline(layer, points, color, width, a=1.0):
    for p, q in zip(points, points[1:]):
        line(layer, p, q, color, width, a)


def neutron(add, head, tail, fade=1.0, thick=2, head_size=26):
    line(add, tail, head, C_TRAIL, thick + 0.65, fade, tapered=True)
    add_glow(add, *head, head_size * 1.25, C_HEAD * fade * 0.67)
    circle(add, head, max(1.5, head_size * 0.107), (0.81, 0.92, 1.0), a=fade)


def flash(add, x, y, u, base, strength=0.9):
    if 0 <= u <= 0.8:
        add_glow(
            add,
            x,
            y,
            max(8, base * (2.5 + 5 * u)),
            np.array([1.0, 0.78, 0.53]) * math.exp(-u / 0.16) * strength,
        )


def moving_neutron(add, p0, p1, t, t0, t1, fade=1.0, trail=0.28, size=30, thick=2):
    if t0 <= t <= t1 and t1 > t0 and fade > 0:
        u = (t - t0) / (t1 - t0)
        head = lerp2(p0, p1, u)
        neutron(add, head, lerp2(p0, p1, max(0, u - trail)), fade, thick, size)
        return head


@lru_cache(maxsize=40)
def _font(path, size):
    return ImageFont.truetype(path, size)


@lru_cache(maxsize=400)
def text(s, font=F_UI, size=40, color=(255, 255, 255)):
    """Chữ rasterize MỘT lần ở độ phân giải RS lần (sắc nét khi GPU siêu lấy mẫu), rồi dùng lại."""
    face = _font(font, int(round(size * RS)))
    l, t, r, b = face.getbbox(s)
    pad = 14 * RS
    im = Image.new("RGBA", (max(1, r - l) + 2 * pad, max(1, b - t) + 2 * pad))
    ImageDraw.Draw(im).text((pad - l, pad - t), s, font=face, fill=tuple(color) + (255,))
    im.info["scale"] = RS
    return im


@lru_cache(maxsize=600)
def text_line(s, font=F_UI, size=40, color=(255, 255, 255)):
    """Như text() nhưng chiều cao theo dòng chữ của font (ascent + descent), canh theo đường chân chữ:
    các từ/chữ số vẽ riêng rẽ vẫn thẳng hàng tuyệt đối (dùng cho hệ thống chữ chuyển động)."""
    face = _font(font, int(round(size * RS)))
    asc, desc = face.getmetrics()
    l, _, r, _ = face.getbbox(s)
    pad = 14 * RS
    im = Image.new("RGBA", (max(1, r - l) + 2 * pad, asc + desc + 2 * pad))
    ImageDraw.Draw(im).text((pad - l, pad + asc), s, font=face, fill=tuple(color) + (255,), anchor="ls")
    im.info["scale"] = RS
    return im


def size_of(im):
    """Kích thước ảnh chữ/nhãn theo toạ độ cảnh (pixel khung 1080×1920)."""
    k = im.info.get("scale", 1)
    return im.width / k, im.height / k


@lru_cache(maxsize=64)
def pill(label, bg=(220, 60, 70), size=26, fg=(255, 255, 255)):
    label_im = text(label, F_SB, size, fg)
    w, h = label_im.size
    m = 12 * RS
    im = Image.new("RGBA", (w + 2 * m, h + 4 * RS))
    ImageDraw.Draw(im).rounded_rectangle(
        (0, 0, im.width - 1, im.height - 1), radius=h // 2, fill=tuple(bg) + (255,)
    )
    im.alpha_composite(label_im, (m, 2 * RS))
    im.info["scale"] = RS
    return im


def blit(layer, im, x, y, a=1.0, scale=1.0):
    w, h = size_of(im)
    layer.put(IMAGE, x, y, w / 2 * scale, h / 2 * scale, WHITE, a, image=im)


def blit_crop(layer, im, x, y, v0, v1, a=1.0, scale=1.0, tint=WHITE):
    """Vẽ dải ngang [v0, v1] (tỉ lệ theo chiều cao, 0 = mép trên) của ảnh, tâm dải tại (x, y).
    Dùng cho hiệu ứng mặt nạ (chữ trượt ra từ sau một khe) — cắt ngay trên GPU, không tạo ảnh mới."""
    if v1 - v0 <= 1e-4:
        return
    w, h = size_of(im)
    layer.put(IMAGE, x, y, w / 2 * scale, h * (v1 - v0) / 2 * scale, tint, a, z=v0, w=v1, image=im)


def blit_tl(layer, im, x, y, a=1.0):
    w, h = size_of(im)
    blit(layer, im, x + w / 2, y + h / 2, a)


def panel(img, x0, y0, x1, y1, alpha=1.0, r=24):
    x, y, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2
    img.put(RECT, x, y, rx + 1, ry + 1, (0.20, 0.25, 0.39), alpha * 0.85, z=r)
    img.put(RECT, x, y, rx - 1, ry - 1, (0.066, 0.089, 0.16), alpha, z=r - 2)


def arrow(img, x0, y0, x1, y1, col, a=1.0, w=5):
    line(img, (x0, y0), (x1, y1), col, w, a)
    dx, dy = x0 - x1, y0 - y1
    for sign in (-1, 1):
        line(
            img, (x1, y1), (x1 + 0.24 * dx - sign * 0.20 * dy, y1 + 0.24 * dy + sign * 0.20 * dx), col, w, a
        )


def icon(img, add, kind, x, y, a=1.0, r=34):
    colors = {"x": (0.95, 0.47, 0.43), "out": (0.67, 0.71, 0.82), "ok": (0.52, 0.87, 0.59)}
    col = colors[kind]
    circle(img, (x, y), r, col, 3, a)
    k = r * 0.42
    if kind == "x":
        for sign in (-1, 1):
            line(img, (x - k, y - sign * k), (x + k, y + sign * k), col, 4, a)
    elif kind == "ok":
        polyline(img, [(x - k, y), (x - k * 0.25, y + k * 0.7), (x + k, y - k * 0.6)], col, 4, a)
    else:
        arrow(img, x - k, y + k, x + k, y - k, col, a, 4)
    add_glow(add, x, y, r * 3, np.array(col) * 0.14 * a)


def load_archive(path):
    try:
        with Image.open(path) as source:
            photo = ImageOps.exif_transpose(source).convert("RGBA")
        photo.thumbnail((W - 100, H - 420), Image.Resampling.LANCZOS)
        return photo
    except (OSError, ValueError) as exc:
        print(f"Không đọc được ảnh ({path}): {exc}.")
        return None
