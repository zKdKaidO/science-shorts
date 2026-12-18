"""Đạo cụ riêng của video "Cháy pin xe điện khi sạc qua đêm".

- Cảnh thật (Wikimedia Commons, assets/CREDIT.txt): clip chuỗi ảnh (chuan_bi_canh_that.py) + ảnh tĩnh, có dòng ghi nguồn.
- Khối pin 3D: các viên pin trụ; mặt cắt 3 lớp (cực âm graphit, màng ngăn, cực dương), ion lithium vàng, electron xanh.
- Xe máy điện mô hình mượt (không hãng), nhà ống 3 tầng cắt dọc, khói, ổ cắm hẹn giờ, đầu báo khói.
Trục: x phải, y lên, z về phía máy quay (mét). Phần chung (ma trận, cảnh thật, phụ đề) chép từ video khí CO.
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
C_LI = (1.35, 1.20, 0.15)          # ion lithium: vàng chanh
C_E = (0.30, 0.65, 1.50)           # electron: xanh lam
C_AN = (0.17, 0.17, 0.19)          # cực âm graphit
C_CA = (0.30, 0.22, 0.55)          # cực dương ô-xít: tím than
C_SEP = (0.93, 0.93, 0.96)         # màng ngăn
C_CU = (0.85, 0.45, 0.25)          # lá đồng
C_AL = (0.75, 0.76, 0.80)          # lá nhôm
C_HOT = (1.6, 0.55, 0.10)
C_HOT2 = (1.6, 0.16, 0.08)
C_SMOKE = (0.36, 0.40, 0.40)       # khói độc xám xanh
C_SLEEVE = (0.16, 0.40, 0.68)      # vỏ bọc viên pin
C_RED = (1.30, 0.20, 0.18)
C_OK = (0.25, 0.95, 0.60)
C_WALL = (0.80, 0.78, 0.76)
C_FLOOR = (0.42, 0.36, 0.32)
C_WOOD = (0.55, 0.38, 0.25)
C_STEEL = (0.62, 0.64, 0.68)
C_SKIN = (0.88, 0.68, 0.55)
C_SHEET = (0.80, 0.82, 0.90)
C_BLANKET = (0.30, 0.42, 0.72)
C_BODY = (0.86, 0.87, 0.90)        # thân xe (trung tính, không hãng)
C_TYRE = (0.08, 0.08, 0.09)


def nhiet_mau(h):
    """0 → màu vỏ, 0.5 → cam, 1 → đỏ rực."""
    if h < 0.5:
        return mix(C_SLEEVE, C_HOT, h / 0.5)
    return mix(C_HOT, C_HOT2, (h - 0.5) / 0.5)


# =====================================================================  VIÊN PIN VÀ KHỐI PIN
CELL_R, CELL_H = 0.5, 3.4


@lru_cache(maxsize=None)
def _cell_than():
    return cylinder_mesh(CELL_R, CELL_H, 40)


@lru_cache(maxsize=None)
def _cell_nap():
    return cylinder_mesh(CELL_R * 0.96, 0.14, 40)


@lru_cache(maxsize=None)
def _cell_cuc():
    return cylinder_mesh(CELL_R * 0.35, 0.12, 24)


def ve_cell(m, s3, add, X, a=1.0, heat=0.0, swell=0.0, vent=0.0):
    """Một viên pin trụ (gốc ở tâm, trục y). heat 0..1 đổi màu và phát sáng; swell phồng giữa."""
    if a <= 0.01:
        return
    sw = 1 + 0.18 * swell
    m.draw(_cell_than(), xform=X @ S((sw, 1, sw)), color=nhiet_mau(heat), glow=1.1 * max(0.0, heat - 0.35), alpha=a)
    m.draw(_cell_nap(), xform=X @ T((0, CELL_H / 2 + 0.05, 0)), color=C_STEEL, metal=0.7, alpha=a)
    m.draw(_cell_cuc(), xform=X @ T((0, CELL_H / 2 + 0.15, 0)), color=C_STEEL, metal=0.8, alpha=a)
    m.draw(_cell_nap(), xform=X @ T((0, -CELL_H / 2 - 0.05, 0)), color=C_STEEL, metal=0.7, alpha=a)
    if heat > 0.4:
        s3.glow(add, tuple(apply(X, (0, 0, 0))), 1.6 * (heat - 0.4) * a, (1.0, 0.35, 0.1))


PACK_NX, PACK_NZ, PACK_D = 6, 4, 1.12


def pack_pos(i, j):
    return ((i - (PACK_NX - 1) / 2) * PACK_D, 0.0, (j - (PACK_NZ - 1) / 2) * PACK_D)


def ve_khoi_pin(m, s3, add, a=1.0, heat=None, skip=None, vo=0.0):
    """Khối pin 6×4 viên; heat(i, j) → 0..1; skip = (i, j) viên đã tách ra; vo = độ hiện vỏ hộp."""
    if a <= 0.01:
        return
    w, d = PACK_NX * PACK_D + 0.3, PACK_NZ * PACK_D + 0.3
    m.draw(box_mesh((w, 0.25, d), bevel=0.06), xform=T((0, -CELL_H / 2 - 0.3, 0)), color=(0.15, 0.15, 0.17),
           alpha=a)
    for i in range(PACK_NX):
        for j in range(PACK_NZ):
            if skip == (i, j):
                continue
            h = heat(i, j) if heat else 0.0
            ve_cell(m, s3, add, T(pack_pos(i, j)), a=a, heat=h)
    for j in range(PACK_NZ):            # thanh nối niken trên đỉnh
        z = (j - (PACK_NZ - 1) / 2) * PACK_D
        m.draw(box_mesh((w - 0.5, 0.04, 0.3)), xform=T((0, CELL_H / 2 + 0.23, z)), color=C_STEEL, metal=0.6,
               alpha=a)
    if vo > 0.01:
        m.draw(box_mesh((w + 0.2, CELL_H + 1.0, d + 0.2), bevel=0.15), xform=T((0, 0.0, 0)),
               color=(0.12, 0.12, 0.14), alpha=a * vo)


# =====================================================================  MẶT CẮT 3 LỚP
LW, LD = 4.4, 2.6          # rộng (x), sâu (z) của tấm lớp
Y_CA, Y_AN, LT = -0.62, 0.62, 0.9     # tâm cực dương / cực âm, độ dày
HOLE = (0.4, 0.0, 0.3)


@lru_cache(maxsize=None)
def _vi_tri_ion(n=54):
    out = []
    for i in range(n):
        x = (hsh(i, 1) - 0.5) * (LW - 0.5)
        z = (hsh(i, 2) - 0.5) * (LD - 0.5)
        y0 = Y_CA + (hsh(i, 3) - 0.5) * (LT - 0.25)
        y1 = Y_AN + (hsh(i, 4) - 0.5) * (LT - 0.25)
        out.append((x, z, y0, y1))
    return out


def ve_lop(m, s3, add, u, a=1.0, charge=0.0, flow=0.0, hole=0.0, hot=0.0, dich=0.0, sep_a=1.0):
    """Mặt cắt pin: cực dương (dưới, tím) | màng ngăn | cực âm (trên, graphit).
    charge 0..1: ion vàng đã sang cực âm; flow: electron chạy dây ngoài; hole: lỗ thủng + chập; hot: điểm nóng;
    dich: dung dịch điện phân hiện ra."""
    if a <= 0.01:
        return
    m.draw(box_mesh((LW, LT, LD), bevel=0.04), xform=T((0, Y_CA, 0)), color=C_CA, alpha=a)
    m.draw(box_mesh((LW, LT, LD), bevel=0.04), xform=T((0, Y_AN, 0)), color=C_AN, alpha=a)
    m.draw(box_mesh((LW + 0.1, 0.06, LD)), xform=T((0, Y_CA - LT / 2 - 0.05, 0)), color=C_AL, metal=0.7, alpha=a)
    m.draw(box_mesh((LW + 0.1, 0.06, LD)), xform=T((0, Y_AN + LT / 2 + 0.05, 0)), color=C_CU, metal=0.7, alpha=a)
    m.draw(box_mesh((LW, 0.07, LD)), xform=T((0, 0, 0)), color=C_SEP, alpha=a * (0.55 + 0.4 * sep_a))
    # ion lithium
    for i, (x, z, y0, y1) in enumerate(_vi_tri_ion()):
        st = i / len(_vi_tri_ion()) * 0.75
        k = smooth(seg(charge, st, st + 0.25))
        y = y0 + (y1 - y0) * k + 0.04 * math.sin(u * 3 + i)
        p = (x, y, z)
        # ion nằm trong tấm: vẽ nổi trên mặt trước để thấy
        s3.sphere((x, y, LD / 2 + 0.06 + 0.1 * hsh(i, 5)), 0.075, C_LI, a=a)
        if 0.05 < k < 0.95:
            s3.glow(add, (x, y, LD / 2 + 0.1), 0.25 * a, (1.0, 0.9, 0.2))
    # dây ngoài và electron
    xw = LW / 2 + 0.55
    P = [(LW / 2, Y_CA - LT / 2 - 0.05, 0.0), (xw, Y_CA - LT / 2 - 0.05, 0.0),
         (xw, Y_AN + LT / 2 + 0.05, 0.0), (LW / 2, Y_AN + LT / 2 + 0.05, 0.0)]
    m.draw(tube_along(tuple(P), r=0.05, n=10), color=C_CU, metal=0.6, alpha=a)
    if flow > 0.01:
        L = [0.55, Y_AN - Y_CA + LT + 0.1, 0.55]
        tot = sum(L)
        for k in range(9):
            s = ((u * 0.9 + k / 9) % 1.0) * tot
            q = None
            for (p0, p1), l in zip(zip(P[:-1], P[1:]), L):
                if s <= l:
                    f = s / l
                    q = tuple(np.asarray(p0) * (1 - f) + np.asarray(p1) * f)
                    break
                s -= l
            if q:
                s3.sphere(q, 0.08, C_E, a=a * flow)
                s3.glow(add, q, 0.22 * a * flow, (0.4, 0.7, 1.0))
    if dich > 0.01:
        m.draw(box_mesh((LW + 0.5, 2 * LT + 0.6, LD + 0.4), bevel=0.2), xform=T((0, 0, 0)),
               color=(0.35, 0.65, 0.95), alpha=0.16 * a * dich, glow=0.05)
    if hole > 0.01:
        hx, _, hz = HOLE
        m.draw(cylinder_mesh(0.28 * hole, 0.09, 24), xform=T((hx, 0, LD / 2 - 0.25)) @ Rx(math.pi / 2),
               color=(0.05, 0.03, 0.03), alpha=a)
        # cầu chập nối hai cực (vẽ ở mặt trước để thấy)
        m.draw(cylinder_mesh(0.04 + 0.03 * hot, 2 * LT * smooth(hole), 16),
               xform=T((hx, 0, LD / 2 + 0.08)), color=mix((0.9, 0.9, 0.95), C_HOT2, hot), glow=1.5 * hot, alpha=a)
        # electron dồn về điểm chập
        for k in range(14):
            ph = (u * 1.3 + k / 14) % 1.0
            ang = k * 2.39
            r = 1.8 * (1 - ph)
            q = (hx + r * math.cos(ang), Y_AN - 0.1 + 0.2 * math.sin(ang * 3) * (1 - ph), LD / 2 + 0.12)
            s3.sphere(q, 0.07, C_E, a=a * hole * min(1.0, ph * 4))
        if hot > 0.01:
            s3.glow(add, (hx, 0, LD / 2 + 0.1), (1.0 + 3.5 * hot) * a, (1.0, 0.4, 0.12))


# =====================================================================  LỬA, KHÓI
def lua(s3, add, p, u, a=1.0, size=1.0, n=36, seed=0):
    """Lửa: hạt bốc lên từ điểm p, vàng → đỏ → tối."""
    if a <= 0.01:
        return
    for i in range(n):
        ph = (u * 1.4 + hsh(i, seed)) % 1.0
        ang = hsh(i, seed + 1) * 6.283
        rr = 0.35 * size * (1 - ph) * hsh(i, seed + 2)
        q = (p[0] + rr * math.cos(ang) + 0.1 * size * math.sin(u * 5 + i), p[1] + 1.4 * size * ph,
             p[2] + rr * math.sin(ang))
        c = mix((1.6, 1.25, 0.4), C_HOT, ph / 0.4) if ph < 0.4 else mix(C_HOT, (0.5, 0.08, 0.04), (ph - 0.4) / 0.6)
        s3.sphere(q, (0.16 - 0.08 * ph) * size, c, a=a * (1 - ph) * 0.9)
    s3.glow(add, (p[0], p[1] + 0.4 * size, p[2]), 2.4 * size * a, (1.0, 0.45, 0.12))


def tia_phun(s3, add, p, d, u, a=1.0, size=1.0, n=40):
    """Tia lửa + khói phun theo hướng d (van an toàn bật)."""
    if a <= 0.01:
        return
    d = np.asarray(d, float) / np.linalg.norm(d)
    for i in range(n):
        ph = (u * 2.2 + hsh(i, 21)) % 1.0
        j = np.array([hsh(i, 22) - 0.5, hsh(i, 23) - 0.5, hsh(i, 24) - 0.5]) * 0.9 * ph * size
        q = np.asarray(p) + d * 3.0 * size * ph + j
        if i % 3 == 0:
            s3.sphere(tuple(q), 0.2 * size * (0.5 + ph), C_SMOKE, a=a * 0.45 * (1 - ph))
        else:
            c = mix((1.6, 1.3, 0.5), C_HOT2, ph)
            s3.sphere(tuple(q), 0.09 * size * (1 - 0.5 * ph), c, a=a * (1 - ph))
    s3.glow(add, tuple(np.asarray(p) + d * 0.5 * size), 2.0 * size * a, (1.0, 0.6, 0.2))


# =====================================================================  XE MÁY ĐIỆN (mô hình chung)
@lru_cache(maxsize=None)
def _banh():
    return cylinder_mesh(0.28, 0.12, 32)


def ve_xe(m, s3, add, X, u, a=1.0, burn=0.0, led=0.0):
    """Xe máy điện hướng +x, bánh chạm y=0. burn 0..1 làm cháy đen; led: đèn sạc."""
    if a <= 0.01:
        return
    body = mix(C_BODY, (0.12, 0.1, 0.1), burn)
    for x in (-0.62, 0.62):
        m.draw(_banh(), xform=X @ T((x, 0.28, 0)) @ Rx(math.pi / 2), color=C_TYRE, alpha=a)
        m.draw(cylinder_mesh(0.12, 0.14, 20), xform=X @ T((x, 0.28, 0)) @ Rx(math.pi / 2), color=C_STEEL,
               metal=0.7, alpha=a)
    m.draw(box_mesh((0.95, 0.1, 0.36), bevel=0.04), xform=X @ T((0.05, 0.36, 0)), color=(0.2, 0.2, 0.22), alpha=a)
    m.draw(box_mesh((0.85, 0.42, 0.42), bevel=0.14), xform=X @ T((-0.4, 0.6, 0)), color=body, alpha=a)
    m.draw(box_mesh((0.72, 0.1, 0.36), bevel=0.05), xform=X @ T((-0.4, 0.86, 0)), color=(0.12, 0.12, 0.13),
           alpha=a)
    m.draw(box_mesh((0.14, 0.72, 0.44), bevel=0.06), xform=X @ T((0.48, 0.68, 0)) @ Rz(-0.22), color=body,
           alpha=a)
    m.draw(tube_along(((0.52, 0.45, 0.0), (0.66, 1.18, 0.0)), r=0.035, n=10), xform=X, color=C_STEEL, metal=0.6,
           alpha=a)
    m.draw(cylinder_mesh(0.03, 0.66, 12), xform=X @ T((0.66, 1.18, 0)) @ Rx(math.pi / 2), color=(0.15, 0.15, 0.16),
           alpha=a)
    m.draw(sphere_mesh(0.07, 16), xform=X @ T((0.7, 1.05, 0)), color=(1.2, 1.2, 1.1), glow=0.3, alpha=a)
    if led > 0.01:
        on = 0.5 + 0.5 * math.sin(u * 4)
        m.draw(sphere_mesh(0.03, 10), xform=X @ T((0.55, 0.95, 0.12)), color=mix((0.2, 0.3, 0.2), C_OK, on),
               glow=1.0 * on * led, alpha=a)


XE_PIN = (-0.4, 0.55, 0.0)     # vị trí pin trong xe (cục bộ)


# =====================================================================  NHÀ ỐNG 3 TẦNG CẮT DỌC
HX0, HX1, HZ0, HZ1, FH = -3.0, 3.0, -2.2, 0.0, 2.8
XE_O = (-1.7, 0.0, -1.3)       # xe đỗ ở tầng trệt, sát cửa cuốn (mặt tiền x = HX0)
STAIR_X0, STAIR_X1, STAIR_Z = 0.5, 2.8, -1.65


def ve_nha(m, s3, add, u, a=1.0, toi=(0.0, 0.0, 0.0), cua_a=1.0, nguoi=1.0):
    """Nhà ống 3 tầng cắt dọc: bỏ tường trước (z = 0). toi[k]: tầng k tối/khói 0..1."""
    if a <= 0.01:
        return
    W_ = HX1 - HX0
    D_ = HZ1 - HZ0
    for f in range(3):
        y = f * FH
        wall = mix(C_WALL, (0.25, 0.25, 0.27), toi[f])
        # sàn (chừa ô cầu thang ở các tầng trên)
        if f == 0:
            m.draw(box_mesh((W_, 0.2, D_)), xform=T((0, y - 0.1, (HZ0 + HZ1) / 2)), color=C_FLOOR, alpha=a)
        else:
            m.draw(box_mesh((STAIR_X0 - HX0, 0.2, D_)), xform=T(((HX0 + STAIR_X0) / 2, y - 0.1, (HZ0 + HZ1) / 2)),
                   color=C_FLOOR, alpha=a)
            m.draw(box_mesh((HX1 - STAIR_X0, 0.2, 0.9)), xform=T(((STAIR_X0 + HX1) / 2, y - 0.1, -0.45)),
                   color=C_FLOOR, alpha=a)
        m.draw(box_mesh((W_, FH, 0.1)), xform=T((0, y + FH / 2, HZ0 - 0.05)), color=wall, alpha=a)
        m.draw(box_mesh((0.1, FH, D_)), xform=T((HX1 + 0.05, y + FH / 2, (HZ0 + HZ1) / 2)), color=wall, alpha=a)
        # đèn trần
        lit = 1 - toi[f]
        m.draw(sphere_mesh(0.12, 14), xform=T((-0.5, y + FH - 0.15, -1.1)), color=mix((0.3, 0.3, 0.3), (1.4, 1.3, 1.0), lit),
               glow=0.8 * lit, alpha=a)
        if lit > 0.05:
            s3.glow(add, (-0.5, y + FH - 0.3, -1.1), 1.6 * lit * a, (1.0, 0.9, 0.7))
        # cầu thang lên tầng trên
        if f < 2:
            n = 10
            for k in range(n):
                x = STAIR_X0 + (STAIR_X1 - STAIR_X0) * (k + 0.5) / n
                h = FH * (k + 1) / n
                m.draw(box_mesh(((STAIR_X1 - STAIR_X0) / n + 0.01, 0.2, 0.9)), xform=T((x, y + h - 0.1, STAIR_Z)),
                       color=C_WOOD, alpha=a)
        if f > 0:        # giường + người ngủ
            bx, bz = -1.5, -1.25
            m.draw(box_mesh((2.0, 0.35, 1.2), bevel=0.04), xform=T((bx, y + 0.18, bz)), color=C_WOOD, alpha=a)
            m.draw(box_mesh((1.9, 0.14, 1.12), bevel=0.05), xform=T((bx, y + 0.42, bz)), color=C_SHEET, alpha=a)
            if nguoi > 0:
                m.draw(sphere_mesh(0.13, 20), xform=T((bx - 0.7, y + 0.62, bz)), color=C_SKIN, alpha=a * nguoi)
                m.draw(box_mesh((1.3, 0.2, 0.75), bevel=0.08), xform=T((bx + 0.15, y + 0.56, bz)), color=C_BLANKET,
                       alpha=a * nguoi)
    # mái
    m.draw(box_mesh((W_ + 0.2, 0.25, D_ + 0.1)), xform=T((0, 3 * FH + 0.1, (HZ0 + HZ1) / 2)), color=(0.5, 0.3, 0.25),
           alpha=a)
    # mặt tiền: tường tầng trên + cửa cuốn tầng trệt (lá thép ngang)
    for f in (1, 2):
        m.draw(box_mesh((0.1, FH, D_)), xform=T((HX0 - 0.05, f * FH + FH / 2, (HZ0 + HZ1) / 2)),
               color=mix(C_WALL, (0.25, 0.25, 0.27), toi[f]), alpha=a)
    for k in range(14):
        y = 0.1 + k * 0.18
        m.draw(box_mesh((0.06, 0.15, D_ - 0.1)), xform=T((HX0 - 0.03, y, (HZ0 + HZ1) / 2)),
               color=(0.55, 0.57, 0.6), metal=0.5, alpha=a * cua_a)


def _duong_khoi(f, tgt):
    src = (XE_O[0] - 0.4, 0.9, XE_O[2])
    pts = [src, (src[0], FH - 0.4, src[2]), (1.4, FH - 0.4, STAIR_Z)]
    if f >= 1:
        pts.append((1.4, FH + FH - 0.4, STAIR_Z))
    if f >= 2:
        pts.append((1.4, 2 * FH + FH - 0.4, STAIR_Z))
    pts.append(tgt)
    return pts


def khoi_nha(s3, u, level, n=180, a=1.0):
    """Khói từ xe lan lên cầu thang, lấp tầng trệt rồi tầng 2, tầng 3; level 0..1."""
    if level <= 0.01 or a <= 0.01:
        return
    for i in range(n):
        f = i % 3
        tx = HX0 + 0.4 + (HX1 - HX0 - 0.8) * hsh(i, 31)
        ty = f * FH + FH - 0.35 - 0.9 * hsh(i, 32) ** 2
        tz = HZ0 + 0.3 + (HZ1 - HZ0 - 0.5) * hsh(i, 33)
        pts = _duong_khoi(f, (tx, ty, tz))
        st = f * 0.28 + 0.15 * hsh(i, 34)
        k = smooth(seg(level, st, st + 0.32))
        if k <= 0:
            continue
        L = [math.dist(p0, p1) for p0, p1 in zip(pts[:-1], pts[1:])]
        s = k * sum(L)
        q = pts[-1]
        for (p0, p1), l in zip(zip(pts[:-1], pts[1:]), L):
            if s <= l:
                g = s / max(l, 1e-6)
                q = tuple(np.asarray(p0) * (1 - g) + np.asarray(p1) * g)
                break
            s -= l
        q = (q[0] + 0.2 * math.sin(u * 0.7 + i), q[1] + 0.1 * math.sin(u * 0.9 + i * 1.3), q[2])
        s3.sphere(q, 0.33 + 0.15 * hsh(i, 35), C_SMOKE, a=a * 0.32 * min(1.0, k * 3))


# =====================================================================  THIẾT BỊ AN TOÀN
def ve_o_hen_gio(m, s3, add, X, u, a=1.0, quay=0.0, tat=0.0):
    """Ổ cắm hẹn giờ cơ gắn tường (mặt trước +z cục bộ): mặt số quay; tat → đèn chuyển đỏ."""
    if a <= 0.01:
        return
    m.draw(box_mesh((0.36, 0.42, 0.14), bevel=0.04), xform=X, color=(0.93, 0.93, 0.95), alpha=a)
    m.draw(cylinder_mesh(0.13, 0.05, 32), xform=X @ T((0, 0.06, 0.08)) @ Rx(math.pi / 2), color=(0.85, 0.85, 0.88),
           alpha=a)
    ang = -6.283 * quay
    m.draw(box_mesh((0.02, 0.11, 0.02)), xform=X @ T((0, 0.06, 0.11)) @ Rz(ang) @ T((0, 0.05, 0)),
           color=C_RED, alpha=a)
    for k in range(12):
        m.draw(box_mesh((0.012, 0.03, 0.01)), xform=X @ T((0, 0.06, 0.106)) @ Rz(k * 0.5236) @ T((0, 0.115, 0)),
               color=(0.3, 0.3, 0.32), alpha=a)
    c = mix(C_OK, C_RED, tat)
    m.draw(sphere_mesh(0.022, 10), xform=X @ T((0.12, -0.14, 0.08)), color=c, glow=1.0, alpha=a)


def ve_dau_bao(m, s3, add, X, u, a=1.0, alarm=0.0):
    """Đầu báo khói tròn gắn trần (mặt dưới hướng -y cục bộ)."""
    if a <= 0.01:
        return
    m.draw(cylinder_mesh(0.24, 0.08, 36), xform=X, color=(0.95, 0.95, 0.96), alpha=a)
    m.draw(cylinder_mesh(0.16, 0.05, 30), xform=X @ T((0, -0.05, 0)), color=(0.88, 0.88, 0.9), alpha=a)
    on = alarm * (0.5 + 0.5 * math.sin(u * 14))
    m.draw(sphere_mesh(0.025, 10), xform=X @ T((0.12, -0.06, 0.06)), color=mix((0.3, 0.06, 0.05), C_RED, max(on, 0.3)),
           glow=1.5 * on, alpha=a)
    if on > 0.05:
        s3.glow(add, tuple(apply(X, (0.12, -0.1, 0.06))), 0.7 * on * a, (1.0, 0.2, 0.15))


def vong_lap(img, x, y, r, u, toc, a=1.0, color=(1.0, 0.45, 0.15)):
    """Vòng mũi tên quay (2D): 3 cung có đầu mũi tên, quay với tốc độ toc (vòng/giây)."""
    from core.engine import line
    if a <= 0.01:
        return
    for k in range(3):
        a0 = u * toc * 6.283 + k * 2.094
        pts = [(x + r * math.cos(a0 + s * 1.6), y + r * math.sin(a0 + s * 1.6)) for s in np.linspace(0, 1, 18)]
        for p0, p1 in zip(pts[:-1], pts[1:]):
            line(img, p0, p1, color, width=12, a=a)
        e = a0 + 1.6
        tip = (x + r * math.cos(e), y + r * math.sin(e))
        tan = (-math.sin(e), math.cos(e))
        nor = (math.cos(e), math.sin(e))
        for sgn in (-1, 1):
            q = (tip[0] - tan[0] * 34 + sgn * nor[0] * 24, tip[1] - tan[1] * 34 + sgn * nor[1] * 24)
            line(img, tip, q, color, width=12, a=a)
