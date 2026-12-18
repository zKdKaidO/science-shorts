"""Đạo cụ riêng của video "Ngộ độc thực phẩm: vi khuẩn sinh sôi nhanh cỡ nào, vì sao đun lại vẫn ngộ độc".

- Cảnh thật (Wikimedia Commons, assets/CREDIT.txt): ảnh tĩnh Ken Burns, timelapse đĩa thạch + dòng ghi nguồn.
- Hộp cơm, hạt cơm, vi khuẩn hình que phân đôi, độc tố, nhiệt kế, nồi, thớt dao, chìa khoá (3D).
Trục: x phải, y lên, z về phía máy quay (mét). Phần chung chép từ video điện giật.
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
    im_tr = phu_de(truoc, size) if truoc else None
    im_sa = phu_de(sau, size) if sau else None
    digit = [phu_de(("[%s]" % c) if mau_so else c, size) for c in "0123456789"]
    cw = max(size_of(d)[0] for d in digit) - 48 - 16          # bỏ phần lề bóng hai bên (pad 24 mỗi bên)
    dw = size_of(phu_de("[.]", size))[0] - 48 - 16
    widths = [cw if ch != "." else dw for ch in s]
    wt = size_of(im_tr)[0] - 48 if im_tr else 0
    ws = size_of(im_sa)[0] - 48 if im_sa else 0
    gap = size * 0.22
    g1, g2 = (gap if im_tr else 0), (gap if im_sa else 0)
    total = wt + g1 + sum(widths) + g2 + ws
    x = W / 2 - total / 2
    p = seg(u, t0, t0 + 0.22)
    al = min(1.0, p * 3) * (1.0 if t1 is None else 1 - seg(u, t1 - 0.3, t1))
    sc = 1.12 - 0.12 * (1 - (1 - p) ** 3)
    def put(im, cx):
        blit(img, im, W / 2 + (cx - W / 2) * sc, y, al, sc)
    if im_tr:
        put(im_tr, x + wt / 2)
    x += wt + g1
    for ch, w in zip(s, widths):
        if ch != " ":
            im = phu_de(("[%s]" % ch) if mau_so else ch, size)
            put(im, x + w / 2)
        x += w
    x += g2
    if im_sa:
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
C_VK = (0.30, 1.10, 0.40)          # vi khuẩn: xanh lá
C_DT = (0.75, 0.25, 1.25)          # độc tố: tím
C_LANH = (0.25, 0.55, 1.20)
C_NGUY = (1.30, 0.55, 0.12)
C_NONG = (1.25, 0.18, 0.15)
C_SONG = (1.00, 0.45, 0.55)        # thực phẩm sống: hồng
C_CHIN = (0.80, 0.52, 0.25)        # thực phẩm chín: vàng nâu
C_COM = (0.97, 0.96, 0.92)
C_XOP = (0.93, 0.93, 0.95)
C_THEP = (0.70, 0.72, 0.76)
C_GO = (0.72, 0.50, 0.30)
C_VANG = (1.25, 0.95, 0.30)


def dong_ho(img, x, y, r, gio, a=1.0, mau=(1.0, 1.0, 1.0), nhan=None):
    """Đồng hồ kim 2D; gio = số giờ (float, 12 giờ một vòng)."""
    from core.engine import circle, line
    if a <= 0.01:
        return
    circle(img, (x, y), r, (0.05, 0.06, 0.09), a=0.75 * a)
    circle(img, (x, y), r, mau, width=6, a=a)
    for k in range(12):
        ang = k * math.pi / 6
        line(img, (x + 0.82 * r * math.sin(ang), y - 0.82 * r * math.cos(ang)),
             (x + 0.95 * r * math.sin(ang), y - 0.95 * r * math.cos(ang)), mau, width=4, a=a)
    ag = gio / 12 * 2 * math.pi
    am = (gio % 1.0) * 2 * math.pi
    line(img, (x, y), (x + 0.5 * r * math.sin(ag), y - 0.5 * r * math.cos(ag)), mau, width=9, a=a)
    line(img, (x, y), (x + 0.8 * r * math.sin(am), y - 0.8 * r * math.cos(am)), (1.0, 0.8, 0.3), width=5, a=a)
    if nhan:
        blit(img, phu_de(nhan, 40), x, y + r + 40, a)


def dau_tich(img, x, y, r, a=1.0):
    from core.engine import line
    if a > 0.01:
        line(img, (x - r, y), (x - 0.3 * r, y + 0.7 * r), (0.3, 1.0, 0.5), width=14, a=a)
        line(img, (x - 0.3 * r, y + 0.7 * r), (x + r, y - 0.8 * r), (0.3, 1.0, 0.5), width=14, a=a)


# =====================================================================  VI KHUẨN PHÂN ĐÔI
@lru_cache(maxsize=None)
def _que():
    """Vi khuẩn hình que (viên nang) dài 1 theo trục x, bán kính 0,25."""
    prof = [(0.0, -0.5)] + [(0.25 * math.sin(a), -0.25 - 0.25 * math.cos(a)) for a in np.linspace(0.3, math.pi / 2, 5)]
    prof += [(0.25 * math.sin(a), 0.25 - 0.25 * math.cos(a)) for a in np.linspace(math.pi / 2, math.pi - 0.3, 5)] + [(0.0, 0.5)]
    return lathe(prof, 16)


def _vi_tri(k, g, buoc=0.55):
    """Vị trí (x, z) và góc của tế bào thứ k ở thế hệ g (cây nhị phân có hạt cố định)."""
    if g == 0:
        return 0.0, 0.0, 0.3
    x, z, ang = _vi_tri(k >> 1, g - 1, buoc)
    s = 1 if k & 1 else -1
    d = buoc * (0.93 ** g) * (1.0 + 0.12 * g ** 0.5)
    x += s * d * math.cos(ang) * 0.55
    z += s * d * math.sin(ang) * 0.55
    ang2 = ang + (hsh(k, g) - 0.5) * 2.4 + math.pi / 2 * (g % 2)
    return x, z, ang2


def ve_vi_khuan(m, X, the_he, a=1.0, y=0.0, k_max=256, mo=0.0, len_k=1.0):
    """the_he float: phần nguyên = số lần đã phân đôi, phần lẻ = đang dài ra/thắt eo/tách.
    mo 0..1: vi khuẩn mờ tan (bị đun chết)."""
    if a <= 0.01:
        return
    g = int(math.floor(the_he))
    f = the_he - g
    n = min(2 ** g, k_max)
    c = mix(C_VK, (0.35, 0.4, 0.35), mo)
    al = a * (1 - mo)
    for k in range(n):
        x0, z0, ang = _vi_tri(k, g)
        if f < 0.6:                          # dài ra
            L = 1.0 + 0.8 * smooth(f / 0.6)
            m.draw(_que(), xform=X @ T((x0, y, z0)) @ Ry(-ang) @ Rz(math.pi / 2) @ S((len_k, L * len_k, len_k)),
                   color=c, alpha=al, glow=0.15)
        else:                                # thắt eo, tách đôi
            p = smooth((f - 0.6) / 0.4)
            for s in (-1, 1):
                x1, z1, a1 = _vi_tri(2 * k + (1 if s > 0 else 0), g + 1)
                xm = x0 + s * 0.45 * math.cos(ang) * len_k
                zm = z0 + s * 0.45 * math.sin(ang) * len_k
                xx, zz = xm + (x1 - xm) * p, zm + (z1 - zm) * p
                aa = ang + (a1 - ang) * p
                m.draw(_que(), xform=X @ T((xx, y, zz)) @ Ry(-aa) @ Rz(math.pi / 2) @ S((len_k, (0.9 - 0.0 * p) * len_k, len_k)),
                       color=c, alpha=al, glow=0.15)


# =====================================================================  HỘP CƠM, HẠT CƠM
@lru_cache(maxsize=None)
def _dong_com():
    return lathe([(0.0, 0.0), (1.05, 0.0), (1.0, 0.18), (0.8, 0.38), (0.45, 0.5), (0.0, 0.53)], 40)


def ve_hop_com(m, s3, X, u, a=1.0, nap=1.0, cham=0.0):
    """Hộp xốp mở nắp: cơm, thịt nướng, rau, trứng. cham 0..1: chấm xanh vi khuẩn trên cơm."""
    if a <= 0.01:
        return
    m.draw(box_mesh((3.0, 0.7, 2.2), bevel=0.08), xform=X @ T((0, 0.35, 0)), color=C_XOP, alpha=a)
    m.draw(box_mesh((2.8, 0.05, 2.0)), xform=X @ T((0, 0.66, 0)), color=(0.82, 0.82, 0.84), alpha=a)
    m.draw(box_mesh((3.0, 0.12, 2.2), bevel=0.05),
           xform=X @ T((0, 0.7, -1.1)) @ Rx(-math.pi / 2 * nap - 0.25 * nap) @ T((0, 0.06, -1.1)), color=C_XOP, alpha=a)
    m.draw(_dong_com(), xform=X @ T((-0.55, 0.62, 0.05)) @ S((0.85, 1.0, 0.85)), color=C_COM, alpha=a)
    for i in range(24):                    # hạt cơm nổi trên mặt
        ang, r = hsh(i, 1) * 6.28, 0.75 * hsh(i, 2) ** 0.5
        h = 0.5 * (1 - (r / 0.9) ** 2) + 0.62
        m.draw(sphere_mesh(0.06, 8), xform=X @ T((-0.55 + r * math.cos(ang), h + 0.02, 0.05 + r * math.sin(ang)))
               @ Ry(hsh(i, 3) * 3) @ S((1.0, 0.45, 0.45)), color=C_COM, alpha=a)
    for i in range(3):                     # thịt nướng
        m.draw(box_mesh((0.9, 0.12, 0.45), bevel=0.05), xform=X @ T((0.75, 0.75 + 0.06 * i, -0.45 + 0.45 * i)) @ Ry(0.2 * i - 0.2),
               color=(0.62, 0.30, 0.12), alpha=a)
    m.draw(sphere_mesh(0.3, 16), xform=X @ T((0.8, 0.75, 0.65)) @ S((1, 0.35, 1)), color=(1.0, 0.95, 0.9), alpha=a)
    m.draw(sphere_mesh(0.14, 12), xform=X @ T((0.8, 0.85, 0.65)) @ S((1, 0.5, 1)), color=(1.2, 0.75, 0.1), alpha=a)
    for i in range(5):
        m.draw(box_mesh((0.35, 0.04, 0.12)), xform=X @ T((1.15, 0.72, -0.1 + 0.15 * i)) @ Ry(hsh(i, 5)),
               color=(0.35, 0.75, 0.3), alpha=a)
    if cham > 0.01:
        for i in range(int(40 * cham)):
            ang, r = hsh(i, 7) * 6.28, 0.8 * hsh(i, 8) ** 0.5
            h = 0.5 * (1 - (r / 0.95) ** 2) + 0.66
            p = apply(X, (-0.55 + r * math.cos(ang), h, 0.05 + r * math.sin(ang)))
            s3.sphere(p, 0.035, C_VK, a=a)


# =====================================================================  NHIỆT KẾ
def y_nhiet(tc):
    return (tc + 10.0) / 110.0 * 5.0         # −10..100 °C → y 0..5


def ve_nhiet_ke(m, X, tc, a=1.0):
    if a <= 0.01:
        return
    for t0, t1, c in [(-10, 5, C_LANH), (5, 60, C_NGUY), (60, 100, C_NONG)]:
        y0, y1 = y_nhiet(t0), y_nhiet(t1)
        m.draw(box_mesh((0.5, y1 - y0, 0.12)), xform=X @ T((-0.62, (y0 + y1) / 2, 0)), color=c, alpha=a, glow=0.15)
    m.draw(cylinder_mesh(0.22, 5.2, 28, caps=True), xform=X @ T((0, 2.6, 0)), color=(0.85, 0.9, 1.0), alpha=0.28 * a)
    m.draw(sphere_mesh(0.42, 28), xform=X @ T((0, -0.25, 0)), color=C_NONG, alpha=a, glow=0.3)
    h = max(0.05, y_nhiet(tc))
    m.draw(cylinder_mesh(0.11, h + 0.1, 16), xform=X @ T((0, h / 2 - 0.05, 0)), color=C_NONG, alpha=a, glow=0.3)


# =====================================================================  NỒI, ĐỘC TỐ
@lru_cache(maxsize=None)
def _noi():
    return lathe([(0.0, 0.0), (1.4, 0.0), (1.5, 0.1), (1.5, 1.6), (1.6, 1.68), (1.45, 1.68), (1.38, 1.6), (1.38, 0.12),
                  (0.0, 0.12)], 48)


@lru_cache(maxsize=None)
def _luc_giac():
    return cylinder_mesh(0.13, 0.08, 6)


def ve_noi(m, s3, add, X, u, a=1.0, soi=0.0, lua=1.0):
    if a <= 0.01:
        return
    m.draw(_noi(), xform=X, color=C_THEP, metal=0.7, alpha=a)
    m.draw(cylinder_mesh(1.37, 0.04, 48), xform=X @ T((0, 1.35, 0)), color=(0.85, 0.65, 0.35), alpha=0.85 * a)
    for i in range(int(30 * soi)):
        ph = (u * 1.3 + hsh(i, 31)) % 1.0
        ang, r = hsh(i, 32) * 6.28, 1.2 * hsh(i, 33) ** 0.5
        s3.sphere(apply(X, (r * math.cos(ang), 0.3 + 1.05 * ph, r * math.sin(ang))), 0.05 + 0.04 * ph,
                  (1.0, 0.95, 0.85), a=a * 0.6 * soi)
    if lua > 0.01:
        for i in range(18):
            ang = 2 * math.pi * i / 18
            ph = 0.6 + 0.4 * math.sin(u * 9 + i * 1.7)
            p = apply(X, (1.0 * math.cos(ang), -0.2, 1.0 * math.sin(ang)))
            s3.sphere(p, 0.1 * ph, (0.4, 0.6, 1.4), a=a * lua * 0.8)
            s3.glow(add, p, 0.18 * lua * a, (0.4, 0.6, 1.0))


def ve_doc_to(m, s3, add, X, u, n=14, a=1.0, vung=1.1, y0=0.5, y1=1.3):
    if a <= 0.01:
        return
    for i in range(n):
        ang, r = hsh(i, 41) * 6.28 + 0.2 * math.sin(u * 0.7 + i), vung * hsh(i, 42) ** 0.5
        y = y0 + (y1 - y0) * hsh(i, 43) + 0.05 * math.sin(u * 1.5 + i)
        p = (r * math.cos(ang), y, r * math.sin(ang))
        m.draw(_luc_giac(), xform=X @ T(p) @ Rx(u * 0.8 + i) @ Ry(u * 0.5 + i), color=C_DT, glow=0.8, alpha=a)
        s3.glow(add, apply(X, p), 0.2 * a, (0.7, 0.3, 1.0))


# =====================================================================  THỚT, DAO
def ve_thot(m, X, a=1.0, mau=C_GO):
    m.draw(box_mesh((3.4, 0.16, 2.2), bevel=0.05), xform=X @ T((0, 0.08, 0)), color=mau, alpha=a)


def ve_dao(m, X, a=1.0):
    m.draw(box_mesh((1.6, 0.5, 0.03), bevel=0.01), xform=X @ T((0, 0.25, 0)), color=C_THEP, metal=0.8, alpha=a)
    m.draw(box_mesh((0.9, 0.22, 0.12), bevel=0.04), xform=X @ T((1.2, 0.36, 0)), color=(0.12, 0.12, 0.14), alpha=a)


# =====================================================================  CHÌA KHOÁ
def ve_chia_khoa(m, X, a=1.0, color=C_VANG, glow=0.2):
    if a <= 0.01:
        return
    m.draw(_vong_chia(), xform=X, color=color, metal=0.7, glow=glow, alpha=a)
    m.draw(box_mesh((1.7, 0.18, 0.12)), xform=X @ T((1.3, 0, 0)), color=color, metal=0.7, glow=glow, alpha=a)
    for k, (dx, h) in enumerate([(1.55, 0.35), (1.85, 0.25), (2.05, 0.4)]):
        m.draw(box_mesh((0.14, h, 0.12)), xform=X @ T((dx, -0.09 - h / 2, 0)), color=color, metal=0.7, glow=glow, alpha=a)


@lru_cache(maxsize=None)
def _vong_chia():
    return tube_along(tuple((0.45 * math.cos(2 * math.pi * i / 40), 0.45 * math.sin(2 * math.pi * i / 40), 0.0)
                            for i in range(41)), r=0.11, n=10)
