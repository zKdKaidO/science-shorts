"""Đạo cụ riêng của video "Rét sau một đêm".

Ma trận T/S/R*, scene/flush/chip_at chép theo mẫu video cũ (tag luu-chu-de-cu, không import chéo).
Mới: bản đồ nổi Bắc Bộ TƯỢNG TRƯNG (địa hình + biển, không đường biên giới), khối khí mềm bán trong suốt có hạt,
nhiệt kế 3D, khối nêm khí lạnh (lăng trụ tam giác), mây, phố tượng trưng, núi phủ băng.

Màu cố định: khí lạnh xanh băng, khí ấm cam, khí bị nén nóng lên cam → đỏ cam, mây trắng xám,
đất xanh rêu, biển xanh đậm, nhiệt kế đỏ (nóng) / xanh (lạnh).
Trục: x đông (phải), y lên, z nam (về phía máy quay). Bản đồ nằm trong |x|, |z| <= MAP_R.
"""

import math
from functools import lru_cache

import numpy as np

from core.engine import W, size_of
from core.khong_gian import Scene3
from core.luoi_3d import Mesh3D
from core.the_chu import chip, pop_in
from thu_vien_3d.hinh_hoc import (Mesh, _from_faces, _merge, box_mesh, cylinder_mesh, lathe, sphere_mesh,
                                  tube_along)

# ---------------------------------------------------------------- màu (0..1, >1 phát sáng)
C_COLD = np.array([0.50, 0.80, 1.15])
C_WARM = np.array([1.15, 0.60, 0.25])
C_HOT = np.array([1.25, 0.32, 0.16])
C_LAND = (0.33, 0.47, 0.30)
C_SEA = (0.10, 0.26, 0.55)
C_CLOUD = (0.92, 0.94, 0.98)
# màu chữ (0..255) trên chip nền trắng
T_COLD, T_WARM, T_HOT, T_INK = (25, 105, 200), (205, 95, 15), (200, 45, 30), (55, 60, 72)


def mix(a, b, k):
    k = min(1.0, max(0.0, k))
    return np.asarray(a, float) * (1 - k) + np.asarray(b, float) * k


# ---------------------------------------------------------------- ma trận 4×4
def T(v):
    m = np.eye(4, dtype=np.float32)
    m[:3, 3] = v
    return m


def S(k):
    k = np.broadcast_to(np.asarray(k, np.float32), (3,))
    return np.diag([k[0], k[1], k[2], 1.0]).astype(np.float32)


def _rot(axis, t):
    c, s = math.cos(t), math.sin(t)
    m = np.eye(4, dtype=np.float32)
    i, j = [(1, 2), (2, 0), (0, 1)][axis]
    m[i, i], m[i, j], m[j, i], m[j, j] = c, -s, s, c
    return m


def Rx(t): return _rot(0, t)
def Ry(t): return _rot(1, t)
def Rz(t): return _rot(2, t)


def apply(M, p):
    return (np.asarray(M, float) @ np.r_[np.asarray(p, float), 1.0])[:3]


def hsh(i, k=0):
    """Số giả ngẫu nhiên cố định 0..1 (hàm thuần)."""
    v = math.sin(i * 12.9898 + k * 78.233) * 43758.5453
    return v - math.floor(v)


def seg(u, a, b):
    return min(1.0, max(0.0, (u - a) / (b - a)))


def smooth(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def _moved(mesh, p, k=1.0):
    k = np.broadcast_to(np.asarray(k, np.float32), (3,))
    return Mesh(mesh.vertices * k + np.asarray(p, np.float32), mesh.normals, mesh.indices)


def _outward(vertices, tris):
    """Lưới lồi: lật tam giác có pháp tuyến hướng vào tâm."""
    v = np.asarray(vertices, float)
    c = v.mean(axis=0)
    out = []
    for a, b, d in tris:
        n = np.cross(v[b] - v[a], v[d] - v[a])
        out.append((a, b, d) if np.dot(n, (v[a] + v[b] + v[d]) / 3 - c) >= 0 else (a, d, b))
    return _from_faces(v, out)


# ---------------------------------------------------------------- cảnh / nhãn
def scene(cam, fog0=10, fog1=60):
    return Mesh3D(cam, fog0, fog1), Scene3(cam, fog0, fog1)


def flush(img, m, s3):
    m.flush(img)
    s3.flush(img)


def on_screen(cam, p, m=60):
    x, y, z = cam.p(p)
    return (x, y) if z > 0 and m < x < W - m and 240 < y < 1650 else None


def chip_at(img, cam, p, text, u, t0, t1=None, dx=0, dy=-90, fg=T_INK, size=40, ymin=400, ymax=1460, a=1.0):
    """Chip bám điểm 3D, kẹp trong khung theo size_of (mép thẻ cách viền >= 40 px)."""
    q = on_screen(cam, p, m=-200)
    if q:
        im = chip(text, size, fg=fg)
        w, h = size_of(im)
        hw = w / 2 - 25
        x = min(max(q[0] + dx, hw + 40), W - hw - 40)
        y = min(max(q[1] + dy, ymin), ymax)
        pop_in(img, im, x, y, u, t0, t1, a=a)


# =====================================================================  BẢN ĐỒ NỔI BẮC BỘ (tượng trưng)
MAP_R = 2.4
HANOI = (0.05, 0.35)                     # (x, z) trên bản đồ


def coast_s(x, z):
    """> 0 là biển (vịnh phía đông – đông nam), bờ biển chéo từ đông bắc xuống nam."""
    return x - (1.15 - 0.35 * z + 0.12 * math.sin(3.1 * z))


def height(x, z):
    d = math.hypot(x - 0.35, (z - 0.75) * 1.1)            # tâm đồng bằng
    rough = 0.55 + 0.25 * math.sin(2.7 * x + 1.3) * math.sin(2.2 * z + 0.4) + 0.2 * math.sin(5.3 * x - 3.7 * z)
    h = 0.62 * smooth((d - 0.75) / 1.7) * rough
    h += 0.25 * smooth((-z - 0.6) / 1.6) * (0.6 + 0.4 * math.sin(4.1 * x))  # núi phía bắc
    s = coast_s(x, z)
    k = smooth(s * 4.0)
    return h * (1 - k) - 0.12 * k + 0.02


@lru_cache(maxsize=None)
def terrain():
    n = 90
    xs = np.linspace(-MAP_R, MAP_R, n)
    V = [(x, height(x, z), z) for z in xs for x in xs]
    F = []
    for j in range(n - 1):
        for i in range(n - 1):
            a = j * n + i
            F.append((a, a + n, a + 1))
            F.append((a + 1, a + n, a + n + 1))
    return _from_faces(V, F)


@lru_cache(maxsize=None)
def base_slab():
    return box_mesh((2 * MAP_R, 0.25, 2 * MAP_R), 0.0)


def ground_y(x, z):
    return max(height(x, z), 0.0)


@lru_cache(maxsize=None)
def stations():
    """Các trạm khí tượng tượng trưng trên đất liền (x, y, z)."""
    out = []
    i = 0
    while len(out) < 26 and i < 400:
        x = (hsh(i, 1) * 2 - 1) * (MAP_R - 0.35)
        z = (hsh(i, 2) * 2 - 1) * (MAP_R - 0.35)
        i += 1
        if coast_s(x, z) > -0.15:
            continue
        if any(math.hypot(x - p[0], z - p[2]) < 0.55 for p in out):
            continue
        out.append((x, ground_y(x, z) + 0.04, z))
    out.sort(key=lambda p: math.hypot(p[0] - HANOI[0], p[2] - HANOI[1]))
    return tuple(out)


def draw_map(m, a=1.0, sea=True):
    m.draw(terrain(), color=C_LAND, metal=0.05, alpha=a)
    m.draw(base_slab(), xform=T((0, -0.25, 0)), color=(0.16, 0.18, 0.2), metal=0.1, alpha=a)
    if sea:
        m.draw(box_mesh((2 * MAP_R, 0.02, 2 * MAP_R), 0.0), xform=T((0, 0.0, 0)), color=C_SEA, metal=0.6,
               glow=0.05, alpha=0.9 * a)


def hanoi_p(y=0.0):
    return (HANOI[0], ground_y(*HANOI) + y, HANOI[1])


# =====================================================================  KHỐI KHÍ
def draw_airmass(m, s3, c, size, col, u, a=1.0, n=40, speed=1.0, seed=0, glow=0.35):
    """Khối khí mềm: vỏ bán trong suốt + hạt trôi bên trong. size = (rx, ry, rz)."""
    if a <= 0.01:
        return
    c = np.asarray(c, float)
    size = np.asarray(size, float)
    m.draw(sphere_mesh(1.0, 28), xform=T(c) @ S(size), color=tuple(col), glow=glow, alpha=0.22 * a)
    pc = tuple(np.minimum(np.asarray(col) * 1.1, 1.0))
    for i in range(n):
        th = 6.283 * hsh(i, seed + 1) + u * 0.3 * speed * (1 if i % 2 else -1)
        r = 0.8 * math.sqrt(hsh(i, seed + 2))
        y = (hsh(i, seed + 3) * 2 - 1) * 0.7
        p = c + size * np.array([r * math.cos(th), y + 0.08 * math.sin(u * 2 * speed + i), r * math.sin(th)])
        s3.sphere(p, 0.035 * max(size.min(), 0.5), pc, a=0.75 * a)


# =====================================================================  NHIỆT KẾ
@lru_cache(maxsize=None)
def thermo_parts():
    glass = cylinder_mesh(0.09, 1.5, 24)
    bulb = sphere_mesh(0.16, 24)
    cap = sphere_mesh(0.09, 16)
    ticks = _merge([_moved(box_mesh((0.08, 0.012, 0.012), 0.0), (0.13, 0.2 + 0.12 * k, 0)) for k in range(11)])
    return dict(glass=_moved(glass, (0, 0.75 + 0.05, 0)), bulb=bulb, cap=_moved(cap, (0, 1.55, 0)), ticks=ticks)


def draw_thermo(m, X, level, col, a=1.0):
    """level 0..1 = chiều cao cột chất lỏng."""
    P = thermo_parts()
    col = tuple(col)
    m.draw(P["bulb"], xform=X, color=col, glow=0.6, alpha=a)
    hh = 0.05 + 1.4 * min(1.0, max(0.0, level))
    m.draw(cylinder_mesh(0.05, 1.0, 16), xform=X @ T((0, 0.08 + hh / 2, 0)) @ S((1, hh, 1)), color=col, glow=0.6,
           alpha=a)
    m.draw(P["glass"], xform=X, color=(0.85, 0.9, 1.0), metal=0.8, alpha=0.25 * a)
    m.draw(P["cap"], xform=X, color=(0.85, 0.9, 1.0), metal=0.8, alpha=0.25 * a)
    m.draw(P["ticks"], xform=X, color=(0.85, 0.87, 0.92), metal=0.4, alpha=a)


def thermo_level(t_c, lo=0.0, hi=40.0):
    return (t_c - lo) / (hi - lo)


# =====================================================================  NÊM KHÍ LẠNH (lăng trụ tam giác)
@lru_cache(maxsize=None)
def wedge_mesh(L=4.0, H=1.4, D=2.0, nose=0.12):
    """Mũi nêm ở x = 0 (đầu thấp, hơi bo), đuôi dày ở x = -L. Đáy y = 0, sâu theo z ∈ [-D/2, D/2]."""
    prof = [(0.0, 0.0), (0.0, nose), (-L, H), (-L, 0.0)]
    V = []
    for z in (-D / 2, D / 2):
        for x, y in prof:
            V.append((x, y, z))
    F = [(0, 1, 2), (0, 2, 3), (4, 6, 5), (4, 7, 6)]            # hai mặt bên
    for i in range(4):
        j = (i + 1) % 4
        F += [(i, j, j + 4), (i, j + 4, i + 4)]
    return _outward(V, F)


# =====================================================================  MÂY
@lru_cache(maxsize=None)
def cloud_mesh(seed=0, n=9):
    parts = []
    for i in range(n):
        r = 0.22 + 0.18 * hsh(i, seed + 5)
        p = ((hsh(i, seed + 6) - 0.5) * 1.3, 0.12 * hsh(i, seed + 7) + r * 0.4, (hsh(i, seed + 8) - 0.5) * 0.5)
        parts.append(_moved(sphere_mesh(1.0, 18), p, r))
    return _merge(parts)


def draw_cloud(m, p, k, seed=0, a=1.0, col=C_CLOUD):
    if k <= 0.01 or a <= 0.01:
        return
    m.draw(cloud_mesh(seed), xform=T(p) @ S(k), color=col, glow=0.15, alpha=0.9 * a)


# =====================================================================  PHỐ TƯỢNG TRƯNG
@lru_cache(maxsize=None)
def city_mesh():
    parts = []
    for i in range(46):
        x = (hsh(i, 11) - 0.5) * 5.0
        z = -hsh(i, 12) * 4.0
        if abs(x) < 0.55 and z > -1.4:
            continue                                         # chừa con đường giữa
        w = 0.35 + 0.3 * hsh(i, 13)
        h = 0.5 + 1.6 * hsh(i, 14) ** 1.6
        parts.append(_moved(box_mesh((w, h, w), 0.03), (x, h / 2, z)))
    return _merge(parts)


@lru_cache(maxsize=None)
def windows_pts():
    pts = []
    for i in range(46):
        x = (hsh(i, 11) - 0.5) * 5.0
        z = -hsh(i, 12) * 4.0
        if abs(x) < 0.55 and z > -1.4:
            continue
        w = 0.35 + 0.3 * hsh(i, 13)
        h = 0.5 + 1.6 * hsh(i, 14) ** 1.6
        for k in range(int(h / 0.28)):
            if hsh(i * 7 + k, 15) > 0.45:
                pts.append((x + (hsh(i + k, 16) - 0.5) * w * 0.6, 0.2 + 0.28 * k, z + w / 2 + 0.01))
    return tuple(pts)


@lru_cache(maxsize=None)
def windows_mesh():
    """Cửa sổ sáng đèn: lưới (có depth) để nhà phía trước che được nhà phía sau."""
    return _merge([_moved(box_mesh((0.07, 0.09, 0.01), 0.0), q) for q in windows_pts()])


@lru_cache(maxsize=None)
def stars_mesh():
    return _merge([_moved(sphere_mesh(1.0, 8), (-7 + 14 * hsh(i, 21), 2.5 + 6 * hsh(i, 22), -6.35),
                          0.025 + 0.025 * hsh(i, 23)) for i in range(70)])


# =====================================================================  NÚI PHỦ BĂNG
@lru_cache(maxsize=None)
def peak_mesh(seed=0):
    prof = [(1.0, 0.0), (0.82, 0.25), (0.62, 0.5), (0.42, 0.78), (0.2, 1.05), (0.06, 1.2), (0.0, 1.22)]
    prof = [(r * (0.9 + 0.2 * hsh(i, seed)), y) for i, (r, y) in enumerate(prof)]
    return lathe(tuple(prof), 9)                               # ít cạnh → núi đá góc cạnh


@lru_cache(maxsize=None)
def snowcap_mesh(seed=0):
    prof = [(0.5, 0.62), (0.38, 0.8), (0.21, 1.06), (0.07, 1.21), (0.0, 1.235)]
    prof = [(r * (0.92 + 0.2 * hsh(i, seed)), y) for i, (r, y) in enumerate(prof)]
    return lathe(tuple(prof), 9)


PEAKS = ((-1.2, -1.0, 1.25, 0), (0.3, -1.6, 1.6, 1), (1.6, -0.9, 1.1, 2), (-0.4, -0.2, 0.9, 3), (1.0, 0.1, 0.75, 4))


def draw_peaks(m, frost, a=1.0):
    for x, z, k, sd in PEAKS:
        X = T((x, 0, z)) @ S(k)
        m.draw(peak_mesh(sd), xform=X, color=tuple(mix((0.38, 0.36, 0.34), (0.8, 0.84, 0.9), frost * 0.5)),
               metal=0.1, alpha=a)
        if frost > 0.01:
            m.draw(snowcap_mesh(sd), xform=X @ S(1.02), color=(1.05, 1.08, 1.15), glow=0.1 + 0.2 * frost,
                   alpha=frost * a)
