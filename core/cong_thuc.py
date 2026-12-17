"""Offline LaTeX subset for production Layer. Cached images are read-only by convention."""
from functools import lru_cache
from math import isfinite
import re
from threading import RLock

import numpy as np
from PIL import Image, ImageOps
from .engine import W, H, RS, blit, size_of

SAFE = (84, 230, 996, 1490)
_LOCK = RLock()
_COMMANDS = frozenset("""
frac dfrac sqrt vec hat bar dot ddot overline tilde mathrm mathbf mathit mathcal
left right langle rangle lvert rvert vert Vert infty partial nabla int iint oint sum prod
cdot times div pm mp approx neq leq geq propto equiv sim simeq to rightarrow leftarrow
sin cos tan arcsin arccos arctan log ln exp lim det max min quad qquad ldots cdots
alpha beta gamma delta epsilon varepsilon zeta eta theta vartheta iota kappa lambda mu
nu xi omicron pi varpi rho varrho sigma varsigma tau upsilon phi varphi chi psi omega
Gamma Delta Theta Lambda Xi Pi Sigma Upsilon Phi Psi Omega
""".split())


def _validate(src):
    if not isinstance(src, str) or not src.strip() or len(src) > 256:
        raise ValueError("Công thức cần 1–256 ký tự")
    if not re.fullmatch(r"[A-Za-z0-9 +*/=.,:;(){}\[\]_^<>|!\\-]+", src):
        raise ValueError("Dùng biểu thức ASCII, không dùng dấu $, xuống dòng hoặc môi trường TeX")
    depth = 0
    for ch in src:
        depth += (ch == "{") - (ch == "}")
        if not 0 <= depth <= 12:
            raise ValueError("Ngoặc nhọn không cân bằng hoặc lồng quá 12 cấp")
    if depth:
        raise ValueError("Thiếu ngoặc đóng trong công thức")
    for cmd in re.findall(r"\\([A-Za-z]+|[^A-Za-z]|$)", src):
        if cmd not in _COMMANDS and cmd not in (",", ";", "!", " "):
            raise ValueError(f"Lệnh MathText không hỗ trợ: \\{cmd}")


@lru_cache(maxsize=32)
def _render(src, size, color, font, scale, padding):
    try:
        from matplotlib.font_manager import FontProperties
        from matplotlib.mathtext import MathTextParser
    except ImportError as exc:
        raise RuntimeError("Cần Matplotlib cho core.cong_thuc. Môi trường đã thử dùng 3.9.4") from exc
    prop = FontProperties(size=size, math_fontfamily=font)
    # Bound the allocation before rasterization. No pyplot, usetex or external TeX.
    expr = f"${src}$"
    with _LOCK:
        try:
            layout = MathTextParser("path").parse(expr, dpi=72, prop=prop)
            if layout.width * scale > 8192 or layout.height * scale > 4096:
                raise ValueError("Công thức quá lớn, hãy giảm size hoặc tách biểu thức")
            result = MathTextParser("agg").parse(expr, dpi=72 * scale, prop=prop)
        except (ValueError, TypeError, RuntimeError, RecursionError, IndexError) as exc:
            raise ValueError(f"Công thức MathText không hợp lệ {src!r}: {exc}") from exc
    mask = Image.fromarray(np.asarray(result.image))
    bounds = mask.getbbox()
    if not bounds:
        raise ValueError("Công thức không tạo được nét hiển thị")
    mask = ImageOps.expand(mask.crop(bounds), border=padding * scale)
    image = Image.new("RGBA", mask.size, color)
    image.putalpha(mask)
    image.info["scale"] = scale
    return image


def formula(src, size=64, color="#ffffff", font="stix", scale=RS, padding=6):
    """Transparent PIL image. Use raw strings without $ delimiters. Do not mutate."""
    _validate(src)
    if font not in ("stix", "cm", "dejavusans", "dejavuserif"):
        raise ValueError("Font toán phải là stix, cm, dejavusans hoặc dejavuserif")
    if type(size) is not int or not 8 <= size <= 180:
        raise ValueError("size phải là số nguyên từ 8 đến 180")
    if type(scale) is not int or not 1 <= scale <= 4 or type(padding) is not int or not 1 <= padding <= 32:
        raise ValueError("scale cần 1–4, padding cần 1–32 pixel")
    if not isinstance(color, str) or not re.fullmatch(r"#[0-9a-fA-F]{6}", color):
        raise ValueError("Màu công thức cần dạng #RRGGBB")
    return _render(src.strip(), size, color.lower(), font, scale, padding)


def draw_formula(img, src, x=540, y=860, *, box=SAFE, alpha=1., **style):
    """Place at the requested center, shrink and clamp to box. Return actual LTRB."""
    left, top, right, bottom = box
    if not (all(map(isfinite, (x, y, alpha))) and 0 <= alpha <= 1 and
            0 <= left < right <= W and 0 <= top < bottom <= H):
        raise ValueError("Tâm, alpha hoặc vùng đặt công thức không hợp lệ")
    image = formula(src, **style)
    w, h = size_of(image)
    factor = min(1., (right-left)/w, (bottom-top)/h)
    dx, dy = w*factor/2, h*factor/2
    x = min(max(x, left+dx), right-dx)
    y = min(max(y, top+dy), bottom-dy)
    blit(img, image, x, y, a=alpha, scale=factor)
    return x-dx, y-dy, x+dx, y+dy
