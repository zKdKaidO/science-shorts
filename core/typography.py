"""HỆ THỐNG CHỮ & CHUYỂN ĐỘNG CHỮ (motion typography) — dùng lại cho mọi video.

Mọi hàm là hàm THUẦN của thời gian u (giây trong khung): cùng u -> cùng hình (deterministic),
không nhớ trạng thái khung trước. Chữ được rasterize MỘT lần (Pillow, có cache) rồi GPU vẽ;
hiệu ứng mặt nạ cắt ảnh ngay trong shader (blit_crop), không tạo ảnh mới mỗi khung.

Các hiệu ứng:
  line()      chữ trượt lên từ sau một khe (mask reveal), lệch từng từ (stagger), rời khung có chủ đích
  block()     nhiều dòng, lệch theo dòng
  tag()       nhãn viên thuốc bật ra kiểu lò xo (spring)
  callout()   chấm + đường dẫn tự vẽ + nhãn, gắn vào vật thể 3D đã chiếu ra màn hình
  count()     số chạy (count-up) với chữ số "bảng" (không rung khi số đổi)
  equation()  công thức hiện từng phần
  underline() gạch chân tự vẽ để nhấn mạnh
  card()      thẻ nền mở ra theo chiều cao

Ví dụ:
    line(img, "Binding energy", CX, ZONE_TOP, u, t0=1.0, t1=6.0, style="h1")
    count(img, 0, 28.3, CX, 900, u, t0=2.0, dur=1.6, decimals=1, unit="MeV")
    callout(img, add, (x, y), (x + 220, y - 160), "He-4", u, t0=3.0)
"""

import math
from functools import lru_cache

from .engine import _font, blit, blit_crop, circle, clamp, line as draw_line, panel, pill, seg, size_of, text_line as text
from . import bang_mau
from . import design_tokens as _dt
from . import the_chu as _tc
from .design_tokens import (
    ACCENT, COOL, CX, ENTER, EXIT, INK, LINE_STAGGER, MUTED, STAGGER, TYPE,
)


def _don(c, mac_dinh):
    """Màu 0..1 theo chủ đề (từ khoá bang_mau) hoặc giá trị cũ khi video không có CHU_DE."""
    return tuple(v / 255 for v in bang_mau.mau(c)) if bang_mau.dang_dung() else mac_dinh

PAD = 14.0      # lề trong suốt quanh mỗi ảnh chữ (xem engine.text)


# ======================================================================  hàm nhịp (easing)
def ease_out_expo(x):
    x = clamp(x)
    return 1.0 if x >= 1 else 1 - 2 ** (-10 * x)


def ease_in_cubic(x):
    x = clamp(x)
    return x * x * x


def ease_io_cubic(x):
    x = clamp(x)
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


from .hoat_hinh import spring


def _ghi_trace(x, y, w, h, nhan, u, t0, t1):
    """Ghi hộp dòng chữ đang hiện vào the_chu.TRACE (kiểm chồng chữ/hình)."""
    if _tc.TRACE is not None and u >= t0 + 0.3 and (t1 is None or u < t1):
        _tc.TRACE.append((x, y, w, h, "chu:" + nhan))


# ======================================================================  đo & bố cục chữ
def _style(style):
    return TYPE[style] if isinstance(style, str) else style


@lru_cache(maxsize=256)
def _words(s, style, color):
    font, size, _ = _style(style)
    space = _font(font, size).getlength(" ")
    out = []
    for w in s.split(" "):
        im = text(w, font, size, color)
        iw, ih = size_of(im)
        out.append((im, iw - 2 * PAD, ih))
    total = sum(w for _, w, _ in out) + space * (len(out) - 1)
    return out, space, total


def measure(s, style="h1"):
    """Bề rộng chữ (pixel khung) — dùng để căn bố cục."""
    return _words(s, style, (255, 255, 255))[2]


def _mask(layer, im, x, y, off, a):
    """Vẽ ảnh chữ lệch `off` pixel (dương = còn ở dưới khe), chỉ phần nằm trong khe [y-h/2, y+h/2]."""
    h = size_of(im)[1]
    if abs(off) >= h:
        return
    v0 = max(0.0, -off / h)
    v1 = min(1.0, 1.0 - off / h)
    blit_crop(layer, im, x, y + off / 2, v0, v1, a)


def line(layer, s, x, y, u, t0, t1=None, style="h1", color=None, align="center", stagger=STAGGER,
         enter=ENTER, exit=EXIT, a=1.0, mode="mask"):
    """Một dòng chữ.
    mode="mask": từng từ trượt lên từ sau khe (sang, gọn) | "rise": nổi lên nhẹ + rõ dần (cho chữ nhỏ).
    t1: lúc bắt đầu rời khung (None = ở lại tới hết khung)."""
    if u < t0 or a <= 0:
        return
    color = _dt.INK if color is None else color
    words, space, total = _words(s, style, tuple(color))
    x0 = x - total / 2 if align == "center" else (x if align == "left" else x - total)
    _ghi_trace(x0 + total / 2, y, total, _style(style)[1] * 1.1, s, u, t0, t1)
    cur = x0
    for i, (im, iw, ih) in enumerate(words):
        cx = cur + iw / 2
        cur += iw + space
        e = ease_out_expo(seg(u, t0 + i * stagger, t0 + i * stagger + enter))
        if e <= 0:
            continue
        k = 0.0 if t1 is None else ease_in_cubic(seg(u, t1 + i * stagger * 0.5, t1 + i * stagger * 0.5 + exit))
        if k >= 1:
            continue
        if mode == "mask":
            off = (1 - e) * ih * 0.92 - k * ih * 0.92
            _mask(layer, im, cx, y, off, a * min(1.0, 0.35 + e))
        else:
            blit(layer, im, cx, y + 26 * (1 - e) - 18 * k, a * e * (1 - k))


def block(layer, lines, x, y, u, t0, t1=None, align="center", a=1.0, mode="mask"):
    """Nhiều dòng: lines = [(chữ, kiểu, màu), ...]; y = tâm dòng đầu. Trả về y cuối."""
    for j, (s, style, color) in enumerate(lines):
        line(layer, s, x, y, u, t0 + j * LINE_STAGGER, None if t1 is None else t1 + j * 0.05, style, color,
             align, a=a, mode=mode)
        font, size, lh = _style(style)
        nxt = _style(lines[j + 1][1]) if j + 1 < len(lines) else (font, size, lh)
        y += (size * lh + nxt[1] * nxt[2]) / 2 + 6
    return y


# ======================================================================  nhãn viên thuốc (spring)
def tag(layer, s, x, y, u, t0, t1=None, bg=None, size=34, fg=None, a=1.0):
    if u < t0:
        return
    bg = (tuple(bang_mau.mau("nen_2")) if bang_mau.dang_dung() else (46, 58, 92)) if bg is None else bg
    fg = (tuple(bang_mau.mau("chu")) if bang_mau.dang_dung() else (255, 255, 255)) if fg is None else fg
    sc = spring(seg(u, t0, t0 + 0.6))
    k = 0.0 if t1 is None else ease_in_cubic(seg(u, t1, t1 + EXIT))
    al = a * min(1.0, seg(u, t0, t0 + 0.15)) * (1 - k)
    if al <= 0:
        return
    blit(layer, pill(s, bg=tuple(bg), size=size, fg=tuple(fg)), x, y - 14 * k, al, scale=0.6 + 0.4 * sc)


# ======================================================================  chú thích có đường dẫn
def callout(img, add, target, anchor, s, u, t0, t1=None, color=None, line_col=None,
            style="label", sub=None, sub_color=None, a=1.0, chip=True):
    """Chấm tại `target` -> đường gấp khúc tự vẽ tới `anchor` -> nhãn (và dòng phụ `sub`)."""
    color = _dt.INK if color is None else color
    sub_color = _dt.MUTED if sub_color is None else sub_color
    line_col = _don("chu_phu", (0.70, 0.76, 0.90)) if line_col is None else line_col
    if u < t0 or a <= 0:
        return
    k = 0.0 if t1 is None else ease_in_cubic(seg(u, t1, t1 + EXIT))
    al = a * (1 - k)
    if al <= 0:
        return
    tx, ty = target
    ax, ay = anchor
    elbow = (tx + (ax - tx) * 0.35, ay)
    d1 = math.hypot(elbow[0] - tx, elbow[1] - ty)
    d2 = math.hypot(ax - elbow[0], 0)
    p = ease_io_cubic(seg(u, t0 + 0.1, t0 + 0.55)) * (d1 + d2)
    r = 7 * spring(seg(u, t0, t0 + 0.5))
    circle(img, (tx, ty), r + 5, line_col, 2, al * 0.8)
    circle(img, (tx, ty), max(0.1, r * 0.55), line_col, 0, al)
    if p > 0:
        q = min(1.0, p / max(d1, 1e-6))
        e1 = (tx + (elbow[0] - tx) * q, ty + (elbow[1] - ty) * q)
        draw_line(img, (tx, ty), e1, line_col, 2.5, al)
        if p > d1:
            q2 = (p - d1) / max(d2, 1e-6)
            draw_line(img, elbow, (elbow[0] + (ax - elbow[0]) * q2, ay), line_col, 2.5, al)
    left = ax >= tx
    tx0 = ax + (14 if left else -14)
    align = "left" if left else "right"
    font, size, lh = _style(style)
    y_text = ay - (size * 0.62 if sub else 0)
    if chip:   # nền mờ sau nhãn để luôn đọc được dù nằm trên vật thể sáng
        w = max(measure(s, style), measure(sub, "caption") if sub else 0) + 36
        h = size * (2.3 if sub else 1.35)
        cx = tx0 + w / 2 - 18 if left else tx0 - w / 2 + 18
        cyc = y_text + (size * 0.5 if sub else 0)
        e = seg(u, t0 + 0.4, t0 + 0.7)
        img.put(0, cx, cyc, w / 2, h / 2, _don("nen_0", (0.03, 0.04, 0.08)), al * 0.62 * e, z=14)
    line(img, s, tx0, y_text, u, t0 + 0.45, None, style, color, align, a=al, stagger=0.04)
    if sub:
        line(img, sub, tx0, y_text + size * 1.05, u, t0 + 0.6, None, "caption", sub_color, align, a=al, mode="rise")


# ======================================================================  gạch chân tự vẽ
def underline(img, x0, x1, y, u, t0, dur=0.45, color=None, width=5, a=1.0):
    color = _don("nhan_chinh", (1.0, 0.75, 0.40)) if color is None else color
    p = ease_io_cubic(seg(u, t0, t0 + dur))
    if p > 0:
        draw_line(img, (x0, y), (x0 + (x1 - x0) * p, y), color, width, a)


# ======================================================================  số liệu
def fmt_num(v, decimals=0, sep=","):
    s = f"{abs(v):,.{decimals}f}".replace(",", "\x00").replace("\x00", sep)
    return ("−" if v < 0 else "") + s


@lru_cache(maxsize=32)
def _digit_slot(style):
    font, size, _ = _style(style)
    return max(size_of(text(d, font, size))[0] for d in "0123456789") - 2 * PAD


def number_width(s, style="number"):
    font, size, _ = _style(style)
    slot = _digit_slot(style)
    return sum(slot if ch.isdigit() else size_of(text(ch, font, size))[0] - 2 * PAD for ch in s)


def number(layer, s, x, y, style="number", color=None, align="center", a=1.0, off=0.0):
    """Chuỗi số với chữ số 'bảng' (mỗi chữ số cùng một ô rộng) -> số chạy không rung."""
    color = _dt.INK if color is None else color
    font, size, _ = _style(style)
    slot = _digit_slot(style)
    cells = []
    for ch in s:
        im = text(ch, font, size, tuple(color))
        w = slot if ch.isdigit() else size_of(im)[0] - 2 * PAD
        cells.append((im, w))
    total = sum(w for _, w in cells)
    cur = x - total / 2 if align == "center" else (x if align == "left" else x - total)
    for im, w in cells:
        if off == 0.0:
            blit(layer, im, cur + w / 2, y, a)
        else:
            _mask(layer, im, cur + w / 2, y, off, a)
        cur += w
    return total


def count(layer, v0, v1, x, y, u, t0, dur=1.4, decimals=0, style="number", color=None, unit=None,
          unit_color=None, align="center", t1=None, a=1.0, sep=","):
    """Số chạy từ v0 tới v1 (chậm dần ở cuối), xuất hiện bằng mặt nạ, có đơn vị phía sau."""
    color = _dt.INK if color is None else color
    unit_color = _dt.MUTED if unit_color is None else unit_color
    if u < t0:
        return
    e = ease_out_expo(seg(u, t0, t0 + 0.5))
    k = 0.0 if t1 is None else ease_in_cubic(seg(u, t1, t1 + EXIT))
    if k >= 1:
        return
    font, size, _ = _style(style)
    off = ((1 - e) - k) * size * 1.2
    v = v0 + (v1 - v0) * ease_io_cubic(seg(u, t0 + 0.15, t0 + 0.15 + dur))
    s = fmt_num(v, decimals, sep)
    if _tc.TRACE is not None:                        # hộp theo số cuối cùng (rộng nhất) để kiểm chồng
        sw = number_width(fmt_num(v1, decimals, sep), style) + (size * 0.5 * (len(unit) + 1) * 0.55 if unit else 0)
        cx = x if align == "center" else (x + sw / 2 if align == "left" else x - sw / 2)
        _ghi_trace(cx, y, sw, size * 1.05, "count", u, t0, t1)
    if unit:
        uim = text(" " + unit, TYPE["h2"][0], int(size * 0.5), tuple(unit_color))
        uw = size_of(uim)[0] - 2 * PAD
        nw = number_width(s, style)
        if align == "center":
            x0 = x - (nw + uw) / 2
            w = number(layer, s, x0, y, style, color, "left", a, off)
        else:
            w = number(layer, s, x, y, style, color, align, a, off)
            x0 = x if align == "left" else x - w
        _mask(layer, uim, x0 + w + uw / 2, y + size * 0.18, off * 0.6, a * e * (1 - k))
    else:
        number(layer, s, x, y, style, color, align, a, off)


# ======================================================================  công thức từng bước
def equation(layer, tokens, x, y, u, t0, step=0.32, style="eq", t1=None, a=1.0, align="center"):
    """tokens = ["Δm", " = ", ("4.0319", ACCENT), ...] — mỗi phần trượt ra lần lượt."""
    font, size, _ = _style(style)
    items = []
    for tk in tokens:
        s, col = (tk, _dt.INK) if isinstance(tk, str) else tk
        im = text(s.strip() or "·", font, size, tuple(col))
        lead = size * 0.28 if s.startswith(" ") else 0.0
        trail = size * 0.28 if s.endswith(" ") else 0.0
        items.append((im, size_of(im)[0] - 2 * PAD, lead, trail, bool(s.strip())))
    total = sum(w + l + t for _, w, l, t, _ in items)
    cur = x - total / 2 if align == "center" else x
    for i, (im, w, lead, trail, vis) in enumerate(items):
        cur += lead
        if vis and u >= t0 + i * step:
            e = ease_out_expo(seg(u, t0 + i * step, t0 + i * step + 0.45))
            k = 0.0 if t1 is None else ease_in_cubic(seg(u, t1, t1 + EXIT))
            h = size_of(im)[1]
            _mask(layer, im, cur + w / 2, y, ((1 - e) - k) * h * 0.92, a)
        cur += w + trail
    return total


# ======================================================================  thẻ nền
def card(img, x0, y0, x1, y1, u, t0, t1=None, a=1.0):
    """Thẻ nền tối, mở ra từ giữa theo chiều cao (lò xo nhẹ)."""
    if u < t0:
        return
    s = spring(seg(u, t0, t0 + 0.55), bounce=0.6)
    k = 0.0 if t1 is None else ease_in_cubic(seg(u, t1, t1 + EXIT))
    cy, hh = (y0 + y1) / 2, (y1 - y0) / 2 * max(0.02, s) * (1 - 0.15 * k)
    panel(img, x0, cy - hh, x1, cy + hh, a * min(1.0, s * 1.5) * (1 - k) * 0.92)
