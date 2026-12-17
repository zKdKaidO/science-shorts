"""THẺ CHỮ KIỂU BIÊN TẬP (editorial title cards) — chữ có "thân": khung viền, băng đỏ, chữ nổi 3D,
giấy note viết tay, dải băng răng cưa, thẻ trắng chữ đỏ. Phối font đậm/nhẹ, màu nhấn, bóng đổ.

Mỗi thẻ được Pillow vẽ thành MỘT ảnh (độ phân giải RS lần, có cache) rồi GPU vẽ + làm chuyển động
(bật lò xo, trượt, quét ngang, đập vào, xoay nghiêng). Không vẽ lại ảnh mỗi khung -> CPU rất nhẹ.

Font (OFL, miễn phí, hỗ trợ tiếng Việt): Be Vietnam Pro (Black / ExtraBold / Light), Patrick Hand (viết tay).
"""

import math
from functools import lru_cache

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

from . import bang_mau
from .engine import ROOT, RS, _font, blit, clamp, seg, size_of

FONT = ROOT / "assets/fonts"
BV_BLACK = str(FONT / "BeVietnamPro-Black.ttf")
BV_XBOLD = str(FONT / "BeVietnamPro-ExtraBold.ttf")
BV_LIGHT = str(FONT / "BeVietnamPro-Light.ttf")
HAND = str(FONT / "PatrickHand-Regular.ttf")
INTER = str(FONT / "Inter-Bold.otf")

RED = (178, 24, 34)
RED_DARK = (110, 10, 18)
PAPER = (246, 242, 232)
INK_DARK = (38, 34, 34)
WHITE = (255, 255, 255)
GREEN = (24, 132, 74)


def _m(khoa, cu):
    """Màu của chủ đề đang dùng (video có CHU_DE); không có chủ đề -> màu cũ `cu` (video cũ không đổi)."""
    return tuple(bang_mau.mau(khoa)) if bang_mau.dang_dung() else cu


def _toi(c, k):
    return tuple(int(v * k) for v in c)


# ---------------------------------------------------------------- tự đổi font khi thiếu ký tự
# Be Vietnam Pro / Patrick Hand không có Δ → Φ α β γ ₁ ... Khi chuỗi đang vẽ chứa ký tự font thiếu,
# toàn bộ chuỗi đó được vẽ bằng Inter cùng độ đậm (không còn ô vuông "tofu").
INTER_MED = str(FONT / "Inter-Medium.otf")
_SWAP = {BV_BLACK: INTER, BV_XBOLD: INTER, BV_LIGHT: INTER_MED, HAND: INTER_MED}
_TEXT = [""]


@lru_cache(maxsize=16)
def _cmap(path):
    try:
        from fontTools.ttLib import TTFont
        return frozenset(TTFont(path, lazy=True).getBestCmap())
    except Exception:                     # chưa cài fonttools: chỉ dùng danh sách ký tự thiếu đã biết
        return None


_KNOWN_MISSING = set("ΔΦΩΣαβγδεθλμπρστφωψ→←↑↓⇒≈≠≤≥±∞√∑∫₀₁₂₃₄₅₆₇₈₉⁻")


@lru_cache(maxsize=4096)
def _needs_swap(path, text):
    if path not in _SWAP or not text:
        return False
    cm = _cmap(path)
    if cm is None:
        return any(c in _KNOWN_MISSING for c in text)
    return any(ord(c) not in cm for c in text if not c.isspace())


def _f(path, size):
    if _needs_swap(path, _TEXT[0]):
        path = _SWAP[path]
    return _font(path, int(round(size * RS)))


def _fallback(fn):
    """Bọc hàm tạo thẻ: ghi lại chữ đang vẽ để _f() tự chọn font có đủ ký tự."""
    import functools

    @functools.wraps(fn)
    def wrapper(*args, **kw):
        prev = _TEXT[0]
        _TEXT[0] = " ".join(a for a in list(args) + list(kw.values()) if isinstance(a, str))
        try:
            return fn(*args, **kw)
        finally:
            _TEXT[0] = prev
    return wrapper


def _text_size(face, s):
    l, t, r, b = face.getbbox(s)
    return r - l, b - t, l, t


def _shadow(im, radius=18, offset=(0, 14), alpha=0.55, pad=40):
    """Bóng đổ mềm dưới một ảnh RGBA."""
    pad *= RS
    W_, H_ = im.width + 2 * pad, im.height + 2 * pad
    base = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
    a = im.split()[3].point(lambda v: int(v * alpha))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 255))
    sh.putalpha(a)
    base.alpha_composite(sh, (pad + offset[0] * RS, pad + offset[1] * RS))
    base = base.filter(ImageFilter.GaussianBlur(radius * RS))
    base.alpha_composite(im, (pad, pad))
    return base


def _finish(im):
    im.info["scale"] = RS
    return im


def _two_lines(draw, x, y, w, l1, l2, s1, s2, c1, c2, gap):
    f1, f2 = _f(BV_BLACK, s1), _f(BV_LIGHT, s2)
    w1, h1, ox1, oy1 = _text_size(f1, l1)
    draw.text((x + (w - w1) / 2 - ox1, y - oy1), l1, font=f1, fill=c1)
    if l2:
        w2, h2, ox2, oy2 = _text_size(f2, l2)
        draw.text((x + (w - w2) / 2 - ox2, y + h1 + gap - oy2), l2, font=f2, fill=c2)
        return h1 + gap + h2
    return h1


# ======================================================================  1. khung viền (ảnh mẫu "40 CHIẾC CONTAINER")
@lru_cache(maxsize=64)
def frame_box(l1, l2="", s1=64, s2=58, stroke=None, fill=None, c1=None, c2=None):
    stroke = _m("mo", (70, 70, 76)) if stroke is None else stroke
    fill = (_m("nen_0", None) + (150,) if bang_mau.dang_dung() else (0, 0, 0, 90)) if fill is None else fill
    c1 = _m("chu", WHITE) if c1 is None else c1
    c2 = _m("chu", WHITE) if c2 is None else c2
    f1, f2 = _f(BV_BLACK, s1), _f(BV_LIGHT, s2)
    w = max(_text_size(f1, l1)[0], _text_size(f2, l2)[0] if l2 else 0) + 90 * RS
    h1 = _text_size(f1, "ÂÝg")[1]
    h = h1 + (_text_size(f2, "ÂÝg")[1] + 14 * RS if l2 else 0) + 64 * RS
    im = Image.new("RGBA", (int(w), int(h)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    lw = 7 * RS
    d.rectangle((lw // 2, lw // 2, w - lw // 2 - 1, h - lw // 2 - 1), fill=fill, outline=stroke + (255,), width=lw)
    _two_lines(d, 0, 30 * RS, w, l1, l2, s1, s2, c1, c2, 14 * RS)
    return _finish(_shadow(im, 14, (0, 8), 0.45))


# ======================================================================  2. băng đỏ (ảnh mẫu "THỰC HIỆN")
@lru_cache(maxsize=64)
def ribbon(text, size=60, color=None, width=None, fg=None):
    color = _m("nhan_chinh", RED) if color is None else color
    fg = _m("chu_tren_nhan", WHITE) if fg is None else fg
    f = _f(BV_BLACK, size)
    tw, th, ox, oy = _text_size(f, text)
    w = int(width * RS) if width else tw + 120 * RS
    h = th + 56 * RS
    arr = np.zeros((h, w, 4), np.uint8)
    g = np.linspace(1.12, 0.82, h)[:, None]                         # đổ bóng nhẹ trên -> dưới
    for i, c in enumerate(color):
        arr[..., i] = np.clip(c * g, 0, 255)
    arr[..., 3] = 245
    arr[:3 * RS, :, :3] = np.clip(np.array(color) * 1.35, 0, 255)  # viền sáng mép trên
    im = Image.fromarray(arr, "RGBA")
    d = ImageDraw.Draw(im)
    d.text(((w - tw) / 2 - ox, (h - th) / 2 - oy), text, font=f, fill=fg)
    return _finish(_shadow(im, 16, (0, 10), 0.5))


# ======================================================================  3. chữ nổi 3D (ảnh mẫu "SỰ THẬT")
@lru_cache(maxsize=32)
def extrude(text, size=120, color=None, side=None, depth=12):
    color = _m("nhan_chinh", (200, 28, 36)) if color is None else color
    side = (_toi(color, 0.52) if bang_mau.dang_dung() else (105, 12, 18)) if side is None else side
    f = _f(BV_BLACK, size)
    tw, th, ox, oy = _text_size(f, text)
    pad = 40 * RS
    W_, H_ = tw + 2 * pad + depth * RS, th + 2 * pad + depth * RS
    im = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for k in range(depth * RS, 0, -1):                              # các lớp đùn khối phía sau
        t = k / (depth * RS)
        c = tuple(int(side[i] * (0.75 + 0.25 * (1 - t))) for i in range(3))
        d.text((pad - ox + k * 0.55, pad - oy + k), text, font=f, fill=c + (255,))
    d.text((pad - ox, pad - oy), text, font=f, fill=color + (255,))
    # ánh sáng phía trên mặt chữ
    hl = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(hl).text((pad - ox, pad - oy), text, font=f, fill=(255, 255, 255, 255))
    mask = Image.fromarray((np.linspace(90, 0, H_)[:, None] * np.ones((1, W_))).astype(np.uint8))
    hl.putalpha(ImageChops.multiply(hl.split()[3], mask))
    im.alpha_composite(hl)
    return _finish(_shadow(im, 22, (6, 18), 0.6))


# ======================================================================  4. giấy note viết tay (ảnh mẫu "Dũng")
@lru_cache(maxsize=64)
def note(text, size=64, paper=None, ink=None, w=360, h=260, angle=0.0, tape=True):
    paper = _m("the_nen", PAPER) if paper is None else paper
    ink = _m("the_chu", INK_DARK) if ink is None else ink
    f = _f(HAND, size)
    W_, H_ = int(w * RS), int(h * RS)
    arr = np.zeros((H_, W_, 4), np.uint8)
    yy = np.linspace(0, 1, H_)[:, None]
    shade = 1.0 - 0.06 * yy - 0.05 * np.linspace(0, 1, W_)[None, :] ** 2
    for i, c in enumerate(paper):
        arr[..., i] = np.clip(c * shade, 0, 255)
    arr[..., 3] = 255
    im = Image.fromarray(arr, "RGBA")
    d = ImageDraw.Draw(im)
    tw, th, ox, oy = _text_size(f, text)
    d.text(((W_ - tw) / 2 - ox, (H_ - th) / 2 - oy), text, font=f, fill=ink)
    if tape:
        d.rectangle((W_ * 0.36, 0, W_ * 0.64, 26 * RS), fill=(225, 215, 180, 170))
    im = im.rotate(angle, resample=Image.BICUBIC, expand=True)
    return _finish(_shadow(im, 14, (4, 12), 0.5))


# ======================================================================  5. dải băng răng cưa (ảnh mẫu "Thành lập")
@lru_cache(maxsize=32)
def zigzag(l1, l2="", s1=60, s2=56, color=None, width=880, teeth=9, fg=None):
    color = _m("nhan_chinh", RED) if color is None else color
    fg = _m("chu_tren_nhan", WHITE) if fg is None else fg
    fg2 = fg if bang_mau.dang_dung() or fg != WHITE else (255, 236, 236)
    f1 = _f(BV_BLACK, s1)
    h_text = _text_size(f1, "ÂÝg")[1] + (_text_size(_f(BV_LIGHT, s2), "ÂÝg")[1] + 12 * RS if l2 else 0)
    W_, H_ = int(width * RS), int(h_text + 110 * RS)
    amp = 26 * RS
    im = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    top, bot = [], []
    for i in range(teeth * 2 + 1):
        x = W_ * i / (teeth * 2)
        top.append((x, amp if i % 2 else 0))
        bot.append((x, H_ - (0 if i % 2 else amp)))
    d.polygon(top + bot[::-1], fill=color + (240,))
    d.polygon([(p[0], p[1] + 6 * RS) for p in top[:]] + [(W_, 20 * RS), (0, 20 * RS)], fill=tuple(
        min(255, int(c * 1.25)) for c in color) + (120,))
    y0 = (H_ - h_text) / 2
    # chữ có bóng đổ riêng
    txt = Image.new("RGBA", im.size, (0, 0, 0, 0))
    _two_lines(ImageDraw.Draw(txt), 0, y0, W_, l1, l2, s1, s2, fg, fg2, 12 * RS)
    im.alpha_composite(_shadow(txt, 6, (0, 4), 0.55, 0).crop((0, 0, W_, H_)))
    return _finish(_shadow(im, 16, (0, 10), 0.45))


# ======================================================================  6. thẻ trắng chữ đỏ (ảnh mẫu "Hiền lành")
@lru_cache(maxsize=64)
def chip(text, size=48, bg=None, fg=None, angle=0.0, pad=(34, 26), font=None):
    """font=INTER cho chữ Hy Lạp (α β γ) — Be Vietnam Pro không có các ký tự này."""
    bg = _m("the_nen", (250, 250, 250)) if bg is None else bg
    fg = _m("nhan_dam", (176, 22, 30)) if fg is None else fg
    f = _f(font or BV_XBOLD, size)
    lines = text.split("\n")
    sizes = [_text_size(f, s) for s in lines]
    lh = _text_size(f, "ÂÝg")[1]
    W_ = max(s[0] for s in sizes) + 2 * pad[0] * RS
    H_ = lh * len(lines) + int(lh * 0.25) * (len(lines) - 1) + 2 * pad[1] * RS
    im = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, W_ - 1, H_ - 1), radius=22 * RS, fill=bg + (255,))
    y = pad[1] * RS
    for s, (tw, th, ox, oy) in zip(lines, sizes):
        d.text(((W_ - tw) / 2 - ox, y - oy + (lh - th) / 2), s, font=f, fill=fg)
        y += lh + int(lh * 0.25)
    im = im.rotate(angle, resample=Image.BICUBIC, expand=True)
    return _finish(_shadow(im, 12, (3, 10), 0.5))


# ======================================================================  chuyển động cho thẻ
TRACE = None   # kiểm thử: đặt = [] để ghi vị trí ĐỨNG YÊN (sau hiệu ứng vào) của mọi thẻ đang hiện


def _trace(im, x, y):
    if TRACE is not None:
        w, h = size_of(im)
        TRACE.append((x, y, w, h, im))

def _ease_out_back(x, k=1.7):
    x = clamp(x)
    return 1 + (k + 1) * (x - 1) ** 3 + k * (x - 1) ** 2


def pop_in(layer, im, x, y, u, t0, t1=None, dur=0.45, a=1.0, angle=0.0):
    _auto_event(t0,"pop_in")
    """Bật ra từ nhỏ -> vọt nhẹ -> đứng yên; rời khung thì thu nhỏ + mờ."""
    if u < t0:
        return
    _trace(im, x, y)
    s = _ease_out_back(seg(u, t0, t0 + dur))
    k = 0.0 if t1 is None else seg(u, t1, t1 + 0.3)
    al = a * min(1.0, seg(u, t0, t0 + 0.12)) * (1 - k)
    if al > 0:
        _blit_rot(layer, im, x, y, al, max(0.01, s * (1 - 0.3 * k)), angle)


def slam(layer, im, x, y, u, t0, t1=None, a=1.0):
    _auto_event(t0,"slam")
    """Đập vào màn hình: từ to 1.6× xuống đúng cỡ, hơi nảy (dùng cho chữ lớn / chữ nổi 3D)."""
    if u < t0:
        return
    _trace(im, x, y)
    p = seg(u, t0, t0 + 0.32)
    s = 1.0 + 0.6 * (1 - p) ** 3 - 0.05 * math.sin(seg(u, t0 + 0.32, t0 + 0.6) * math.pi)
    k = 0.0 if t1 is None else seg(u, t1, t1 + 0.3)
    al = a * min(1.0, p * 3) * (1 - k)
    if al > 0:
        _blit_rot(layer, im, x, y, al, s)


def slide(layer, im, x, y, u, t0, t1=None, frm=-1, dist=700, dur=0.55, a=1.0, angle=0.0):
    _auto_event(t0,"slide")
    """Trượt vào từ trái (frm=-1) hoặc phải (frm=1), giảm tốc mượt; rời khung trượt tiếp sang phía kia."""
    if u < t0:
        return
    _trace(im, x, y)
    e = 1 - (1 - seg(u, t0, t0 + dur)) ** 4
    k = 0.0 if t1 is None else seg(u, t1, t1 + 0.4) ** 3
    xx = x + frm * dist * (1 - e) - frm * dist * k
    al = a * min(1.0, seg(u, t0, t0 + 0.2)) * (1 - k)
    if al > 0:
        _blit_rot(layer, im, xx, y, al, 1.0, angle)


def wipe(layer, im, x, y, u, t0, t1=None, dur=0.5, a=1.0):
    _auto_event(t0,"wipe")
    """Quét ngang từ trái sang phải (cắt ngay trên GPU)."""
    if u < t0:
        return
    _trace(im, x, y)
    p = 1 - (1 - seg(u, t0, t0 + dur)) ** 3
    k = 0.0 if t1 is None else seg(u, t1, t1 + 0.35)
    w, h = size_of(im)
    u0 = k
    u1 = p
    if u1 - u0 <= 1e-3:
        return
    cx = x - w / 2 + w * (u0 + u1) / 2
    layer.put(5, cx, y, w * (u1 - u0) / 2, h / 2, (1.0, 1.0, 1.0), a, z=u0, w=-u1, image=im)


def _blit_rot(layer, im, x, y, a, scale, angle=0.0):
    w, h = size_of(im)
    layer.put(5, x, y, w / 2 * scale, h / 2 * scale, (1.0, 1.0, 1.0), a, angle=math.radians(angle), image=im)


# ======================================================================  7. bước quy trình (số tròn + chữ)
@lru_cache(maxsize=32)
def step(num, text, size=40, active=True):
    """Ô quy trình: vòng tròn số + nhãn. active=False -> mờ (bước chưa tới / đã qua)."""
    f, fn = _f(BV_XBOLD, size), _f(BV_BLACK, size * 0.95)
    tw, th, ox, oy = _text_size(f, text)
    lh = _text_size(f, "ÂÝg")[1]
    d = int(lh * 1.55)
    pad = 26 * RS
    W_, H_ = d + 18 * RS + tw + 2 * pad, d + 22 * RS
    bg = _m("the_nen", (250, 250, 250)) + (255,) if active else _m("nen_2", (40, 44, 58)) + (230,)
    fg = _m("nhan_dam", RED) if active else _m("mo", (150, 156, 176))
    tron = _m("nhan_chinh", RED) if active else _m("nen_1", (70, 76, 96))
    so = _m("chu_tren_nhan", WHITE) if active else _m("chu_phu", WHITE)
    im = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle((0, 0, W_ - 1, H_ - 1), radius=H_ // 2, fill=bg)
    cy = H_ // 2
    x0 = 11 * RS
    dr.ellipse((x0, cy - d // 2, x0 + d, cy + d // 2), fill=tron + (255,))
    nw, nh, nox, noy = _text_size(fn, str(num))
    dr.text((x0 + (d - nw) / 2 - nox, cy - nh / 2 - noy), str(num), font=fn, fill=so)
    dr.text((x0 + d + 18 * RS - ox, cy - th / 2 - oy), text, font=f, fill=fg)
    return _finish(_shadow(im, 12, (0, 8), 0.45))


# ======================================================================  8. ảnh thật (assets\)
ASSETS = ROOT / "assets"
VIDEO_DIR = None          # pipeline.configure() đặt = folder video đang dựng


def find_asset(name):
    """Tìm ảnh: <video>/assets/ trước, rồi assets/."""
    folders = ([VIDEO_DIR / "assets"] if VIDEO_DIR is not None else []) + [ASSETS]
    for folder in folders:
        for ext in (".jpg", ".jpeg", ".png", ".webp", ".JPG", ".JPEG", ".PNG"):
            p = folder / (name + ext)
            if p.exists():
                return p
    return None


@lru_cache(maxsize=16)
def _photo_card(path, mtime, w, h, caption, angle, grade):
    with Image.open(path) as src:
        from PIL import ImageOps, ImageEnhance
        ph = ImageOps.exif_transpose(src).convert("RGB")
    W_, H_ = int(w * RS), int(h * RS)
    ph = ImageOps.fit(ph, (W_, H_), Image.Resampling.LANCZOS, centering=(0.5, 0.45))   # cắt vừa khung
    from PIL import ImageEnhance
    ph = ImageEnhance.Contrast(ph).enhance(1.08)
    ph = ImageEnhance.Color(ph).enhance(0.88)
    arr = np.asarray(ph).astype(np.float32) / 255.0
    tint = np.array(grade, np.float32)                      # chỉnh màu cho khớp tông video
    arr = arr * (0.86 + 0.14 * tint)
    yy, xx = np.mgrid[0:H_, 0:W_]
    vig = 1 - 0.28 * (((xx / W_ - 0.5) ** 2 + (yy / H_ - 0.5) ** 2) * 2.2) ** 1.4   # tối góc nhẹ
    arr = np.clip(arr * vig[..., None], 0, 1)
    ph = Image.fromarray((arr * 255).astype(np.uint8), "RGB")
    b = 18 * RS                                             # viền trắng kiểu ảnh in
    cap_h = 70 * RS if caption else 0
    card = Image.new("RGBA", (W_ + 2 * b, H_ + 2 * b + cap_h), PAPER + (255,))
    card.paste(ph, (b, b))
    if caption:
        f = _f(HAND, 46)
        tw, th, ox, oy = _text_size(f, caption)
        ImageDraw.Draw(card).text(((card.width - tw) / 2 - ox, H_ + b + (cap_h + b - th) / 2 - oy), caption,
                                  font=f, fill=INK_DARK)
    card = card.rotate(angle, resample=Image.BICUBIC, expand=True)
    return _finish(_shadow(card, 20, (6, 16), 0.6))


def photo_card(name, w=640, h=420, caption="", angle=0.0, grade=(0.85, 0.95, 1.1)):
    """Ảnh thật assets\\<name>.jpg trong khung ảnh in, có chú thích viết tay. Không có file -> None
    (cảnh tự dùng hình 3D thay thế)."""
    p = find_asset(name)
    if p is None:
        return None
    try:
        return _photo_card(str(p), p.stat().st_mtime, w, h, caption, angle, tuple(grade))
    except (OSError, ValueError) as exc:
        print(f"Không đọc được ảnh {p}: {exc}")
        return None


def float_in(layer, im, x, y, u, t0, t1=None, frm=(0, 160), dur=0.7, push=0.05, a=1.0):
    _auto_event(t0,"float_in")
    """Ảnh bay vào nhẹ + chậm rãi phóng to (Ken Burns) suốt lúc hiện; rời khung thì trôi lên + mờ."""
    if im is None or u < t0:
        return
    _trace(im, x, y)
    e = 1 - (1 - seg(u, t0, t0 + dur)) ** 4
    k = 0.0 if t1 is None else seg(u, t1, t1 + 0.45) ** 2
    span = (t1 if t1 is not None else t0 + 6.0) - t0
    sc = (0.92 + 0.08 * e) * (1 + push * seg(u, t0, t0 + span))
    xx = x + frm[0] * (1 - e)
    yy = y + frm[1] * (1 - e) - 80 * k
    al = a * min(1.0, seg(u, t0, t0 + 0.25)) * (1 - k)
    if al > 0:
        _blit_rot(layer, im, xx, yy, al, sc)

# ======================================================================  thẻ mới v1

def _simple_card(contents, font_path=INTER, size=42, ink=None, bg=None, pad=18, radius=14):
    """Tạo ảnh chữ một lần trên CPU; texture được GPU cache giữa các frame."""
    ink = _m("the_chu", INK_DARK) if ink is None else ink
    bg = _m("the_nen", PAPER) if bg is None else bg
    face=_f(font_path,size)
    l,t,r,b=face.getbbox(contents)
    ww=max(1,r-l)+2*pad*RS;hh=max(1,b-t)+2*pad*RS
    im=Image.new('RGBA',(ww,hh),(0,0,0,0))
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,ww-1,hh-1),radius=radius*RS,fill=tuple(bg))
    d.text((pad*RS-l,pad*RS-t),contents,font=face,fill=tuple(ink))
    return _finish(_shadow(im,5,(1,4),.25,pad=12))


@lru_cache(maxsize=128)
def highlight(text,size=45):
    """Chữ đậm trên nền vàng bút dạ; hoạt họa dùng wipe()."""
    return _simple_card(text,font_path=INTER,size=size,ink=_m("the_chu",INK_DARK),bg=_m("canh_bao",(250,224,112)),radius=5)


@lru_cache(maxsize=128)
def strike(text,size=45):
    """Thẻ trắng với vệt gạch đỏ (ngộ nhận hoặc đáp án sai)."""
    im=_simple_card(text,font_path=INTER,size=size)
    d=ImageDraw.Draw(im)
    y=im.height//2
    d.line((15*RS,y,im.width-15*RS,y),fill=_m("nhan_dam",(212,43,61))+(244,),width=4*RS)
    return im


@lru_cache(maxsize=128)
def bubble(text,tail='left',size=40):
    """Bong bóng hội thoại, đuôi ở left/right/down."""
    nen_bong=_m("the_nen",(246,246,250))
    im=_simple_card(text,size=size,bg=nen_bong)
    # Đuôi được trang trí trong khung trong suốt mở rộng.
    w,h=im.size
    result=Image.new('RGBA',(w+24*RS,h+24*RS),(0,0,0,0))
    xx=24*RS if tail=='left' else 0
    result.alpha_composite(im,(xx,0))
    d=ImageDraw.Draw(result)
    if tail=='right':p=[(w-3*RS,h//2),(w+22*RS,h//2+12*RS),(w-3*RS,h//2+18*RS)]
    elif tail=='down':p=[(w//2-15*RS,h-4*RS),(w//2,h+20*RS),(w//2+15*RS,h-4*RS)]
    else:p=[(24*RS,h//2),(0,h//2+12*RS),(24*RS,h//2+20*RS)]
    d.polygon(p,fill=nen_bong+(255,))
    return _finish(result)


@lru_cache(maxsize=64)
def badge(number,size=56):
    """Hình tròn đỏ đánh dấu bước có số."""
    r=int(size*RS*.65)
    im=Image.new('RGBA',(2*r+8*RS,2*r+8*RS),(0,0,0,0))
    d=ImageDraw.Draw(im)
    d.ellipse((4*RS,4*RS,2*r+4*RS,2*r+4*RS),fill=_m("nhan_chinh",RED))
    txt=str(number);font=_f(BV_XBOLD,size)
    bb=d.textbbox((0,0),txt,font=font)
    d.text(((im.width-(bb[2]-bb[0]))/2-bb[0],(im.height-(bb[3]-bb[1]))/2-bb[1]),txt,font=font,fill=_m("chu_tren_nhan",WHITE))
    return _finish(im)


@lru_cache(maxsize=64)
def _formula(text, size, label):
    face=_f(INTER,size)
    small=_f(INTER_MED,max(24,size*0.5))
    l,t,r,b=face.getbbox(text)
    tw,th=r-l,b-t
    if label:
        lb=small.getbbox(label.upper())
        tw=max(tw,lb[2]-lb[0])
    lab_h=(small.getbbox("Ag")[3]+10*RS) if label else 0
    pad=30*RS; bar=12*RS
    ww=tw+2*pad+bar; hh=th+2*pad+lab_h
    im=Image.new('RGBA',(ww,hh),(0,0,0,0))
    d=ImageDraw.Draw(im)
    mat=_m("the_nen",(250,250,250))+(255,)
    d.rounded_rectangle((0,0,ww-1,hh-1),radius=16*RS,fill=mat)
    d.rounded_rectangle((0,0,bar+16*RS,hh-1),radius=16*RS,fill=_m("nhan_chinh",RED))
    d.rectangle((bar,0,bar+16*RS,hh-1),fill=mat)
    if label:
        d.text((bar+pad,pad*0.7),label.upper(),font=small,fill=_m("nhan_dam",(150,30,40)))
    d.text((bar+pad-l,pad+lab_h-t),text,font=face,fill=_m("the_chu",INK_DARK))
    return _finish(_shadow(im,16,(0,10),.5))


def formula_card(tokens,size=58,label=None):
    """Thẻ công thức trắng có vạch đỏ (Inter -> đủ ký hiệu Δ → Φ ₁ ²). Tối đa MỘT thẻ công thức / khung.
    tokens: chuỗi hoặc danh sách token; label: dòng nhỏ phía trên, vd "Chapter 4"."""
    text=tokens if isinstance(tokens,str) else ' '.join(str(x) for x in tokens)
    return _formula(text,size,label)


def typewriter_in(layer,im,x,y,u,t0,t1=None,dur=.75,a=1.0):
    """Hiện dần texture theo trục x. Dùng blit_crop trên GPU."""
    if u<t0:return
    width=size_of(im)[0]
    fraction=seg(u,t0,t0+dur)
    if t1 is not None:a*=1-seg(u,t1-.25,t1)
    if fraction>0:blit_crop(layer,im,x,y,0.0,fraction,a)


def bounce_in(layer,im,x,y,u,t0,t1=None,dur=.5,a=1.0):
    return pop_in(layer,im,x,y,u,t0,t1,dur,a)


def flip_in(layer,im,x,y,u,t0,t1=None,dur=.55,a=1.0):
    if u<t0:return
    factor=seg(u,t0,t0+dur)
    if t1 is not None:a*=1-seg(u,t1-.25,t1)
    layer.put(5,x,y,size_of(im)[0]/2,max(1,size_of(im)[1]/2*factor),(1.,1.,1.),a,image=im)


def exit_up(layer,im,x,y,u,t0,t1,dur=.35,a=1.0):
    if u<t0 or u>t1:return
    k=seg(u,t1-dur,t1)
    blit(layer,im,x,y-k*70,a*(1-k))


def shake_card(layer,im,x,y,u,t0,dur=.5,a=1.0):
    if u<t0:return
    k=(1-seg(u,t0,t0+dur))**2
    blit(layer,im,x+12*k*math.sin(65*u),y+4*k*math.sin(49*u),a)

# Thu sự kiện tự động cho âm thanh, không tạo tiếng khi GPU chỉ render frame.
AUTO_EVENTS = None

def _auto_event(t,name):
    if AUTO_EVENTS is not None and t >= 0:
        AUTO_EVENTS.append((float(t),name))


# bọc mọi thẻ dùng font Be Vietnam Pro / Patrick Hand bằng cơ chế tự đổi font
for _name in ("frame_box", "ribbon", "extrude", "note", "zigzag", "chip", "step"):
    _goc = globals()[_name]
    globals()[_name] = _fallback(_goc)
    globals()[_name].cache_clear = _goc.cache_clear      # đổi chủ đề màu (design_tokens.ap_dung_chu_de) xoá được cache
del _goc
del _name


# ======================================================================  phụ đề kiểu TikTok (2026-12-11)
VANG = (255, 214, 10)


@lru_cache(maxsize=256)
def phu_de(text, size=78, width=900, color=WHITE, nhan=VANG, font=BV_BLACK, stroke=7, upper=True):
    """Phụ đề đậm, viền tối + bóng, IN HOA; từ trong [ngoặc vuông] đổi màu nhấn.
    Ví dụ: phu_de("Không phải là [kiến thức] của ai đúng hơn"). Tự xuống dòng theo width (px khung)."""
    if upper:
        text = text.upper()
    face = _f(font, size)
    toks = []                                     # (chữ, nhấn?)
    hot = False
    for part in text.replace("[", "\x00[").replace("]", "]\x00").split("\x00"):
        if not part:
            continue
        hot_part = part.startswith("[")
        for w in part.strip("[]").split():
            if toks and all(ch in ",.;:!?…" for ch in w):
                toks[-1] = (toks[-1][0] + w, toks[-1][1])     # dấu câu dính vào chữ trước
            else:
                toks.append((w, hot_part))
    sp = face.getlength(" ")
    lines, cur, cur_w = [], [], 0.0
    for w, h_ in toks:
        lw = face.getlength(w)
        if cur and cur_w + sp + lw > width * RS:
            lines.append(cur); cur, cur_w = [], 0.0
        cur.append((w, h_, lw)); cur_w += (sp if len(cur) > 1 else 0) + lw
    if cur:
        lines.append(cur)
    asc, desc = face.getmetrics()
    lh = int((asc + desc) * 1.18)          # giãn dòng (góp ý 11/12)
    st = stroke * RS
    widths = [sum(t[2] for t in ln) + sp * (len(ln) - 1) for ln in lines]
    Wd, Hd = int(max(widths)) + 2 * st + 4, lh * len(lines) + 2 * st
    im = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, ln in enumerate(lines):
        x = (Wd - widths[i]) / 2
        y = st + i * lh
        for w, h_, lw in ln:
            d.text((x, y), w, font=face, fill=tuple(nhan if h_ else color) + (255,),
                   stroke_width=st, stroke_fill=(12, 12, 16, 255))
            x += lw + sp
    return _finish(_shadow(im, 10, (0, 8), 0.7, pad=24))


def phu_de_in(layer, im, x, y, u, t0, t1=None, dur=0.22, a=1.0):
    """Phụ đề bật nhanh (phóng 1.12 → 1) và tắt gọn ở t1 — nhịp kiểu Shorts/TikTok."""
    # không gắn âm tự động: phụ đề đổi liên tục, gắn tiếng sẽ ồn
    if u < t0 or (t1 is not None and u >= t1):
        return
    _trace(im, x, y)
    p = seg(u, t0, t0 + dur)
    sc = 1.12 - 0.12 * (1 - (1 - p) ** 3)
    blit(layer, im, x, y, a * min(1.0, p * 3), sc)


@lru_cache(maxsize=64)
def ghi_nguon(text, size=28):
    """Dòng ghi nguồn nhỏ cho cảnh thật (vd "Ảnh: NASA/JPL-Caltech"), đặt góc dưới trái."""
    face = _f(BV_XBOLD, size)
    l, t, r, b = face.getbbox(text)
    st = 3 * RS
    im = Image.new("RGBA", (r - l + 2 * st + 4, b - t + 2 * st + 4), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((st - l, st - t), text, font=face, fill=(255, 255, 255, 230),
                            stroke_width=st, stroke_fill=(0, 0, 0, 170))
    return _finish(im)


def gauge(img, x, y, r, v, label=None, red_from=0.8, a=1.0):
    """Đồng hồ kim 2D (v: 0..1) vẽ bằng Layer; vạch đỏ từ red_from."""
    from core.engine import circle, line
    circle(img, (x, y), r, (0.08, 0.08, 0.1), a=0.85 * a)
    circle(img, (x, y), r, (0.85, 0.85, 0.9), width=6, a=a)
    for i in range(11):
        t = i / 10
        ang = math.radians(225 - 270 * t)
        c = (1.0, 0.3, 0.25) if t >= red_from else (0.9, 0.9, 0.9)
        line(img, (x + math.cos(ang) * r * 0.78, y - math.sin(ang) * r * 0.78),
             (x + math.cos(ang) * r * 0.92, y - math.sin(ang) * r * 0.92), c, width=5, a=a)
    ang = math.radians(225 - 270 * min(1.0, max(0.0, v)))
    line(img, (x, y), (x + math.cos(ang) * r * 0.75, y - math.sin(ang) * r * 0.75), (1.0, 0.25, 0.2), width=8, a=a)
    circle(img, (x, y), 12, (0.9, 0.9, 0.9), a=a)
    if label:
        im = phu_de(label, 40)
        phu_de_in(img, im, x, y + r + 50, 1.0, 0.0, a=a)


def thanh_do(img, x, y0, y1, v, nhan_moc, a=1.0, mau=(0.62, 0.62, 0.66), w=56):
    """Thanh đo dọc 2D (y0 đáy, y1 đỉnh), v 0..1; nhan_moc = [(v, chữ)] hiện khi v vượt mốc."""
    from core.engine import RECT
    h = y0 - y1
    img.put(RECT, x, (y0 + y1) / 2, w / 2 + 6, h / 2 + 6, (0.05, 0.05, 0.07), 0.75 * a)
    vv = min(1.0, max(0.0, v))
    if vv > 0:
        img.put(RECT, x, y0 - h * vv / 2, w / 2, h * vv / 2, mau, 0.95 * a)
    for mv, txt in nhan_moc:
        yy = y0 - h * mv
        img.put(RECT, x, yy, w / 2 + 14, 3, (1, 1, 1), 0.8 * a)
        if v >= mv:
            im = phu_de(txt, 40, width=520)
            phu_de_in(img, im, x + w / 2 + 30 + size_of(im)[0] / 2 - 24, yy, 1.0, 0.0, a=a)
