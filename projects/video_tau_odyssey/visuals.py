"""Đạo cụ riêng của video "Tàu Odyssey ngừng hoạt động".

- Cảnh thật (NASA): chuỗi ảnh cắt sẵn bằng chuan_bi_canh_that.py, ảnh tĩnh chạy Ken Burns, dòng ghi nguồn.
- Phụ đề tiếng Việt theo lời đọc: cum() tính mốc từ số tiếng (3,5 tiếng/s); sau khi có voice, CUES ở video.py
  kéo mốc khớp lời thật.
- Mô hình 3D tàu Odyssey (thân vàng, cánh pin, đĩa ăng-ten, cần GRS) với 4 bánh đà bên trong (chế độ nhìn xuyên).

Màu cố định: thân vàng đồng, pin xanh đậm, Sao Hỏa đỏ cam, bánh đà tốt xanh ngọc / hỏng đỏ,
mũi tên quay của bánh vàng, của thân tàu trắng xanh, hydrazine tím nhạt.
Trục: x phải, y lên, z về phía máy quay. Ma trận T/S/R chép theo video trước (không import chéo).
"""

import math
import re
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter, ImageOps

from core.engine import IMAGE, W, H, blit, size_of
from core.khong_gian import Scene3
from core.luoi_3d import Mesh3D
from core.the_chu import ghi_nguon, phu_de, phu_de_in
from geometry.hinh_hoc import Mesh, _merge, box_mesh, cylinder_mesh, sphere_mesh, tube_along
from geometry.hinh_hoc import lathe as _lathe


def lathe(profile, n=32):
    """lathe của thư viện có lru_cache → đổi list sang tuple."""
    return _lathe(tuple(tuple(float(v) for v in p) for p in profile), n)

Image.MAX_IMAGE_PIXELS = None
ASSETS = Path(__file__).resolve().parent / "assets"
FPS_SRC = 30000 / 1001

# ---------------------------------------------------------------- màu
C_GOLD = (1.00, 0.66, 0.22)
C_PANEL = (0.10, 0.16, 0.42)
C_FRAME = (0.78, 0.80, 0.86)
C_WHITE = (0.92, 0.93, 0.96)
C_MARS = (0.85, 0.38, 0.20)
C_OK = (0.25, 0.95, 0.85)
C_BAD = (1.30, 0.22, 0.20)
C_SPIN = (1.30, 0.95, 0.25)
C_SHIP = (0.70, 0.90, 1.30)
C_FUEL = (0.75, 0.55, 1.05)
C_ICE = (0.70, 0.90, 1.10)
C_SOIL = (0.62, 0.30, 0.18)


def mix(a, b, k):
    k = min(1.0, max(0.0, k))
    return tuple(np.asarray(a, float) * (1 - k) + np.asarray(b, float) * k)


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


def R_axis(axis, t):
    """Quay góc t quanh trục bất kỳ (Rodrigues)."""
    a = np.asarray(axis, float)
    a = a / np.linalg.norm(a)
    K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
    R3 = np.eye(3) + math.sin(t) * K + (1 - math.cos(t)) * K @ K
    m = np.eye(4, dtype=np.float32)
    m[:3, :3] = R3
    return m


def align_y(axis):
    """Ma trận quay đưa trục y của lưới về hướng axis."""
    a = np.asarray(axis, float)
    a = a / np.linalg.norm(a)
    y = np.array([0.0, 1.0, 0.0])
    v = np.cross(y, a)
    s = np.linalg.norm(v)
    if s < 1e-8:
        return np.eye(4, dtype=np.float32) if a[1] > 0 else Rx(math.pi)
    return R_axis(v, math.atan2(s, float(np.dot(y, a))))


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


def win(u, t0, t1, f=0.35):
    """Độ hiện của một cảnh trong [t0, t1]: mờ vào f giây, mờ ra f giây."""
    return smooth(seg(u, t0, t0 + f)) * (1 - smooth(seg(u, t1 - f, t1)))


def scene(cam, fog0=10, fog1=80):
    return Mesh3D(cam, fog0, fog1), Scene3(cam, fog0, fog1)


def flush(img, m, s3):
    m.flush(img)
    s3.flush(img)


# =====================================================================  CẢNH THẬT
def _ra_layer(im):
    im = im.convert("RGBA")
    im.info["scale"] = 1
    return im


@lru_cache(maxsize=1)
def _so_hinh(ten):
    return len(list((ASSETS.parent / "build" / ("clip_" + ten)).glob("*.jpg")))


@lru_cache(maxsize=150)
def _hinh_clip(ten, i):
    return _ra_layer(Image.open(ASSETS.parent / "build" / ("clip_" + ten) / ("%04d.jpg" % (i + 1))))


def clip(img, ten, u, t0, t1, toc=1.0, zoom=(1.0, 1.05), a=1.0, f=0.3, y=H / 2, scale=1.0, dx=0.0):
    """Phát cảnh thật toàn màn hình trong [t0, t1]; toc < 1 là chiếu chậm (dừng ở hình cuối nếu hết)."""
    if u < t0 or u > t1:
        return 0.0
    n = _so_hinh(ten)
    if n == 0:
        return 0.0
    i = min(n - 1, int((u - t0) * FPS_SRC * toc))
    al = a * win(u, t0, t1, f)
    k = zoom[0] + (zoom[1] - zoom[0]) * seg(u, t0, t1)
    im = _hinh_clip(ten, i)
    blit(img, im, W / 2 + dx, y, al, k * scale)
    return al


@lru_cache(maxsize=12)
def _anh(ten, cx, cy, crop):
    """Cắt ảnh dọc 9:16 quanh điểm (cx, cy) (tỉ lệ 0..1), crop = bề rộng cắt / bề rộng ảnh; ra 1188×2112."""
    im = Image.open(ASSETS / ten)
    im.draft("RGB", (4000, 4000))
    im = ImageOps.exif_transpose(im).convert("RGB")
    w, h = im.size
    cw = min(w, crop * w)
    ch = cw * 16 / 9
    if ch > h:
        ch, cw = h, h * 9 / 16
    x0 = min(max(0, cx * w - cw / 2), w - cw)
    y0 = min(max(0, cy * h - ch / 2), h - ch)
    im = im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((1188, 2112), Image.LANCZOS)
    return _ra_layer(im)


def anh(img, ten, u, t0, t1, cx=0.5, cy=0.5, crop=1.0, z=(0.92, 1.0), pan=(0.0, 0.0), a=1.0, f=0.35):
    """Ảnh tĩnh Ken Burns: phóng từ z[0] tới z[1] (1188 px × z ≥ 1080 luôn kín khung), lia pan px."""
    if u < t0 or u > t1:
        return 0.0
    p = smooth(seg(u, t0, t1)) * 0.6 + seg(u, t0, t1) * 0.4
    k = z[0] + (z[1] - z[0]) * p
    al = a * win(u, t0, t1, f)
    blit(img, _anh(ten, cx, cy, crop), W / 2 + pan[0] * (p - 0.5), H / 2 + pan[1] * (p - 0.5), al, k)
    return al


@lru_cache(maxsize=1)
def _toi():
    g = np.linspace(0, 1, 480)[:, None]
    al = (np.clip((g - 0.0) / 1.0, 0, 1) ** 1.4 * 190).astype(np.uint8)
    im = Image.new("RGBA", (8, 480), (0, 0, 0, 255))
    im.putalpha(Image.fromarray(np.repeat(al, 8, axis=1)))
    im.info["scale"] = 1
    return im


def toi_duoi(img, a=1.0):
    """Lớp tối dần phía dưới để phụ đề nổi trên ảnh thật."""
    img.put(IMAGE, W / 2, 1920 - 470, W / 2 + 2, 470, (1, 1, 1), a, image=_toi())


def nguon(img, text, a=1.0):
    """Dòng ghi nguồn nhỏ góc dưới trái (bắt buộc mỗi lần cảnh thật hiện)."""
    if a <= 0.01:
        return
    im = ghi_nguon(text)
    w, h = size_of(im)
    blit(img, im, 70 + w / 2, 1540, a)


def chan_troi(img, u, t0, t1, a=1.0, f=0.5):
    """Dải đường chân trời Sao Hỏa (ảnh thật Odyssey/THEMIS), phóng to giữa màn hình, lia ngang."""
    if u < t0 or u > t1:
        return 0.0
    n = _so_hinh("chan_troi")
    i = min(n - 1, int((u - t0) * FPS_SRC * 0.9))
    al = a * win(u, t0, t1, f)
    im = _hinh_clip("chan_troi", i)
    k = 1.25 + 0.08 * seg(u, t0, t1)
    blit(img, im, W / 2 + 300 - 600 * smooth(seg(u, t0, t1)), H / 2 - 60, al, k)
    return al


# =====================================================================  PHỤ ĐỀ
PD_Y = 1250


def so_tieng(s):
    s = re.sub(r"[\[\]]", "", s)
    try:
        from tools.chuan_hoa_vb import chuan_hoa      # đọc số thành chữ để đếm đúng số tiếng
        s = chuan_hoa(s)
    except Exception:
        pass
    n = 0
    for w in re.split(r"[\s\-–]+", s):
        w = re.sub(r"[^\wÀ-ỹ]", "", w.lower())
        if w:
            n += {"odyssey": 3, "hydrazine": 3, "nasa": 2}.get(w, 1)
    return n


def cum(t_bat_dau, cac_cau, nhip=3.5):
    """[(chữ, ...)] → [(chữ, t0, t1)] theo số tiếng; t_bat_dau = giây hoạt hình của tiếng đầu."""
    out, t = [], t_bat_dau
    for c in cac_cau:
        d = so_tieng(c) / nhip
        out.append((c, t, t + d))
        t += d
    return out


def _gon(c):
    """Bỏ dấu chấm/phẩy cuối cụm (phụ đề Shorts không cần), giữ dấu hỏi."""
    return c.rstrip().rstrip(".,;:").rstrip()


def phu_de_khung(img, u, ds, y=PD_Y, size=74, lead=0.08):
    for i, (c, t0, t1) in enumerate(ds):
        c = _gon(c)
        t_end = ds[i + 1][1] if i + 1 < len(ds) else t1 + 0.6
        if t0 - lead <= u < t_end - lead:
            phu_de_in(img, phu_de(c, size), 540, y, u, t0 - lead, t_end - lead)


def nhan(img, cam, p, text, u, t0, t1=None, dx=0, dy=-80, size=40, a=1.0):
    """Nhãn chỉ vào vật 3D, cùng kiểu chữ phụ đề; kẹp trong vùng an toàn."""
    if u < t0 or (t1 is not None and u > t1):
        return
    x, y, z = cam.p(p)
    if z <= 0:
        return
    im = phu_de(text, size, width=700)
    half = size_of(im)[0] / 2
    xx = min(max(x + dx, half + 90), W - half - 90)
    yy = min(max(y + dy, 560), 1080)          # tránh vùng chữ lớn trên cùng và phụ đề dưới
    k = 1.0 if t1 is None else 1 - seg(u, t1 - 0.25, t1)
    phu_de_in(img, im, xx, yy, u, t0, None, a=a * k)


# =====================================================================  NỀN VŨ TRỤ 3D
@lru_cache(maxsize=None)
def stars_mesh(n=420, R=70.0):
    parts = []
    for i in range(n):
        th = 2 * math.pi * hsh(i, 1)
        ph = math.acos(2 * hsh(i, 2) - 1)
        p = np.array([math.sin(ph) * math.cos(th), math.cos(ph), math.sin(ph) * math.sin(th)]) * R
        r = 0.05 + 0.09 * hsh(i, 3) ** 3
        b = sphere_mesh(r, 6)
        parts.append(Mesh((b.vertices + p).astype(np.float32), b.normals, b.indices))
    return _merge(parts)


@lru_cache(maxsize=None)
def mars_mesh():
    return sphere_mesh(1.0, 72)


BASE = Rz(1.15) @ Ry(0.0)       # dựng tàu chéo dọc để vừa khung 9:16


def space(m, mars=False, mars_pos=(-16.0, -22.0, -55.0), mars_r=12.0, a=1.0):
    m.draw(stars_mesh(), color=(1.0, 1.0, 1.0), glow=1.0, alpha=a)
    if mars:
        m.draw(mars_mesh(), xform=T(mars_pos) @ S(mars_r), color=C_MARS, metal=0.05, alpha=a)


# =====================================================================  TÀU ODYSSEY
WHEELS = [  # (vị trí trong thân, trục quay)
    ((0.22, -0.18, 0.05), (1.0, 0.0, 0.0)),
    ((-0.22, -0.18, 0.05), (0.0, 1.0, 0.0)),
    ((0.0, 0.18, -0.22), (0.0, 0.0, 1.0)),
    ((0.0, 0.20, 0.22), (1.0, 1.0, 1.0)),   # bánh xiên (dự phòng)
]
BUS = (1.1, 0.9, 1.0)


@lru_cache(maxsize=None)
def bus_mesh():
    return box_mesh(BUS, 0.06)


@lru_cache(maxsize=None)
def array_mesh():
    parts = []
    for k in range(3):
        b = box_mesh((0.82, 0.03, 1.3), 0.0)
        parts.append(Mesh((b.vertices + np.array([-1.0 - 0.86 * k, 0.0, 0.0], np.float32)).astype(np.float32),
                          b.normals, b.indices))
    return _merge(parts)


@lru_cache(maxsize=None)
def array_frame():
    pts = []
    for k in range(4):
        x = -0.57 - 0.86 * k
        pts.append(tube_along(((x, 0, -0.66), (x, 0, 0.66)), 0.018, 6))
    pts.append(tube_along(((-0.55, 0, 0), (-0.6, 0, 0)), 0.03, 8))
    for z in (-0.66, 0.66):
        pts.append(tube_along(((-0.57, 0, z), (-3.15, 0, z)), 0.018, 6))
    return _merge(pts)


@lru_cache(maxsize=None)
def dish_mesh():
    prof = [(0.0, 0.0), (0.2, 0.012), (0.4, 0.05), (0.58, 0.11), (0.62, 0.13)]
    return lathe(prof, 40)


@lru_cache(maxsize=None)
def mast_mesh():
    return tube_along(((0.25, 0.45, -0.2), (0.35, 1.05, -0.25)), 0.035, 8)


@lru_cache(maxsize=None)
def boom_mesh():
    a, b = np.array([0.55, 0.25, 0.25]), np.array([3.4, 0.55, 0.25])
    parts = [tube_along((a, b), 0.022, 6), tube_along((a + (0, 0.1, 0), b + (0, 0.05, 0)), 0.012, 6)]
    for k in range(1, 9):
        p = a + (b - a) * k / 9
        parts.append(tube_along((p, p + (0, 0.1, 0)), 0.01, 5))
    c = cylinder_mesh(0.11, 0.22, 20)
    parts.append(Mesh((c.vertices @ Rz(math.pi / 2)[:3, :3].T + b).astype(np.float32),
                      (c.normals @ Rz(math.pi / 2)[:3, :3].T).astype(np.float32), c.indices))
    return _merge(parts)


@lru_cache(maxsize=None)
def nozzle_mesh():
    return lathe([(0.02, 0.0), (0.05, -0.05), (0.09, -0.16)], 20)


NOZZLES = [(0.48, -0.45, 0.42), (-0.48, -0.45, 0.42), (0.48, -0.45, -0.42), (-0.48, -0.45, -0.42)]


@lru_cache(maxsize=None)
def wheel_mesh():
    r, h = 0.15, 0.06
    parts = [cylinder_mesh(r, h, 32), cylinder_mesh(0.03, 0.16, 12)]
    for k in range(3):     # vạch trên mặt bánh để thấy bánh quay
        b = box_mesh((0.2, 0.012, 0.03), 0.0)
        R3 = Ry(k * math.pi / 3)[:3, :3]
        parts.append(Mesh((b.vertices @ R3.T + np.array([0, h / 2 + 0.004, 0], np.float32)).astype(np.float32),
                          (b.normals @ R3.T).astype(np.float32), b.indices))
    return _merge(parts)


@lru_cache(maxsize=None)
def tank_mesh():
    return sphere_mesh(0.26, 36)


def ve_tau(m, X, a=1.0, xray=0.0, wheels=None, spin=None, glow_wheel=None, tank=0.0, fuel=1.0, dish_rot=0.0):
    """Vẽ tàu theo ma trận X. xray 0..1: thân trong suốt dần, lộ bánh đà (và bình nhiên liệu nếu tank > 0).
    wheels: list màu 4 bánh; spin: list góc quay 4 bánh; glow_wheel: list độ sáng."""
    bus_a = a * (1 - 0.78 * xray)
    m.draw(array_mesh(), xform=X, color=C_PANEL, metal=0.55, alpha=a, glow=0.05)
    m.draw(array_frame(), xform=X, color=C_FRAME, metal=0.7, alpha=a)
    m.draw(mast_mesh(), xform=X, color=C_FRAME, metal=0.6, alpha=a)
    m.draw(dish_mesh(), xform=X @ T((0.35, 1.08, -0.25)) @ Rz(-0.5 + dish_rot) @ Rx(0.25), color=C_WHITE,
           metal=0.3, alpha=a)
    m.draw(boom_mesh(), xform=X, color=C_FRAME, metal=0.6, alpha=a)
    for p in NOZZLES:
        m.draw(nozzle_mesh(), xform=X @ T(p), color=(0.55, 0.56, 0.6), metal=0.8, alpha=a)
    if xray > 0.01:
        for i, (p, ax) in enumerate(WHEELS):
            col = wheels[i] if wheels else C_OK
            ang = spin[i] if spin else 0.0
            g = glow_wheel[i] if glow_wheel else 0.2
            Xw = X @ T(p) @ align_y(ax) @ Ry(ang)
            m.draw(wheel_mesh(), xform=Xw, color=col, metal=0.5, glow=g, alpha=a * smooth(xray))
        if tank > 0.01:
            m.draw(tank_mesh(), xform=X @ T((0.0, -0.02, 0.0)), color=(0.85, 0.9, 1.0), metal=0.6,
                   alpha=0.35 * a * tank)
            lv = max(0.02, fuel)
            m.draw(sphere_mesh(0.22, 24), xform=X @ T((0.0, -0.02, 0.0)) @ S(lv ** 0.33), color=C_FUEL,
                   glow=0.35, alpha=0.8 * a * tank)
    m.draw(bus_mesh(), xform=X, color=C_GOLD, metal=0.85, glow=0.04, alpha=bus_a)


def nozzle_world(X, i, d=0.2):
    return apply(X, np.asarray(NOZZLES[i]) + (0, -0.16 - d, 0))


# =====================================================================  MŨI TÊN CONG (chiều quay)
@lru_cache(maxsize=None)
def arc_mesh(R=0.6, a0=0.0, a1=4.4, r=0.035):
    """Cung tròn trong mặt phẳng xz (quanh trục y) có đầu mũi tên ở a1."""
    th = np.linspace(a0, a1, 48)
    P = np.c_[R * np.cos(th), np.zeros_like(th), R * np.sin(th)]
    tube = tube_along(P, r, 10)
    end = P[-1]
    tg = np.array([-math.sin(a1), 0, math.cos(a1)])
    cone = lathe([(r * 3.2, 0.0), (0.0, r * 7)], 18)
    M = align_y(tg)[:3, :3]
    cone = Mesh((cone.vertices @ M.T + end).astype(np.float32), (cone.normals @ M.T).astype(np.float32),
                cone.indices)
    return _merge([tube, cone])


def ve_cung(m, X, axis, ang, color, R=0.6, a=1.0, flip=False):
    """Mũi tên cong quanh trục axis (toạ độ của X), xoay theo ang để cho thấy chiều quay."""
    M = X @ align_y(axis) @ Ry(ang)
    if flip:
        M = M @ S((1, 1, -1))
    m.draw(arc_mesh(R), xform=M, color=color, glow=0.5, alpha=a)


@lru_cache(maxsize=None)
def axis_arrow(L=1.6):
    shaft = tube_along(((0, -L, 0), (0, L - 0.2, 0)), 0.025, 10)
    cone = lathe([(0.08, 0.0), (0.0, 0.22)], 18)
    cone = Mesh((cone.vertices + np.array([0, L - 0.2, 0], np.float32)).astype(np.float32), cone.normals,
                cone.indices)
    return _merge([shaft, cone])


# =====================================================================  BỘ ĐẾM SỐ KHÔNG GIẬT
def dem_so(img, u, t0, v, n_cho, truoc, sau, y, size=92, t1=None, mau_so=True):
    """Số đang chạy trong câu phụ đề mà không xê dịch: mỗi chữ số nằm trong một ô cố định
    (độ rộng = chữ số rộng nhất), số căn phải trong n_cho ô; chữ trước/sau đứng yên."""
    if u < t0 or (t1 is not None and u >= t1):
        return
    s = "{:,}".format(int(v)).replace(",", ".")
    s = s.rjust(n_cho)
    im_tr = phu_de(truoc, size)
    im_sa = phu_de(sau, size)
    digit = [phu_de(("[%s]" % c) if mau_so else c, size) for c in "0123456789"]
    cw = max(size_of(d)[0] for d in digit) - 48 - 16          # bỏ phần lề bóng hai bên (pad 24 mỗi bên)
    dw = size_of(phu_de("[.]", size))[0] - 48 - 16
    widths = [cw if ch != "." else dw for ch in s]
    wt, ws = size_of(im_tr)[0] - 48, size_of(im_sa)[0] - 48
    gap = size * 0.22
    total = wt + gap + sum(widths) + gap + ws
    x = W / 2 - total / 2
    p = seg(u, t0, t0 + 0.22)
    al = min(1.0, p * 3) * (1.0 if t1 is None else 1 - seg(u, t1 - 0.3, t1))
    sc = 1.12 - 0.12 * (1 - (1 - p) ** 3)
    def put(im, cx):
        blit(img, im, W / 2 + (cx - W / 2) * sc, y, al, sc)
    put(im_tr, x + wt / 2)
    x += wt + gap
    for ch, w in zip(s, widths):
        if ch != " ":
            im = phu_de(("[%s]" % ch) if mau_so else ch, size)
            put(im, x + w / 2)
        x += w
    x += gap
    put(im_sa, x + ws / 2)
