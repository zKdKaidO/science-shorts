"""Đạo cụ riêng của video "Kính Roman chụp 10 triệu ngôi sao".

Phần dùng chung (ma trận, cảnh thật, phụ đề, nền sao, số chạy) chép theo video_tau_odyssey, không import chéo.
Phần riêng: phóng sâu liên tục vào ảnh 13051×7793 của NASA, thiên hà hạt, quầng sao, kính Roman 3D.
Màu cố định: Cepheid vàng; cặp sao che nhau xanh lam + cam; Ngân Hà trắng xanh; Magellan Lớn hồng cam; đường đo vàng.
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
FPS_SRC = 6.0      # video sao biến quang của NASA: 6 hình/giây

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


@lru_cache(maxsize=240)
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
            n += {"roman": 2, "magellan": 3, "leavitt": 2, "cepheid": 3, "hubble": 2, "nasa": 2}.get(w, 1)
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


def can_dong(c, size, width=900):
    """Phụ đề cân dòng: thu hẹp bề rộng tới mức vẫn giữ số dòng, để không rơi một chữ lẻ xuống dòng cuối."""
    im = phu_de(c, size, width=width)
    for w in range(width - 40, 300, -40):
        k = phu_de(c, size, width=w)
        if size_of(k)[1] > size_of(im)[1] + 4:
            break
        im = k
    return im


@lru_cache(maxsize=None)
def _cd(c, size, width=900):
    return can_dong(c, size, width)


def phu_de_khung(img, u, ds, y=PD_Y, size=74, lead=0.08):
    for i, (c, t0, t1) in enumerate(ds):
        c = _gon(c)
        t_end = ds[i + 1][1] if i + 1 < len(ds) else t1 + 0.6
        if t0 - lead <= u < t_end - lead:
            phu_de_in(img, _cd(c, size), 540, y, u, t0 - lead, t_end - lead)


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


# =====================================================================  RIÊNG VIDEO NÀY
NGUON_ROMAN = "Ảnh: NASA, STScI, Caltech/IPAC"
C_CEP = (1.00, 0.80, 0.28)          # sao Cepheid
C_XANH = (0.45, 0.68, 1.00)         # sao nóng trong cặp che nhau
C_CAM = (1.00, 0.52, 0.22)          # sao nguội trong cặp che nhau
C_NGANHA = (0.72, 0.84, 1.00)
C_LMC = (1.00, 0.66, 0.58)
C_DO = (1.00, 0.84, 0.30)           # đường đo khoảng cách

Z_RONG = (3700.0, 1850.0, 925.0, 462.0)     # phải khớp chuan_bi_canh_that.py
_DICH, _DAU = (7583.0, 5723.0), (6600.0, 3650.0)


def _tam(w):
    k = (w - Z_RONG[-1]) / (Z_RONG[0] - Z_RONG[-1])
    return _DICH[0] + (_DAU[0] - _DICH[0]) * k, _DICH[1] + (_DAU[1] - _DICH[1]) * k


@lru_cache(maxsize=4)
def _nac(i):
    return _ra_layer(Image.open(ASSETS / ("zoom_%d.jpg" % i)))


def phong_sau(img, p, a=1.0):
    """Phóng liên tục vào ảnh Roman: p = 0 (rộng nhất) → 1 (sát cụm sao NGC 1916), đều theo lôgarit."""
    if a <= 0:
        return
    p = min(1.0, max(0.0, p))
    w = Z_RONG[0] * (Z_RONG[-1] / Z_RONG[0]) ** p
    cx, cy = _tam(w)
    i = max(k for k, r in enumerate(Z_RONG) if r >= w - 1e-6)
    for k, al in ((i - 1, 1.0), (i, 1.0)):
        if k < 0:
            continue
        if k == i and i > 0:                       # nấc nét hơn hiện dần, không giật
            al = smooth((Z_RONG[i] - w) / (0.12 * Z_RONG[i]))
        elif k == i - 1 and (Z_RONG[i] - w) > 0.12 * Z_RONG[i]:
            continue
        gx, gy = _tam(Z_RONG[k])
        px = W / w                                 # px màn hình trên 1 px ảnh gốc
        blit(img, _nac(k), W / 2 + (gx - cx) * px, H / 2 + (gy - cy) * px, a * al, Z_RONG[k] * px / 1620.0)


def hat(add, cam, P, co, mau, a=1.0):
    """Vẽ nhiều quầng sáng 3D một lần (thiên hà, bụi sao). P (n,3), co (n,), mau (n,3)."""
    if a <= 0.005:
        return
    X, Y, Z = cam.project(P)
    s = np.maximum(1.6, cam.focal * co / np.maximum(Z, 1e-3)) / 2
    ok = (Z > 0.3) & (X > -80) & (X < W + 80) & (Y > -80) & (Y < H + 80) & (s < 500)
    for x, y, r, c in zip(X[ok], Y[ok], s[ok], mau[ok] * a):
        add.put(3, float(x), float(y), float(r), float(r), (float(c[0]), float(c[1]), float(c[2])), 1.0)


@lru_cache(maxsize=None)
def thien_ha_xoan(n=1700, tay=2, seed=3, xoan=3.4):
    """Hạt của một thiên hà xoắn bán kính 1 trong mặt phẳng xz. Trả (P, cỡ, màu)."""
    r_ = np.random.RandomState(seed)
    nb = n // 5
    r = np.concatenate([np.abs(r_.normal(0, 0.11, nb)), 0.10 + 0.9 * r_.rand(n - nb) ** 0.85])
    nhanh = r_.randint(0, tay, n) * 2 * math.pi / tay
    th = nhanh + xoan * np.log(r + 0.12) + r_.normal(0, 0.24, n) * (1.1 - 0.5 * r)
    th[:nb] = r_.rand(nb) * 2 * math.pi
    y = r_.normal(0, 0.016, n)
    y[:nb] = r_.normal(0, 0.05, nb)
    P = np.stack([r * np.cos(th), y, r * np.sin(th)], 1)
    k = np.clip(r * 1.6, 0, 1)[:, None]
    mau = (1 - k) * np.array([1.0, 0.78, 0.50]) + k * np.array([0.50, 0.68, 1.0])
    hong = r_.rand(n) < 0.05
    mau[hong] = (1.0, 0.45, 0.55)
    co = 0.020 + 0.030 * r_.rand(n) ** 3
    sang = (0.10 + 0.22 * r_.rand(n) ** 2)[:, None]
    return P, co, mau * sang


@lru_cache(maxsize=None)
def thien_ha_meo(n=520, seed=8):
    """Thiên hà không đều có thanh sao lệch tâm (Đám Mây Magellan Lớn), bán kính ~1."""
    r_ = np.random.RandomState(seed)
    nb = n // 2
    P = r_.normal(0, 1, (n, 3)) * np.array([0.42, 0.06, 0.36])
    P[:nb] = r_.normal(0, 1, (nb, 3)) * np.array([0.34, 0.05, 0.08]) + np.array([0.12, 0, 0.10])
    mau = np.where(r_.rand(n)[:, None] < 0.14, np.array([1.0, 0.35, 0.55]), np.array(C_LMC))
    return P, 0.05 + 0.05 * r_.rand(n) ** 2, mau * (0.16 + 0.26 * r_.rand(n))[:, None]


def ve_thien_ha(add, cam, loai, tam, R, quay=0.0, nghieng=0.0, a=1.0):
    P, co, mau = loai
    M = (Rx(nghieng) @ Ry(quay))[:3, :3].astype(float)
    hat(add, cam, P @ M.T * R + np.asarray(tam, float), co * R, mau, a)


@lru_cache(maxsize=None)
def cau():
    return sphere_mesh(1.0, 48)


def ngoi_sao(m, s3, add, p, r, mau, sang=1.0, quang=1.0):
    """Sao 3D tự phát sáng + quầng; sang điều khiển cả thân và quầng."""
    k = 0.40 + 0.50 * sang
    m.draw(cau(), xform=T(p) @ S(r), color=tuple(min(1.3, c * k) for c in mau), glow=0.8)
    q = quang * sang
    s3.glow(add, p, r * 5.6, tuple(0.30 * q * c for c in mau))
    s3.glow(add, p, r * 2.4, tuple(0.16 * q * c for c in mau))


def chu(img, text, u, t0, t1=None, y=400, size=80, x=540, width=900, a=1.0):
    """Chữ lớn phía trên, cùng kiểu phụ đề."""
    if u >= t0 and (t1 is None or u < t1):
        k = 1.0 if t1 is None else 1 - seg(u, t1 - 0.25, t1)
        phu_de_in(img, _cd(text, size, width), x, y, u, t0, None, a=a * k)


def ghi_chu(img, text, u, t0, t1=None, y=1600, f=0.3):
    """Ghi chú nhỏ dưới dòng nguồn (màu gán, tua nhanh, hình minh hoạ)."""
    if u >= t0 and (t1 is None or u < t1):
        a = seg(u, t0, t0 + f) * (1.0 if t1 is None else 1 - seg(u, t1 - f, t1))
        im = ghi_nguon(text)
        blit(img, im, 70 + size_of(im)[0] / 2, y, a)


# --------------------------------------------------------------------- kính Roman (mô hình đơn giản)
@lru_cache(maxsize=None)
def _kinh():
    ong = lathe([(0.62, -0.9), (0.62, 0.95), (0.56, 0.95), (0.56, -0.8), (0.0, -0.8)], 48)
    guong = lathe([(0.0, -0.70), (0.2, -0.69), (0.4, -0.66), (0.54, -0.62)], 48)
    than = box_mesh((1.15, 0.75, 1.15), 0.06)
    pin = []
    for k in range(-2, 3):
        b = box_mesh((0.46, 1.6, 0.03), 0.0)
        pin.append(Mesh((b.vertices + np.array([0.49 * k, -0.30, -0.80 + 0.08 * abs(k)], np.float32))
                        .astype(np.float32), b.normals, b.indices))
    che = box_mesh((1.35, 0.04, 0.55), 0.0)
    dia = lathe([(0.0, 0.0), (0.16, 0.03), (0.30, 0.11), (0.31, 0.11), (0.0, -0.03)], 32)
    return ong, guong, than, _merge(pin), che, dia


def ve_kinh(m, X, a=1.0):
    ong, guong, than, pin, che, dia = _kinh()
    m.draw(ong, xform=X, color=(0.62, 0.64, 0.70), metal=0.5, alpha=a)
    m.draw(guong, xform=X, color=(0.80, 0.86, 1.0), metal=0.9, glow=0.25, alpha=a)
    m.draw(than, xform=X @ T((0, -1.28, 0)), color=C_GOLD, metal=0.6, alpha=a)
    m.draw(pin, xform=X, color=(0.16, 0.28, 0.72), metal=0.4, glow=0.35, alpha=a)
    m.draw(che, xform=X @ T((0, 1.02, -0.55)), color=(0.30, 0.31, 0.36), metal=0.3, alpha=a)
    m.draw(dia, xform=X @ T((0, -1.95, 0.2)) @ Rx(2.6), color=C_FRAME, metal=0.4, alpha=a)
