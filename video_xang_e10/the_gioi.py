"""Đạo cụ riêng của video "Xăng E10".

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


# =====================================================================  BÌNH XĂNG CẮT ĐÔI
TANK_HW, TANK_HH, TANK_HD = 1.5, 0.85, 0.6           # nửa rộng, nửa cao, nửa sâu (lòng bình)
RECT = [(-TANK_HW, -TANK_HH), (TANK_HW, -TANK_HH), (TANK_HW, TANK_HH), (-TANK_HW, TANK_HH)]
PICK_X = 0.45                                        # miệng ống hút xăng (toạ độ bình)
PICK_Y = -TANK_HH + 0.10


def clip_half(poly, n, h):
    """Giữ phần đa giác có n·p <= h (Sutherland–Hodgman)."""
    out = []
    L = len(poly)
    for i in range(L):
        P, Q = np.asarray(poly[i], float), np.asarray(poly[(i + 1) % L], float)
        dp, dq = np.dot(n, P) - h, np.dot(n, Q) - h
        if dp <= 0:
            out.append(P)
        if dp * dq < 0:
            t = dp / (dp - dq)
            out.append(P + (Q - P) * t)
    return out


def area(poly):
    if len(poly) < 3:
        return 0.0
    P = np.asarray(poly)
    return 0.5 * float(np.dot(P[:, 0], np.roll(P[:, 1], -1)) - np.dot(P[:, 1], np.roll(P[:, 0], -1)))


def level_for(theta, A, poly=RECT):
    """Mực chất lỏng (theo hướng 'lên' của thế giới) để phần dưới có diện tích A khi bình nghiêng góc theta."""
    n = np.array([math.sin(theta), math.cos(theta)])        # hướng lên của thế giới, trong toạ độ bình
    vals = [float(np.dot(n, p)) for p in poly]
    lo, hi = min(vals), max(vals)
    for _ in range(40):
        mid = (lo + hi) / 2
        if abs(area(clip_half(poly, n, mid))) < A:
            lo = mid
        else:
            hi = mid
    return n, (lo + hi) / 2


def layer_poly(theta, A_below, A_top):
    """Đa giác lớp chất lỏng nằm giữa diện tích A_below và A_top (tính từ đáy theo trọng lực)."""
    n, h1 = level_for(theta, A_top)
    poly = clip_half(RECT, n, h1)
    if A_below > 1e-4:
        _, h0 = level_for(theta, A_below)
        poly = clip_half(poly, -n, -h0)
    return poly


def extrude(poly, z0, z1):
    """Lăng trụ từ đa giác lồi (mặt phẳng xy), các mặt phẳng tô phẳng."""
    P = [np.asarray(p, float) for p in poly]
    if len(P) < 3:
        return None
    if area(P) < 0:
        P = P[::-1]
    n = len(P)
    front = _from_faces([(p[0], p[1], z1) for p in P], [(0, i, i + 1) for i in range(1, n - 1)])
    back = _from_faces([(p[0], p[1], z0) for p in P], [(0, i + 1, i) for i in range(1, n - 1)])
    sides = []
    for i in range(n):
        a, b = P[i], P[(i + 1) % n]
        sides.append(_from_faces([(a[0], a[1], z0), (b[0], b[1], z0), (b[0], b[1], z1), (a[0], a[1], z1)],
                                 [(0, 1, 2), (0, 2, 3)]))
    return _merge([front, back] + sides)


@lru_cache(maxsize=None)
def tank_static():
    shell = box_mesh((2 * TANK_HW + 0.16, 2 * TANK_HH + 0.16, 2 * TANK_HD + 0.16), 0.18)
    back = box_mesh((2 * TANK_HW, 2 * TANK_HH, 0.04), 0.0)
    vent = cylinder_mesh(0.07, 0.35, 16)
    cap = cylinder_mesh(0.32, 0.12, 32)
    neck = cylinder_mesh(0.22, 0.25, 32)
    pick = tube_along([(PICK_X, PICK_Y, 0), (PICK_X, TANK_HH + 0.05, 0), (PICK_X + 0.15, TANK_HH + 0.35, 0),
                       (TANK_HW + 0.9, TANK_HH + 0.45, 0)], 0.06, 12)
    mouth = cylinder_mesh(0.11, 0.12, 24)
    return dict(shell=shell, back=back, vent=vent, cap=cap, neck=neck, pick=pick, mouth=mouth)


@lru_cache(maxsize=None)
def rust_mesh(seed=3):
    spots = []
    for i in range(26):
        x = -TANK_HW + 0.15 + 2.7 * hsh(i, seed)
        y = -TANK_HH + 0.1 + 1.6 * hsh(i, seed + 1)
        r = 0.05 + 0.09 * hsh(i, seed + 2)
        spots.append(Mesh(sphere_mesh(1.0, 12).vertices * np.array([r, r, 0.02], np.float32)
                          + np.array([x, y, -TANK_HD + 0.03], np.float32),
                          sphere_mesh(1.0, 12).normals, sphere_mesh(1.0, 12).indices))
    return _merge(spots)


@lru_cache(maxsize=None)
def sediment_mesh(seed=5):
    bits = []
    for i in range(40):
        x = -TANK_HW + 0.1 + 2.8 * hsh(i, seed)
        z = -TANK_HD + 0.1 + 1.0 * hsh(i, seed + 1)
        r = 0.03 + 0.05 * hsh(i, seed + 2)
        bits.append(_moved(sphere_mesh(1.0, 10), (x, -TANK_HH + r * 0.6, z), r))
    return _merge(bits)


def draw_tank(m, s3, X, u, water_A=0.0, fuel_A=4.2, theta=0.0, old=False, shell_a=0.22, a=1.0, fuel_col=None,
              water_glow=0.25):
    """Bình xăng cắt đôi đặt tại xform X (đã gồm phép nghiêng theta quanh z)."""
    K = tank_static()
    fc = C_FUEL if fuel_col is None else np.asarray(fuel_col)
    if water_A > 1e-3:
        pw = layer_poly(theta, 0.0, water_A)
        mw = extrude(pw, -TANK_HD, TANK_HD)
        if mw is not None:
            m.draw(mw, xform=X, color=tuple(C_WATER * 0.85), glow=water_glow, alpha=0.88 * a)
    if fuel_A > water_A + 1e-3:
        pf = layer_poly(theta, water_A, fuel_A)
        mf = extrude(pf, -TANK_HD, TANK_HD)
        if mf is not None:
            m.draw(mf, xform=X, color=tuple(fc * 0.9), glow=0.18, alpha=0.62 * a)
    m.draw(K["back"], xform=X @ T((0, 0, -TANK_HD - 0.02)), color=(0.16, 0.17, 0.20), metal=0.4, alpha=a)
    if old:
        m.draw(rust_mesh(), xform=X, color=C_RUST, alpha=0.95 * a)
        m.draw(sediment_mesh(), xform=X, color=(0.40, 0.25, 0.14), alpha=a)
    m.draw(K["pick"], xform=X, color=(0.75, 0.77, 0.82), metal=0.85, alpha=a)
    m.draw(K["mouth"], xform=X @ T((PICK_X, PICK_Y, 0)), color=(0.85, 0.80, 0.55), metal=0.7, alpha=a)
    m.draw(K["neck"], xform=X @ T((-0.75, TANK_HH + 0.18, 0)), color=(0.55, 0.57, 0.62), metal=0.8, alpha=a)
    m.draw(K["cap"], xform=X @ T((-0.75, TANK_HH + 0.34, 0)), color=(0.25, 0.26, 0.30), metal=0.6, alpha=a)
    m.draw(K["vent"], xform=X @ T((-0.2, TANK_HH + 0.2, 0)), color=(0.55, 0.57, 0.62), metal=0.8, alpha=a)
    shell_col = (0.55, 0.42, 0.30) if old else (0.70, 0.80, 0.95)
    m.draw(K["shell"], xform=X, color=shell_col, metal=0.5, alpha=shell_a * a)


def mouth_in_water(theta, water_A):
    if water_A <= 1e-3:
        return False
    n, h = level_for(theta, water_A)
    return float(np.dot(n, (PICK_X, PICK_Y))) < h


# =====================================================================  ỐNG NGHIỆM
TUBE_R, TUBE_BOT, TUBE_TOP = 0.62, -2.3, 2.2


def _tube_r(y, r):
    c = TUBE_BOT + r
    if y >= c:
        return r
    d = c - y
    return math.sqrt(max(0.0, r * r - d * d))


@lru_cache(maxsize=256)
def tube_liquid(y0, y1, r=TUBE_R - 0.05):
    y0 = max(y0, TUBE_BOT + 0.05 + 0.001)
    if y1 <= y0 + 1e-3:
        return None
    ys = np.linspace(y0, y1, 18)
    prof = [(0.0, y0)] + [(_tube_r(y, r), y) for y in ys] + [(0.0, y1)]
    return lathe(tuple(prof), 36)


@lru_cache(maxsize=None)
def tube_glass():
    r = TUBE_R
    ys = list(np.linspace(TUBE_BOT, TUBE_BOT + r, 10)) + [TUBE_TOP]
    prof = [(_tube_r(y, r) if y > TUBE_BOT else 0.0, y) for y in ys]
    return lathe(tuple(prof), 40)


def lvl(v):
    return round(float(v), 2)


# =====================================================================  VĂN BẢN QUY ĐỊNH TƯỢNG TRƯNG
DOC_W, DOC_H = 800, 1080              # pixel khung
DOC_LINES = [  # (y trong văn bản, loại, chữ)
    (70, "title", "FUEL REGULATION"),
    (122, "sub", "on bio-gasoline for road vehicles"),
    (200, "head", "Article 1. Scope"),
    (250, "bar", 0.92), (292, "bar", 0.78),
    (365, "head", "Article 2. E10 blend"),
    (415, "body", "Gasoline for spark-ignition engines"),
    (460, "body", "shall be sold as E10:"),
    (520, "key", "ethanol: 10 % by volume"),
    (575, "bar", 0.85), (617, "bar", 0.66),
    (690, "head", "Article 3. Effect"),
    (742, "key2", "effective from 01 · 06 · 2026"),
    (800, "bar", 0.74),
    (950, "sign", "symbolic illustration"),
]


@lru_cache(maxsize=None)
def doc_paper():
    k = RS
    im = Image.new("RGBA", (DOC_W * k, DOC_H * k), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, DOC_W * k - 1, DOC_H * k - 1), radius=10 * k, fill=(247, 244, 236, 255))
    d.rectangle((0, 0, DOC_W * k, 14 * k), fill=(210, 200, 180, 255))
    pad = 40 * k
    base = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 150))
    sh.putalpha(im.split()[3].point(lambda v: int(v * 0.55)))
    base.alpha_composite(sh, (pad + 6 * k, pad + 18 * k))
    base = base.filter(ImageFilter.GaussianBlur(16 * k))
    base.alpha_composite(im, (pad, pad))
    base.info["scale"] = k
    return base


@lru_cache(maxsize=None)
def doc_line(i):
    """Ảnh của một dòng văn bản (rộng = DOC_W, cao 50 px)."""
    k = RS
    y, kind, val = DOC_LINES[i]
    im = Image.new("RGBA", (DOC_W * k, 56 * k), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x0 = 60 * k
    if kind == "bar":
        d.rounded_rectangle((x0, 22 * k, x0 + int((DOC_W - 120) * val * k), 34 * k), radius=6 * k,
                            fill=(175, 170, 160, 255))
    else:
        font, size, col, cx = {
            "title": (BV_BLACK, 46, (40, 36, 34), True), "sub": (BV_LIGHT, 28, (90, 86, 80), True),
            "head": (BV_XBOLD, 32, (40, 36, 34), False), "body": (INTER, 28, (70, 66, 62), False),
            "key": (BV_XBOLD, 34, (150, 20, 28), False), "key2": (BV_XBOLD, 34, (150, 20, 28), False),
            "sign": (BV_LIGHT, 24, (120, 116, 110), True)}[kind]
        f = _font(font, size * k)
        l, t, r, b = f.getbbox(val)
        x = (DOC_W * k - (r - l)) / 2 - l if cx else x0 - l
        d.text((x, 28 * k - (t + b) / 2), val, font=f, fill=col + (255,))
    im.info["scale"] = k
    return im


@lru_cache(maxsize=None)
def stamp_img():
    k = RS
    s = 230 * k
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    red = (190, 30, 40, 230)
    d.ellipse((6 * k, 6 * k, s - 6 * k, s - 6 * k), outline=red, width=9 * k)
    d.ellipse((24 * k, 24 * k, s - 24 * k, s - 24 * k), outline=red, width=3 * k)
    f = _font(BV_BLACK, 40 * k)
    l, t, r, b = f.getbbox("APPROVED")
    d.text(((s - (r - l)) / 2 - l, s / 2 - (t + b) / 2), "APPROVED", font=f, fill=red)
    f2 = _font(BV_XBOLD, 22 * k)
    l, t, r, b = f2.getbbox("★  E10  ★")
    d.text(((s - (r - l)) / 2 - l, s / 2 + 38 * k - (t + b) / 2), "★  E10  ★", font=f2, fill=red)
    im = im.rotate(-14, resample=Image.BICUBIC, expand=True)
    im.info["scale"] = k
    return im


# =====================================================================  LY BIA (bóng mờ)
@lru_cache(maxsize=None)
def glass_mesh():
    return lathe(((0.0, -1.0), (0.55, -1.0), (0.62, -0.9), (0.72, 0.9), (0.74, 1.0)), 36)


@lru_cache(maxsize=None)
def beer_mesh():
    return lathe(((0.0, -0.95), (0.52, -0.95), (0.58, -0.85), (0.66, 0.55), (0.0, 0.55)), 36)


@lru_cache(maxsize=None)
def foam_mesh():
    return lathe(((0.0, 0.5), (0.67, 0.5), (0.70, 0.62), (0.55, 0.80), (0.0, 0.84)), 36)


# =====================================================================  XI-LANH ĐỘNG CƠ
@lru_cache(maxsize=None)
def engine_static():
    return dict(
        wall=cylinder_mesh(1.0, 3.0, 48, caps=False),
        head=box_mesh((2.6, 0.5, 2.6), 0.08),
        piston=cylinder_mesh(0.96, 0.55, 48),
        ring=cylinder_mesh(0.975, 0.05, 48),
        rod=box_mesh((0.3, 1.6, 0.3), 0.06),
        plug=cylinder_mesh(0.12, 0.55, 20),
        tip=sphere_mesh(0.08, 12),
        port=tube_along([(-2.6, 1.9, 0), (-1.5, 1.9, 0), (-0.75, 1.45, 0)], 0.28, 18),
        exh=tube_along([(0.75, 1.45, 0), (1.5, 1.9, 0), (2.6, 1.9, 0)], 0.28, 18),
        inj=cylinder_mesh(0.08, 0.5, 12),
    )


# =====================================================================  XE TAY GA (đơn giản hoá, mượt)
@lru_cache(maxsize=None)
def wheel_mesh():
    th = np.linspace(0, 2 * math.pi, 49)[:-1]
    tyre = tube_along([(0.30 * math.cos(t), 0.30 * math.sin(t), 0) for t in th], 0.075, 14, closed=True)
    return tyre


@lru_cache(maxsize=None)
def rim_mesh():
    parts = [Mesh(cylinder_mesh(0.07, 0.12, 20).vertices, cylinder_mesh(0.07, 0.12, 20).normals,
                  cylinder_mesh(0.07, 0.12, 20).indices)]
    for k in range(5):
        a = 2 * math.pi * k / 5
        parts.append(tube_along([(0, 0, 0), (0.24 * math.cos(a), 0.24 * math.sin(a), 0)], 0.022, 8))
    th = np.linspace(0, 2 * math.pi, 41)[:-1]
    parts.append(tube_along([(0.235 * math.cos(t), 0.235 * math.sin(t), 0) for t in th], 0.02, 8, closed=True))
    hub = parts[0]
    parts[0] = Mesh(hub.vertices @ np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]], np.float32),
                    hub.normals @ np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]], np.float32), hub.indices[:, ::-1])
    return _merge(parts)


@lru_cache(maxsize=None)
def scooter_body():
    body = _merge([
        _moved(box_mesh((0.80, 0.07, 0.34), 0.03), (0.05, 0.30, 0)),             # sàn để chân
        _moved(box_mesh((0.70, 0.42, 0.38), 0.15), (-0.42, 0.50, 0)),            # thân sau
        _moved(box_mesh((0.16, 0.66, 0.40), 0.07), (0.44, 0.62, 0)),             # yếm trước
        _moved(box_mesh((0.30, 0.20, 0.30), 0.08), (0.62, 0.42, 0)),             # chắn bùn trước
    ])
    seat = _moved(box_mesh((0.62, 0.10, 0.30), 0.05), (-0.38, 0.76, 0))
    bars = _merge([tube_along([(0.48, 0.92, 0), (0.50, 1.02, 0)], 0.035, 10),
                   tube_along([(0.50, 1.02, -0.30), (0.50, 1.02, 0.30)], 0.03, 10),
                   tube_along([(0.62, 0.15, 0.10), (0.50, 0.95, 0.10)], 0.035, 10),
                   tube_along([(0.62, 0.15, -0.10), (0.50, 0.95, -0.10)], 0.035, 10)])
    lamp = _moved(sphere_mesh(1.0, 16), (0.55, 0.95, 0), 0.08)
    return body, seat, bars, lamp


def draw_scooter(m, s3, add, X, u, speed=6.0, a=1.0, body_col=(0.85, 0.20, 0.22)):
    body, seat, bars, lamp = scooter_body()
    m.draw(body, xform=X, color=body_col, metal=0.55, alpha=a)
    m.draw(seat, xform=X, color=(0.10, 0.10, 0.12), metal=0.2, alpha=a)
    m.draw(bars, xform=X, color=(0.70, 0.72, 0.78), metal=0.85, alpha=a)
    m.draw(lamp, xform=X, color=(1.6, 1.5, 1.2), glow=1.5, alpha=a)
    ang = -u * speed / 0.37
    for wx in (-0.55, 0.62):
        WX = X @ T((wx, 0.0, 0)) @ Rz(ang)
        m.draw(wheel_mesh(), xform=X @ T((wx, 0.0, 0)), color=(0.08, 0.08, 0.09), metal=0.1, alpha=a)
        m.draw(rim_mesh(), xform=WX, color=(0.78, 0.80, 0.85), metal=0.9, alpha=a)
    s3.glow(add, apply(X, (0.62, 0.95, 0)), 0.9, np.array([1.0, 0.9, 0.6]) * 0.6 * a)
