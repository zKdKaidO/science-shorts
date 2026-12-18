"""Đạo cụ riêng của video "Vì sao xe tải, xe khách mất phanh khi đổ đèo".

- Cảnh thật (Wikimedia Commons, assets/CREDIT.txt): ảnh đèo, đường cứu nạn, có dòng ghi nguồn.
- Con đèo 3D (sườn dốc, đường uốn lượn), xe tải mô hình mượt (cabin xanh lá, thùng xám), tang trống phanh cắt ngang,
  bãi sỏi cứu nạn.
Trục: x phải, y lên, z về phía máy quay (mét). Phần chung (ma trận, cảnh thật, phụ đề) chép từ video cháy pin.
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
FPS_SRC = 30.0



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


@lru_cache(maxsize=24)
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
    """Dòng ghi nguồn nhỏ góc dưới trái (bắt buộc mỗi lần cảnh thật hiện); "\n" tách dòng, xếp từ dưới lên."""
    if a <= 0.01:
        return
    y = 1560
    for dong in reversed(text.split("\n")):
        im = ghi_nguon(dong, 26)
        w, h = size_of(im)
        blit(img, im, 64 + w / 2, y, a)
        y -= 38


# =====================================================================  PHỤ ĐỀ
PD_Y = 1335          # phụ đề thấp hơn (góp ý 11/12), vẫn trên dòng ghi nguồn ở 1500–1560


EXTRA_TIENG = {"co": 2, "co2": 3, "hemoglobin": 4, "electron": 3, "lithium": 3, "ion": 2, "ma": 1}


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
            n += EXTRA_TIENG.get(w, 1)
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


@lru_cache(maxsize=512)
def phu_de_can(c, size):
    """Phụ đề chia dòng đều: thu hẹp bề rộng tới mức nhỏ nhất mà chưa thêm dòng,
    để dòng cuối không còn trơ 1–2 chữ lẻ."""
    im = phu_de(c, size, width=900)
    h = size_of(im)[1]
    best = im
    for w in range(860, 420, -20):
        im2 = phu_de(c, size, width=w)
        if size_of(im2)[1] > h + 2:
            break
        best = im2
    return best


def phu_de_khung(img, u, ds, y=PD_Y, size=64, lead=0.08):
    for i, (c, t0, t1) in enumerate(ds):
        c = _gon(c)
        t_end = ds[i + 1][1] if i + 1 < len(ds) else t1 + 0.6
        if t0 - lead <= u < t_end - lead:
            phu_de_in(img, phu_de_can(c, size), 540, y, u, t0 - lead, t_end - lead)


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
    yy = min(max(y + dy, 560), 1150)          # tránh vùng chữ lớn trên cùng và phụ đề dưới
    k = 1.0 if t1 is None else 1 - seg(u, t1 - 0.25, t1)
    phu_de_in(img, im, xx, yy, u, t0, None, a=a * k)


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


# =====================================================================  CHỮ LỚN PHÍA TRÊN
TOP_Y = 420


def chu_tren(img, text, u, t0, t1=None, y=TOP_Y, size=82, a=1.0, width=900):
    """Câu chữ lớn phía trên (cùng kiểu phụ đề), tắt mờ 0,25 s trước t1."""
    if u < t0 or (t1 is not None and u >= t1):
        return
    k = 1.0 if t1 is None else 1 - seg(u, t1 - 0.25, t1)
    phu_de_in(img, phu_de(text, size, width=width), 540, y, u, t0, None, a=a * k)




def gauge(img, x, y, r, v, label=None, red_from=0.8, a=1.0):
    """Đồng hồ kim 2D (v: 0..1) vẽ bằng Layer; vạch đỏ từ red_from."""
    from core.engine import circle, line
    circle(img, (x, y), r, (0.08, 0.08, 0.1), a=0.85 * a)
    circle(img, (x, y), r, (0.85, 0.85, 0.9), width=6, a=a)
    for i in range(11):
        t = i / 10
        ang = math.radians(225 - 270 * t)
        c = (1.0, 0.3, 0.25) if t >= red_from else (0.9, 0.9, 0.9)
        line(img, (x + math.cos(ang) * r * 0.78, y - math.sin(ang) * r * 0.78),
             (x + math.cos(ang) * r * 0.92, y - math.sin(ang) * r * 0.92), c, width=5, a=a)
    ang = math.radians(225 - 270 * min(1.0, max(0.0, v)))
    line(img, (x, y), (x + math.cos(ang) * r * 0.75, y - math.sin(ang) * r * 0.75), (1.0, 0.25, 0.2), width=8, a=a)
    circle(img, (x, y), 12, (0.9, 0.9, 0.9), a=a)
    if label:
        im = phu_de(label, 40)
        phu_de_in(img, im, x, y + r + 50, 1.0, 0.0, a=a)





def mix(a, b, k):
    k = min(1.0, max(0.0, k))
    return tuple(np.asarray(a, float) * (1 - k) + np.asarray(b, float) * k)


from core.khong_gian import look_at  # noqa: E402
from geometry.hinh_hoc import arrow3d  # noqa: E402,F401


def lk(eye, tgt, fov=38):
    return look_at(eye, tgt, fov)




def song_coi(img, x, y, u, t0, a=1.0, n=3, r0=60, r1=330, color=(1.0, 0.35, 0.3)):
    """Vòng sóng còi lan ra (2D) quanh điểm (x, y)."""
    from core.engine import circle
    if u < t0:
        return
    for k in range(n):
        ph = ((u - t0) * 0.9 + k / n) % 1.0
        circle(img, (x, y), r0 + (r1 - r0) * ph, color, width=7, a=a * (1 - ph) * 0.8)


def dau_x(img, x, y, r, a=1.0):
    from core.engine import line
    line(img, (x - r, y - r), (x + r, y + r), (1.0, 0.18, 0.15), width=16, a=a)
    line(img, (x - r, y + r), (x + r, y - r), (1.0, 0.18, 0.15), width=16, a=a)


def thanh_do(img, x, y0, y1, v, nhan_moc, a=1.0, mau=(0.62, 0.62, 0.66), w=56):
    """Thanh đo dọc 2D (y0 đáy, y1 đỉnh), v 0..1; nhan_moc = [(v, chữ)] hiện khi v vượt mốc."""
    from core.engine import RECT
    h = y0 - y1
    img.put(RECT, x, (y0 + y1) / 2, w / 2 + 6, h / 2 + 6, (0.05, 0.05, 0.07), 0.75 * a)
    vv = min(1.0, max(0.0, v))
    if vv > 0:
        img.put(RECT, x, y0 - h * vv / 2, w / 2, h * vv / 2, mau, 0.95 * a)
    for mv, txt in nhan_moc:
        yy = y0 - h * mv
        img.put(RECT, x, yy, w / 2 + 14, 3, (1, 1, 1), 0.8 * a)
        if v >= mv:
            im = phu_de(txt, 40, width=520)
            phu_de_in(img, im, x + w / 2 + 30 + size_of(im)[0] / 2 - 24, yy, 1.0, 0.0, a=a)





# =====================================================================  MÀU
C_CAB = (0.14, 0.45, 0.26)         # cabin xanh lá đậm
C_BOX = (0.62, 0.63, 0.66)         # thùng xám
C_TYRE = (0.08, 0.08, 0.09)
C_STEEL = (0.60, 0.62, 0.66)
C_LINING = (0.45, 0.28, 0.16)      # má phanh nâu
C_HOT = (1.6, 0.55, 0.10)
C_HOT2 = (1.6, 0.16, 0.08)
C_E = (0.30, 0.65, 1.50)           # năng lượng chuyển động: xanh lam
C_GRAVEL = (0.80, 0.72, 0.58)      # sỏi be
C_ROAD = (0.22, 0.22, 0.24)
C_GRASS = (0.20, 0.38, 0.18)
C_TREE = (0.10, 0.28, 0.14)
C_RED = (1.30, 0.20, 0.18)
C_OK = (0.25, 0.95, 0.60)


def nhiet_mau(h, base=C_STEEL):
    if h < 0.5:
        return mix(base, C_HOT, h / 0.5)
    return mix(C_HOT, C_HOT2, (h - 0.5) / 0.5)


# =====================================================================  XE TẢI
@lru_cache(maxsize=None)
def _banh_tai():
    return cylinder_mesh(0.42, 0.32, 32)


TRUCK_WHEELS = [(2.0, 0.42, 0.55), (2.0, 0.42, -0.55), (-0.6, 0.42, 0.55), (-0.6, 0.42, -0.55),
                (-1.6, 0.42, 0.55), (-1.6, 0.42, -0.55)]


def ve_xe_tai(m, s3, add, X, u, a=1.0, hot=0.0, qua_tai=0.0, spin=0.0):
    """Xe tải hướng +x cục bộ, bánh chạm y=0. hot: tang trống đỏ rực; qua_tai: hàng chất cao quá thùng."""
    if a <= 0.01:
        return
    m.draw(box_mesh((4.9, 0.3, 1.0)), xform=X @ T((0.1, 0.72, 0)), color=(0.12, 0.12, 0.13), alpha=a)
    m.draw(box_mesh((1.35, 1.55, 1.3), bevel=0.14), xform=X @ T((2.05, 1.62, 0)), color=C_CAB, alpha=a)
    m.draw(box_mesh((0.06, 0.6, 1.1), bevel=0.02), xform=X @ T((2.73, 1.95, 0)), color=(0.12, 0.2, 0.3), metal=0.5,
           alpha=a)
    m.draw(box_mesh((3.4, 1.75, 1.36), bevel=0.05), xform=X @ T((-0.6, 1.78, 0)), color=C_BOX, alpha=a)
    if qua_tai > 0.01:
        for k in range(3):
            for j in range(2):
                h = 0.55
                m.draw(box_mesh((1.0, h, 0.62), bevel=0.03),
                       xform=X @ T((-1.7 + 1.1 * k, 2.66 + h / 2 + (h + 0.02) * j * qua_tai, -0.33 + 0.66 * ((k + j) % 2))),
                       color=(0.6, 0.45, 0.28), alpha=a * qua_tai)
    for (x, y, z) in TRUCK_WHEELS:
        W_ = X @ T((x, y, z)) @ Rx(math.pi / 2) @ Ry(spin)
        m.draw(_banh_tai(), xform=W_, color=C_TYRE, alpha=a)
        m.draw(cylinder_mesh(0.24, 0.34, 20), xform=W_, color=nhiet_mau(hot), glow=1.2 * max(0.0, hot - 0.3),
               metal=0.5, alpha=a)
        if hot > 0.4:
            s3.glow(add, tuple(apply(X, (x, y, z * 1.1))), 0.9 * (hot - 0.4) * a, (1.0, 0.35, 0.1))
    for z in (0.45, -0.45):
        m.draw(sphere_mesh(0.09, 12), xform=X @ T((2.74, 0.95, z)), color=(1.3, 1.25, 1.0), glow=0.4, alpha=a)


# =====================================================================  CON ĐÈO 3D
DEO_L = 26.0


def duong(s):
    """Tâm đường đèo theo tham số s 0..1: đi xuống theo +x, uốn lượn theo z."""
    x = -DEO_L / 2 + DEO_L * s
    return np.array([x, 6.5 * (1 - s), 2.6 * math.sin(3.0 * math.pi * s)])


def huong(s):
    d = duong(min(1.0, s + 0.004)) - duong(max(0.0, s - 0.004))
    return d / np.linalg.norm(d)


def dat_xe(s, k=0.38, lift=0.06):
    """Ma trận đặt xe tải trên đường tại s (theo chiều xuống dốc)."""
    p = duong(s) + (0, lift, 0)
    d = huong(s)
    yaw = math.atan2(-d[2], d[0])
    pitch = math.atan2(d[1], math.hypot(d[0], d[2]))
    return T(tuple(p)) @ Ry(yaw) @ Rz(pitch) @ S(k)


@lru_cache(maxsize=None)
def _mat_duong():
    pts = tuple((float(p[0]), float(p[1] / 0.06), float(p[2])) for p in (duong(i / 160) for i in range(161)))
    return tube_along(pts, r=0.9, n=12)


@lru_cache(maxsize=None)
def _vach_giua():
    out = []
    for i in range(0, 160, 4):
        pts = tuple((float(p[0]), float((p[1] + 0.06) / 0.06), float(p[2])) for p in (duong((i + k) / 160) for k in range(3)))
        out.append(tube_along(pts, r=0.05, n=6))
    return _merge(out)


@lru_cache(maxsize=None)
def _nui_mesh():
    return lathe([(0.0, 0.0), (6.0, 0.0), (4.5, 3.0), (2.0, 6.5), (0.6, 8.0), (0.0, 8.2)], 24)


@lru_cache(maxsize=None)
def _cay_mesh():
    return lathe([(0.0, 0.0), (0.35, 0.25), (0.05, 1.2), (0.0, 1.25)], 10)


SLOPE = math.atan(6.5 / DEO_L)


def ve_deo(m, s3, add, u, a=1.0, cay=True):
    """Sườn đèo nghiêng, đường uốn lượn, cây, núi xa."""
    if a <= 0.01:
        return
    c = math.cos(SLOPE)
    m.draw(box_mesh((DEO_L / c + 10, 0.6, 26.0)), xform=T((0, 3.25 - 0.36 / c, 0)) @ Rz(-SLOPE), color=C_GRASS,
           alpha=a)
    m.draw(_mat_duong(), xform=S((1, 0.06, 1)), color=C_ROAD, alpha=a)
    m.draw(_vach_giua(), xform=S((1, 0.06, 1)), color=(0.95, 0.9, 0.6), glow=0.1, alpha=a)
    if cay:
        for i in range(70):
            x = -DEO_L / 2 - 3 + (DEO_L + 6) * hsh(i, 71)
            z = -11 + 22 * hsh(i, 72)
            s = (x + DEO_L / 2) / DEO_L
            if abs(z - 2.6 * math.sin(3.0 * math.pi * min(1, max(0, s)))) < 1.8:
                continue
            y = 6.5 * (1 - s) - 0.05
            k = 0.7 + 0.8 * hsh(i, 73)
            m.draw(_cay_mesh(), xform=T((x, y, z)) @ S(k), color=C_TREE, alpha=a)
    for i, (x, z, k) in enumerate([(-16, -22, 2.2), (-2, -26, 2.8), (12, -24, 2.0), (24, -18, 1.6), (-26, -12, 1.8)]):
        m.draw(_nui_mesh(), xform=T((x, -2.0, z)) @ S(k), color=mix((0.25, 0.35, 0.3), (0.45, 0.55, 0.65), 0.5), alpha=a)


# =====================================================================  TANG TRỐNG PHANH (cắt ngang)
@lru_cache(maxsize=None)
def _vanh_trong():
    return lathe([(0.86, -0.3), (1.02, -0.3), (1.02, 0.3), (0.86, 0.3), (0.86, -0.3)], 64)


def _cung(r, a0, a1, n=24):
    return tuple((r * math.cos(a0 + (a1 - a0) * i / n), r * math.sin(a0 + (a1 - a0) * i / n), 0.0) for i in range(n + 1))


@lru_cache(maxsize=64)
def _guoc(r_lining, th):
    """Hai guốc phanh (lõi thép + má nâu) dạng cung; r_lining = bán kính mặt má."""
    thep, ma = [], []
    for a0 in (0.35, math.pi + 0.35):
        a1 = a0 + math.pi - 0.7
        ma.append(tube_along(_cung(r_lining - 0.06 * th, a0, a1), r=0.06 * th, n=8))
        thep.append(tube_along(_cung(r_lining - 0.17, a0, a1), r=0.045, n=8))
    return _merge(ma), _merge(thep)


def ve_tang_trong(m, s3, add, X, u, a=1.0, heat=0.0, no=0.0, mon=0.0, spin=0.0, ep=1.0):
    """Tang trống nhìn thẳng (trục z). heat: nhiệt; no: tang nở ra (phóng đại); mon: má mòn; ep: guốc ép vào."""
    if a <= 0.01:
        return
    k = 1 + 0.12 * no
    m.draw(_vanh_trong(), xform=X @ Rx(math.pi / 2) @ S((k, 1, k)), color=nhiet_mau(heat),
           glow=1.3 * max(0.0, heat - 0.3), metal=0.5, alpha=a)
    for i in range(8):            # bu lông quay theo bánh
        ang = spin + i * math.pi / 4
        m.draw(sphere_mesh(0.035, 10), xform=X @ T((1.08 * k * math.cos(ang), 1.08 * k * math.sin(ang), 0.3)),
               color=C_STEEL, metal=0.8, alpha=a)
    m.draw(cylinder_mesh(0.22, 0.4, 24), xform=X @ Rx(math.pi / 2), color=(0.3, 0.3, 0.33), metal=0.6, alpha=a)
    r_l = 0.86 - 0.02 - (1 - ep) * 0.08
    ma, thep = _guoc(round(r_l, 3), round(1 - 0.6 * mon, 2))
    m.draw(ma, xform=X, color=mix(C_LINING, (0.25, 0.15, 0.1), heat * 0.6),
           alpha=a)
    m.draw(thep, xform=X, color=C_STEEL, metal=0.6, alpha=a)
    if heat > 0.35:
        s3.glow(add, tuple(apply(X, (0, 0, 0.3))), (1.0 + 2.5 * (heat - 0.35)) * a, (1.0, 0.35, 0.1))


# =====================================================================  BÃI SỎI CỨU NẠN
def soi_vi_tri(i):
    return (0.3 + 31.5 * hsh(i, 81), 0.05 + 0.12 * hsh(i, 82), -1.6 + 3.2 * hsh(i, 83))


def ve_bai_soi(m, s3, add, u, a=1.0, n=260):
    """Làn cứu nạn: đường thẳng (x < 0) rồi bãi sỏi dày (x 0..32)."""
    if a <= 0.01:
        return
    m.draw(box_mesh((30.0, 0.1, 3.6)), xform=T((-15.0, -0.05, 0)), color=C_ROAD, alpha=a)
    m.draw(box_mesh((34.0, 0.3, 3.6)), xform=T((15.0, 0.0, 0)), color=C_GRAVEL, alpha=a)
    m.draw(box_mesh((64.0, 0.08, 40.0)), xform=T((0, -0.2, 0)), color=C_GRASS, alpha=a)
    for i in range(n):
        s3.sphere(soi_vi_tri(i), 0.09, mix(C_GRAVEL, (0.6, 0.55, 0.45), hsh(i, 84)), a=a)
    for z in (-1.9, 1.9):
        for k in range(18):
            m.draw(box_mesh((0.12, 0.6, 0.12)), xform=T((-2 + 2 * k, 0.3, z)), color=(0.9, 0.9, 0.9), alpha=a)


def thanh_nang_luong(img, x, y0, y1, v, a=1.0):
    thanh_do(img, x, y0, y1, v, [], a=a, mau=(0.35, 0.65, 1.0))


def chu_xy(img, text, x, y, u, t0, t1=None, size=44, a=1.0, width=460):
    """Chữ kiểu phụ đề ở vị trí bất kỳ."""
    if u < t0 or (t1 is not None and u >= t1):
        return
    k = 1.0 if t1 is None else 1 - seg(u, t1 - 0.25, t1)
    phu_de_in(img, phu_de(text, size, width=width), x, y, u, t0, None, a=a * k)
