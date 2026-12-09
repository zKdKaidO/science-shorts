"""Đạo cụ riêng của video "Các loại sóng điện từ".

- em_wave(): sóng điện từ 3D chuẩn sách giáo khoa: hàng vectơ E (đỏ, phương y) và B (xanh, phương z) vuông góc
  nhau và vuông góc phương truyền; E và B CÙNG PHA. Vẽ bằng nét Scene3 (rẻ CPU), mũi tên lớn dùng arrow3d.
- wave_strip(): một sợi sóng (đường hình sin) dọc một đoạn thẳng, có thể đổi bước sóng / biên độ theo vị trí.
- spectrum_bar(): thước thang sóng điện từ 2D (λ giảm sang phải, f tăng), dải "bạn đang ở đây".
- earth(): Trái Đất (shader hành tinh của core) + tầng điện li + đài phát / vệ tinh.
Màu cố định: E đỏ, B xanh dương, phương truyền trắng.
"""

import math
from functools import lru_cache

import numpy as np

from core.engine import RECT, add_glow, line as draw_line, planet
from core.typography import line

C_E = np.array([1.25, 0.32, 0.30])
C_B = np.array([0.35, 0.62, 1.30])
C_V = np.array([1.0, 1.0, 1.0])
C_EM = np.array([1.25, 1.05, 0.45])      # sợi sóng "trung tính" (vàng)

# ---------------------------------------------------------------- dải sóng (log10 λ, mét)
BANDS = [  # (khoá, nhãn ngắn, log λ đầu (dài), log λ cuối (ngắn), màu 0..1)
    ("mw", "MEDIUM", 3.0, 2.0, (0.62, 0.66, 0.74)),
    ("sw", "SHORT", 2.0, 1.0, (0.55, 0.62, 0.78)),
    ("vhf", "ULTRA-SHORT", 1.0, -3.0, (0.45, 0.62, 0.86)),
    ("ir", "INFRARED", -3.0, -6.12, (0.85, 0.22, 0.20)),
    ("vis", "VISIBLE", -6.12, -6.42, None),
    ("uv", "UV", -6.42, -8.0, (0.62, 0.30, 1.0)),
]
MICRO = (-0.5, -3.0)            # vi ba: phần ngắn nhất của sóng cực ngắn (cỡ cm)
LOG_L, LOG_R = 3.2, -8.2


def rainbow(t):
    """t: 0 (đỏ) -> 1 (tím), màu 0..1."""
    stops = [(0.0, (1.0, 0.15, 0.12)), (0.2, (1.0, 0.55, 0.1)), (0.38, (1.0, 0.95, 0.2)), (0.55, (0.2, 0.9, 0.3)),
             (0.72, (0.15, 0.55, 1.0)), (0.86, (0.3, 0.25, 1.0)), (1.0, (0.62, 0.2, 0.95))]
    for (a, ca), (b, cb) in zip(stops, stops[1:]):
        if t <= b:
            k = (t - a) / (b - a)
            return tuple(ca[i] + (cb[i] - ca[i]) * k for i in range(3))
    return stops[-1][1]


def band_color(logl):
    """Màu theo bước sóng (dùng cho sợi sóng bay dọc thang)."""
    for key, _, l0, l1, col in BANDS:
        if l1 <= logl <= l0:
            if col is None:
                return rainbow((l0 - logl) / (l0 - l1))
            return col
    return (0.55, 0.58, 0.66)


def spectrum_bar(img, add, u, x0, x1, y, h, t0=0.0, light=None, labels=True, a=1.0, reveal=None):
    """Thước 2D: trái = bước sóng dài, phải = ngắn. light: khoá dải đang nói tới (sáng lên, dải khác mờ).
    reveal: (t_bat_dau, giây_mỗi_dải) -> các dải sáng lần lượt."""
    def X(logl):
        return x0 + (x1 - x0) * (LOG_L - logl) / (LOG_L - LOG_R)

    img.put(RECT, (x0 + x1) / 2, y, (x1 - x0) / 2 + 6, h / 2 + 6, (0.05, 0.06, 0.10), 0.85 * a, z=10)
    for i, (key, lab, l0, l1, col) in enumerate(BANDS):
        k = 1.0
        if reveal is not None:
            k = min(1.0, max(0.0, (u - reveal[0] - i * reveal[1]) / 0.3))
        dim = 1.0 if light is None or light == key or (light == "micro" and key == "vhf") else 0.28
        xa, xb = X(l0), X(l1)
        if col is None:
            n = 14
            for j in range(n):
                c = rainbow((j + 0.5) / n)
                img.put(RECT, xa + (xb - xa) * (j + 0.5) / n, y, (xb - xa) / n / 2 + 0.6, h / 2, c, a * k * dim, z=0)
        else:
            img.put(RECT, (xa + xb) / 2, y, (xb - xa) / 2 - 1.5, h / 2, col, a * k * dim, z=4)
        if light == key or (light == "micro" and key == "vhf"):
            add_glow(add, (xa + xb) / 2, y, (xb - xa) * 1.2 + 60, np.array(col or (1, 1, 1)) * 0.35 * a)
        if labels and k > 0 and h >= 40:
            line(img, lab, (xa + xb) / 2, y + h / 2 + 34 + (40 if i % 2 else 0), u, t0, None, style="caption",
                 color=(230, 232, 240) if dim == 1.0 else (110, 115, 130), a=a * k)
    if light == "micro":                                     # vi ba: vạch riêng trong dải cực ngắn
        xa, xb = X(MICRO[0]), X(MICRO[1])
        img.put(RECT, (xa + xb) / 2, y, (xb - xa) / 2, h / 2 + 4, (0.25, 0.95, 0.85), a, z=4)
        add_glow(add, (xa + xb) / 2, y, 160, np.array([0.2, 0.9, 0.8]) * 0.4 * a)
    return X


def em_wave(s3, add, x0, x1, lam, amp, t, a=1.0, speed=1.0, n_vec=46, y=0.0, z=0.0, show_e=True, show_b=True,
            curve=True, axis=True, clip=None):
    """Sóng điện từ dọc trục x từ x0 tới x1. E dao động theo y, B theo z, cùng pha: sin(k x − ω t).
    clip: chỉ vẽ phần x <= clip (sóng đang lan tới)."""
    k = 2 * math.pi / lam
    w = k * speed
    xe = x1 if clip is None else min(x1, clip)
    if xe <= x0:
        return
    base = np.array([0.0, y, z])
    if axis:
        s3.line(base + (x0 - 0.5, 0, 0), base + (x1 + 0.6, 0, 0), (0.85, 0.87, 0.92), px=2.0, a=0.7 * a)
    xs = np.linspace(x0, xe, max(4, int(n_vec * (xe - x0) / max(1e-6, x1 - x0))))
    ph = np.sin(k * xs - w * t)
    for x, s in zip(xs, ph):
        p = base + (x, 0, 0)
        if show_e:
            s3.line(p, p + (0, amp * s, 0), tuple(C_E), px=3.0, a=0.9 * a)
        if show_b:
            s3.line(p, p + (0, 0, amp * 0.8 * s), tuple(C_B), px=3.0, a=0.9 * a)
    if curve:
        xf = np.linspace(x0, xe, 160)
        sf = np.sin(k * xf - w * t)
        if show_e:
            s3.strip(np.stack([xf, y + amp * sf, np.full_like(xf, z)], 1), C_E, px=4.0, a=a)
        if show_b:
            s3.strip(np.stack([xf, np.full_like(xf, y), z + amp * 0.8 * sf], 1), C_B, px=4.0, a=a)


def wave_strip(s3, add, p0, p1, lam, amp, t, color, a=1.0, px=4.0, up=(0, 1, 0), speed=1.0, n=220,
               lam_fn=None, amp_fn=None, glow=True):
    """Sợi sóng hình sin chạy từ p0 tới p1. lam_fn(s)/amp_fn(s) (s = 0..1 dọc đoạn) cho bước sóng/biên độ đổi."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
    L = np.linalg.norm(p1 - p0)
    if L < 1e-6:
        return
    s = np.linspace(0, 1, n)
    if lam_fn is None:
        phase = 2 * math.pi * (s * L) / lam
    else:
        lams = np.array([lam_fn(v) for v in s])
        phase = np.r_[0, np.cumsum(2 * math.pi * np.diff(s) * L / ((lams[1:] + lams[:-1]) / 2))]
    amps = amp if amp_fn is None else np.array([amp_fn(v) for v in s])
    disp = np.sin(phase - 2 * math.pi * speed * t) * amps
    P = p0 + (p1 - p0) * s[:, None] + np.asarray(up, float) * disp[:, None]
    s3.strip(P, np.asarray(color), px=px, a=a)
    if glow:
        s3.glow(add, P[-1], 0.5, np.asarray(color) * 0.6 * a)


# ---------------------------------------------------------------- Trái Đất + tầng điện li
EARTH_R = 6.0
IONO_R = 7.3


def surf(ang, r=EARTH_R):
    """Điểm trên mặt cắt (mặt phẳng xy) của Trái Đất tâm (0, -R, 0); ang = 0 ở đỉnh, dương sang phải."""
    return np.array([r * math.sin(ang), -EARTH_R + r * math.cos(ang), 0.0])


def earth(img, s3, add, cam, spin=0.0, iono_col=(0.4, 0.6, 1.0), iono_a=0.5, a=1.0, iono=True):
    c = np.array([0.0, -EARTH_R, 0.0])
    x, y, z = cam.p(c)
    if z > 0:
        planet(img, x, y, cam.px(EARTH_R, z), spin=spin, a=a)
    if iono:
        th = np.linspace(-1.9, 1.9, 140)
        for dr, k in ((0.0, 1.0), (0.18, 0.5), (-0.18, 0.5)):
            P = np.stack([(IONO_R + dr) * np.sin(th), -EARTH_R + (IONO_R + dr) * np.cos(th), np.full_like(th, 0.6)],
                         1)
            s3.strip(P, np.asarray(iono_col), px=5.0 * k + 1, a=iono_a * a * k)


def tower(s3, ang, h=0.9, a=1.0, col=(0.85, 0.87, 0.92)):
    """Cột anten (khung tam giác) đặt trên mặt Trái Đất."""
    base = surf(ang)
    up = base - np.array([0.0, -EARTH_R, 0.0])
    up = up / np.linalg.norm(up)
    side = np.array([up[1], -up[0], 0.0])
    top = base + up * h
    for sg in (-1, 1):
        s3.line(base + side * 0.18 * sg + (0, 0, 0.8), top + (0, 0, 0.8), col, px=3.0, a=a)
    for k in (0.3, 0.55, 0.8):
        p = base + up * h * k + (0, 0, 0.8)
        w = 0.18 * (1 - k)
        s3.line(p - side * w, p + side * w, col, px=2.0, a=a)
    s3.sphere(top + (0, 0, 0.8), 0.07, (1.3, 0.3, 0.3), a)
    return top + (0, 0, 0.8)


# ---------------------------------------------------------------- thẻ công thức có ký hiệu ⊥ (Inter thiếu glyph này)
@lru_cache(maxsize=8)
def perp_card(text="E ⊥ B ⊥ v", size=64, label=None):
    """Giống core.the_chu.formula_card nhưng ký tự Inter không có (⊥) được vẽ bằng DejaVu Sans Mono."""
    from PIL import Image, ImageDraw
    from core import the_chu as TC
    from core.engine import RS, _font
    face = _font(TC.INTER, int(size * RS))
    alt = _font(str(TC.FONT / "DejaVuSansMono.ttf"), int(size * 1.05 * RS))
    small = _font(TC.INTER_MED, int(max(24, size * 0.5) * RS))
    runs = [(ch, alt if ch == "⊥" else face) for ch in text]
    widths = [f.getlength(ch) for ch, f in runs]
    l, t, r, b = face.getbbox("EBv")
    tw, th = sum(widths), b - t
    lab_h = 0
    if label:
        lb = small.getbbox(label.upper())
        tw = max(tw, lb[2] - lb[0])
        lab_h = small.getbbox("Ag")[3] + 10 * RS
    pad, bar = 30 * RS, 12 * RS
    ww, hh = int(tw + 2 * pad + bar), int(th + 2 * pad + lab_h)
    im = Image.new("RGBA", (ww, hh), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, ww - 1, hh - 1), radius=16 * RS, fill=(250, 250, 250, 255))
    d.rounded_rectangle((0, 0, bar + 16 * RS, hh - 1), radius=16 * RS, fill=TC.RED)
    d.rectangle((bar, 0, bar + 16 * RS, hh - 1), fill=(250, 250, 250, 255))
    if label:
        d.text((bar + pad, pad * 0.7), label.upper(), font=small, fill=(150, 30, 40))
    x = bar + pad
    for (ch, f), w in zip(runs, widths):
        d.text((x, pad + lab_h + th), ch, font=f, fill=TC.INK_DARK, anchor="ls")
        x += w
    return TC._finish(TC._shadow(im, 16, (0, 10), .5))
