"""Hạt nhân 3D dựng từ từng nucleon (khối cầu chiếu sáng trên GPU) + đạo cụ 3D + số liệu vật lý.

Hạt nhân xếp chặt kiểu lập phương tâm mặt (FCC), proton/neutron rải ngẫu nhiên (cố định theo seed)
-> hình dạng tự nhiên, không đối xứng máy móc. Mọi cấu hình tính sẵn MỘT lần (cache).
"""

import math
from functools import lru_cache

import numpy as np

from core.design_tokens import C_ENERGY, C_NEUTRON, C_PROTON
from core.khong_gian import box, cylinder

R_N = 0.5          # bán kính một nucleon (đơn vị cảnh)

# (A, Z)
NUC = {
    "p": (1, 1), "n": (1, 0), "H-2": (2, 1), "H-3": (3, 1), "He-4": (4, 2), "Li-6": (6, 3),
    "C-12": (12, 6), "O-16": (16, 8), "Fe-56": (56, 26), "Kr-92": (92, 36), "Ba-141": (141, 56),
    "U-235": (235, 92), "C-12": (12, 6), "C-14": (14, 6), "N-14": (14, 7),
}

# =====================================================================  số liệu đã kiểm chứng
M_P, M_N = 1.007276, 1.008665          # u
M_HE4 = 4.001506                       # u (hạt nhân, đã trừ 2 electron)
U_MEV = 931.494                        # MeV / u
DM_HE4 = 2 * M_P + 2 * M_N - M_HE4     # ≈ 0.03038 u
W_HE4 = DM_HE4 * U_MEV                 # ≈ 28.3 MeV
# năng lượng liên kết riêng (MeV/nucleon) — giá trị thực nghiệm cho hạt nhân nhẹ
BA_LIGHT = [
    (2, 1.112, "H-2"), (3, 2.827, "H-3"), (4, 7.074, "He-4"), (6, 5.332, "Li-6"), (7, 5.606, None),
    (9, 6.463, None), (10, 6.475, None), (11, 6.928, None), (12, 7.680, "C-12"), (14, 7.476, None),
    (16, 7.976, "O-16"), (19, 7.779, None), (20, 8.032, None),
]
BA_KEY = {"H-2": 1.112, "H-3": 2.827, "He-4": 7.074, "C-12": 7.680, "O-16": 7.976, "Fe-56": 8.790,
          "Kr-92": 8.512, "Ba-141": 8.326, "U-235": 7.591}


def semf(A):
    """Công thức bán thực nghiệm (Weizsäcker), Z theo thung lũng bền — chỉ để vẽ phần A > 20."""
    Z = A / (1.98 + 0.0155 * A ** (2 / 3))
    B = 15.8 * A - 18.3 * A ** (2 / 3) - 0.714 * Z * (Z - 1) / A ** (1 / 3) - 23.2 * (A - 2 * Z) ** 2 / A
    return B / A


@lru_cache(maxsize=1)
def curve_points():
    pts = [(A, b) for A, b, _ in BA_LIGHT]
    for A in list(range(22, 60, 2)) + list(range(60, 241, 5)):
        pts.append((A, semf(A)))
    return pts


# =====================================================================  cấu hình hạt nhân
@lru_cache(maxsize=32)
def cluster(name):
    """Trả về (P: A×3 vị trí, is_p: A bool). Khoảng cách tâm hai nucleon kề nhau = 1.0 (chạm nhau)."""
    A, Z = NUC[name]
    rng = np.random.default_rng(sum(map(ord, name)) * 7 + 3)
    if A == 1:
        P = np.zeros((1, 3))
    elif A == 2:
        P = np.array([[-0.5, 0, 0], [0.5, 0, 0]], float)
    elif A == 3:
        P = np.array([[0, 0.577, 0], [-0.5, -0.289, 0], [0.5, -0.289, 0]], float)
    elif A == 4:
        P = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]], float) * (1 / (2 * math.sqrt(2)))
    else:
        n = int(math.ceil((A * 3) ** (1 / 3))) + 3
        g = np.arange(-n, n + 1)
        I, J, K = np.meshgrid(g, g, g, indexing="ij")
        L = np.stack([I.ravel(), J.ravel(), K.ravel()], 1)
        L = L[(L.sum(1) % 2) == 0] / math.sqrt(2)          # FCC, láng giềng gần nhất cách 1.0
        c = rng.uniform(-0.25, 0.25, 3)
        d = np.linalg.norm((L - c) * np.array([1.0, 0.94, 1.03]), axis=1) + rng.uniform(0, 0.08, len(L))
        P = L[np.argsort(d)[:A]]
        P = P - P.mean(0)
        P = P + rng.normal(0, 0.035, P.shape)
    is_p = np.zeros(A, bool)
    is_p[rng.permutation(A)[:Z]] = True
    shade = rng.uniform(0.94, 1.06, A)
    return P, is_p, shade


def nuc_radius(name):
    P = cluster(name)[0]
    return float(np.linalg.norm(P, axis=1).max()) + R_N


def rot_matrix(yaw, pitch=0.0):
    cy, sy, cp, sp = math.cos(yaw), math.sin(yaw), math.cos(pitch), math.sin(pitch)
    Ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    Rx = np.array([[1, 0, 0], [0, cp, -sp], [0, sp, cp]])
    return Rx @ Ry


def nucleon(s3, p, proton, scale=1.0, a=1.0, shade=1.0, bias=0.0):
    col = np.array(C_PROTON if proton else C_NEUTRON) * shade
    s3.sphere(p, R_N * 1.04 * scale, tuple(col), a, bias=bias)


def nucleus(s3, add, name, c, scale=1.0, a=1.0, yaw=0.0, pitch=0.3, explode=0.0, glow=0.25, bias=0.0):
    """Hạt nhân `name` đặt tại c. explode > 0: các nucleon bay toả ra (tách hạt nhân)."""
    if a <= 0:
        return
    P, is_p, shade = cluster(name)
    c = np.asarray(c, float)
    Q = P @ rot_matrix(yaw, pitch).T
    if explode > 0:
        r = np.linalg.norm(Q, axis=1, keepdims=True)
        dirs = np.where(r > 1e-6, Q / np.maximum(r, 1e-6), np.array([[0.0, 1.0, 0.0]]))
        dirs = dirs * np.array([1.0, 1.0, 0.35])          # toả chủ yếu trong mặt phẳng hình, không lao vào máy quay
        Q = Q + dirs * explode * (1.0 + 0.3 * shade[:, None])
    keep = np.ones(len(P), bool)
    if len(P) > 30 and explode < 0.3:       # nucleon nằm sâu bên trong bị che -> bỏ (đỡ việc cho CPU)
        r = np.linalg.norm(P, axis=1)
        keep = r > r.max() - 1.35
    for i in np.nonzero(keep)[0]:
        nucleon(s3, c + Q[i] * scale, is_p[i], scale, a, shade[i], bias)
    if glow > 0:
        R = nuc_radius(name) * scale
        s3.glow(add, c, R * 4.0, np.array([0.55, 0.50, 0.65]) * glow * a)


def nucleons_at(name, c, scale=1.0, yaw=0.0, pitch=0.3):
    """Vị trí 3D từng nucleon của hạt nhân (để hoạt hình tách/ghép)."""
    P, is_p, shade = cluster(name)
    return np.asarray(c, float) + (P @ rot_matrix(yaw, pitch).T) * scale, is_p, shade


# =====================================================================  hiệu ứng năng lượng
_k = np.arange(90) + 0.5
_phi = np.arccos(1 - 2 * _k / 90)
_th = math.pi * (1 + 5 ** 0.5) * _k
SPH_DIRS = np.stack([np.cos(_th) * np.sin(_phi), np.cos(_phi), np.sin(_th) * np.sin(_phi)], 1)


def burst(s3, add, c, t, size=1.0, color=C_ENERGY, a=1.0):
    """Năng lượng toả ra: lớp vỏ hạt sáng nở rộng, t: 0 -> 1."""
    if t <= 0 or t >= 1 or a <= 0:
        return
    c = np.asarray(c, float)
    r = size * (0.6 + 7.5 * (1 - (1 - t) ** 2.2))
    f = (1 - t) ** 1.4 * a
    col = np.asarray(color)
    for d in SPH_DIRS:
        s3.glow(add, c + d * r, 0.35 * size, col * 0.9 * f, min_px=3)
    s3.glow(add, c, size * (2.5 + 6 * t), col * 1.4 * f * (1 - t))


def inflow(s3, add, c, t, size=1.0, color=(0.55, 0.80, 1.25), a=1.0, n=60):
    """Năng lượng bơm VÀO (ngược với burst): các hạt sáng hội tụ về tâm, t tăng liên tục."""
    c = np.asarray(c, float)
    for i, d in enumerate(SPH_DIRS[:n]):
        ph = (t * 0.9 + i * 0.6180339) % 1.0
        r = size * (7.0 * (1 - ph) + 0.8)
        s3.glow(add, c + d * r, 0.28 * size, np.asarray(color) * 0.8 * a * math.sin(math.pi * ph), min_px=3)


# =====================================================================  đạo cụ
def scale_digital():
    """Cân điện tử: mặt cân tròn + thân + màn hình (toạ độ: mặt cân ở y = 0)."""
    return dict(
        plate=cylinder((0, 0, 0), (0, 1, 0), 2.6, -0.18, 0.0, 48),
        neck=cylinder((0, 0, 0), (0, 1, 0), 0.5, -0.9, -0.18, 20, caps=False),
        body=box((0, -1.25, 0.5), (6.2, 0.7, 5.2)),
        display=box((0, -1.05, 3.12), (2.6, 0.34, 0.05)),
    )


SCALE_D = scale_digital()


def balance_parts():
    return dict(
        base=cylinder((0, 0, 0), (0, 1, 0), 1.6, 0.0, 0.25, 40),
        post=cylinder((0, 0, 0), (0, 1, 0), 0.14, 0.25, 5.0, 16),
        knob=cylinder((0, 0, 0), (0, 1, 0), 0.26, 4.95, 5.25, 16),
    )


BAL = balance_parts()
