"""Sa mạc nở hoa · nền sa mạc, tư liệu thật, nhãn, tiêu đề lớn, phụ đề và dòng nguồn dùng chung.
Mọi hàm thuần theo thời gian u (giây hoạt hình). Tọa độ màn hình 1080×1920, y xuống."""
from functools import lru_cache
from math import tau
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

from core.engine import W, blit, size_of, text
from core.the_chu import BV_XBOLD, INTER, ghi_nguon, phu_de
from core.visual import Surface, surface, vector_layer, ease as E  # noqa: F401

A = Path(__file__).resolve().parent / "assets"
Image.MAX_IMAGE_PIXELS = None

# Màu cố định của video (script.txt)
INK = "2a1a10"
SNOW = "fff6e6"
GOLD = "ffd25e"
SAND = "d9a35f"       # cát vàng đất
SAND_D = "8a5a2e"
WATER = "4fb3ff"      # nước xanh lam
SEED = "7a4a26"       # hạt nâu
LEAF = "5fc46a"       # mầm, lá
FLOWER = "e34fb8"     # hoa tím hồng (pata de guanaco)
FLOWER_L = "ff9ae0"
ORANGE = "ff9a4a"

NGUON_ISS = "Ảnh: NASA, Trạm Vũ trụ Quốc tế"
NGUON_LANDSAT = "Ảnh: NASA Earth Observatory, dữ liệu Landsat USGS"
NGUON = {
    "tham_hong_doc.jpg": "Ảnh: Joselyn Anfossi Mardones, CC BY 2.0",
    "doi_nui_doc.jpg": "Ảnh: Chang Hyon Lee, CC BY-SA 4.0",
    "suong_mu_doc.jpg": "Ảnh: Chang Hyon Lee, CC BY-SA 4.0",
    "pata_doc.jpg": "Ảnh: Mar del Sur, CC BY-SA 4.0",
    "cay_da_doc.jpg": "Ảnh: Pato Novoa, CC BY 2.0",
    "toan_canh_doc.jpg": "Ảnh: Pato Novoa, CC BY 2.0",
    "nolana_doc.jpg": "Ảnh: PUC Chile, CC BY-SA 2.0",
    "garra_doc.jpg": "Ảnh: Leenarti, CC BY-SA 4.0",
    "llanos_doc.jpg": "Ảnh: Orlando Muñoz Amigo, CC BY-SA 4.0",
}
NAM = {
    "tham_hong_doc.jpg": "2010", "doi_nui_doc.jpg": "2017", "suong_mu_doc.jpg": "2017",
    "cay_da_doc.jpg": "2015", "toan_canh_doc.jpg": "2015", "llanos_doc.jpg": "2017",
}


# ---------------------------------------------------------------- nền sa mạc (cảnh code)
SKY = Surface("""#version 330
#include kit
in vec2 uv;
out vec4 f;
uniform float hz,warm,dim,ox;
void main(){
    vec2 p=vec2(uv.x,1.-uv.y);
    vec3 top=mix(vec3(.18,.36,.62),vec3(.35,.22,.30),warm);
    vec3 low=mix(vec3(.93,.78,.58),vec3(.98,.62,.38),warm);
    vec3 c=mix(top,low,smoothstep(0.,hz,p.y));
    float g=sat((p.y-hz)/(1.-hz));
    vec3 sand=mix(vec3(.86,.64,.38),vec3(.55,.35,.18),g);
    float n=.6*noise((p+vec2(ox,0.))*vec2(9.,40.))+.4*noise((p+vec2(ox,0.))*vec2(40.,140.));
    sand*=.9+.18*n;
    c=p.y>hz?sand:c;
    c*=1.-.35*dot(p-.5,p-.5);
    c*=1.-dim;
    c+=.012*(hash(floor(p*vec2(1080.,1920.)))-.5);
    f=vec4(c,1.);
}""")


def nen(img, hz=.55, warm=0., dim=0., ox=0.):
    """Trời + mặt cát thủ tục. hz: chân trời (tỷ lệ chiều cao)."""
    surface(img, SKY, hz=float(hz), warm=float(warm), dim=float(dim), ox=float(ox))


SHADE = Surface("""#version 330
#include kit
in vec2 uv;
out vec4 f;
uniform float bot,top,vig;
void main(){
    vec2 p=vec2(uv.x,1.-uv.y);
    float a=bot*smoothstep(.56,.80,p.y)*.82+top*smoothstep(.24,0.,p.y)*.6;
    a=max(a,vig*sat(length((p-.5)*vec2(1.,.75))*1.5-.42));
    f=vec4(0.,0.,0.,sat(a));
}""")


def toi(img, bot=1., top=.6, vig=.4):
    """Làm tối đáy (phụ đề), đỉnh (tiêu đề) và viền khi đặt trên ảnh thật."""
    surface(img, SHADE, bot=float(bot), top=float(top), vig=float(vig))


# ---------------------------------------------------------------- tư liệu
@lru_cache(maxsize=32)
def anh(name, mo=0, kho=0.):
    """Ảnh RGBA. Ảnh dọc 1620×2880 phủ trọn khung ở s=1. mo: làm mờ; kho: hút màu (hoa tàn)."""
    im = Image.open(A / name).convert("RGB")
    if kho > 0:
        g = im.convert("L").convert("RGB")
        warm = Image.new("RGB", im.size, (196, 150, 98))
        g = Image.blend(g, warm, .28)
        im = Image.blend(im, g, kho)
    if mo:
        im = im.filter(ImageFilter.GaussianBlur(mo))
    im = im.convert("RGBA")
    if im.width * 16 == im.height * 9:
        im.info["scale"] = im.width / W
    return im


def phu(img, im, x=540, y=960, s=1., a=1.):
    if a > 0:
        blit(img, im, x, y, min(1., a), s)


def anh_doc(img, name, u, t0, t1, a, k0=1.0, k1=1.12, dx=0., dy=0., kho=0.):
    """Ảnh dọc phủ khung, Ken Burns tuyến tính theo thời gian; kho ∈ [0,1] hòa dần sang bản hút màu."""
    if a <= 0:
        return
    p = min(1., max(0., (u - t0) / max(1e-6, t1 - t0)))
    s = k0 + (k1 - k0) * p
    x, y = 540 + dx * p, 960 + dy * p
    phu(img, anh(name), x, y, s, a)
    if kho > 0:
        phu(img, anh(name, kho=1.), x, y, s, a * kho)


def nguon(img, s, a=1.):
    """Dòng nguồn ngắn, góc trái dưới phụ đề, hiện suốt lúc có tư liệu."""
    if a <= 0:
        return
    im = ghi_nguon(s, 25)
    w, _ = size_of(im)
    blit(img, im, 86 + w / 2, 1482, min(1., a))


def ghi_chu(img, s, a=1., y=1518):
    if a <= 0:
        return
    im = ghi_nguon(s, 22)
    w, _ = size_of(im)
    blit(img, im, 86 + w / 2, y, min(1., a) * .9)


def nguon_anh(img, name, a):
    """Nguồn + ghi chú 'Ảnh minh họa, mùa hoa <năm>' cho ảnh hoa mặt đất."""
    nguon(img, NGUON[name], a)
    nam = NAM.get(name)
    ghi_chu(img, f"Ảnh minh họa, mùa hoa {nam}" if nam else "Ảnh minh họa", a)


# ---------------------------------------------------------------- vector
ring = np.linspace(0, tau, 13)
ring = np.stack([np.cos(ring), np.sin(ring)], 1)
_dot = np.stack([ring[1:] * 0, ring[1:], ring[:-1]], 1).reshape(-1, 2)


def dots(d, c, x, y, r, a=1.):
    circles = np.stack(np.broadcast_arrays(x, y), -1).reshape(-1, 1, 2)
    radii = np.stack(np.broadcast_arrays(r, r), -1).reshape(-1, 1, 2)
    d.paint((circles + _dot * radii).reshape(-1, 2), c, a)


def pill(d, c, x, y, w, h, a=1.):
    r = h / 2
    cx = (w - h) / 2
    t = np.linspace(-tau / 4, tau / 4, 17)
    phai = np.stack([x + cx + r * np.cos(t), y + r * np.sin(t)], 1)
    trai = np.stack([x - cx - r * np.cos(t), y - r * np.sin(t)], 1)
    vien = np.concatenate([phai, trai, phai[:1]])
    tam = np.array([[x, y]] * (len(vien) - 1))
    d.paint(np.stack([tam, vien[:-1], vien[1:]], 1).reshape(-1, 2), c, a)


def halo(d, x, y, r, c=GOLD, a=.4):
    d.oval(c, x, y, r, r, a, k=3)


def chu(img, s, x, y, n=40, c=SNOW, a=1., width=900, font=BV_XBOLD):
    if a <= 0:
        return
    im = text(s, font, n, tuple(bytes.fromhex(c)))
    blit(img, im, x, y, min(1., a), min(1., width / size_of(im)[0]))


def tag(img, s, x, y, a=1., n=32, c=SNOW, nen_c=INK, nen_a=.86):
    """Nhãn pill nhỏ."""
    if a <= 0:
        return
    im = text(s, BV_XBOLD, n, tuple(bytes.fromhex(c)))
    w, _ = size_of(im)
    w = w - 28 + 2 * n
    with vector_layer(img) as d:
        pill(d, nen_c, x, y, w, n + 30, nen_a * min(1., a))
    blit(img, im, x, y, min(1., a))


def nho(img, s, x, y, a=1., n=26, c=SNOW):
    chu(img, s, x, y, n, c, a, font=INTER)


def vong(d, x, y, r, c=GOLD, w=5, a=1.):
    if a <= 0:
        return
    pts = [(x + r * np.cos(t), y + r * np.sin(t)) for t in np.linspace(0, tau, 73)]
    d.line(c, w, *pts, a=a)


def duong(d, c, w, xs, ys, a=1.):
    pts = np.column_stack([xs, ys])
    if len(pts) < 2:
        return
    keep = np.r_[True, np.hypot(*np.diff(pts, axis=0).T) > .5]
    pts = pts[keep]
    if len(pts) >= 2:
        d.line(c, w, *map(tuple, pts), a=a)


def khung_anh(d, x, y, w, h, c=SNOW, a=.85, lw=3):
    x0, y0, x1, y1 = x - w / 2, y - h / 2, x + w / 2, y + h / 2
    d.line(c, lw, (x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0), a=a)


# ---------------------------------------------------------------- hình vẽ dùng chung
def hat(d, x, y, s=1., a=1., r=0., nut=0.):
    """Hạt giống nâu hình giọt; nut ∈ [0,1]: vỏ nứt, lộ mầm."""
    with d.group(x, y, r=r, s=s):
        d.shape("a8743f/7a4a26/4a2a12", (0, -22), (16, -20, 20, 4, 14, 14), (8, 24, -8, 24, -14, 14),
                (-20, 4, -16, -20, 0, -22), a=a, k=2)
        d.oval("e8c08a", -5, -8, 4, 7, a=.45 * a)
        if nut > 0:
            d.line("2a1608", 3, (-2, -20), (3, -10), (-2, -2), a=a * min(1., 3 * nut))


def cu(d, x, y, s=1., a=1.):
    """Củ nhỏ (hình củ hành) có rễ tơ."""
    with d.group(x, y, s=s):
        for k in range(5):
            xx = -14 + 7 * k
            d.line("c9a77a", 2, (xx, 26), (xx * 1.5, 52 + 6 * (k % 2)), a=.8 * a)
        d.shape("e6c79c/b88a58/7d5530", (0, -40), (10, -20, 34, -6, 30, 14), (26, 30, -26, 30, -30, 14),
                (-34, -6, -10, -20, 0, -40), a=a, k=2)
        for sx in (-1, 1):
            d.line("8a6038", 2, (sx * 4, -30), (sx * 18, 0, sx * 12, 24), a=.6 * a)


def mam(d, x, y, h, a=1., la=1.):
    """Mầm xanh cao h, hai lá mầm mở theo la ∈ [0,1]."""
    if a <= 0 or h <= 1:
        return
    d.line(LEAF, 6, (x, y), (x + 6, y - h * .5, x - 4, y - h * .8, x, y - h), a=a)
    if la > 0:
        for sx in (-1, 1):
            with d.group(x, y - h, r=sx * (.9 - .5 * la), s=la):
                d.shape("8fe08a/3e9a48", (0, 0), (sx * 14, -18, sx * 40, -16, sx * 46, 0), (sx * 34, 10, sx * 12, 8, 0, 0),
                        a=a, k=0)


def hoa(d, x, y, r, a=1., mo=1., c=FLOWER, cl=FLOWER_L):
    """Hoa 5 cánh; mo ∈ [0,1] độ nở."""
    if a <= 0 or r <= 0:
        return
    for i in range(5):
        th = i * tau / 5 - tau / 4
        rr = r * (.35 + .65 * mo)
        with d.group(x + .55 * rr * np.cos(th), y + .55 * rr * np.sin(th), r=th + tau / 4):
            d.oval(cl + "/" + c, 0, 0, .42 * rr, .62 * rr, a=a, k=2)
    d.oval("ffe27a/e0a020", x, y, .22 * r * (.4 + .6 * mo), a=a, k=2)


def coc(d, x, y, muc, a=1., w=150, h=210):
    """Cốc thủy tinh đo mưa; muc ∈ [0,1] mực nước."""
    if a <= 0:
        return
    x0, y0 = x - w / 2, y - h / 2
    d.rect("ffffff", x0, y0, w, h, .10 * a)
    if muc > 0:
        hh = h * muc
        d.rect("8fd6ff/2f8fe0", x0 + 6, y0 + h - hh, w - 12, hh - 6, .9 * a)
        d.line("d8f2ff", 3, (x0 + 8, y0 + h - hh), (x0 + w - 8, y0 + h - hh), a=.8 * a)
    d.line("f4fbff", 5, (x0, y0), (x0, y0 + h), (x0 + w, y0 + h), (x0 + w, y0), a=.9 * a)
    for k in range(1, 4):
        yy = y0 + h * k / 4
        d.line("f4fbff", 2, (x0 + w - 30, yy), (x0 + w - 6, yy), a=.5 * a)


def giot(d, x, y, s=1., a=1., c=WATER):
    with d.group(x, y, s=s):
        d.shape("c8ecff/" + c, (0, -18), (8, -4, 12, 4, 12, 9), (12, 18, -12, 18, -12, 9), (-12, 4, -8, -4, 0, -18),
                a=a, k=2)


def zzz(img, x, y, u, a=1., n=30):
    """Ba chữ z nhỏ bay lên chậm (hạt đang ngủ)."""
    if a <= 0:
        return
    for k in range(3):
        ph = ((u * .45 + k / 3.) % 1.)
        aa = a * min(1., 4 * ph) * (1 - ph)
        chu(img, "z", x + 18 * k + 10 * ph, y - 70 * ph - 10 * k, int(n * (.7 + .2 * k)), "f4e7c8", aa, font=INTER)


# ---------------------------------------------------------------- tiêu đề lớn và phụ đề
def _gon(c):
    return c.rstrip().rstrip(".,;:").rstrip()


@lru_cache(maxsize=512)
def phu_de_can(c, size):
    im = phu_de(c, size, width=900)
    h = size_of(im)[1]
    best = im
    for w in range(860, 420, -20):
        im2 = phu_de(c, size, width=w)
        if size_of(im2)[1] > h + 2:
            break
        best = im2
    return best


def tieu_de(img, s, u, t0, t1=99., y=330, size=74):
    """Chữ lớn kiểu Shorts ở đỉnh khung: nảy vào ở t0, mờ ra ở t1. [..] đổi vàng."""
    if not t0 - .01 <= u < t1 + .3:
        return
    im = phu_de_can(s, size)
    p = min(1., (u - t0) / .25)
    a = min(1., 3 * p) * (1 - E(u, t1, t1 + .3))
    k = 1 + .14 * (1 - p) ** 3
    blit(img, im, 540, y, a, min(k, 980 / size_of(im)[0] * k))


def cum(D, ds):
    return [(c, t, ds[i + 1][1] if i + 1 < len(ds) else D - .1) for i, (c, t) in enumerate(ds)]


def cap(img, t, pd):
    for i, (s, t0, t1) in enumerate(pd):
        end = pd[i + 1][1] if i + 1 < len(pd) else t1 + .6
        if t0 - .035 <= t < end - .035:
            im = phu_de_can(_gon(s), 58)
            p = min(1., (t - t0 + .035) / .22)
            scale = min(1 + .12 * (1 - p) ** 3, 910 / size_of(im)[0], 256 / size_of(im)[1])
            blit(img, im, 540, 1355, min(1., 3 * p), scale)
            break
