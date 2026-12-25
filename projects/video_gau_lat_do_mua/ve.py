"""Bút phụ của bài: cắt theo mặt nạ lồi, chiếu xiên, mốc lời đọc từ WAV."""
from contextlib import contextmanager
from functools import lru_cache
from math import sin, cos, pi, tau, hypot
from pathlib import Path
import re
import numpy as np
from core.visual import vector_layer, stamp, ease, path
from core.engine import blit, text
from tools import loi_doc

GOC = Path(__file__).parent


def E(t, a, b):
    return ease(t, a, b)


def lin(t, a, b):
    return min(1., max(0., (t-a)/(b-a)))


def mix(a, b, k):
    return a+(b-a)*k


def fade(t, a, b, d=.35):
    """Hiện từ a, tắt hẳn ở b."""
    return ease(t, a, a+d)*(1-ease(t, b-d, b))


# ── Mốc lời ──────────────────────────────────────────────────────────────────
def _tu(s):
    return re.findall(r"\w+", s.casefold())


@lru_cache(None)
def _marks():
    out = {}
    for k, row in loi_doc.nhip_chu(GOC/"voice").items():
        out[int(k)] = [(w, a, b) for g, a, b in row for w in _tu(g)]
    return out


@lru_cache(None)
def T(k, cum, lan=1, cuoi=False):
    """Giây bắt đầu (hoặc kết thúc) của một cụm lời trong bản thu khung k."""
    row, need = _marks()[k], _tu(cum)
    for i in range(len(row)-len(need)+1):
        if [r[0] for r in row[i:i+len(need)]] == need:
            lan -= 1
            if lan == 0:
                return row[i+len(need)-1][2] if cuoi else row[i][1]
    raise ValueError(f"Khung {k} không có cụm {cum}")


# ── Hình học ─────────────────────────────────────────────────────────────────
def arc(cx, cy, r, a0, a1, n=24, ry=None):
    ry = r if ry is None else ry
    return [(cx+r*cos(a0+(a1-a0)*i/n), cy+ry*sin(a0+(a1-a0)*i/n)) for i in range(n+1)]


def rrect(x, y, w, h, r, n=6):
    r = min(r, w/2, h/2)
    p = []
    for cx, cy, a in ((x+w-r, y+r, -pi/2), (x+w-r, y+h-r, 0), (x+r, y+h-r, pi/2), (x+r, y+r, pi)):
        p += arc(cx, cy, r, a, a+pi/2, n)
    return p


def ring(cx, cy, r0, r1, a0=0, a1=tau, n=64):
    return arc(cx, cy, r1, a0, a1, n)+arc(cx, cy, r0, a1, a0, n)


@contextmanager
def phang(d, ux, uy, vx, vy, x=0, y=0):
    """Đặt mặt phẳng: trục ngang cục bộ thành (ux,uy), trục dọc thành (vx,vy)."""
    old = d.mat
    d.mat = old@np.array([[ux, vx, x], [uy, vy, y], [0, 0, 1.]])
    try:
        yield d
    finally:
        d.mat = old


def _half(t, ids, n, c):
    """Giữ phần n·p ≥ c của các tam giác, nội suy mọi thuộc tính ở mép."""
    s = t[:, :, 0]*n[0]+t[:, :, 1]*n[1]-c
    k = (s >= 0).sum(1)
    out, thu_tu = [t[k == 3]], [ids[k == 3]]
    for want in (1, 2):
        m = k == want
        if not m.any():
            continue
        a, b = t[m], s[m]
        lone = (b >= 0) if want == 1 else (b < 0)
        i = lone.argmax(1)
        r = np.arange(len(a))
        A, B, C = a[r, i], a[r, (i+1) % 3], a[r, (i+2) % 3]
        sa, sb, sc = b[r, i], b[r, (i+1) % 3], b[r, (i+2) % 3]
        P = A+(B-A)*(sa/(sa-sb))[:, None]
        Q = A+(C-A)*(sa/(sa-sc))[:, None]
        for tri in ([(A, P, Q)] if want == 1 else [(P, B, C), (P, C, Q)]):
            out.append(np.stack(tri, 1))
            thu_tu.append(ids[m])
    return np.concatenate(out), np.concatenate(thu_tu)


@contextmanager
def cat(d, *pts):
    """Chỉ giữ phần vẽ bên trong đa giác lồi (tọa độ cục bộ hiện tại)."""
    P = np.array([(d.mat@(x, y, 1.))[:2] for x, y in pts])
    i0 = len(d.batch)
    yield d
    if len(d.batch) == i0:
        return
    q = np.concatenate(d.batch[i0:])
    del d.batch[i0:]
    ctr = P.mean(0)
    mep = []
    for a, b in zip(P, np.roll(P, -1, 0)):
        n = np.array([-(b-a)[1], (b-a)[0]])
        L = np.hypot(*n)
        if L < 1e-6:
            continue
        n = n/L
        c = n@a
        mep.append((-n, -c) if n@ctr < c else (n, c))
    N = np.array([m[0] for m in mep], "f4")
    s = (q[:, :2]@N.T-np.array([m[1] for m in mep], "f4")).reshape(-1, 3, len(mep)) >= 0
    trong = s.all((1, 2))
    lai = s.any(1).all(1) & ~trong       # chỉ những tam giác vắt qua mép mới phải chia
    t = q.reshape(-1, 3, q.shape[1])
    ids = np.arange(len(t))
    if lai.any():
        x, xi = t[lai].astype(float), ids[lai]
        for n, c in mep:
            x, xi = _half(x, xi, n, c)
        order = np.argsort(np.concatenate([ids[trong], xi]), kind="stable")
        t = np.concatenate([t[trong], x.astype("f4")])[order]
    else:
        t = t[trong]
    if len(t):
        d.batch.append(t.reshape(-1, q.shape[1]))


def hop(d, x, y, w, h):
    return cat(d, (x, y), (x+w, y), (x+w, y+h), (x, y+h))


def nhan(img, s, x, y, size=44, color=(255, 240, 214), a=1., scale=1.):
    if a > 0:
        blit(img, text(s, size=size, color=color), x, y, min(1., a), scale)


def bong(d, x, y, rx, ry, a=.5, c='02060c'):
    d.oval(c, x, y, rx, ry, a=a, k=3)
