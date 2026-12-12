"""Đạo cụ riêng của video "Điện mặt trời trên mái".

Ma trận, scene/flush/chip_at, nhiệt kế, phố đêm chép theo video_ret_sau_mot_dem (không import chéo giữa video).
Mới: dãy nhà mái dốc + tấm pin, đồng xu, máy phát (nam châm + cuộn dây), bánh tua bin, cột biểu đồ nguồn điện,
lát cắt tấm pin, hộp biến tần, hồ thủy điện + đập, cục nóng điều hòa, khối pin lưu trữ, cột điện.

Màu cố định: than xám đen, nước xanh dương, gió xanh ngọc, mặt trời vàng, khí cam, nhập khẩu tím nhạt,
điện (dòng electron) xanh lam sáng, lỗ trống đỏ.
Trục: x phải, y lên, z về phía máy quay.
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

# ---------------------------------------------------------------- màu
C_COAL = (0.24, 0.24, 0.27)
C_HYDRO = (0.22, 0.55, 1.05)
C_WIND = (0.25, 0.85, 0.80)
C_SUN = (1.25, 0.95, 0.30)
C_GAS = (1.15, 0.55, 0.20)
C_IMPORT = (0.72, 0.58, 0.95)
C_ELEC = (0.45, 0.85, 1.30)
C_HOLE = (1.15, 0.35, 0.35)
C_PANEL = (0.10, 0.17, 0.42)
C_FRAME = (0.80, 0.83, 0.88)
C_GOLD = (1.15, 0.85, 0.30)
C_COPPER = (0.95, 0.50, 0.25)
C_GRASS = (0.33, 0.47, 0.30)
C_WATER = (0.16, 0.42, 0.85)
C_ROCK = (0.55, 0.50, 0.44)
C_HOT = np.array([1.25, 0.32, 0.16])
T_COAL, T_HYDRO, T_WIND, T_SUN = (60, 62, 70), (30, 100, 210), (20, 140, 130), (190, 130, 10)
T_GAS, T_IMPORT, T_ELEC, T_HOT, T_INK = (205, 95, 15), (120, 80, 190), (25, 110, 200), (200, 45, 30), (55, 60, 72)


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
    v = np.asarray(vertices, float)
    c = v.mean(axis=0)
    out = []
    for a, b, d in tris:
        n = np.cross(v[b] - v[a], v[d] - v[a])
        out.append((a, b, d) if np.dot(n, (v[a] + v[b] + v[d]) / 3 - c) >= 0 else (a, d, b))
    return _from_faces(v, out)


def scene(cam, fog0=10, fog1=60):
    return Mesh3D(cam, fog0, fog1), Scene3(cam, fog0, fog1)


def flush(img, m, s3):
    m.flush(img)
    s3.flush(img)


def on_screen(cam, p, m=60):
    x, y, z = cam.p(p)
    return (x, y) if z > 0 and m < x < W - m and 240 < y < 1650 else None


def chip_at(img, cam, p, text, u, t0, t1=None, dx=0, dy=-90, fg=T_INK, size=40, ymin=400, ymax=1460, a=1.0):
    q = on_screen(cam, p, m=-200)
    if q:
        im = chip(text, size, fg=fg)
        w, h = size_of(im)
        hw = w / 2 - 25
        x = min(max(q[0] + dx, hw + 40), W - hw - 40)
        y = min(max(q[1] + dy, ymin), ymax)
        pop_in(img, im, x, y, u, t0, t1, a=a)


def along(P, t):
    """Điểm trên polyline P (N×3) ở tham số t ∈ [0,1] theo độ dài."""
    P = np.asarray(P, float)
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    s = (t % 1.0) * d[-1]
    i = min(int(np.searchsorted(d, s, side="right")) - 1, len(P) - 2)
    k = (s - d[i]) / max(d[i + 1] - d[i], 1e-9)
    return P[i] * (1 - k) + P[i + 1] * k


# =====================================================================  NHÀ MÁI DỐC + TẤM PIN
@lru_cache(maxsize=None)
def roof_mesh(w=1.6, d=1.4, h=0.55, over=0.1):
    """Mái hai dốc, nóc chạy theo trục x; đáy mái ở y = 0."""
    x0, x1 = -w / 2 - over, w / 2 + over
    z0, z1 = -d / 2 - over, d / 2 + over
    V = [(x0, 0, z0), (x1, 0, z0), (x1, 0, z1), (x0, 0, z1), (x0, h, 0), (x1, h, 0)]
    F = [(0, 1, 5), (0, 5, 4), (3, 4, 5), (3, 5, 2), (0, 4, 3), (1, 2, 5), (0, 3, 2), (0, 2, 1)]
    return _outward(V, F)


@lru_cache(maxsize=None)
def panel_mesh(nx=4, nz=2):
    """Tấm pin phẳng nằm trong mặt xz (khung bạc + các ô xanh đậm), tâm ở gốc."""
    cw, cd, g = 0.26, 0.30, 0.025
    W_, D_ = nx * (cw + g) + g, nz * (cd + g) + g
    frame = box_mesh((W_, 0.03, D_), 0.0)
    cells = [_moved(box_mesh((cw, 0.012, cd), 0.0), (-W_ / 2 + g + cw / 2 + i * (cw + g), 0.02,
                                                      -D_ / 2 + g + cd / 2 + j * (cd + g)))
             for i in range(nx) for j in range(nz)]
    return frame, _merge(cells), (W_, D_)


HOUSES = ((-3.4, 0.0, 1.0, (0.92, 0.85, 0.74), (0.62, 0.22, 0.18)),
          (-1.7, -0.25, 1.15, (0.82, 0.88, 0.92), (0.30, 0.32, 0.38)),
          (0.0, 0.0, 1.05, (0.95, 0.90, 0.78), (0.58, 0.26, 0.20)),
          (1.7, -0.2, 1.2, (0.86, 0.80, 0.88), (0.35, 0.30, 0.42)),
          (3.4, 0.05, 0.95, (0.90, 0.92, 0.82), (0.60, 0.30, 0.18)))
HW, HD, HH, RH = 1.4, 1.3, 1.25, 0.55          # nhà: rộng, sâu, cao tường, cao mái
SLOPE = math.atan2(RH, HD / 2 + 0.1)


def house_X(i):
    x, z, k = HOUSES[i][:3]
    return T((x, 0, z)) @ S(k)


def panel_X(i, flip=1.0):
    """Ma trận tấm pin nằm trên mặt mái phía nam (hướng máy quay). flip 0→1: lật từ dựng đứng xuống nằm."""
    yaw = 0.0
    mid = (0.0, HH + RH / 2 + 0.03, (HD / 2 + 0.1) / 2)
    ang = SLOPE + (1 - flip) * 1.2
    return house_X(i) @ T(mid) @ Rx(ang) @ Ry(yaw) @ T((0, 0.02, 0))


def draw_house(m, i, a=1.0, lit=0.0):
    x, z, k, wall, roof = HOUSES[i]
    X = house_X(i)
    m.draw(box_mesh((HW, HH, HD), 0.02), xform=X @ T((0, HH / 2, 0)), color=wall, metal=0.05, alpha=a)
    m.draw(roof_mesh(HW, HD, RH), xform=X @ T((0, HH, 0)), color=roof, metal=0.1, alpha=a)
    win = mix((0.25, 0.32, 0.42), (1.3, 0.95, 0.5), lit)
    for wx in (-0.35, 0.35):
        m.draw(box_mesh((0.32, 0.38, 0.02), 0.0), xform=X @ T((wx, 0.75, HD / 2 + 0.01)), color=tuple(win),
               glow=0.9 * lit, alpha=a)
    m.draw(box_mesh((0.3, 0.62, 0.02), 0.0), xform=X @ T((0.0, 0.31, HD / 2 + 0.01)), color=(0.38, 0.26, 0.18),
           alpha=a)


def draw_panel(m, X, a=1.0, glint=0.0):
    frame, cells, _ = panel_mesh()
    m.draw(frame, xform=X, color=C_FRAME, metal=0.7, alpha=a)
    m.draw(cells, xform=X, color=tuple(mix(C_PANEL, (0.6, 0.75, 1.2), glint)), metal=0.6, glow=0.3 * glint,
           alpha=a)


@lru_cache(maxsize=None)
def coin_mesh():
    return cylinder_mesh(0.16, 0.035, 28)


# =====================================================================  MÁY PHÁT + TUA BIN (trục quay theo x)
@lru_cache(maxsize=None)
def stator_mesh(R=0.95):
    ring = lathe(((R + 0.18, -0.25), (R + 0.18, 0.25), (R + 0.06, 0.25), (R + 0.06, -0.25), (R + 0.18, -0.25)), 48)
    return _moved(ring, (0, 0, 0))                     # trục y; xoay Rz(pi/2) để trục thành x


@lru_cache(maxsize=None)
def coil_mesh(R=0.95, n_coils=6):
    """Các cuộn đồng quấn quanh lõi hướng tâm, trong mặt yz (trục máy = x)."""
    parts = []
    for c in range(n_coils):
        th = c * 2 * math.pi / n_coils
        ey = np.array([0, math.cos(th), math.sin(th)])            # hướng tâm
        ex = np.array([1.0, 0, 0])
        ez = np.cross(ex, ey)
        pts = []
        turns, L = 5, 0.34
        for j in range(turns * 20 + 1):
            ph = j / 20 * 2 * math.pi
            r_along = (R - 0.05) - L * j / (turns * 20)
            pts.append(ey * r_along + ex * 0.16 * math.cos(ph) + ez * 0.13 * math.sin(ph))
        parts.append(tube_along(np.array(pts), 0.022, 6))
        parts.append(Mesh(*_core_box(ey, ez, R - 0.05 - L / 2, L)))
    return _merge(parts)


def _core_box(ey, ez, r_mid, L):
    b = box_mesh((0.2, L + 0.06, 0.16), 0.0)
    R = np.column_stack((np.array([1.0, 0, 0]), ey, ez)).astype(np.float32)   # cột = ảnh của trục x, y, z
    v = b.vertices @ R.T + (ey * r_mid).astype(np.float32)
    n = b.normals @ R.T
    return v.astype(np.float32), n.astype(np.float32), b.indices


@lru_cache(maxsize=None)
def magnet_halves(L=1.1):
    n = box_mesh((0.3, L / 2, 0.32), 0.04)
    return _moved(n, (0, L / 4, 0)), _moved(n, (0, -L / 4, 0))


def draw_generator(m, X, ang, a=1.0, glow_coil=0.0):
    """X: vị trí máy phát; ang: góc quay của rotor (quanh trục x)."""
    m.draw(stator_mesh(), xform=X @ Rz(math.pi / 2), color=(0.55, 0.58, 0.64), metal=0.6, alpha=0.55 * a)
    m.draw(coil_mesh(), xform=X, color=C_COPPER, metal=0.8, glow=0.15 + 0.5 * glow_coil, alpha=a)
    N, Sm = magnet_halves()
    m.draw(N, xform=X @ Rx(ang), color=(1.1, 0.25, 0.22), metal=0.3, alpha=a)
    m.draw(Sm, xform=X @ Rx(ang), color=(0.25, 0.45, 1.1), metal=0.3, alpha=a)


@lru_cache(maxsize=None)
def turbine_mesh(n=10, R=0.85):
    """Bánh tua bin: cánh xoắn quanh trục x."""
    parts = [_moved(cylinder_mesh(0.16, 0.5, 20), (0, 0, 0))]
    for i in range(n):
        th = i * 2 * math.pi / n
        b = box_mesh((0.36, R - 0.15, 0.05), 0.0)
        c, s = math.cos(th), math.sin(th)
        # cánh: dài theo hướng tâm, nghiêng 0.5 rad quanh trục hướng tâm
        ey = np.array([c, s, 0.0])
        ex = np.array([-s, c, 0.0])
        ez = np.array([0, 0, 1.0])
        tw = 0.5
        ex2 = ex * math.cos(tw) + ez * math.sin(tw)
        ez2 = np.cross(ex2, ey)
        Rm = np.column_stack((ex2, ey, ez2)).astype(np.float32)
        v = b.vertices @ Rm.T + (ey * (0.15 + (R - 0.15) / 2)).astype(np.float32)
        parts.append(Mesh(v.astype(np.float32), (b.normals @ Rm.T).astype(np.float32), b.indices))
    tur = _merge(parts)
    # tua bin dựng theo trục z; xoay Ry(pi/2) để trục thành x
    return tur


def draw_turbine(m, X, ang, col=(0.75, 0.78, 0.84), a=1.0):
    m.draw(turbine_mesh(), xform=X @ Rx(ang) @ Ry(math.pi / 2), color=col, metal=0.7, alpha=a)


@lru_cache(maxsize=None)
def blade3_mesh(L=1.6):
    parts = [sphere_mesh(0.14, 16)]
    for i in range(3):
        th = i * 2 * math.pi / 3
        prof = ((0.0, 0.0), (0.12, 0.25), (0.10, L * 0.6), (0.03, L))
        b = lathe(prof, 6)
        b = _moved(b, (0, 0, 0), (1.0, 1.0, 0.35))
        c, s = math.cos(th), math.sin(th)
        Rm = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]], np.float32)
        parts.append(Mesh((b.vertices @ Rm.T).astype(np.float32), (b.normals @ Rm.T).astype(np.float32), b.indices))
    return _merge(parts)


# =====================================================================  BIỂU TƯỢNG NHỎ TRÊN CỘT BIỂU ĐỒ
@lru_cache(maxsize=None)
def icon_coal():
    return _merge([_moved(box_mesh((0.5, 0.3, 0.4), 0.02), (0, 0.15, 0)),
                   _moved(cylinder_mesh(0.07, 0.55, 14), (0.14, 0.42, 0))])


@lru_cache(maxsize=None)
def icon_dam():
    prof = [(-0.3, 0.0), (0.3, 0.0), (0.12, 0.42), (-0.05, 0.42)]
    V = [(x, y, z) for z in (-0.25, 0.25) for x, y in prof]
    F = [(0, 1, 2), (0, 2, 3), (4, 6, 5), (4, 7, 6)]
    for i in range(4):
        j = (i + 1) % 4
        F += [(i, j, j + 4), (i, j + 4, i + 4)]
    return _outward(V, F)


@lru_cache(maxsize=None)
def icon_pylon():
    p = []
    for sx in (-1, 1):
        p.append(tube_along(np.array([(0.18 * sx, 0, 0), (0.03 * sx, 0.7, 0)]), 0.02, 6))
    p.append(_moved(box_mesh((0.5, 0.03, 0.03), 0.0), (0, 0.55, 0)))
    p.append(_moved(box_mesh((0.36, 0.03, 0.03), 0.0), (0, 0.35, 0)))
    return _merge(p)


@lru_cache(maxsize=None)
def atom_mesh():
    parts = [sphere_mesh(0.09, 14)]
    for k in range(3):
        th = k * math.pi / 3
        pts = [(0.32 * math.cos(t), 0.12 * math.sin(t), 0) for t in np.linspace(0, 2 * math.pi, 40)]
        Rm = np.array([[math.cos(th), -math.sin(th), 0], [math.sin(th), math.cos(th), 0], [0, 0, 1]])
        parts.append(tube_along(np.array(pts) @ Rm.T, 0.012, 6, closed=True))
    return _merge(parts)


# =====================================================================  NHIỆT KẾ
@lru_cache(maxsize=None)
def thermo_parts():
    glass = cylinder_mesh(0.09, 1.5, 24)
    bulb = sphere_mesh(0.16, 24)
    cap = sphere_mesh(0.09, 16)
    ticks = _merge([_moved(box_mesh((0.08, 0.012, 0.012), 0.0), (0.13, 0.2 + 0.12 * k, 0)) for k in range(11)])
    return dict(glass=_moved(glass, (0, 0.80, 0)), bulb=bulb, cap=_moved(cap, (0, 1.55, 0)), ticks=ticks)


def draw_thermo(m, X, level, col, a=1.0):
    P = thermo_parts()
    col = tuple(col)
    m.draw(P["bulb"], xform=X, color=col, glow=0.6, alpha=a)
    hh = 0.05 + 1.4 * min(1.0, max(0.0, level))
    m.draw(cylinder_mesh(0.05, 1.0, 16), xform=X @ T((0, 0.08 + hh / 2, 0)) @ S((1, hh, 1)), color=col, glow=0.6,
           alpha=a)
    m.draw(P["glass"], xform=X, color=(0.85, 0.9, 1.0), metal=0.8, alpha=0.25 * a)
    m.draw(P["cap"], xform=X, color=(0.85, 0.9, 1.0), metal=0.8, alpha=0.25 * a)
    m.draw(P["ticks"], xform=X, color=(0.85, 0.87, 0.92), metal=0.4, alpha=a)


# =====================================================================  CỤC NÓNG ĐIỀU HOÀ
@lru_cache(maxsize=None)
def ac_body():
    return box_mesh((1.0, 0.7, 0.4), 0.04)


@lru_cache(maxsize=None)
def fan_mesh(n=5):
    parts = [cylinder_mesh(0.05, 0.06, 12)]
    for i in range(n):
        th = i * 2 * math.pi / n
        b = box_mesh((0.1, 0.22, 0.02), 0.0)
        c, s = math.cos(th), math.sin(th)
        Rm = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]], np.float32)
        parts.append(Mesh((b.vertices @ Rm.T + np.array([-s, c, 0], np.float32) * 0.13).astype(np.float32),
                          (b.normals @ Rm.T).astype(np.float32), b.indices))
    return _merge(parts)


def draw_ac(m, X, ang, a=1.0):
    m.draw(ac_body(), xform=X, color=(0.88, 0.89, 0.9), metal=0.3, alpha=a)
    m.draw(cylinder_mesh(0.27, 0.02, 32), xform=X @ T((0.18, 0, 0.2)) @ Rx(math.pi / 2), color=(0.2, 0.22, 0.26),
           alpha=a)
    m.draw(fan_mesh(), xform=X @ T((0.18, 0, 0.22)) @ Rz(ang), color=(0.75, 0.78, 0.82), metal=0.5, alpha=a)


# =====================================================================  HỒ THUỶ ĐIỆN
RES_W, RES_D = 7.0, 9.0


def valley_h(x, z):
    """Lòng hồ hình chữ V mở về phía sau (z âm), đập ở z = 0."""
    return 0.28 * abs(x) ** 1.35 + 0.25 * smooth((abs(x) - 1.0) / 2.5) + 0.06 * math.sin(2.3 * x + 1.7 * z)


@lru_cache(maxsize=None)
def valley_mesh():
    nx, nz = 70, 80
    xs = np.linspace(-RES_W / 2, RES_W / 2, nx)
    zs = np.linspace(-RES_D, 0.0, nz)
    V = [(x, valley_h(x, z), z) for z in zs for x in xs]
    F = []
    for j in range(nz - 1):
        for i in range(nx - 1):
            a = j * nx + i
            F.append((a, a + nx, a + 1))
            F.append((a + 1, a + nx, a + nx + 1))
    return _from_faces(V, F)


@lru_cache(maxsize=None)
def stripes_mesh():
    """Vệt nước cũ trên vách: các dải sáng ở vài mức cao."""
    parts = []
    for lv in (1.25, 1.45, 1.6):
        for sgn in (-1, 1):
            xs = []
            for z in np.linspace(-RES_D + 0.2, -0.1, 30):
                lo, hi = 0.0, RES_W / 2
                for _ in range(30):
                    mid = (lo + hi) / 2
                    if valley_h(sgn * mid, z) < lv:
                        lo = mid
                    else:
                        hi = mid
                xs.append((sgn * lo, lv + 0.01, z))
            parts.append(tube_along(np.array(xs), 0.012, 5))
    return _merge(parts)


@lru_cache(maxsize=None)
def dam_mesh():
    prof = [(-0.25, 0.0), (0.45, 0.0), (0.1, 1.75), (-0.25, 1.75)]
    V = [(x, y, z) for x in (-RES_W / 2, RES_W / 2) for z, y in prof]
    F = [(0, 1, 2), (0, 2, 3), (4, 6, 5), (4, 7, 6)]
    for i in range(4):
        j = (i + 1) % 4
        F += [(i, j, j + 4), (i, j + 4, i + 4)]
    return _outward(V, F)


# =====================================================================  PHỐ ĐÊM (cắt điện luân phiên)
@lru_cache(maxsize=None)
def town():
    """Danh sách nhà: (x, z, w, h)."""
    out = []
    for i in range(30):
        x = (hsh(i, 61) - 0.5) * 6.0
        z = -hsh(i, 62) * 3.0
        w = 0.35 + 0.3 * hsh(i, 63)
        h = 0.5 + 1.4 * hsh(i, 64) ** 1.5
        out.append((x, z, w, h))
    return tuple(out)


@lru_cache(maxsize=None)
def town_mesh():
    return _merge([_moved(box_mesh((w, h, w), 0.03), (x, h / 2, z)) for x, z, w, h in town()])


@lru_cache(maxsize=None)
def town_windows(group, ngroups=3):
    pts = []
    for i, (x, z, w, h) in enumerate(town()):
        g = min(ngroups - 1, int((x + 3.0) / 6.0 * ngroups))
        if g != group:
            continue
        for k in range(int(h / 0.26)):
            if hsh(i * 7 + k, 65) > 0.4:
                pts.append((x + (hsh(i + k, 66) - 0.5) * w * 0.6, 0.2 + 0.26 * k, z + w / 2 + 0.01))
    if not pts:
        return None
    return _merge([_moved(box_mesh((0.07, 0.09, 0.01), 0.0), q) for q in pts])


@lru_cache(maxsize=None)
def stars_mesh():
    return _merge([_moved(sphere_mesh(1.0, 8), (-7 + 14 * hsh(i, 21), 2.5 + 6 * hsh(i, 22), -6.35),
                          0.025 + 0.025 * hsh(i, 23)) for i in range(70)])


# =====================================================================  PIN LƯU TRỮ, CỘT ĐIỆN
@lru_cache(maxsize=None)
def battery_shell():
    return box_mesh((0.55, 1.0, 0.35), 0.05)


def draw_battery(m, X, level, a=1.0, glow=0.0):
    m.draw(battery_shell(), xform=X @ T((0, 0.5, 0)), color=(0.85, 0.87, 0.9), metal=0.4, alpha=0.35 * a)
    hh = 0.04 + 0.86 * min(1.0, max(0.0, level))
    m.draw(box_mesh((0.43, 1.0, 0.25), 0.02), xform=X @ T((0, 0.06 + hh / 2, 0)) @ S((1, hh, 1)),
           color=tuple(mix((0.4, 1.0, 0.5), (0.55, 1.25, 0.6), glow)), glow=0.4 + 0.5 * glow, alpha=a)
    m.draw(box_mesh((0.16, 0.06, 0.12), 0.0), xform=X @ T((0, 1.03, 0)), color=(0.5, 0.52, 0.56), alpha=a)


@lru_cache(maxsize=None)
def pylon_mesh(h=2.6):
    p = []
    for sx in (-1, 1):
        for sz in (-1, 1):
            p.append(tube_along(np.array([(0.35 * sx, 0, 0.35 * sz), (0.06 * sx, h, 0.06 * sz)]), 0.03, 6))
    for y, w in ((h * 0.72, 1.3), (h * 0.9, 0.9)):
        p.append(_moved(box_mesh((w, 0.05, 0.05), 0.0), (0, y, 0)))
    return _merge(p)
