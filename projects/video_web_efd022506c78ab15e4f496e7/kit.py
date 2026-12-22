"""Dụng cụ vẽ riêng của bài. Tất cả đều là hàm thuần theo thời gian, mốc lấy từ chính bản thu."""
from functools import lru_cache
from math import *
from pathlib import Path
import colorsys

import numpy as np
from PIL import Image, ImageFilter

from core import tu_lieu
from core.engine import blit, size_of
from core.engine import pill as _pill
from core.hoat_hinh import out_back, out_cubic
from core.scene_labels import clean, text as _text
from core.the_chu import BV_BLACK, BV_XBOLD, ghi_nguon
from core.visual import Mesh3D, cycle, dots, ease, lighting, look_at, path, spline, stamp, vector_layer
from tools import loi_doc

GOC = Path(__file__).resolve().parent


@lru_cache(None)
def _moc():
    return loi_doc.nhip_chu(GOC / "voice")


@lru_cache(None)
def at(k, cum, lan=1):
    """Giây bắt đầu đọc một cụm lời trong khung k."""
    can = loi_doc.tokens(cum)
    chu = [(t, a) for w, a, b in _moc()[f"{k:02d}"] for t in loi_doc.tokens(w)]
    n = 0
    for i in range(len(chu)):
        if [t for t, _ in chu[i:i+len(can)]] == can:
            n += 1
            if n == lan:
                return chu[i][1]
    raise ValueError(f"Khung {k} không có cụm «{cum}»")


def mix(a, b, t):
    return a + (b-a)*t


def mix2(p, q, t):
    return (mix(p[0], q[0], t), mix(p[1], q[1], t))


def win(u, a, b, f=.35):
    return min(ease(u, a, a+f), 1-ease(u, b-f, b))


def pop(u, a, d=.45):
    t = min(1, max(0, (u-a)/d))
    return out_back(t) if t > 0 else 0.


def hx(c):
    return tuple(bytes.fromhex(c))


def tone(c, k):
    """Sáng lên (k>0) hoặc tối đi (k<0)."""
    r, g, b = hx(c)
    to = 255 if k > 0 else 0
    return "%02x%02x%02x" % tuple(round(v+(to-v)*abs(k)) for v in (r, g, b))


def blend(c, e, t):
    return "%02x%02x%02x" % tuple(round(mix(x, y, min(1, max(0, t)))) for x, y in zip(hx(c), hx(e)))


def rnd(i, k=0):
    v = sin(i*12.9898+k*78.233+1.7)*43758.5453
    return v-floor(v)


# ------------------------------------------------------------------ nền, bóng, nét
def bg(d, c, glow=(), grain=.10):
    d.rect(c, 0, 0, 1080, 1920)
    for g, x, y, r, a in glow:
        d.oval(g, x, y, r, r, a=a, k=3)
    if grain:
        d.rect(tone(c.split("/")[-1], .35), 0, 0, 1080, 1920, a=grain, k=4)


def vig(d, c="000000", a=.55):
    d.rect(c+"/"+c, 0, 0, 1080, 1, a=0)
    for y0, h in ((0, 420), (1500, 420)):
        for i in range(10):
            f = i/10
            y = y0+h*f if y0 else h*(1-f)-h/10
            d.rect(c, 0, y if not y0 else y, 1080, h/10+1, a=a*(f**1.7)*.8 if y0 else a*(f**1.7)*.8)


def shade(d, x, y, rx, ry=None, a=.5, c="02060c"):
    d.oval(c, x, y, rx, ry if ry is not None else rx*.22, a=a, k=3)


def glow(d, c, x, y, r, a=.6):
    d.oval(c, x, y, r, r, a=a, k=3)


def ball(d, c, x, y, r, a=1):
    """Quả cầu có khối: bóng, thân, vệt sáng."""
    d.oval(tone(c, -.55), x, y, r, a=a)
    d.oval(tone(c, .25)+"/"+c+"/"+tone(c, -.35), x-.05*r, y-.06*r, r*.94, a=a)
    d.oval(tone(c, .45), x-.24*r, y-.28*r, r*.62, a=.55*a, k=3)
    d.oval("ffffff", x-.36*r, y-.42*r, r*.17, r*.12, a=.75*a)


def rrect(d, c, x, y, w, h, r=24, a=1, k=0):
    r = min(r, w/2, h/2)
    q = r*.45
    d.shape(c, (x+r, y), (x+w-r, y), (x+w-q, y, x+w, y+q, x+w, y+r), (x+w, y+h-r),
            (x+w, y+h-q, x+w-q, y+h, x+w-r, y+h), (x+r, y+h), (x+q, y+h, x, y+h-q, x, y+h-r),
            (x, y+r), (x, y+q, x+q, y, x+r, y), a=a, k=k)


def arr(d, c, w, p, q, f=1, a=1, head=None):
    if f <= .02 or a <= 0:
        return
    q = mix2(p, q, min(1, f))
    L = hypot(q[0]-p[0], q[1]-p[1])
    if L < 2:
        return
    h = min(head or 3.4*w, L*.7)
    r = atan2(q[1]-p[1], q[0]-p[0])
    e = (q[0]-h*.8*cos(r), q[1]-h*.8*sin(r))
    d.line(c, w, p, e, a=a)
    n = (-sin(r)*h*.56, cos(r)*h*.56)
    b = (q[0]-h*cos(r), q[1]-h*sin(r))
    d.shape(c, q, (b[0]+n[0], b[1]+n[1]), (b[0]-n[0], b[1]-n[1]), a=a)


def arc(x, y, rx, a0, a1, ry=None, n=48):
    ry = rx if ry is None else ry
    return [(x+rx*cos(mix(a0, a1, i/n)), y+ry*sin(mix(a0, a1, i/n))) for i in range(n+1)]


def carr(d, c, w, x, y, r, a0, a1, f=1, a=1, head=None, ry=None):
    """Mũi tên cong quanh (x, y)."""
    if f <= .03 or a <= 0:
        return
    h = head or 3.6*w
    a1 = mix(a0, a1, min(1, f))
    s = 1 if a1 > a0 else -1
    k = min(abs(a1-a0)*.7, h/r)
    P = arc(x, y, r, a0, a1-s*k*.85, ry)
    d.line(c, w, *P, a=a)
    ryy = r if ry is None else ry
    tip = (x+r*cos(a1+s*.02), y+ryy*sin(a1+s*.02))
    b = (x+r*cos(a1-s*k), y+ryy*sin(a1-s*k))
    t = atan2(tip[1]-b[1], tip[0]-b[0])
    n = (-sin(t)*h*.56, cos(t)*h*.56)
    d.shape(c, tip, (b[0]+n[0], b[1]+n[1]), (b[0]-n[0], b[1]-n[1]), a=a)


def ring(d, c, w, x, y, rx, ry=None, a=1, f=1, a0=-pi/2):
    if f > .01 and a > 0:
        d.line(c, w, *arc(x, y, rx, a0, a0+tau*min(1, f), ry, 80), a=a)


def dash(d, c, w, p, q, a=1, step=26, duty=.55, off=0):
    L = hypot(q[0]-p[0], q[1]-p[1])
    if L < 1:
        return
    s = -(off % step)
    while s < L:
        s0, s1 = max(0, s), min(L, s+step*duty)
        if s1 > s0+.5:
            d.line(c, w, mix2(p, q, s0/L), mix2(p, q, s1/L), a=a)
        s += step


def dashp(d, c, w, P, a=1, on=2, off=2, f=1):
    """Nét đứt theo đường nhiều điểm."""
    n = int((len(P)-1)*min(1, f))
    for i in range(0, n, on+off):
        d.line(c, w, *P[i:min(n, i+on)+1], a=a)


def part(P, f):
    """Phần đầu của một đường nhiều điểm."""
    f = min(1, max(0, f))*(len(P)-1)
    i = int(f)
    out = list(P[:i+1])
    if i < len(P)-1 and f > i:
        out.append(mix2(P[i], P[i+1], f-i))
    return out if len(out) > 1 else [P[0], (P[0][0]+.5, P[0][1])]


def on(P, f):
    f = min(1, max(0, f))*(len(P)-1)
    i = min(int(f), len(P)-2)
    return mix2(P[i], P[i+1], f-i)


def smooth(P, n=8):
    return [tuple(p) for p in spline(np.asarray(P, float), n)]


# ------------------------------------------------------------------ chữ trong hình, tư liệu
def lab(img, s, x, y, size=38, c="FFFFFF", a=1, box=None, scale=1., black=False):
    """Tên vật hoặc số đo cạnh hình. Không dùng cho lời đọc."""
    if a <= .01:
        return
    im = _pill(clean(s), hx(box), size, hx(c)) if box else _text(s, BV_BLACK if black else BV_XBOLD, size, hx(c))
    w, _ = size_of(im)
    w *= scale
    if w < 1000:
        x = min(max(x, 44+w/2), 1036-w/2)
    if not box:
        blit(img, _bong(s, size, black), x+1, y+3, a*.75, scale)
    blit(img, im, x, y, a, scale)


@lru_cache(256)
def _bong(s, size, black):
    im = _text(s, BV_BLACK if black else BV_XBOLD, size, (4, 9, 16))
    al = im.getchannel("A").filter(ImageFilter.GaussianBlur(5)).point(lambda v: min(255, int(v*1.7)))
    out = Image.new("RGBA", im.size, (4, 9, 16, 0))
    out.putalpha(al)
    out.info["scale"] = im.info.get("scale", 1)
    return out


def anh(img, ten, u, t0, t1, credit, focus=(.5, .5), zoom=(1., 1.08), pan=(0, 0), fade=.3):
    """Ảnh thật phủ kín khung."""
    return tu_lieu.anh(img, GOC / "assets" / ten, u, t0, t1, credit=credit, focus=focus, zoom=zoom, pan=pan, fade=fade)


def phim(img, ten, u, t0, t1, credit, fps=30, toc=1., zoom=(1., 1.), pan=(0, 0), fade=.3):
    return tu_lieu.clip(img, GOC / "build" / ten, u, t0, t1, credit=credit, fps=fps, toc=toc, zoom=zoom, pan=pan, fade=fade)


@lru_cache(16)
def _the(ten, crop, w):
    im = Image.open(GOC / "assets" / ten).convert("RGB")
    if crop:
        x0, y0, x1, y1 = crop
        im = im.crop((int(x0*im.width), int(y0*im.height), int(x1*im.width), int(y1*im.height)))
    w2 = int(w*1.5)
    im = im.resize((w2, round(im.height*w2/im.width)), Image.LANCZOS).convert("RGBA")
    im.info["scale"] = 1.5
    nen = im.convert("RGB").resize((108, 192)).filter(ImageFilter.GaussianBlur(9)).point(lambda v: int(v*.42))
    nen = nen.resize((540, 960), Image.BICUBIC).convert("RGBA")
    nen.info["scale"] = .5
    return im, nen


def the(img, ten, u, t0, t1, credit, y=900, w=1080, crop=None, zoom=(1., 1.04), fade=.3, nen=True, x=540):
    """Ảnh ngang giữ trọn bề rộng, nền là chính ảnh ấy đã làm mờ. Trả (độ hiện, hộp ảnh)."""
    if not t0 <= u < t1:
        return 0., None
    im, back = _the(ten, crop, w)
    a = win(u, t0, t1, fade)
    if nen:
        blit(img, back, 540, 960, a)
    z = mix(*zoom, ease(u, t0, t1))
    blit(img, im, x, y, a, z)
    ww, hh = size_of(im)
    tag = ghi_nguon(credit)
    tw, th = size_of(tag)
    k = min(1, 820/tw)
    blit(img, tag, max(60, x-ww*z/2+24)+tw*k/2, y+hh*z/2-26, a, k)
    return a, (x-ww*z/2, y-hh*z/2, ww*z, hh*z)


def m4(x=0, y=0, z=0, s=1., rx=0, ry=0, rz=0):
    """Ma trận đặt vật 3D (co giãn → xoay → dời)."""
    def R(i, j, t):
        M = np.eye(4)
        M[i, i] = M[j, j] = cos(t)
        M[i, j], M[j, i] = -sin(t), sin(t)
        return M
    S = np.diag([*(s if np.ndim(s) else (s, s, s)), 1.])
    T = np.eye(4)
    T[:3, 3] = x, y, z
    return (T @ R(1, 2, rx) @ R(2, 0, ry) @ R(0, 1, rz) @ S).astype("f4")


def than(d, c, P, W, a=1, n=6, k=0):
    """Thân mềm: đường cong có bề dày thay đổi, hai đầu tròn."""
    P = smooth(P, n)
    w = np.interp(np.linspace(0, 1, len(P)), np.linspace(0, 1, len(W)), W)
    d.line(c, w, *P, a=a)
    d.oval(c, *P[0], W[0]/2, a=a)
    d.oval(c, *P[-1], W[-1]/2, a=a)
    return P


# ------------------------------------------------------------------ khối 3D (vẽ dưới lớp 2D)
def nen3(img, c0, c1, c2, u=0., k=1., vig=.35):
    """Nền chuyển sắc cho cảnh có vật 3D, vì lớp 2D luôn nằm trên khối."""
    from core.bang_mau import tuyen_tinh_tu_srgb as t
    img.nen = (1, *[tuple(t(v/255) for v in hx(c)) for c in (c0, c1, c2)], float(u), k, vig)


def mat_luoi(f, nx=120, nz=60, sx=6., sz=4., day=.5):
    """Khối có mặt trên y = f(x, z). Dùng chung một mảng lưới, nên bọc lru_cache ở nơi gọi."""
    from geometry.hinh_hoc import Mesh, _from_faces
    x = np.linspace(-sx/2, sx/2, nx)
    z = np.linspace(-sz/2, sz/2, nz)
    X, Z = np.meshgrid(x, z)
    Y = f(X, Z)
    v = np.stack([X, Y, Z], -1).reshape(-1, 3)
    i = np.arange(nx*nz).reshape(nz, nx)
    a, b, c, e = i[:-1, :-1].ravel(), i[:-1, 1:].ravel(), i[1:, :-1].ravel(), i[1:, 1:].ravel()
    top = _from_faces(v, np.concatenate([np.stack([a, c, b], 1), np.stack([b, c, e], 1)]))
    V, N, I = [top.vertices], [top.normals], [top.indices]
    n0 = len(v)
    for ids, n in ((i[-1], (0, 0, 1)), (i[0][::-1], (0, 0, -1)), (i[:, 0], (-1, 0, 0)), (i[::-1, -1], (1, 0, 0))):
        p = v[ids]
        q = p.copy()
        q[:, 1] = -day
        m = len(ids)
        V.append(np.concatenate([q, p]))
        N.append(np.tile(np.array(n, float), (2*m, 1)))
        s = np.arange(m-1)+n0
        I.append(np.concatenate([np.stack([s, s+1, s+m], 1), np.stack([s+1, s+m+1, s+m], 1)]))
        n0 += 2*m
    return Mesh(np.concatenate(V), np.concatenate(N), np.concatenate(I))


def mo_tren(d, h=760, a=.7, c="03050C", duoi=False):
    """Nền chữ mờ dần từ mép trên (hoặc mép dưới) để chữ đọc được trên ảnh."""
    n = 40
    T = [a*(1-(i/n)**1.6) for i in range(n)]+[0]
    for i in range(n):  # các lớp lồng nhau, không có mép chồng tạo vạch
        y = round(h*(i+1)/n)
        d.rect(c, 0, 1920-y if duoi else 0, 1080, y, a=1-(1-T[i])/(1-T[i+1]))
