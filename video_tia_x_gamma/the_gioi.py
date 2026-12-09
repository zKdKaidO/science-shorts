"""Đạo cụ riêng của video "Tia X và tia gamma".

Nguồn chép (không import chéo giữa video, theo CLAUDE.md mục 5):
- Thước sóng điện từ: rainbow, band_color, spectrum_bar, wave_strip — chép từ video_song_dien_tu/the_gioi.py,
  mở rộng thêm hai dải "X-RAY" và "GAMMA" ở phía λ ngắn (file gốc giữ nguyên).
- Bàn tay 3D: _capsule, _palm, _wrist, _thenar, FINGERS, THUMB, POSES, _hand_parts, _bake, ma trận T/S/R*,
  basis, apply — chép từ video_luc_tu_lorentz/the_gioi.py. Mới: bộ xương bàn tay (bones_mesh) dựng bằng
  tube_along / sphere_mesh đặt đúng theo khớp ngón của chính mô hình tay đó, nhẫn kim loại, da bán trong suốt.
- scene / flush / on_screen / chip_at / arrow / field_grid theo mẫu canh_a.py và the_gioi.py cũ.
Mới hoàn toàn: ống tia X 3D (vỏ thuỷ tinh, catốt có dây nung, anốt vonfram vát, anốt quay), chùm electron
dạng hạt, tia X toả ra từ điểm va chạm, thẻ công thức có chỉ số trên (exp_card).

Quy ước màu: tia X xanh lam nhạt, gamma tím đậm, electron xanh lơ, chì xám đậm, xương trắng sáng.
Trục: x sang phải, y lên, z hướng về máy quay. Ống tia X đặt ĐỨNG (trục y) cho vừa khung dọc 9:16.
"""

import math
from functools import lru_cache

import numpy as np

from core.engine import RECT, W, add_glow, circle, line as draw_line, size_of
from core.khong_gian import Scene3
from core.luoi_3d import Mesh3D
from core.the_chu import chip, pop_in
from core.typography import line
from thu_vien_3d import hat_nhan as HN
from thu_vien_3d.hinh_hoc import (Mesh, _merge, arrow3d, box_mesh, cylinder_mesh, helix_tube, lathe, sphere_mesh,
                                  tube_along)

# ---------------------------------------------------------------- màu (0..1, >1 phát sáng)
C_X = np.array([0.55, 0.85, 1.35])        # tia X: xanh lam nhạt
C_G = np.array([0.72, 0.22, 1.30])        # gamma: tím đậm
C_ELE = np.array([0.25, 1.05, 1.30])      # electron: xanh lơ
C_ALPHA = np.array([1.30, 0.32, 0.28])    # hạt anpha: đỏ
C_LEAD = (0.22, 0.23, 0.26)               # chì: xám đậm
C_BONE = (1.45, 1.45, 1.38)               # xương: trắng sáng
C_W = (0.62, 0.64, 0.70)                  # vonfram: xám bạc
C_CU = (0.95, 0.55, 0.30)                 # đồng (cần anốt)
C_GLASS = (0.70, 0.88, 1.00)
SKIN = (0.86, 0.69, 0.58)
# màu chữ (0..255) cho chip
T_X, T_G, T_E, T_A = (30, 110, 200), (110, 30, 165), (0, 130, 170), (200, 40, 40)
T_LEAD, T_INK, T_HEAT = (70, 72, 80), (60, 60, 70), (200, 90, 10)

X3, Y3, Z3 = np.eye(3)

# hạt nhân côban 60 / niken 60 cho khung 5 (bổ sung vào bảng của thư viện, không sửa file thư viện)
HN.NUC.setdefault("Co-60", (60, 27))
HN.NUC.setdefault("Ni-60", (60, 28))


# ---------------------------------------------------------------- ma trận 4×4 (chép từ video_luc_tu_lorentz)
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


def basis(x_to, y_to, z_to):
    m = np.eye(4, dtype=np.float32)
    m[:3, 0], m[:3, 1], m[:3, 2] = x_to, y_to, z_to
    assert abs(np.linalg.det(m[:3, :3]) - 1.0) < 1e-5, "basis không phải phép quay"
    return m


def apply(M, p):
    return (np.asarray(M, float) @ np.r_[np.asarray(p, float), 1.0])[:3]


def hsh(i, k=0):
    """Số giả ngẫu nhiên cố định 0..1 (hàm thuần, không trạng thái)."""
    v = math.sin(i * 12.9898 + k * 78.233) * 43758.5453
    return v - math.floor(v)


# ---------------------------------------------------------------- cảnh / nhãn (mẫu canh_a.py cũ)
def scene(cam, fog0=10, fog1=60):
    return Mesh3D(cam, fog0, fog1), Scene3(cam, fog0, fog1)


def flush(img, m, s3):
    m.flush(img)          # lưới trước
    s3.flush(img)         # nét Scene3 sau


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


def arrow(m, p0, p1, color, r=0.06, head=0.3, glow=0.4, a=1.0):
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
    if np.linalg.norm(p1 - p0) < 0.02 or a <= 0:
        return
    m.draw(arrow3d(p0, p1, r, head, r * 2.6), color=tuple(color), glow=glow, alpha=min(1.0, a))


def dot(m, s3, add, p, color, r=0.07, a=1.0, glow=4.0):
    """Hạt nhỏ phát sáng (electron, anpha, bêta)."""
    if a <= 0:
        return
    s3.sphere(p, r, tuple(np.minimum(np.asarray(color), 1.0)), a)
    s3.glow(add, p, r * glow, np.asarray(color) * 0.45 * a)


def field_grid(img, u, t0, box=(90, 1000, 990, 1400), step=112, a=1.0, size=18, col=(0.30, 0.52, 1.05)):
    """Lưới × (từ trường hướng vào màn hình) — chép từ video_luc_tu_lorentz/the_gioi.py (rút gọn)."""
    x0, y0, x1, y1 = box
    nx = int((x1 - x0) // step) + 1
    ny = int((y1 - y0) // step) + 1
    ox = x0 + (x1 - x0 - (nx - 1) * step) / 2
    oy = y0 + (y1 - y0 - (ny - 1) * step) / 2
    for j in range(ny):
        for i in range(nx):
            k = min(1.0, max(0.0, (u - t0 - 0.03 * (i + j)) / 0.3)) * a
            if k <= 0:
                continue
            x, y = ox + i * step, oy + j * step
            draw_line(img, (x - size, y - size), (x + size, y + size), col, 4, 0.55 * k)
            draw_line(img, (x - size, y + size), (x + size, y - size), col, 4, 0.55 * k)


# ---------------------------------------------------------------- thang sóng (chép + mở rộng từ video_song_dien_tu)
BANDS = [  # (khoá, nhãn ngắn, log λ đầu (dài), log λ cuối (ngắn), màu 0..1)
    ("mw", "MEDIUM", 3.0, 2.0, (0.62, 0.66, 0.74)),
    ("sw", "SHORT", 2.0, 1.0, (0.55, 0.62, 0.78)),
    ("vhf", "ULTRA-SHORT", 1.0, -3.0, (0.45, 0.62, 0.86)),
    ("ir", "INFRARED", -3.0, -6.12, (0.85, 0.22, 0.20)),
    ("vis", "VISIBLE", -6.12, -6.42, None),
    ("uv", "UV", -6.42, -8.0, (0.62, 0.30, 1.0)),
    ("xray", "X-RAY", -8.0, -11.0, (0.55, 0.80, 1.0)),       # MỚI: 10⁻⁸ – 10⁻¹¹ m
    ("gamma", "GAMMA", -11.0, -13.2, (0.48, 0.12, 0.80)),    # MỚI: < 10⁻¹¹ m
]
NEW = ("xray", "gamma")
LOG_L, LOG_R_OLD, LOG_R = 3.2, -8.2, -13.4


def rainbow(t):
    """t: 0 (đỏ) -> 1 (tím), màu 0..1."""
    stops = [(0.0, (1.0, 0.15, 0.12)), (0.2, (1.0, 0.55, 0.1)), (0.38, (1.0, 0.95, 0.2)), (0.55, (0.2, 0.9, 0.3)),
             (0.72, (0.15, 0.55, 1.0)), (0.86, (0.3, 0.25, 1.0)), (1.0, (0.62, 0.2, 0.95))]
    for (a, ca), (b, cb) in zip(stops, stops[1:]):
        if t <= b:
            k = (t - a) / (b - a)
            return tuple(ca[i] + (cb[i] - ca[i]) * k for i in range(3))
    return stops[-1][1]


def band_color(logl):
    for key, _, l0, l1, col in BANDS:
        if l1 <= logl <= l0:
            if col is None:
                return rainbow((l0 - logl) / (l0 - l1))
            return col
    return (0.55, 0.58, 0.66) if logl > -13.2 else BANDS[-1][4]


def spectrum_bar(img, add, u, x0, x1, y, h, t0=0.0, light=None, labels=True, a=1.0, log_r=LOG_R, ext=1.0,
                 dim_old=1.0, mystery=0.0):
    """Thước 2D: trái = bước sóng dài, phải = ngắn. log_r: đầu phải của thước (đổi được -> thước kéo dài).
    ext: độ hiện của hai dải mới (X-RAY, GAMMA); mystery > 0: hai dải mới là ô tối có dấu "?".
    light: khoá dải đang nói tới (sáng lên, các dải khác mờ). Trả hàm X(logλ) -> px."""
    def X(logl):
        return x0 + (x1 - x0) * (LOG_L - logl) / (LOG_L - log_r)

    img.put(RECT, (x0 + x1) / 2, y, (x1 - x0) / 2 + 6, h / 2 + 6, (0.05, 0.06, 0.10), 0.85 * a, z=10)
    for i, (key, lab, l0, l1, col) in enumerate(BANDS):
        if l0 <= log_r:
            continue
        l1c = max(l1, log_r)
        new = key in NEW
        k = ext if new else 1.0
        if k <= 0:
            continue
        dim = 1.0 if light is None or light == key else 0.28
        if not new:
            dim *= dim_old
        xa, xb = X(l0), X(l1c)
        if new and mystery > 0:
            img.put(RECT, (xa + xb) / 2, y, (xb - xa) / 2 - 2, h / 2, (0.20, 0.20, 0.26), a * k * mystery, z=4)
        if col is None:
            n = 14
            for j in range(n):
                c = rainbow((j + 0.5) / n)
                img.put(RECT, xa + (xb - xa) * (j + 0.5) / n, y, (xb - xa) / n / 2 + 0.6, h / 2, c, a * k * dim, z=0)
        else:
            img.put(RECT, (xa + xb) / 2, y, (xb - xa) / 2 - 1.5, h / 2, col, a * k * dim * (1 - mystery), z=4)
        if light == key:
            add_glow(add, (xa + xb) / 2, y, (xb - xa) * 1.3 + 80, np.array(col or (1, 1, 1)) * 0.45 * a)
        if labels and h >= 40 and (xb - xa) > 12:
            line(img, lab, (xa + xb) / 2, y + h / 2 + 34 + (40 if i % 2 else 0), u, t0, None, style="caption",
                 color=(230, 232, 240) if dim >= 0.99 else (110, 115, 130), a=a * k)
    return X


def wave_strip(s3, add, p0, p1, lam, amp, t, color, a=1.0, px=4.0, up=(0, 1, 0), speed=1.0, n=220, glow=True):
    """Sợi sóng hình sin chạy từ p0 tới p1 (chép từ video_song_dien_tu, rút gọn)."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
    L = np.linalg.norm(p1 - p0)
    if L < 1e-6 or a <= 0:
        return
    s = np.linspace(0, 1, n)
    disp = np.sin(2 * math.pi * (s * L) / lam - 2 * math.pi * speed * t) * amp * np.minimum(1, np.minimum(s, 1 - s) * 8)
    P = p0 + (p1 - p0) * s[:, None] + np.asarray(up, float) * disp[:, None]
    s3.strip(P, np.asarray(color), px=px, a=a)
    if glow:
        s3.glow(add, P[-1], 0.35, np.asarray(color) * 0.6 * a)


def photon(s3, add, p, d, color, t, a=1.0, length=0.9, lam=0.16, amp=0.07, px=3.5, up=None):
    """Một "gói sóng" ngắn (photon) bay theo hướng d, đầu sóng tại p."""
    d = np.asarray(d, float)
    d = d / np.linalg.norm(d)
    if up is None:
        up = np.cross(d, Z3) if abs(d[2]) < 0.9 else np.cross(d, X3)
        up = up / np.linalg.norm(up)
    p = np.asarray(p, float)
    wave_strip(s3, add, p - d * length, p, lam, amp, t, color, a=a, px=px, up=up, speed=2.5, n=60)


# ---------------------------------------------------------------- bàn tay 3D (chép từ video_luc_tu_lorentz)
@lru_cache(maxsize=64)
def _capsule(L, r0, r1, n=18):
    prof = [(r0 * math.cos(t), r0 * math.sin(t)) for t in np.linspace(-math.pi / 2, 0, 6)]
    prof += [(r1 * math.cos(t), L + r1 * math.sin(t)) for t in np.linspace(0, math.pi / 2, 6)]
    prof[0] = (1e-4, prof[0][1])
    prof[-1] = (1e-4, prof[-1][1])
    return lathe(tuple(prof), n)


@lru_cache(maxsize=1)
def _palm():
    b = box_mesh((0.86, 0.94, 0.27), 0.13)
    v = b.vertices.astype(float).copy()
    k = (v[:, 1] + 0.47) / 0.94
    v[:, 0] *= 0.86 + 0.14 * k
    v[:, 2] -= 0.025 * np.exp(-(v[:, 0] / 0.3) ** 2 - ((v[:, 1] - 0.05) / 0.3) ** 2) * (v[:, 2] > 0)
    v[:, 1] += 0.51
    return Mesh(v, b.normals, b.indices)


@lru_cache(maxsize=1)
def _wrist():
    prof = ((0.001, -0.62), (0.22, -0.62), (0.25, -0.5), (0.25, -0.1), (0.29, 0.06), (0.30, 0.12), (0.001, 0.14))
    w = lathe(prof, 28)
    v = w.vertices.astype(float).copy()
    v[:, 0] *= 1.30
    v[:, 2] *= 0.62
    return Mesh(v, w.normals, w.indices)


@lru_cache(maxsize=1)
def _thenar():
    s = sphere_mesh(0.2, 20)
    return Mesh(s.vertices * np.array([1.15, 1.5, 0.5], np.float32), s.normals, s.indices)


FINGERS = [("index", 0.300, 0.935, (0.37, 0.22, 0.19), 0.092),
           ("middle", 0.100, 0.975, (0.41, 0.255, 0.20), 0.096),
           ("ring", -0.100, 0.945, (0.385, 0.24, 0.19), 0.090),
           ("little", -0.290, 0.875, (0.30, 0.185, 0.17), 0.078)]
THUMB = ((0.33, 0.40, 0.03), (0.34, 0.28, 0.23), 0.105)

POSES = {
    "open": dict(c=((0.10, 0.08, 0.05),) * 4, s=(0.16, 0.04, -0.08, -0.22), t=(0.80, 0.25, 0.10, 0.10, 0.10)),
    "flat": dict(c=((0.05, 0.04, 0.03),) * 4, s=(0.10, 0.02, -0.05, -0.14), t=(0.62, 0.10, 0.05, 0.05, 0.0)),
}


def _hand_parts(pose):
    """(lưới, ma trận cục bộ) của bàn tay PHẢI: ngón chỉ +y, lòng tay hướng +z, ngón cái phía +x, cổ tay ở gốc."""
    pose = POSES[pose] if isinstance(pose, str) else pose
    C, Sp, Tt = np.asarray(pose["c"], float), np.asarray(pose["s"], float), np.asarray(pose["t"], float)
    parts = [(_palm(), np.eye(4)), (_wrist(), np.eye(4)), (_thenar(), T((0.22, 0.34, 0.05)))]
    marks = {}
    for i, (name, x, y, Ls, r) in enumerate(FINGERS):
        M = T((x, y, 0.0)) @ Rz(-Sp[i])
        rads = (r, r * 0.92, r * 0.86, r * 0.80)
        joints = []
        for j in range(3):
            M = M @ Rx(C[i][j])
            joints.append(apply(M, (0, 0, 0)))
            parts.append((_capsule(round(Ls[j], 4), round(rads[j], 4), round(rads[j + 1], 4)), M @ S((1, 1, 0.88))))
            M = M @ T((0, Ls[j], 0))
        joints.append(apply(M, (0, 0, 0)))
        marks[name] = joints
    (bx, by, bz), Ls, r = THUMB
    phi, lift, f1, f2, b1 = Tt
    M = T((bx, by, bz)) @ Rz(-phi) @ Rx(lift)
    rads = (r, r * 0.92, r * 0.86, r * 0.80)
    joints = []
    for j in range(3):
        if j == 1:
            M = M @ Rz(-b1) @ Rx(f1)
        elif j == 2:
            M = M @ Rx(f2)
        joints.append(apply(M, (0, 0, 0)))
        parts.append((_capsule(round(Ls[j], 4), round(rads[j], 4), round(rads[j + 1], 4)), M @ S((1, 1, 0.9))))
        M = M @ T((0, Ls[j], 0))
    joints.append(apply(M, (0, 0, 0)))
    marks["thumb"] = joints
    return parts, marks


def _bake(parts, pre=np.eye(4), offset=0.0):
    out = []
    for mesh, M in parts:
        A = np.asarray(pre, float) @ np.asarray(M, float)
        v = mesh.vertices.astype(float)
        n = mesh.normals.astype(float)
        if offset:
            v = v + n * offset
        v = v @ A[:3, :3].T + A[:3, 3]
        nn = n @ np.linalg.inv(A[:3, :3])
        nn /= np.maximum(np.linalg.norm(nn, axis=1, keepdims=True), 1e-9)
        out.append(Mesh(v, nn, mesh.indices))
    return _merge(out)


@lru_cache(maxsize=4)
def skin_mesh(pose="flat"):
    return _bake(_hand_parts(pose)[0])


# ---------------------------------------------------------------- MỚI: xương bàn tay + nhẫn
@lru_cache(maxsize=4)
def bones_mesh(pose="flat"):
    """Bộ xương bàn tay trong khung cục bộ của tay: đốt ngón nối đúng các khớp của mô hình tay,
    5 xương bàn, 8 xương cổ tay, đầu xương quay / xương trụ. Bán kính nhỏ hơn đốt da để nằm gọn bên trong."""
    _, marks = _hand_parts(pose)
    parts = []
    knuckle = sphere_mesh(1.0, 14)

    def bone(p, q, r0, r1):
        p, q = np.asarray(p, float), np.asarray(q, float)
        d = q - p
        L = np.linalg.norm(d)
        s = np.linspace(0, 1, 7)
        P = p + d * (0.10 + 0.80 * s)[:, None]
        rr = r0 + (r1 - r0) * s
        rr = rr * (1 + 0.28 * (np.abs(s - 0.5) * 2) ** 3)          # đầu xương phình, thân thon
        parts.append(tube_along(P, rr, 10))
        for c, r in ((p + d * 0.08, r0 * 1.12), (q - d * 0.08, r1 * 1.12)):
            parts.append(Mesh(knuckle.vertices * r + c, knuckle.normals, knuckle.indices))
        return L

    carp = {"index": (0.17, 0.20), "middle": (0.05, 0.22), "ring": (-0.07, 0.21), "little": (-0.17, 0.19)}
    for name, *_ in FINGERS:
        J = marks[name]
        bx, by = carp[name]
        bone((bx, by, -0.01), J[0], 0.040, 0.036)                   # xương bàn
        bone(J[0], J[1], 0.034, 0.030)                              # đốt gần
        bone(J[1], J[2], 0.029, 0.026)                              # đốt giữa
        bone(J[2], J[3] - (J[3] - J[2]) * 0.25, 0.025, 0.020)       # đốt xa
    J = marks["thumb"]
    bone((0.22, 0.16, 0.0), J[1], 0.042, 0.037)                      # xương bàn ngón cái
    bone(J[1], J[2], 0.036, 0.031)
    bone(J[2], J[3] - (J[3] - J[2]) * 0.25, 0.030, 0.024)
    for i, (x, y) in enumerate([(-0.16, 0.06), (-0.05, 0.05), (0.06, 0.05), (0.17, 0.06),
                                (-0.14, 0.14), (-0.03, 0.14), (0.08, 0.14), (0.19, 0.13)]):
        r = 0.050 + 0.008 * hsh(i, 3)
        parts.append(Mesh(knuckle.vertices * np.array([r * 1.15, r, r * 0.9], np.float32) + (x, y, 0.0),
                          knuckle.normals, knuckle.indices))
    bone((-0.13, -0.62, 0.0), (-0.12, -0.03, 0.0), 0.055, 0.060)    # xương trụ
    bone((0.10, -0.62, 0.0), (0.09, -0.03, 0.0), 0.062, 0.078)      # xương quay
    return _merge(parts)


@lru_cache(maxsize=4)
def ring_mesh(pose="flat"):
    """Nhẫn quanh đốt gần của ngón áp út."""
    _, marks = _hand_parts(pose)
    J = marks["ring"]
    c = J[0] + (J[1] - J[0]) * 0.45
    ax = (J[1] - J[0]) / np.linalg.norm(J[1] - J[0])
    e1 = np.cross(ax, Z3)
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(ax, e1)
    th = np.linspace(0, 2 * math.pi, 36, endpoint=False)
    P = c + 0.098 * (np.cos(th)[:, None] * e1 + 0.9 * np.sin(th)[:, None] * e2)
    return tube_along(P, 0.022, 10, closed=True)


def ring_center(pose="flat"):
    _, marks = _hand_parts(pose)
    J = marks["ring"]
    return J[0] + (J[1] - J[0]) * 0.45


# tay đặt nằm sấp trên tấm phim (mặt phẳng xz): ngón -> −z (ra xa máy quay), lòng tay úp xuống (−y)
R_FLAT = basis(-X3, -Z3, -Y3)


def xray_hand(m, s3, add, xform, skin_a=0.3, bone=1.0, ring=True, pose="flat", skin_col=SKIN):
    """Bàn tay "nhìn bằng tia X": xương sáng trắng bên trong lớp da bán trong suốt.
    skin_a = 1: tay bình thường; bone = 0: không thấy xương."""
    if bone > 0:
        m.draw(bones_mesh(pose), xform=xform, color=tuple(np.array(C_BONE) * (0.55 + 0.45 * bone)),
               glow=0.75 * bone, alpha=1.0)
    if ring:
        m.draw(ring_mesh(pose), xform=xform, color=(1.25, 1.15, 0.85), metal=0.9, glow=0.5 * bone, alpha=1.0)
    if skin_a > 0.01:
        m.draw(skin_mesh(pose), xform=xform, color=skin_col, metal=0.1, alpha=min(1.0, skin_a))


def flatten(xform, y=0.012):
    """Ép một vật xuống mặt phẳng y = const (bóng chiếu song song từ trên xuống) -> "ảnh trên phim"."""
    return T((0.0, y, 0.0)) @ S((1.0, 0.002, 1.0)) @ np.asarray(xform, np.float32)


# ---------------------------------------------------------------- MỚI: ống tia X (đứng dọc trục y)
CATH_Y = 1.55            # đáy chén catốt
FIL = np.array([0.0, 1.40, 0.0])     # dây nung
TGT_C = np.array([0.0, -1.25, 0.0])  # tâm khối vonfram
TGT_TILT = 0.62          # góc vát mặt anốt (rad) -> mặt nhìn lên và sang phải
TGT_HALF = 0.25
TGT_N = np.array([math.sin(TGT_TILT), math.cos(TGT_TILT), 0.0])
# điểm electron (bay thẳng xuống theo x = 0) chạm mặt vát
_fc = TGT_C + TGT_N * TGT_HALF
HIT = np.array([0.0, _fc[1] - TGT_N[0] * (0.0 - _fc[0]) / TGT_N[1], 0.0])
XRAY_DIR = np.array([1.0, -0.12, 0.0]) / math.hypot(1.0, 0.12)   # hướng chính chùm tia X (qua cửa sổ bên phải)
WINDOW = np.array([1.30, -1.38, 0.0])
DISC_C = np.array([-0.62, -1.38, 0.0])      # anốt quay (khung 4): electron chạm mép đĩa ở bán kính 0,62
DISC_R, DISC_H = 0.95, 0.16


@lru_cache(maxsize=1)
def tube_meshes():
    glass = lathe(((0.001, -3.30), (0.40, -3.25), (0.44, -2.60), (0.62, -2.15), (1.10, -1.55), (1.34, -0.60),
                   (1.34, 0.55), (1.10, 1.45), (0.60, 2.10), (0.44, 2.60), (0.40, 3.25), (0.001, 3.30)), 48)
    cup = lathe(((0.001, 0.30), (0.30, 0.30), (0.36, 0.20), (0.36, -0.10), (0.27, -0.12), (0.24, 0.10),
                 (0.001, 0.12)), 32)
    rod_c = cylinder_mesh(0.07, 1.6, 16)
    fil = helix_tube(0.055, 0.016, 7, 0.34, 8)
    rod_a = cylinder_mesh(0.27, 1.9, 32)
    tgt = box_mesh((0.70, 2 * TGT_HALF, 0.62), 0.03)
    disc = cylinder_mesh(DISC_R, DISC_H, 56)
    stem = cylinder_mesh(0.12, 1.9, 20)
    house = lathe(((0.001, -3.0), (1.55, -3.0), (1.62, -2.6), (1.62, 2.6), (1.55, 3.0), (0.001, 3.0)), 48)
    return dict(glass=glass, cup=cup, rod_c=rod_c, fil=fil, rod_a=rod_a, tgt=tgt, disc=disc, stem=stem, house=house)


def heat_color(h):
    """Màu kim loại nóng: 0 xám -> đỏ -> cam -> vàng trắng."""
    stops = [(0.0, C_W), (0.35, (1.2, 0.25, 0.08)), (0.65, (1.6, 0.65, 0.12)), (1.0, (1.9, 1.6, 0.9))]
    h = min(1.0, max(0.0, h))
    for (a, ca), (b, cb) in zip(stops, stops[1:]):
        if h <= b:
            k = (h - a) / (b - a)
            return tuple(ca[i] + (cb[i] - ca[i]) * k for i in range(3))
    return stops[-1][1]


def xray_tube(m, s3, add, u, pos=(0, 0, 0), a=1.0, fil=1.0, heat=0.0, rotating=0.0, spin=0.0, glass=0.16,
              oil=0.0, signs=0.0):
    """Ống tia X đứng: catốt (chén + dây nung) ở trên, anốt vonfram vát ở dưới. rotating: 0 -> 1 đổi anốt
    cố định thành đĩa quay; spin: góc quay đĩa; heat: độ nóng điểm va chạm; fil: độ nung dây; oil: lớp dầu."""
    P = np.asarray(pos, float)
    M = tube_meshes()
    TP = T(P)
    # catốt
    m.draw(M["rod_c"], xform=TP @ T((0, CATH_Y + 0.95, 0)), color=(0.70, 0.72, 0.78), metal=0.8, alpha=a)
    m.draw(M["cup"], xform=TP @ T((0, CATH_Y - 0.2, 0)), color=(0.78, 0.80, 0.86), metal=0.85, alpha=a)
    fcol = np.array(heat_color(0.30 + 0.45 * fil)) if fil > 0 else np.array(C_W)
    m.draw(M["fil"], xform=TP @ T(FIL) @ Rz(math.pi / 2), color=tuple(fcol), glow=1.2 * fil, alpha=a)
    if fil > 0:
        s3.glow(add, P + FIL, 0.9, np.array([1.4, 0.45, 0.10]) * 0.55 * fil * a)
    # anốt
    if rotating < 1:
        k = 1 - rotating
        m.draw(M["rod_a"], xform=TP @ T((0.05, -2.30, 0)), color=C_CU, metal=0.7, alpha=a * k if k < 1 else a)
        hc = np.array(heat_color(heat))
        m.draw(M["tgt"], xform=TP @ T(TGT_C) @ Rz(-TGT_TILT), color=tuple(hc), metal=0.6, glow=0.9 * heat,
               alpha=a * k if k < 1 else a)
        if heat > 0:
            s3.glow(add, P + HIT, 0.5 + 1.6 * heat, np.array([1.5, 0.55, 0.12]) * 0.6 * heat * a * k)
    if rotating > 0:
        k = rotating
        m.draw(M["stem"], xform=TP @ T(DISC_C + (0, -1.0, 0)), color=(0.60, 0.62, 0.68), metal=0.8, alpha=a * k
               if k < 1 else a)
        m.draw(M["disc"], xform=TP @ T(DISC_C) @ Ry(spin), color=C_W, metal=0.75, alpha=a * k if k < 1 else a)
        top = P + DISC_C + (0, DISC_H / 2 + 0.01, 0)
        for j in range(12):                                   # vạch trên mặt đĩa cho thấy đĩa quay
            ang = spin + j * math.pi / 6
            d = np.array([math.cos(ang), 0, -math.sin(ang)])
            s3.line(top + d * 0.25, top + d * 0.85, (0.35, 0.36, 0.40), px=2.5, a=0.8 * k * a)
        if heat > 0:                                          # vệt nóng: vòng tròn đỏ trải theo đường electron chạm
            hit_ang = 0.0                                     # điểm chạm ở phía +x của tâm đĩa
            for j in range(60):
                back = j / 60 * 2 * math.pi
                ang = hit_ang + back
                q = top + np.array([math.cos(ang), 0, -math.sin(ang)]) * 0.62
                f = math.exp(-back * 0.55)
                s3.glow(add, q, 0.18, np.array([1.5, 0.35, 0.08]) * 0.5 * heat * f * k * a, min_px=3)
            s3.glow(add, top + (0.62, 0, 0), 0.9, np.array([1.6, 0.9, 0.3]) * 0.45 * heat * k * a)
    # vỏ thuỷ tinh + cửa sổ
    m.draw(M["glass"], xform=TP, color=C_GLASS, metal=0.9, alpha=glass * a)
    s3.glow(add, P + WINDOW, 0.5, C_X * 0.10 * a)
    if oil > 0:
        m.draw(M["house"], xform=TP, color=(0.95, 0.62, 0.18), metal=0.3, alpha=0.10 * oil * a)
        for j in range(6):
            yy = -2.6 + j * 1.0 + 0.3 * math.sin(u * 1.5 + j)
            th = np.linspace(0, 2 * math.pi, 50)
            r = 1.48 + 0.04 * np.sin(th * 5 + u * 3 + j)
            Q = np.stack([r * np.cos(th), yy + 0.05 * np.sin(th * 3 + u * 2), r * np.sin(th)], 1) + P
            s3.strip(Q, np.array([1.2, 0.75, 0.25]), px=2.0, a=0.35 * oil * a)
    if signs > 0:
        pass


def hit_point(rotating=0.0):
    if rotating >= 0.5:
        return DISC_C + np.array([0.62, DISC_H / 2, 0.0])
    return HIT


def electrons(m, s3, add, u, pos=(0, 0, 0), stream=1.0, cloud=1.0, n=28, a=1.0, speed=0.85, rotating=0.0):
    """Electron: đám mây quanh dây nung (cloud) và dòng hạt tăng tốc xuống anốt (stream)."""
    P = np.asarray(pos, float)
    if cloud > 0:
        for i in range(14):
            ang = 2 * math.pi * hsh(i) + u * (0.8 + hsh(i, 1))
            r = 0.16 + 0.10 * math.sin(u * 2.3 + i)
            q = P + FIL + np.array([r * math.cos(ang), -0.05 - 0.10 * hsh(i, 2) + 0.04 * math.sin(u * 3 + i),
                                    r * math.sin(ang) * 0.8])
            dot(m, s3, add, q, C_ELE, r=0.035, a=cloud * a * (0.6 + 0.4 * hsh(i, 4)))
    if stream > 0:
        top = FIL + (0, -0.12, 0)
        bot = hit_point(rotating)
        for i in range(n):
            s = (u * speed + i / n) % 1.0
            e = s ** 1.7                                        # tăng tốc dần
            jit = np.array([0.08 * math.sin(i * 2.1), 0.0, 0.08 * math.cos(i * 1.7)]) * (1 - e)
            q = P + top + (bot - top) * e + jit
            dot(m, s3, add, q, C_ELE, r=0.04, a=stream * a)
            back = P + top + (bot - top) * max(0.0, (s - 0.06)) ** 1.7 + jit
            s3.line(back, q, tuple(np.minimum(C_ELE, 1)), px=2.5, a=0.5 * stream * a * e)


def xrays(s3, add, u, pos=(0, 0, 0), a=1.0, n=11, spread=0.55, reach=4.2, rotating=0.0, color=C_X, t0=0.0):
    """Tia X toả ra hình nón từ điểm va chạm, chủ yếu theo XRAY_DIR (qua cửa sổ)."""
    if a <= 0:
        return
    P = np.asarray(pos, float) + hit_point(rotating)
    base = math.atan2(XRAY_DIR[1], XRAY_DIR[0])
    s3.glow(add, P, 0.7 + 0.25 * math.sin(u * 20), np.asarray(color) * 0.6 * a)
    for i in range(n):
        ang = base + spread * (i / (n - 1) - 0.5) * 2
        dz = 0.35 * math.sin(i * 1.9)
        d = np.array([math.cos(ang), math.sin(ang), dz])
        d /= np.linalg.norm(d)
        s3.beam(add, P, P + d * reach, 0.10, np.asarray(color) * 0.07 * a)
        for j in range(2):
            ph = ((u - t0) * 0.9 + hsh(i, j) + j * 0.5) % 1.0
            photon(s3, add, P + d * (0.4 + reach * ph), d, color, u, a=a * (1 - ph) * min(1.0, ph * 5),
                   length=0.7, lam=0.13, amp=0.055, px=3.0)


# ---------------------------------------------------------------- MỚI: thẻ công thức có chỉ số trên
@lru_cache(maxsize=8)
def exp_card(base="I = I₀·e", sup="−μx", size=58, label=None):
    """Như core.the_chu.formula_card, thêm phần mũ (sup) nhỏ và nâng cao sau `base` (Inter có đủ glyph)."""
    from PIL import Image, ImageDraw
    from core import the_chu as TC
    from core.engine import RS, _font
    face = _font(TC.INTER, int(size * RS))
    supf = _font(TC.INTER, int(size * 0.62 * RS))
    small = _font(TC.INTER_MED, int(max(24, size * 0.5) * RS))
    wb = face.getlength(base)
    ws = supf.getlength(sup)
    l, t, r, b = face.getbbox("I₀e")
    th = b - t
    rise = int(size * 0.42 * RS)
    tw = wb + ws + 6 * RS
    lab_h = 0
    if label:
        lb = small.getbbox(label.upper())
        tw = max(tw, lb[2] - lb[0])
        lab_h = small.getbbox("Ag")[3] + 10 * RS
    pad, bar = 30 * RS, 12 * RS
    ww, hh = int(tw + 2 * pad + bar), int(th + 2 * pad + lab_h + rise * 0.6)
    im = Image.new("RGBA", (ww, hh), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, ww - 1, hh - 1), radius=16 * RS, fill=(250, 250, 250, 255))
    d.rounded_rectangle((0, 0, bar + 16 * RS, hh - 1), radius=16 * RS, fill=TC.RED)
    d.rectangle((bar, 0, bar + 16 * RS, hh - 1), fill=(250, 250, 250, 255))
    if label:
        d.text((bar + pad, pad * 0.7), label.upper(), font=small, fill=(150, 30, 40))
    yb = pad + lab_h + rise * 0.6 + th
    d.text((bar + pad, yb), base, font=face, fill=TC.INK_DARK, anchor="ls")
    d.text((bar + pad + wb + 4 * RS, yb - rise), sup, font=supf, fill=TC.INK_DARK, anchor="ls")
    return TC._finish(TC._shadow(im, 16, (0, 10), .5))


# ---------------------------------------------------------------- 2D: thanh, đồng hồ, bảng điều khiển
def bar2d(img, x0, x1, y, h, frac, col, a=1.0, bg=(0.12, 0.13, 0.18)):
    img.put(RECT, (x0 + x1) / 2, y, (x1 - x0) / 2, h / 2, bg, 0.9 * a, z=h / 2)
    if frac > 0:
        xe = x0 + (x1 - x0) * min(1.0, frac)
        img.put(RECT, (x0 + xe) / 2, y, max(1.0, (xe - x0) / 2), h / 2 - 3, col, a, z=h / 2 - 3)


def ring2d(img, c, r, col, a=1.0, width=4, frac=1.0, start=-math.pi / 2, n=64):
    th = np.linspace(start, start + 2 * math.pi * frac, max(3, int(n * frac) + 1))
    P = [(c[0] + r * math.cos(t), c[1] + r * math.sin(t)) for t in th]
    for p, q in zip(P, P[1:]):
        draw_line(img, p, q, col, width, a)
