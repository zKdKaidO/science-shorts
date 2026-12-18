"""Đạo cụ riêng của video "Điện giật khi tắm: bình nước nóng và aptomat chống giật".

- Cảnh thật (Wikimedia Commons, assets/CREDIT.txt): ảnh tĩnh Ken Burns + dòng ghi nguồn.
- Nhà tắm 3D cắt ngang: bình nước nóng, ống, vòi sen, người đứng (mô hình mượt), dây tiếp địa.
- Thanh đốt cắt ngang (ống bọc, bột cách điện, dây xoắn), phân tử nước + ion, tim, aptomat chống giật (vòng từ).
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
from core.the_chu import ghi_nguon, phu_de_in
from core.the_chu import phu_de as _phu_de


def phu_de(text, size=78, width=900, **kw):
    """Như the_chu.phu_de nhưng giữ đúng chữ hoa/thường của đơn vị "mA" (mi-li-am-pe), không thành "MA"."""
    parts = re.split(r"(\bmA\b)", text)
    text = "".join(p if p == "mA" else p.upper() for p in parts)
    return _phu_de(text, size, width=width, upper=False, **kw)
from geometry.hinh_hoc import Mesh, _merge, box_mesh, cylinder_mesh, helix_tube, sphere_mesh, tube_along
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


EXTRA_TIENG = {"co": 2, "co2": 3, "hemoglobin": 4, "electron": 3, "lithium": 3, "ion": 2, "ma": 1, "aptomat": 3}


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
C_I = (1.35, 1.20, 0.15)           # dòng điện: vàng chanh
C_LEAK = (1.5, 0.45, 0.10)         # dòng rò: đỏ cam
C_WATER = (0.35, 0.65, 0.95)
C_PHA = (1.1, 0.15, 0.12)
C_TT = (0.15, 0.35, 1.1)
C_PE = (0.75, 0.80, 0.15)          # tiếp địa vàng–xanh
C_PE2 = (0.15, 0.65, 0.25)
C_STEEL = (0.62, 0.64, 0.68)
C_RUST = (0.50, 0.25, 0.10)
C_TILE = (0.82, 0.86, 0.88)
C_FLOOR = (0.55, 0.60, 0.64)
C_SKIN = (0.88, 0.68, 0.55)
C_RED = (1.30, 0.20, 0.18)
C_OK = (0.25, 0.95, 0.60)
C_CU = (0.85, 0.45, 0.25)


def lk(eye, tgt, fov=38):
    from core.khong_gian import look_at
    return look_at(eye, tgt, fov)


def cham_chay(s3, add, pts, u, n=14, toc=0.6, color=C_LEAK, r=0.035, a=1.0, glow=0.12, pha=0.0):
    """Chấm sáng chạy dọc đường gấp khúc pts (dòng điện)."""
    if a <= 0.01 or n <= 0:
        return
    P = [np.asarray(p, float) for p in pts]
    L = [np.linalg.norm(b - a_) for a_, b in zip(P[:-1], P[1:])]
    tot = sum(L)
    for k in range(n):
        s = ((u * toc + k / n + pha) % 1.0) * tot
        for p0, p1, l in zip(P[:-1], P[1:], L):
            if s <= l:
                q = tuple(p0 + (p1 - p0) * (s / max(l, 1e-6)))
                s3.sphere(q, r, color, a=a)
                if glow:
                    s3.glow(add, q, glow * a, (1.0, 0.5, 0.15) if color == C_LEAK else (1.0, 0.9, 0.3))
                break
            s -= l


# =====================================================================  NHÀ TẮM
HEATER = (0.95, 2.05, -1.3)
NGUOI = (0.2, 0.0, -0.45)
TAY = (0.47, 1.52, -0.37)
VOI = (0.5, 1.64, -0.33)
ONG = [(0.55, 1.8, -1.3), (0.55, 1.25, -1.52), (0.75, 1.0, -1.45), (0.9, 1.15, -0.9), (0.6, 1.5, -0.45), VOI]
DUONG_NGUOI = [(0.95, 1.85, -1.3), (0.55, 1.8, -1.3), (0.55, 1.25, -1.52), (0.75, 1.0, -1.45), (0.9, 1.15, -0.9),
               (0.6, 1.5, -0.45), TAY, (0.38, 1.38, -0.45), (0.22, 1.15, -0.4), (0.22, 0.8, -0.4), (0.28, 0.4, -0.42),
               (0.28, 0.03, -0.42)]
DAY_PE = [(1.35, 1.95, -1.3), (1.5, 1.9, -1.57), (1.5, 0.02, -1.57), (1.5, -0.7, -1.2)]


@lru_cache(maxsize=None)
def _than_nguoi():
    return lathe([(0.0, 0.0), (0.13, 0.02), (0.14, 0.45), (0.15, 0.8), (0.19, 1.0), (0.21, 1.25), (0.16, 1.38),
                  (0.06, 1.45), (0.05, 1.5), (0.0, 1.5)], 28)


def ve_nguoi(m, X, u, a=1.0, tay_gio=1.0, run=0.0, color=C_SKIN):
    """Người đứng (mô hình mượt): thân, đầu, hai tay; tay phải giơ cầm vòi."""
    jit = run * 0.012 * math.sin(u * 60)
    X = X @ T((jit, 0, 0))
    m.draw(_than_nguoi(), xform=X, color=color, alpha=a)
    m.draw(sphere_mesh(0.12, 20), xform=X @ T((0, 1.62, 0)), color=color, alpha=a)
    m.draw(sphere_mesh(0.125, 20), xform=X @ T((0, 1.66, -0.02)) @ S((1, 0.75, 1)), color=(0.12, 0.09, 0.08), alpha=a)
    ph = (0.2, 1.35, 0.0)
    tay_p = (0.27, 1.52 * tay_gio + 0.8 * (1 - tay_gio), 0.08)
    m.draw(tube_along((ph, (0.32, 1.38 - 0.15 * (1 - tay_gio), 0.06), tay_p), r=0.045, n=8), xform=X, color=color,
           alpha=a)
    m.draw(tube_along(((-0.2, 1.35, 0.0), (-0.26, 1.05, 0.03), (-0.24, 0.8, 0.05)), r=0.045, n=8), xform=X,
           color=color, alpha=a)


def ve_nha_tam(m, s3, add, u, a=1.0, nguoi=1.0, nuoc=1.0, pe=0.0, pe_dut=0.0, toi=0.0, run=0.0, binh_on=1.0):
    if a <= 0.01:
        return
    wall = mix(C_TILE, (0.3, 0.32, 0.35), toi)
    m.draw(box_mesh((4.0, 0.08, 2.8)), xform=T((0, -0.04, -0.2)), color=mix(C_FLOOR, (0.2, 0.22, 0.25), toi), alpha=a)
    m.draw(box_mesh((4.0, 2.8, 0.08)), xform=T((0, 1.4, -1.64)), color=wall, alpha=a)
    m.draw(box_mesh((0.08, 2.8, 2.8)), xform=T((-2.04, 1.4, -0.2)), color=wall, alpha=a)
    for k in range(1, 7):        # đường ron gạch
        m.draw(box_mesh((4.0, 0.012, 0.01)), xform=T((0, 0.4 * k, -1.59)), color=(0.65, 0.68, 0.7), alpha=a)
    # vũng nước trên sàn
    m.draw(cylinder_mesh(0.7, 0.012, 36), xform=T((0.25, 0.006, -0.4)), color=C_WATER, alpha=0.5 * a, metal=0.4)
    # bình nước nóng (nằm ngang)
    m.draw(cylinder_mesh(0.28, 0.85, 36), xform=T(HEATER) @ Rz(math.pi / 2), color=(0.95, 0.95, 0.96), alpha=a)
    m.draw(sphere_mesh(0.035, 10), xform=T((HEATER[0] - 0.2, HEATER[1] - 0.12, HEATER[2] + 0.27)),
           color=mix((0.3, 0.1, 0.1), C_RED, binh_on), glow=1.0 * binh_on, alpha=a)
    m.draw(tube_along(tuple(ONG), r=0.025, n=8), color=C_STEEL, metal=0.6, alpha=a)
    m.draw(cylinder_mesh(0.07, 0.06, 20), xform=T(VOI) @ Rx(0.5), color=C_STEEL, metal=0.6, alpha=a)
    # công tắc bình trên tường
    m.draw(box_mesh((0.12, 0.18, 0.03)), xform=T((-0.6, 1.3, -1.59)), color=(0.95, 0.95, 0.95), alpha=a)
    m.draw(box_mesh((0.05, 0.08, 0.03)), xform=T((-0.6, 1.3 + 0.03 * (2 * binh_on - 1), -1.57)),
           color=mix((0.4, 0.4, 0.4), C_RED, binh_on), alpha=a)
    if nuoc > 0.01:              # tia nước
        for i in range(26):
            ph = (u * 1.4 + hsh(i, 3)) % 1.0
            ang = hsh(i, 4) * 6.28
            q = (VOI[0] - 0.1 * ph + 0.12 * ph * math.cos(ang), VOI[1] - 1.5 * ph, VOI[2] + 0.12 * ph * math.sin(ang))
            s3.sphere(q, 0.018, (0.6, 0.85, 1.2), a=a * nuoc * 0.8)
    if nguoi > 0.01:
        ve_nguoi(m, T(NGUOI), u, a=a * nguoi, run=run)
    if pe > 0.01:
        if pe_dut < 0.5:
            m.draw(tube_along(tuple(DAY_PE), r=0.02, n=8), color=C_PE, alpha=a * pe)
        else:
            m.draw(tube_along(tuple(DAY_PE[:2]) + ((1.5, 1.25, -1.57),), r=0.02, n=8), color=C_PE, alpha=a * pe)
            m.draw(tube_along(((1.5, 1.05, -1.57), DAY_PE[2], DAY_PE[3]), r=0.02, n=8), color=C_PE, alpha=a * pe)
        m.draw(cylinder_mesh(0.04, 0.8, 12), xform=T((1.5, -0.75, -1.2)), color=C_CU, metal=0.6, alpha=a * pe)


# =====================================================================  BÌNH CẮT ĐÔI + THANH ĐỐT
U_PATH = ((-1.45, 0.28, 0.0), (0.6, 0.28, 0.0), (0.85, 0.2, 0.0), (0.93, 0.0, 0.0), (0.85, -0.2, 0.0),
          (0.6, -0.28, 0.0), (-1.45, -0.28, 0.0))


def ve_binh_cat(m, s3, add, u, a=1.0, heat=0.6, leak=0.0):
    if a <= 0.01:
        return
    m.draw(cylinder_mesh(1.0, 3.2, 48), xform=Rz(math.pi / 2), color=(0.95, 0.95, 0.96), alpha=0.22 * a)
    m.draw(cylinder_mesh(0.95, 3.1, 48), xform=Rz(math.pi / 2), color=C_WATER, alpha=0.25 * a, glow=0.05)
    m.draw(cylinder_mesh(0.35, 0.1, 30), xform=T((-1.5, 0, 0)) @ Rz(math.pi / 2), color=C_STEEL, metal=0.6, alpha=a)
    m.draw(tube_along(U_PATH, r=0.07, n=12), color=mix(C_STEEL, (1.4, 0.45, 0.1), heat), glow=0.6 * heat, alpha=a)
    for i in range(18):          # bọt khí
        ph = (u * 0.6 + hsh(i, 6)) % 1.0
        s3.sphere((-1.2 + 2.0 * hsh(i, 7), -0.3 + 1.1 * ph, (hsh(i, 8) - 0.5) * 0.8), 0.03, (0.8, 0.9, 1.0),
                  a=a * 0.6 * (1 - ph))
    if leak > 0.01:
        for i in range(60):
            r = 0.9 * min(1.0, leak * 1.2) * hsh(i, 9) ** 0.5
            ang = hsh(i, 10) * 6.28
            q = (0.2 + 1.3 * r * math.cos(ang), 0.9 * r * math.sin(ang) * 0.95, (hsh(i, 11) - 0.5) * 1.4 * r)
            fl = 0.5 + 0.5 * math.sin(u * 8 + i)
            s3.sphere(q, 0.03, C_LEAK, a=a * leak * fl)


def ve_mat_cat_thanh_dot(m, s3, add, u, a=1.0, gi=0.0, thung=0.0, nuoc_vao=0.0, leak=0.0):
    """Đoạn thanh đốt nằm ngang (trục x), bóc lớp: ống bọc thép (cắt nửa trước), bột trắng, dây xoắn đỏ."""
    if a <= 0.01:
        return
    m.draw(cylinder_mesh(0.5, 3.6, 48), xform=Rz(math.pi / 2), color=mix(C_STEEL, C_RUST, 0.6 * gi), metal=0.5,
           alpha=0.35 * a)
    m.draw(cylinder_mesh(0.44, 3.4, 40), xform=Rz(math.pi / 2), color=(0.93, 0.92, 0.88), alpha=0.45 * a)
    m.draw(helix_tube(0.2, 0.035, 12, 3.2, 10), xform=Rz(math.pi / 2), color=(1.4, 0.35, 0.1), glow=0.9, alpha=a)
    m.draw(cylinder_mesh(0.025, 3.6, 10), xform=Rz(math.pi / 2), color=(0.9, 0.5, 0.2), alpha=a)
    if gi > 0.01:
        for i in range(22):
            ang = 0.4 + 2.2 * hsh(i, 21)
            x = -0.2 + 1.3 * (hsh(i, 22) - 0.5)
            k = smooth(seg(gi, hsh(i, 23) * 0.6, hsh(i, 23) * 0.6 + 0.4))
            m.draw(sphere_mesh(0.09 * k + 0.001, 10), xform=T((x, 0.5 * math.cos(ang), 0.5 * math.sin(ang))) @ S((1, 0.4, 1)),
                   color=C_RUST, alpha=a * k)
    if thung > 0.01:
        m.draw(cylinder_mesh(0.16 * thung, 0.06, 24), xform=T((0.1, 0.46, 0.18)) @ Rx(-0.35),
               color=(0.04, 0.03, 0.03), alpha=a)
    if nuoc_vao > 0.01:
        for i in range(16):
            ph = (u * 0.8 + hsh(i, 24)) % 1.0
            q = (0.1 + 0.2 * (hsh(i, 25) - 0.5), 0.95 - 0.7 * ph * nuoc_vao, 0.3 - 0.1 * ph)
            s3.sphere(q, 0.035, (0.45, 0.75, 1.2), a=a * nuoc_vao * (1 - 0.5 * ph))
    if leak > 0.01:
        for i in range(30):
            ph = (u * 0.7 + hsh(i, 26)) % 1.0
            ang = hsh(i, 27) * 6.28
            q = (0.1 + 1.8 * ph * math.cos(ang), 0.5 + 1.2 * ph * abs(math.sin(ang)), 0.2 + 0.6 * ph * math.sin(ang * 2))
            s3.sphere(q, 0.035, C_LEAK, a=a * leak * (1 - ph))
        s3.glow(add, (0.1, 0.5, 0.2), 0.8 * leak * a, (1.0, 0.5, 0.15))


# =====================================================================  PHÂN TỬ NƯỚC, ION
def phan_tu_nuoc(s3, p, rot, a=1.0, k=1.0):
    s3.sphere(p, 0.18 * k, (1.1, 0.25, 0.22), a=a)
    for sg in (-1, 1):
        ang = rot + sg * 0.91
        q = (p[0] + 0.2 * k * math.cos(ang), p[1] + 0.2 * k * math.sin(ang), p[2] + 0.05 * sg)
        s3.sphere(q, 0.11 * k, (0.95, 0.95, 0.98), a=a)


ION_LOAI = [("Na+", (0.75, 0.45, 1.3), 0.13), ("Cl-", (0.35, 1.2, 0.45), 0.19), ("Ca2+", (1.3, 0.85, 0.35), 0.14)]


# =====================================================================  TIM
@lru_cache(maxsize=None)
def _tim():
    tam_that = lathe([(0.0, -0.9), (0.25, -0.75), (0.5, -0.35), (0.6, 0.05), (0.55, 0.35), (0.35, 0.55), (0.0, 0.6)], 32)
    return tam_that


def ve_tim(m, s3, add, X, u, a=1.0, rung=0.0):
    """Tim cách điệu: co bóp đều (rung=0) hoặc rung loạn (rung=1)."""
    if a <= 0.01:
        return
    ph = (u * 1.2) % 1.0
    beat = math.exp(-((ph - 0.1) / 0.06) ** 2) + 0.6 * math.exp(-((ph - 0.3) / 0.06) ** 2)
    k_deu = 1.0 + 0.09 * beat
    j = rung * 0.035 * (math.sin(u * 47) + math.sin(u * 61 + 1.3) + math.sin(u * 83 + 0.4))
    k = k_deu * (1 - rung) + (1.0 + j) * rung
    c = mix((0.85, 0.08, 0.12), (0.55, 0.1, 0.3), rung)
    m.draw(_tim(), xform=X @ Rz(0.35) @ S((k, k * (1 + j * rung), k)), color=c, alpha=a, glow=0.1)
    m.draw(sphere_mesh(0.34, 24), xform=X @ T((-0.28, 0.6, 0.05)) @ S(k), color=c, alpha=a)
    m.draw(sphere_mesh(0.3, 24), xform=X @ T((0.3, 0.55, 0.0)) @ S(k + j), color=c, alpha=a)
    m.draw(tube_along(((0.05, 0.7, 0.0), (0.05, 1.15, 0.0), (0.4, 1.3, 0.0), (0.6, 1.1, 0.0)), r=0.11, n=12), xform=X,
           color=mix((0.85, 0.2, 0.25), (0.6, 0.15, 0.35), rung), alpha=a)


# =====================================================================  APTOMAT CHỐNG GIẬT
@lru_cache(maxsize=None)
def _vong_tu():
    pts = tuple((0.8 * math.cos(2 * math.pi * i / 64), 0.0, 0.8 * math.sin(2 * math.pi * i / 64)) for i in range(65))
    return tube_along(pts, r=0.2, n=16)


@lru_cache(maxsize=None)
def _cuon_phu():
    pts = []
    for i in range(241):
        th = -0.9 + 1.8 * i / 240
        ph = i / 240 * 2 * math.pi * 12
        R = 0.8 + 0.26 * math.cos(ph)
        pts.append((R * math.cos(th), 0.26 * math.sin(ph), R * math.sin(th)))
    return tube_along(tuple(pts), r=0.022, n=6)


def vong_tu_truong(s3, x, y, sg, u, a, color):
    """Vòng tròn từ trường quanh dây (nằm ngang), mũi chấm chạy theo chiều sg."""
    if a <= 0.01:
        return
    for k in range(24):
        ang = 2 * math.pi * k / 24
        s3.sphere((x + 0.32 * math.cos(ang), y, 0.32 * math.sin(ang)), 0.018, color, a=a * 0.5)
    for k in range(3):
        ang = sg * u * 2.5 + k * 2.09
        s3.sphere((x + 0.32 * math.cos(ang), y, 0.32 * math.sin(ang)), 0.04, color, a=a)


def ve_aptomat_trong(m, s3, add, u, a=1.0, can_bang=1.0, ro=0.0, lech=0.0, ngat=0.0):
    """Vòng từ nằm ngang, dây đi (đỏ, xuống) và dây về (xanh, lên) xuyên qua; lech: vòng từ sáng tím,
    cuộn phụ có dòng; ngat 0..1: cần gạt sập."""
    if a <= 0.01:
        return
    m.draw(_vong_tu(), color=mix((0.45, 0.45, 0.5), (0.8, 0.3, 1.3), lech), glow=0.8 * lech, metal=0.5, alpha=a)
    m.draw(_cuon_phu(), color=C_CU, glow=0.8 * lech, metal=0.5, alpha=a)
    m.draw(cylinder_mesh(0.07, 4.0, 16), xform=T((-0.22, 0, 0)), color=C_PHA, alpha=a)
    m.draw(cylinder_mesh(0.07, 4.0, 16), xform=T((0.22, 0, 0)), color=C_TT, alpha=a)
    song = 1 - ngat
    n_ve = int(round(12 * (1 - 0.45 * ro)))
    cham_chay(s3, add, [(-0.22, 2.0, 0.0), (-0.22, -2.0, 0.0)], u, n=12, toc=0.5, color=C_I, r=0.06, a=a * song)
    cham_chay(s3, add, [(0.22, -2.0, 0.0), (0.22, 2.0, 0.0)], u, n=n_ve, toc=0.5, color=C_I, r=0.06, a=a * song)
    for y in (0.9, -0.9):
        vong_tu_truong(s3, -0.22, y, 1, u, a * song * can_bang, (1.0, 0.5, 0.45))
        vong_tu_truong(s3, 0.22, y, -1, u, a * song * can_bang, (0.5, 0.65, 1.2))
    if lech > 0.01:
        s3.glow(add, (0.0, 0.0, 0.8), 1.4 * lech * a, (0.7, 0.3, 1.0))
        cham_chay(s3, add, [(0.8, 0.0, -0.4), (1.3, 0.0, -0.6), (1.6, 1.2, -0.6)], u, n=6, toc=1.2, color=(0.8, 0.4, 1.3),
                  r=0.05, a=a * lech, glow=0.2)
    # cần gạt
    m.draw(box_mesh((0.5, 0.3, 0.5)), xform=T((1.6, 1.4, -0.6)), color=(0.9, 0.9, 0.92), alpha=a)
    ang = 0.6 - 1.2 * ngat
    m.draw(box_mesh((0.12, 0.5, 0.14), bevel=0.03), xform=T((1.6, 1.55, -0.6)) @ Rz(ang) @ T((0, 0.25, 0)),
           color=(0.15, 0.35, 0.9), alpha=a)


def ve_aptomat_mat(m, s3, add, X, u, a=1.0, ngat=0.0, bam=0.0):
    """Mặt trước aptomat 2 cực trên thanh ray: cần gạt lên (ON) / xuống (OFF), nút test."""
    if a <= 0.01:
        return
    m.draw(box_mesh((0.72, 1.6, 0.6), bevel=0.04), xform=X, color=(0.93, 0.93, 0.95), alpha=a)
    m.draw(box_mesh((0.5, 0.5, 0.05)), xform=X @ T((0, 0.05, 0.31)), color=(0.8, 0.8, 0.84), alpha=a)
    ang = 0.5 - 1.0 * ngat
    m.draw(box_mesh((0.16, 0.36, 0.18), bevel=0.04), xform=X @ T((0, 0.05, 0.33)) @ Rx(-ang) @ T((0, 0.0, 0.1)),
           color=(0.15, 0.35, 0.9), alpha=a)
    m.draw(cylinder_mesh(0.07, 0.1 - 0.06 * bam, 20), xform=X @ T((0.2, 0.55, 0.32)) @ Rx(math.pi / 2),
           color=(0.95, 0.75, 0.15), alpha=a)
    for sx in (-0.18, 0.18):
        for sy in (-0.7, 0.7):
            m.draw(cylinder_mesh(0.05, 0.04, 16), xform=X @ T((sx, sy, 0.31)) @ Rx(math.pi / 2), color=C_STEEL,
                   metal=0.7, alpha=a)
