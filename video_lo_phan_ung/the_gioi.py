"""Đạo cụ 3D riêng của video lò phản ứng nước áp lực (PWR).

Nhà máy là MÔ HÌNH CẮT LỚP ĐƠN GIẢN HOÁ, nằm dọc trục x (trái -> phải):
  nhà lò (bình lò + bộ sinh hơi) | nhà tua bin (tua bin + máy phát, bình ngưng bên dưới) | tháp giải nhiệt.
Bảng màu cố định cả video: cam = vòng sơ cấp, xanh dương = vòng thứ cấp, xanh ngọc = vòng làm mát, vàng = điện.

Lưới (mesh) tính một lần (lru_cache), mỗi khung chỉ gửi ma trận + màu cho GPU (core.luoi_3d.Mesh3D).
Dòng chảy = các chấm sáng chạy dọc đường ống (Scene3.glow, lớp cộng sáng).
"""

import math
from functools import lru_cache

import numpy as np

from thu_vien_3d.hinh_hoc import box_mesh, cylinder_mesh, lathe, sphere_mesh, tube_along

# ---------------------------------------------------------------- màu (0..1; >1 = phát sáng)
C_PRIMARY = np.array([1.00, 0.45, 0.16])
C_SECOND = np.array([0.30, 0.55, 1.00])
C_STEAM = np.array([0.85, 0.92, 1.05])
C_COOL = np.array([0.20, 0.85, 0.80])
C_ELEC = np.array([1.25, 1.05, 0.35])
C_CORE = np.array([1.35, 0.55, 0.20])
C_STEEL = (0.62, 0.66, 0.72)
C_CONCRETE = (0.70, 0.71, 0.74)
C_DARK = (0.16, 0.18, 0.22)
C_GROUND = (0.10, 0.12, 0.16)
C_GEN = (0.30, 0.62, 0.48)

VESSEL = np.array([-4.2, 1.3, 0.0])
SG = np.array([-2.75, 1.7, 0.0])
TURB = np.array([0.55, 1.75, 0.0])
GEN = np.array([2.65, 1.75, 0.0])
COND = np.array([0.55, 0.45, 0.0])
TOWER = np.array([5.6, 0.0, 0.0])


# =====================================================================  ma trận biến đổi 4×4
def T(v):
    m = np.eye(4, dtype=np.float32)
    m[:3, 3] = v
    return m


def S(k):
    k = np.broadcast_to(np.asarray(k, np.float32), (3,))
    return np.diag([k[0], k[1], k[2], 1.0]).astype(np.float32)


def Rx(t):
    c, s = math.cos(t), math.sin(t)
    m = np.eye(4, dtype=np.float32)
    m[1:3, 1:3] = ((c, -s), (s, c))
    return m


def Ry(t):
    c, s = math.cos(t), math.sin(t)
    m = np.eye(4, dtype=np.float32)
    m[0, 0], m[0, 2], m[2, 0], m[2, 2] = c, s, -s, c
    return m


def Rz(t):
    c, s = math.cos(t), math.sin(t)
    m = np.eye(4, dtype=np.float32)
    m[:2, :2] = ((c, -s), (s, c))
    return m


X_AXIS = Rz(-math.pi / 2)          # đưa vật dựng theo trục y nằm theo trục x


# =====================================================================  đường ống (đường đi của dòng chảy)
def _path(*pts):
    return np.array(pts, float)


# vòng sơ cấp: bình lò -> nhánh nóng -> lên ống chữ U trong bộ sinh hơi -> xuống -> bơm -> bình lò
P_PRIMARY = _path((-4.2, 1.9, 0.0), (-3.55, 1.9, 0.0), (-3.25, 1.9, 0.0), (-3.25, 0.55, 0.0), (-2.95, 0.55, 0.0),
                  (-2.95, 2.55, 0.0), (-2.55, 2.55, 0.0), (-2.55, 0.55, 0.0), (-2.2, 0.55, 0.0), (-2.2, 0.25, 0.35),
                  (-3.6, 0.25, 0.35), (-3.6, 0.9, 0.0), (-4.2, 0.9, 0.0))
# vòng thứ cấp: đỉnh bộ sinh hơi -> ống hơi -> tua bin -> bình ngưng -> nước cấp -> bộ sinh hơi
P_SECOND = _path((-2.75, 3.35, 0.0), (-2.75, 3.9, 0.0), (-0.75, 3.9, 0.0), (-0.75, 1.75, 0.0), (-0.45, 1.75, 0.0),
                 (1.6, 1.75, 0.0), (1.6, 0.85, 0.0), (0.55, 0.45, 0.0), (-0.5, 0.25, 0.0), (-1.9, 0.25, 0.0),
                 (-1.9, 1.3, 0.0), (-2.3, 1.3, 0.0), (-2.75, 2.2, 0.0), (-2.75, 3.35, 0.0))
# vòng làm mát: bình ngưng -> tháp giải nhiệt -> bình ngưng
P_COOL = _path((1.4, 0.35, 0.45), (4.9, 0.35, 0.45), (4.9, 1.6, 0.45), (5.6, 1.6, 0.0), (5.6, 0.25, -0.2),
               (4.6, 0.2, -0.45), (1.4, 0.2, -0.45))
# đoạn ống vẽ ra (phần nằm ngoài các thiết bị)
TUBES = {
    "primary": [P_PRIMARY[0:5], P_PRIMARY[7:13]],
    "second": [P_SECOND[0:5], P_SECOND[7:12]],
    "cool": [P_COOL[0:3], P_COOL[4:7]],
}
LOOP_COLORS = {"primary": C_PRIMARY, "second": C_SECOND, "cool": C_COOL}


@lru_cache(maxsize=8)
def _arc(key):
    P = {"primary": P_PRIMARY, "second": P_SECOND, "cool": P_COOL}[key]
    d = np.r_[0.0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    return P, d


def along(key, s):
    """Điểm trên vòng `key` ở tỉ lệ quãng đường s (0..1, lặp vòng)."""
    P, d = _arc(key)
    t = (np.asarray(s) % 1.0) * d[-1]
    return np.stack([np.interp(t, d, P[:, i]) for i in range(3)], -1)


def flow(s3, add, key, u, a=1.0, n=34, speed=0.06, size=0.18, color=None):
    """Chấm sáng chạy dọc vòng `key` (dòng nước/hơi)."""
    if a <= 0:
        return
    col = LOOP_COLORS[key] if color is None else np.asarray(color)
    pts = along(key, np.arange(n) / n + u * speed)
    for p in pts:
        s3.glow(add, p, size, col * 0.75 * a, min_px=5)


@lru_cache(maxsize=8)
def tube_mesh(key, r=0.075):
    from thu_vien_3d.hinh_hoc import _merge
    return _merge([tube_along(seg_, r, 12) for seg_ in TUBES[key]])


# =====================================================================  các khối nhà máy
@lru_cache(maxsize=1)
def dome_mesh():
    prof = [(1.95, 0.0), (1.95, 2.4)] + [(1.95 * math.cos(t), 2.4 + 1.95 * math.sin(t))
                                          for t in np.linspace(0.12, math.pi / 2 - 0.02, 10)]
    return lathe(tuple(prof), 48)


@lru_cache(maxsize=1)
def tower_mesh():
    ys = np.linspace(0, 3.4, 14)
    rs = 0.62 + 0.55 * ((ys - 2.3) / 2.3) ** 2
    return lathe(tuple(zip(rs, ys)), 40)


@lru_cache(maxsize=1)
def turbine_mesh():
    """Rôto tua bin: trục + 7 tầng cánh, mỗi tầng = đĩa + vòng cánh mỏng ở mép; tầng lớn dần theo hướng hơi
    đi (dựng theo trục y, khi vẽ xoay về trục x)."""
    from thu_vien_3d.hinh_hoc import Mesh, _merge
    parts = [cylinder_mesh(0.12, 2.7, 20)]
    for i, y in enumerate(np.linspace(-1.0, 1.0, 7)):
        R = 0.36 + 0.075 * i
        parts.append(_shift_mesh(cylinder_mesh(R * 0.62, 0.07, 28), (0, y, 0)))
        L = R * 0.42
        blade = box_mesh((L, 0.045, 0.16))
        for k in range(22):
            ang = 2 * math.pi * k / 22
            c, s = math.cos(ang), math.sin(ang)
            tw = 0.55                                         # góc xoắn cánh
            Mt = np.array([[1, 0, 0], [0, math.cos(tw), -math.sin(tw)], [0, math.sin(tw), math.cos(tw)]])
            M = np.array([[c, 0, -s], [0, 1, 0], [s, 0, c]])
            v = blade.vertices @ Mt.T
            v[:, 0] += R * 0.62 + L / 2 - 0.02
            v = v @ M.T
            v[:, 1] += y
            parts.append(Mesh(v, (blade.normals @ Mt.T) @ M.T, blade.indices))
    return _merge(parts)


def _shift_mesh(mesh, d):
    from thu_vien_3d.hinh_hoc import Mesh
    return Mesh(mesh.vertices + np.asarray(d, np.float32), mesh.normals, mesh.indices)


@lru_cache(maxsize=1)
def rotor_poles():
    """Rôto máy phát 4 cực: lõi trụ + 4 má cực (N, S, N, S)."""
    return box_mesh((0.30, 1.05, 0.22), 0.03)


def plant(m, s3, add, u, cut=0.0, focus=None, flows=("primary", "second", "cool"), flow_a=1.0, spin=None,
          core_glow=1.0, dim=0.0, bulb=0.0, plume=1.0, shell=1.0, dome=1.0):
    """Toàn bộ nhà máy.
    cut: 0 = nhìn từ ngoài (vỏ đặc), 1 = cắt lớp (vỏ trong suốt).  focus: tên vòng được làm nổi, vòng khác mờ.
    dim: làm mờ thiết bị (0..1) để nổi bật dòng chảy.  spin: góc quay trục tua bin (rad)."""
    k_eq = 1.0 - 0.55 * dim
    # nền + vỏ
    m.draw(box_mesh((17.0, 0.2, 7.0)), xform=T((0.5, -0.1, 0.0)), color=C_GROUND)
    shell_a = (1.0 - 0.82 * cut) * shell
    if shell_a > 0.02:
        if dome > 0.01:
            m.draw(dome_mesh(), xform=T((-3.55, 0.0, 0.0)), color=C_CONCRETE, alpha=min(1.0, shell_a) * dome,
                   metal=0.1)
        m.draw(box_mesh((5.0, 3.0, 2.6), 0.05), xform=T((1.4, 1.5, 0.0)), color=(0.55, 0.58, 0.62),
               alpha=min(1.0, shell_a), metal=0.1)
    m.draw(tower_mesh(), xform=T(TOWER), color=C_CONCRETE, alpha=0.999 if cut < 0.5 else 0.9)
    if cut > 0.05 or shell < 1:
        # bình lò + lõi
        m.draw(cylinder_mesh(0.55, 2.1, 32), xform=T(VESSEL), color=np.array(C_STEEL) * k_eq, metal=0.6)
        m.draw(sphere_mesh(0.55, 32), xform=T(VESSEL + (0, 1.05, 0)) @ S((1, 0.45, 1)), color=np.array(C_STEEL) * k_eq,
               metal=0.6)
        s3.glow(add, VESSEL, 1.4, C_CORE * 0.45 * core_glow)
        # bộ sinh hơi (vỏ trong mờ để thấy ống chữ U)
        m.draw(cylinder_mesh(0.42, 2.4, 32), xform=T(SG), color=(0.70, 0.74, 0.80), alpha=0.35, metal=0.3)
        m.draw(cylinder_mesh(0.55, 0.9, 32), xform=T(SG + (0, 1.45, 0)), color=np.array(C_STEEL) * k_eq, metal=0.5)
        # tua bin + máy phát + bình ngưng
        ang = 0.0 if spin is None else spin
        m.draw(turbine_mesh(), xform=T(TURB) @ X_AXIS @ Ry(ang), color=np.array((0.80, 0.82, 0.86)) * k_eq,
               metal=0.7)
        m.draw(cylinder_mesh(0.58, 1.25, 32), xform=T(GEN) @ X_AXIS, color=np.array(C_GEN) * k_eq, metal=0.4)
        m.draw(box_mesh((2.1, 0.75, 1.3), 0.05), xform=T(COND), color=np.array((0.36, 0.52, 0.56)) * k_eq,
               metal=0.3)
        # ống
        for key in ("primary", "second", "cool"):
            a = 1.0 if focus is None or focus == key else 0.25
            m.draw(tube_mesh(key), color=LOOP_COLORS[key] * (0.55 + 0.25 * (focus == key)), alpha=a if a < 1 else 1.0,
                   glow=0.15 if focus == key else 0.0)
    # dòng chảy
    for key in flows:
        a = flow_a * (1.0 if focus is None or focus == key else 0.15)
        flow(s3, add, key, u, a, speed={"primary": 0.09, "second": 0.06, "cool": 0.05}[key])
    # hơi nước bốc lên khỏi tháp
    if plume > 0:
        for i in range(18):
            ph = (i / 18 + u * 0.05) % 1.0
            p = TOWER + np.array([0.25 * math.sin(i * 1.7) + 0.9 * ph, 3.5 + 2.4 * ph, 0.3 * math.cos(i)])
            s3.glow(add, p, 0.9 + 1.8 * ph, np.array([0.55, 0.58, 0.64]) * 0.30 * (1 - ph) * plume)
    if bulb > 0:
        p = GEN + np.array([1.35, 0.9, 0.0])
        s3.glow(add, p, 1.0 + 0.6 * bulb, C_ELEC * 0.9 * bulb)
