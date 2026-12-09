"""Đạo cụ riêng của video "Nổ bình gas".

Chép theo mẫu video_tia_x_gamma/the_gioi.py (không import chéo): ma trận T/S/R*, scene/flush/on_screen/chip_at.
Mới: phân tử bi – que (etanol, iso-octan, ankan mạch thẳng, nước, O2, CO2, CO) tự thêm H theo hình tứ diện;
bản đồ điện thế (vỏ cầu trong mờ theo điện tích); bình xăng cắt đôi có chất lỏng tính bằng cắt đa giác
(nước luôn nằm ngang theo trọng lực khi bình nghiêng); ống nghiệm hai lớp; văn bản quy định TƯỢNG TRƯNG
(không tên cơ quan, không quốc huy, không số hiệu thật); xi-lanh động cơ; xe tay ga đơn giản hoá.

Màu cố định: xăng vàng hổ phách, etanol xanh lục nhạt, nước xanh dương, O đỏ, C xám đen, H trắng, gỉ nâu cam.
Trục: x phải, y lên, z về phía máy quay. Phân tử tính bằng Å rồi thu phóng bằng xform.
"""

import math
from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from core.engine import RS, W, _font, size_of
from core.khong_gian import Scene3
from core.luoi_3d import Mesh3D
from core.the_chu import BV_BLACK, BV_LIGHT, BV_XBOLD, INTER, chip, pop_in
from thu_vien_3d.hinh_hoc import Mesh, _from_faces, _merge, box_mesh, cylinder_mesh, lathe, sphere_mesh, tube_along

# ---------------------------------------------------------------- màu (0..1, >1 phát sáng)
C_FUEL = np.array([1.00, 0.66, 0.16])
C_ETH = np.array([0.45, 1.00, 0.55])
C_WATER = np.array([0.22, 0.55, 1.15])
C_RUST = (0.62, 0.30, 0.12)
ELEM = {"C": ((0.20, 0.21, 0.24), 0.36), "H": ((0.92, 0.93, 0.96), 0.24), "O": ((1.05, 0.20, 0.18), 0.34)}
# màu chữ (0..255)
T_FUEL, T_ETH, T_WATER = (170, 105, 0), (20, 130, 60), (20, 90, 200)
T_O, T_INK, T_RUST, T_GOOD = (200, 40, 40), (60, 60, 70), (165, 75, 20), (24, 132, 74)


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


def align_y(d):
    """Ma trận quay đưa trục y về hướng d."""
    d = np.asarray(d, float)
    d = d / np.linalg.norm(d)
    ref = np.array([1.0, 0, 0]) if abs(d[0]) < 0.9 else np.array([0, 0, 1.0])
    x = np.cross(d, ref)
    x /= np.linalg.norm(x)
    z = np.cross(x, d)
    m = np.eye(4, dtype=np.float32)
    m[:3, 0], m[:3, 1], m[:3, 2] = x, d, z
    return m


def hsh(i, k=0):
    """Số giả ngẫu nhiên cố định 0..1 (hàm thuần)."""
    v = math.sin(i * 12.9898 + k * 78.233) * 43758.5453
    return v - math.floor(v)


def seg(u, a, b):
    return min(1.0, max(0.0, (u - a) / (b - a)))


def smooth(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


# ---------------------------------------------------------------- cảnh / nhãn
def scene(cam, fog0=10, fog1=60):
    return Mesh3D(cam, fog0, fog1), Scene3(cam, fog0, fog1)


def flush(img, m, s3):
    m.flush(img)
    s3.flush(img)


def on_screen(cam, p, m=60):
    x, y, z = cam.p(p)
    return (x, y) if z > 0 and m < x < W - m and 240 < y < 1650 else None


def chip_at(img, cam, p, text, u, t0, t1=None, dx=0, dy=-90, fg=(176, 22, 30), size=40, angle=0.0, font=None,
            ymin=400, ymax=1460, a=1.0):
    """Chip bám điểm 3D, kẹp trong khung theo size_of (mép thẻ cách viền >= 40 px)."""
    q = on_screen(cam, p, m=-200)
    if q:
        im = chip(text, size, fg=fg, angle=angle, font=font)
        w, h = size_of(im)
        hw = w / 2 - 25
        x = min(max(q[0] + dx, hw + 40), W - hw - 40)
        y = min(max(q[1] + dy, ymin), ymax)
        pop_in(img, im, x, y, u, t0, t1, a=a)


# =====================================================================  PHÂN TỬ
_ZZ = math.radians(35.26)          # nửa góc zig-zag: 180 - 2·35.26 = 109.5° (góc tứ diện)


def _zig(i):
    return np.array([math.cos(_ZZ), math.sin(_ZZ) * (1 if i % 2 == 0 else -1), 0.0])


def _tetra_rest(D):
    """Các hướng tứ diện còn trống quanh một nguyên tử đã có các hướng liên kết D (đơn vị)."""
    k = len(D)
    if k == 1:
        a = D[0]
        p = np.cross(a, [0, 0, 1.0])
        if np.linalg.norm(p) < 1e-6:
            p = np.cross(a, [0, 1.0, 0])
        p /= np.linalg.norm(p)
        q = np.cross(a, p)
        return [-a / 3 + math.sqrt(8 / 9) * (p * math.cos(f) + q * math.sin(f))
                for f in (0, 2 * math.pi / 3, 4 * math.pi / 3)]
    if k == 2:
        b = -(D[0] + D[1])
        b /= np.linalg.norm(b)
        c = np.cross(D[0], D[1])
        c /= np.linalg.norm(c)
        ang = math.radians(54.75)
        return [b * math.cos(ang) + c * math.sin(ang), b * math.cos(ang) - c * math.sin(ang)]
    if k == 3:
        v = -(D[0] + D[1] + D[2])
        return [v / np.linalg.norm(v)]
    return []


def _add_h(heavy, bonds):
    """heavy: [(nguyên tố, vị trí)], bonds: [(i, j)] → thêm H đủ hoá trị (C 4, O 2)."""
    atoms = [(e, np.asarray(p, float)) for e, p in heavy]
    bl = list(bonds)
    for i, (e, p) in enumerate(list(atoms)):
        val = {"C": 4, "O": 2}.get(e, 0)
        nb = [j for a, b in bonds for j in ((b,) if a == i else (a,) if b == i else ())]
        D = [(atoms[j][1] - p) / np.linalg.norm(atoms[j][1] - p) for j in nb]
        need = val - len(nb)
        if need <= 0:
            continue
        dirs = _tetra_rest(D)[:need]
        L = 1.09 if e == "C" else 0.96
        for d in dirs:
            atoms.append(("H", p + L * d))
            bl.append((i, len(atoms) - 1))
    return atoms, bl


def _chain(n, L=1.53):
    pts = [np.zeros(3)]
    for i in range(n - 1):
        pts.append(pts[-1] + L * _zig(i))
    return pts


@lru_cache(maxsize=None)
def molecule(name):
    """Trả (atoms [(e, pos)], bonds [(i, j, bậc)]) đã căn tâm."""
    if name == "ethanol":
        c1 = np.zeros(3)
        c2 = c1 + 1.53 * _zig(0)
        o = c2 + 1.43 * _zig(1)
        atoms, bl = _add_h([("C", c1), ("C", c2), ("O", o)], [(0, 1), (1, 2)])
        # H của nhóm OH: đặt theo hướng zig-zag kế tiếp (nằm trong mặt phẳng, dễ nhìn)
        for i, j in bl:
            if i == 2 and atoms[j][0] == "H":
                atoms[j] = ("H", o + 0.96 * _zig(2))
        bonds = [(a, b, 1) for a, b in bl]
    elif name == "isooctane":                      # 2,2,4-trimetylpentan, C8H18
        bb = _chain(5)
        heavy = [("C", p) for p in bb]
        bonds = [(i, i + 1) for i in range(4)]
        for ci, nmet in ((1, 2), (3, 1)):
            D = [(bb[j] - bb[ci]) / np.linalg.norm(bb[j] - bb[ci]) for j in (ci - 1, ci + 1)]
            for d in _tetra_rest(D)[:nmet]:
                heavy.append(("C", bb[ci] + 1.53 * d))
                bonds.append((ci, len(heavy) - 1))
        atoms, bl = _add_h(heavy, bonds)
        bonds = [(a, b, 1) for a, b in bl]
    elif name.startswith("chain"):                 # ankan mạch thẳng CnH2n+2
        n = int(name[5:])
        atoms, bl = _add_h([("C", p) for p in _chain(n)], [(i, i + 1) for i in range(n - 1)])
        bonds = [(a, b, 1) for a, b in bl]
    elif name == "water":
        h = math.radians(104.5 / 2)
        atoms = [("O", np.zeros(3)), ("H", 0.96 * np.array([math.sin(h), -math.cos(h), 0])),
                 ("H", 0.96 * np.array([-math.sin(h), -math.cos(h), 0]))]
        bonds = [(0, 1, 1), (0, 2, 1)]
    elif name == "o2":
        atoms, bonds = [("O", np.array([-0.6, 0, 0])), ("O", np.array([0.6, 0, 0]))], [(0, 1, 2)]
    elif name == "co2":
        atoms = [("C", np.zeros(3)), ("O", np.array([-1.16, 0, 0])), ("O", np.array([1.16, 0, 0]))]
        bonds = [(0, 1, 2), (0, 2, 2)]
    elif name == "co":
        atoms, bonds = [("C", np.array([-0.56, 0, 0])), ("O", np.array([0.56, 0, 0]))], [(0, 1, 3)]
    else:
        raise KeyError(name)
    c = np.mean([p for _, p in atoms], axis=0)
    atoms = [(e, np.asarray(p, float) - c) for e, p in atoms]
    return atoms, bonds


def _moved(mesh, p, k=1.0):
    return Mesh(mesh.vertices * k + np.asarray(p, np.float32), mesh.normals, mesh.indices)


@lru_cache(maxsize=None)
def mol_meshes(name, scale_r=1.0):
    """{nguyên tố: lưới các quả cầu} + 'bond': lưới các que."""
    atoms, bonds = molecule(name)
    out = {}
    for e in ("C", "H", "O"):
        items = [_moved(sphere_mesh(1.0, 22), p, ELEM[e][1] * scale_r) for ee, p in atoms if ee == e]
        if items:
            out[e] = _merge(items)
    sticks = []
    for i, j, order in bonds:
        p0, p1 = atoms[i][1], atoms[j][1]
        if order == 1:
            sticks.append(tube_along((p0, p1), 0.085, 10))
        else:
            d = p1 - p0
            off = np.cross(d / np.linalg.norm(d), [0, 0, 1.0])
            off = off / np.linalg.norm(off) * 0.14
            for s in np.linspace(-1, 1, order):
                sticks.append(tube_along((p0 + off * s, p1 + off * s), 0.06, 8))
    out["bond"] = _merge(sticks)
    return out


def draw_mol(m, name, X, a=1.0, glow=0.0, tint=None, glow_elem=None, glow_k=0.0):
    """Vẽ phân tử bi – que. glow_elem: nguyên tố được làm sáng thêm glow_k."""
    if a <= 0.01:
        return
    M = mol_meshes(name)
    for e in ("C", "H", "O"):
        if e in M:
            col = np.array(ELEM[e][0], float)
            if tint is not None:
                col = col * 0.55 + np.asarray(tint) * 0.45
            g = glow + (glow_k if e == glow_elem else 0.0)
            if e == glow_elem:
                col = col + glow_k * 0.4
            m.draw(M[e], xform=X, color=tuple(col), metal=0.25, glow=g, alpha=a)
    m.draw(M["bond"], xform=X, color=(0.70, 0.72, 0.78), metal=0.4, glow=glow * 0.5, alpha=a)


def atom_pos(name, idx_elem, X):
    """Vị trí thế giới của nguyên tử thứ idx_elem = (nguyên tố, thứ tự)."""
    atoms, _ = molecule(name)
    e, n = idx_elem
    ps = [p for ee, p in atoms if ee == e]
    return apply(X, ps[n])


def oh_pair(name="ethanol"):
    atoms, bonds = molecule(name)
    o = [k for k, (e, _) in enumerate(atoms) if e == "O"][0]
    h = [j if i == o else i for i, j, _ in bonds if o in (i, j) and atoms[j if i == o else i][0] == "H"][0]
    return atoms[o][1], atoms[h][1]


@lru_cache(maxsize=None)
def esp_meshes(name):
    """Vỏ bản đồ điện thế: 'neg' (quanh O), 'pos' (H của OH), 'neu' (phần còn lại)."""
    atoms, bonds = molecule(name)
    o_idx = [k for k, (e, _) in enumerate(atoms) if e == "O"]
    hpos = set()
    for i, j, _ in bonds:
        if i in o_idx and atoms[j][0] == "H":
            hpos.add(j)
        if j in o_idx and atoms[i][0] == "H":
            hpos.add(i)
    R = {"C": 1.15, "H": 0.85, "O": 1.05}
    grp = {"neg": [], "pos": [], "neu": []}
    for k, (e, p) in enumerate(atoms):
        g = "neg" if k in o_idx else "pos" if k in hpos else "neu"
        grp[g].append(_moved(sphere_mesh(1.0, 20), p, R[e]))
    return {g: _merge(v) for g, v in grp.items() if v}


def draw_esp(m, name, X, a=0.35, polar=True):
    E = esp_meshes(name)
    cols = {"neg": (1.15, 0.22, 0.20), "pos": (0.25, 0.45, 1.25), "neu": (0.40, 0.95, 0.50)}
    for g, mesh in E.items():
        c = cols[g] if polar else cols["neu"]
        m.draw(mesh, xform=X, color=c, glow=0.35, alpha=a)


def hbond(s3, p0, p1, col=(0.55, 0.95, 1.0), a=1.0, n=7, px=4.0):
    """Liên kết hiđro: đoạn nét đứt."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
    for i in range(n):
        q0 = p0 + (p1 - p0) * (i / n)
        q1 = p0 + (p1 - p0) * ((i + 0.55) / n)
        s3.line(q0, q1, col, a=a, px=px)


# =====================================================================  MÀU RIÊNG VIDEO GAS
C_GAS = np.array([0.72, 0.45, 1.15])        # khí gas: tím nhạt
C_AIR = np.array([0.55, 0.80, 1.10])        # không khí: xanh nhạt
C_FIRE = np.array([1.40, 0.62, 0.20])       # lửa: cam
C_TANKRED = (0.85, 0.16, 0.16)              # bình gas thép đỏ
T_GAS, T_AIR, T_FIRE = (120, 60, 190), (30, 110, 200), (210, 90, 10)


# =====================================================================  BẢN ĐỒ VIỆT NAM TỐI GIẢN
# Đường viền phác hoạ (vĩ độ, kinh độ), đủ để nhận ra hình chữ S — không phải bản đồ chính xác.
VN_OUTLINE = [(23.39, 105.32), (22.85, 106.70), (21.55, 107.95), (20.90, 106.80), (20.00, 106.25),
              (19.00, 105.75), (18.30, 106.05), (17.45, 106.60), (16.50, 107.60), (16.05, 108.22),
              (15.10, 108.90), (13.80, 109.22), (12.25, 109.20), (11.60, 109.05), (10.95, 108.40),
              (10.35, 107.10), (9.60, 106.50), (8.60, 104.80), (10.38, 104.48), (10.90, 105.10),
              (11.60, 106.20), (12.70, 107.50), (14.60, 107.55), (15.90, 107.40), (17.10, 106.30),
              (18.10, 105.10), (19.20, 104.10), (20.60, 104.40), (21.00, 103.05), (22.40, 102.15),
              (22.60, 103.95), (23.39, 105.32)]
CITY = {"hcm": (10.78, 106.70), "hn": (21.03, 105.85)}


def map_xy(lat, lon, cx, cy, k):
    """Chiếu phẳng: k pixel / độ."""
    return cx + (lon - 106.0) * k * math.cos(math.radians(16)), cy - (lat - 16.0) * k


# =====================================================================  CĂN BẾP
ROOM_X, ROOM_Z, ROOM_H = 2.2, 1.6, 2.4
CYL_P = np.array([-1.25, 0.0, -0.95])         # đáy bình gas
VALVE_P = CYL_P + (0, 0.70, 0)
WIN_X = 1.72                                   # cửa sổ: lệch phải để không bị tủ treo che


@lru_cache(maxsize=None)
def cylinder_body():
    prof = ((0.0, 0.0), (0.15, 0.0), (0.17, 0.03), (0.17, 0.48), (0.15, 0.55), (0.07, 0.60), (0.0, 0.60))
    return lathe(prof, 40)


@lru_cache(maxsize=None)
def cylinder_parts():
    th = np.linspace(0, 2 * math.pi, 41)[:-1]
    collar = tube_along([(0.12 * math.cos(t), 0.70, 0.12 * math.sin(t)) for t in th], 0.018, 8, closed=True)
    posts = _merge([tube_along([(0.12 * math.cos(a), 0.58, 0.12 * math.sin(a)), (0.12 * math.cos(a), 0.70,
                                                                               0.12 * math.sin(a))], 0.015, 8)
                    for a in (0.3, 2.4, 4.5)])
    base = cylinder_mesh(0.15, 0.05, 32)
    valve = _moved(cylinder_mesh(0.03, 0.12, 16), (0, 0.65, 0))
    wheel = tube_along([(0.05 * math.cos(t), 0.0, 0.05 * math.sin(t)) for t in th], 0.012, 8, closed=True)
    return dict(collar=_merge([collar, posts]), base=_moved(base, (0, 0.025, 0)), valve=valve, wheel=wheel)


def draw_gas_cyl(m, X, a=1.0, wheel_rot=0.0, cut=False):
    P = cylinder_parts()
    m.draw(cylinder_body(), xform=X, color=C_TANKRED, metal=0.55, alpha=(0.35 if cut else 1.0) * a)
    m.draw(P["base"], xform=X, color=(0.3, 0.3, 0.33), metal=0.6, alpha=a)
    m.draw(P["collar"], xform=X, color=(0.75, 0.77, 0.8), metal=0.85, alpha=a)
    m.draw(P["valve"], xform=X, color=(0.85, 0.7, 0.35), metal=0.9, alpha=a)
    m.draw(P["wheel"], xform=X @ T((0, 0.72, 0)) @ Ry(wheel_rot), color=(0.2, 0.2, 0.22), metal=0.4, alpha=a)


@lru_cache(maxsize=None)
def hose_mesh():
    v = VALVE_P + (0, 0.02, 0)
    pts = [v, v + (0.15, 0.05, 0), (-0.75, 0.55, -1.05), (-0.45, 0.85, -1.15), (-0.15, 0.95, -1.2)]
    P = []
    for i in range(len(pts) - 1):                      # nội suy mượt
        for t in np.linspace(0, 1, 8, endpoint=False):
            P.append(np.asarray(pts[i], float) * (1 - t) + np.asarray(pts[i + 1], float) * t)
    P.append(np.asarray(pts[-1], float))
    P = np.array(P)
    for _ in range(3):
        P[1:-1] = (P[:-2] + P[1:-1] * 2 + P[2:]) / 4
    return tube_along(P, 0.022, 10)


@lru_cache(maxsize=None)
def kitchen_static():
    floor = box_mesh((2 * ROOM_X, 0.06, 2 * ROOM_Z), 0.0)
    back = box_mesh((2 * ROOM_X, ROOM_H, 0.08), 0.0)
    left = box_mesh((0.08, ROOM_H, 2 * ROOM_Z), 0.0)
    counter = box_mesh((2.3, 0.88, 0.62), 0.03)
    top = box_mesh((2.36, 0.05, 0.68), 0.01)
    stove = box_mesh((0.72, 0.07, 0.46), 0.02)
    burner = _merge([_moved(cylinder_mesh(0.09, 0.03, 24), (x, 0, 0)) for x in (-0.18, 0.18)])
    upper = box_mesh((1.6, 0.6, 0.35), 0.03)
    window = box_mesh((0.9, 0.7, 0.04), 0.0)
    return dict(floor=floor, back=back, left=left, counter=counter, top=top, stove=stove, burner=burner,
                upper=upper, window=window)


def draw_kitchen(m, s3, add, a=1.0, back_wall=True, left_wall=True, light=1.0):
    K = kitchen_static()
    m.draw(K["floor"], xform=T((0, -0.03, 0)), color=(0.42, 0.38, 0.34), metal=0.1, alpha=a)
    if back_wall:
        m.draw(K["back"], xform=T((0, ROOM_H / 2, -ROOM_Z - 0.04)), color=(0.62, 0.62, 0.66), metal=0.05, alpha=a)
        m.draw(K["window"], xform=T((WIN_X, 1.55, -ROOM_Z + 0.01)), color=(0.35, 0.55, 0.85), glow=0.3 * light,
               metal=0.6, alpha=a)
    if left_wall:
        m.draw(K["left"], xform=T((-ROOM_X - 0.04, ROOM_H / 2, 0)), color=(0.55, 0.56, 0.60), metal=0.05,
               alpha=a)
    m.draw(K["counter"], xform=T((0.55, 0.44, -1.25)), color=(0.80, 0.78, 0.74), metal=0.2, alpha=a)
    m.draw(K["top"], xform=T((0.55, 0.905, -1.25)), color=(0.25, 0.25, 0.28), metal=0.5, alpha=a)
    m.draw(K["stove"], xform=T((0.05, 0.965, -1.2)), color=(0.12, 0.12, 0.14), metal=0.7, alpha=a)
    m.draw(K["burner"], xform=T((0.05, 1.01, -1.2)), color=(0.55, 0.55, 0.6), metal=0.9, alpha=a)
    m.draw(K["upper"], xform=T((0.55, 1.95, -1.42)), color=(0.80, 0.78, 0.74), metal=0.2, alpha=a)
    draw_gas_cyl(m, T(CYL_P), a=a)
    m.draw(hose_mesh(), color=(0.25, 0.25, 0.28), metal=0.3, alpha=a)


def draw_gas_layer(m, s3, add, h, col=None, a=1.0, u=0.0, x0=-ROOM_X, x1=ROOM_X, z0=-ROOM_Z, z1=ROOM_Z):
    """Lớp khí sát sàn dày h (m)."""
    if h <= 0.005 or a <= 0.01:
        return
    col = C_GAS if col is None else np.asarray(col)
    m.draw(box_mesh((x1 - x0, h, z1 - z0), 0.0), xform=T(((x0 + x1) / 2, h / 2 + 0.005, (z0 + z1) / 2)),
           color=tuple(col), glow=0.35, alpha=0.18 * a)
    for i in range(18):                                   # gợn trên mặt lớp khí
        x = x0 + (x1 - x0) * hsh(i, 1)
        z = z0 + (z1 - z0) * hsh(i, 2)
        y = h * (0.9 + 0.1 * math.sin(u * 1.5 + i))
        s3.sphere((x + 0.1 * math.sin(u * 0.7 + i), y, z), 0.07 + 0.06 * hsh(i, 3), tuple(np.minimum(col, 1.0)),
                  a=0.08 * a)


def leak_puffs(s3, add, u, t0, n=24, rate=0.18, dur=2.2, a=1.0, col=None):
    """Vệt khí từ van bình chảy xuống sàn rồi loang ra."""
    col = np.minimum(C_GAS if col is None else np.asarray(col), 1.0)
    for i in range(n):
        ts = t0 + rate * i
        k = seg(u, ts, ts + dur)
        if not 0 < k < 1:
            continue
        ang = 6.283 * hsh(i, 4)
        k1 = min(1.0, k * 2.2)
        k2 = max(0.0, k * 2.2 - 1.0) / 1.2
        p = VALVE_P + np.array([0.12, -0.05, 0.05]) * k1 + np.array([0.1, -VALVE_P[1] + 0.06, 0.1]) * smooth(k1)
        p = p + np.array([math.cos(ang), 0, math.sin(ang)]) * 1.2 * k2
        s3.sphere(p, 0.05 + 0.08 * k, tuple(col), a=0.2 * a * (1 - 0.6 * k))


# =====================================================================  CÂN HAI ĐĨA
def draw_balance(m, s3, add, tilt, a=1.0, right_col=None, left_col=None):
    """Cán cân xoay góc tilt (rad, dương = bên phải hạ xuống)."""
    m.draw(cylinder_mesh(0.06, 1.6, 16), xform=T((0, 0.8, 0)), color=(0.7, 0.72, 0.76), metal=0.85, alpha=a)
    m.draw(box_mesh((0.7, 0.08, 0.5), 0.03), xform=T((0, 0.04, 0)), color=(0.3, 0.31, 0.35), metal=0.6, alpha=a)
    B = T((0, 1.6, 0)) @ Rz(-tilt)
    m.draw(box_mesh((2.6, 0.07, 0.07), 0.02), xform=B, color=(0.75, 0.77, 0.82), metal=0.9, alpha=a)
    ends = []
    for side, col in ((-1, left_col), (1, right_col)):
        e = apply(B, (1.25 * side, 0, 0))
        pan = e - np.array([0, 0.75, 0])
        s3.line(e, pan + (0, 0.05, 0), (0.7, 0.72, 0.78), a=a, px=3)
        m.draw(cylinder_mesh(0.45, 0.04, 32), xform=T(pan), color=(0.7, 0.72, 0.78), metal=0.9, alpha=a)
        m.draw(box_mesh((0.6, 0.6, 0.6), 0.04), xform=T(pan + (0, 0.32, 0)),
               color=tuple(C_AIR if col is None else col), glow=0.3, alpha=0.35 * a)
        ends.append(pan + (0, 0.32, 0))
    return ends


# =====================================================================  CÔNG TẮC ĐIỆN (bên trong)
@lru_cache(maxsize=None)
def switch_parts():
    return dict(plate=box_mesh((1.4, 2.0, 0.12), 0.08), rocker=box_mesh((0.5, 0.9, 0.18), 0.06),
                contact=box_mesh((0.35, 0.18, 0.25), 0.04), arm=box_mesh((0.9, 0.08, 0.12), 0.02))


# =====================================================================  TƯỜNG GẠCH
BR_W, BR_H, BR_ROWS, BR_COLS = 0.40, 0.20, 12, 8


@lru_cache(maxsize=None)
def bricks():
    """Vị trí tâm các viên gạch tường phải (x = ROOM_X), so le."""
    out = []
    for r in range(BR_ROWS):
        off = 0.5 * BR_W if r % 2 else 0.0
        for c in range(BR_COLS + 1):
            z = -ROOM_Z + off + c * BR_W
            if z - BR_W / 2 < -ROOM_Z - 0.01 or z + BR_W / 2 > ROOM_Z + 0.21:
                continue
            out.append(np.array([ROOM_X + 0.06, BR_H / 2 + r * BR_H, z]))
    return out


@lru_cache(maxsize=None)
def brick_mesh():
    return box_mesh((0.12, BR_H - 0.015, BR_W - 0.015), 0.012)


@lru_cache(maxsize=None)
def wall_static():
    return _merge([_moved(brick_mesh(), p) for p in bricks()])


# =====================================================================  ĐỒ VẬT NHỎ
@lru_cache(maxsize=None)
def lighter_mesh():
    return _merge([box_mesh((0.22, 0.55, 0.12), 0.04), _moved(box_mesh((0.16, 0.12, 0.1), 0.02), (0.02, 0.33, 0))])


@lru_cache(maxsize=None)
def brush_mesh():
    return _merge([_moved(cylinder_mesh(0.035, 0.6, 16), (0, 0.45, 0)),
                   _moved(box_mesh((0.16, 0.16, 0.06), 0.02), (0, 0.08, 0))])


@lru_cache(maxsize=None)
def detector_mesh():
    return box_mesh((0.30, 0.20, 0.07), 0.04)


@lru_cache(maxsize=None)
def phone_mesh():
    return box_mesh((0.36, 0.72, 0.05), 0.06)


@lru_cache(maxsize=None)
def nose_mesh():
    """Mũi cách điệu: khối mượt hình giọt + hai cánh mũi."""
    prof = [(0.0, 0.9), (0.10, 0.85), (0.16, 0.6), (0.22, 0.25), (0.30, 0.05), (0.26, -0.05), (0.0, -0.08)]
    body = lathe(tuple(prof), 36)
    wings = _merge([_moved(sphere_mesh(1.0, 20), (s * 0.2, 0.02, -0.05), 0.14) for s in (-1, 1)])
    return _merge([body, wings])
