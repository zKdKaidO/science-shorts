"""Đạo cụ riêng của video "Khí CO khi đốt than sưởi và máy báo CO".

- Cảnh thật (Wikimedia Commons, assets/CREDIT.txt): ảnh tĩnh Ken Burns + dòng ghi nguồn.
- Phòng ngủ 3D cắt ngang: sàn, 2 tường, giường, người nằm ngủ (mô hình mượt), chậu than, cửa, cửa sổ.
- Phân tử: C đen, O xanh nhạt; đám CO trong phòng: xám mờ. Hồng cầu đỏ, hemoglobin 4 tiểu phần.
Trục: x phải, y lên, z về phía máy quay (mét). Phần chung (ma trận, cảnh thật, phụ đề) chép từ video gas.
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


# =====================================================================  MÀU
C_C = (0.16, 0.16, 0.18)          # nguyên tử cacbon
C_O = (0.55, 0.85, 1.10)          # nguyên tử ô-xi
C_CO = (0.62, 0.62, 0.66)         # đám khí CO
C_EMBER = (1.6, 0.55, 0.12)
C_RBC = (0.85, 0.08, 0.10)
C_RBC_BAD = (0.55, 0.12, 0.35)
C_E = (0.30, 0.65, 1.50)
C_RED = (1.30, 0.20, 0.18)
C_OK = (0.25, 0.95, 0.60)
C_WALL = (0.78, 0.76, 0.80)
C_FLOOR = (0.40, 0.33, 0.28)
C_WOOD = (0.55, 0.38, 0.25)
C_SHEET = (0.80, 0.82, 0.90)
C_BLANKET = (0.30, 0.42, 0.72)
C_SKIN = (0.88, 0.68, 0.55)
C_STEEL = (0.62, 0.64, 0.68)


def mix(a, b, k):
    k = min(1.0, max(0.0, k))
    return tuple(np.asarray(a, float) * (1 - k) + np.asarray(b, float) * k)


from core.khong_gian import look_at  # noqa: E402
from geometry.hinh_hoc import arrow3d  # noqa: E402,F401


def lk(eye, tgt, fov=38):
    return look_at(eye, tgt, fov)


# =====================================================================  PHÒNG NGỦ 3D
RX0, RX1, RZ0, RZ1, RH = -2.0, 2.0, -2.0, 1.2, 2.6
BRAZIER = (-0.55, 0.0, -0.55)      # chậu than cạnh giường
BED = (0.55, 0.0, -0.9)
DOOR_HINGE = (-2.0, 0.0, 0.55)
DET_WALL = (-1.97, 1.85, -0.2)     # máy báo CO trên tường cạnh cửa


@lru_cache(maxsize=None)
def brazier_mesh():
    return lathe([(0.0, 0.02), (0.16, 0.02), (0.22, 0.08), (0.27, 0.22), (0.25, 0.24), (0.20, 0.10),
                  (0.0, 0.07)], 40)


@lru_cache(maxsize=None)
def person_mesh():
    """Người nằm ngửa dọc trục z (đầu về phía -z), mô hình mượt: thân + đầu."""
    body = lathe([(0.0, -0.85), (0.10, -0.83), (0.15, -0.6), (0.19, -0.2), (0.22, 0.25), (0.20, 0.45),
                  (0.10, 0.55), (0.0, 0.56)], 28)
    return body


def ve_phong(m, s3, add, u, a=1.0, door=0.0, win_open=0.0, brazier=1.0, ember=1.0, person=1.0,
             breath=1.0, heater=0.0, warm=0.0):
    """Phòng ngủ cắt ngang (bỏ tường trước và tường phải)."""
    wall = mix(C_WALL, (1.0, 0.95, 0.85), warm)
    m.draw(box_mesh((RX1 - RX0, 0.06, RZ1 - RZ0)), xform=T(((RX0 + RX1) / 2, -0.03, (RZ0 + RZ1) / 2)),
           color=C_FLOOR, alpha=a)
    m.draw(box_mesh((RX1 - RX0, RH, 0.08)), xform=T(((RX0 + RX1) / 2, RH / 2, RZ0 - 0.04)), color=wall, alpha=a)
    m.draw(box_mesh((0.08, RH, RZ1 - RZ0)), xform=T((RX0 - 0.04, RH / 2, (RZ0 + RZ1) / 2)), color=wall,
           alpha=a)
    # cửa sổ trên tường sau
    wx, wy = -0.2, 1.65
    m.draw(box_mesh((1.0, 0.75, 0.05)), xform=T((wx, wy, RZ0 + 0.01)), color=(0.16, 0.22, 0.34), alpha=a,
           glow=0.15 + 0.5 * warm)
    for dx in (-0.5, 0.0, 0.5):
        m.draw(box_mesh((0.05, 0.8, 0.07)), xform=T((wx + dx, wy, RZ0 + 0.03)), color=C_WOOD, alpha=a)
    for dy in (-0.39, 0.39):
        m.draw(box_mesh((1.05, 0.05, 0.07)), xform=T((wx, wy + dy, RZ0 + 0.03)), color=C_WOOD, alpha=a)
    for sgn in (-1, 1):            # hai cánh cửa sổ mở ra
        ang = sgn * 1.4 * win_open
        hx = wx + sgn * 0.5
        X = T((hx, wy, RZ0 + 0.05)) @ Ry(-ang) @ T((-sgn * 0.25, 0, 0))
        m.draw(box_mesh((0.48, 0.72, 0.03)), xform=X, color=(0.6, 0.75, 0.9), alpha=0.35 * a)
    # cửa ra vào trên tường trái
    X = T(DOOR_HINGE) @ Ry(-1.3 * door) @ T((0.0, 1.0, -0.45))
    m.draw(box_mesh((0.05, 2.0, 0.9)), xform=X, color=C_WOOD, alpha=a)
    m.draw(sphere_mesh(0.035, 12), xform=X @ T((0.05, 0.0, -0.35)), color=C_STEEL, metal=0.8, alpha=a)
    # giường
    bx, _, bz = BED
    m.draw(box_mesh((1.15, 0.32, 2.1), bevel=0.04), xform=T((bx, 0.16, bz)), color=C_WOOD, alpha=a)
    m.draw(box_mesh((1.08, 0.14, 2.0), bevel=0.05), xform=T((bx, 0.38, bz)), color=C_SHEET, alpha=a)
    m.draw(box_mesh((1.15, 0.8, 0.08), bevel=0.03), xform=T((bx, 0.55, bz - 1.07)), color=C_WOOD, alpha=a)
    m.draw(box_mesh((0.6, 0.12, 0.35), bevel=0.05), xform=T((bx, 0.5, bz - 0.78)), color=(0.95, 0.95, 1.0),
           alpha=a)
    if person > 0:
        br = 1.0 + 0.025 * math.sin(u * 2.0 * breath) * breath
        m.draw(person_mesh(), xform=T((bx, 0.47, bz + 0.05)) @ Rx(math.pi / 2) @ S((1.0 * br, 1.0, 0.8 * br)),
               color=(0.55, 0.62, 0.72), alpha=a * person)
        m.draw(sphere_mesh(0.13, 24), xform=T((bx, 0.6, bz - 0.72)), color=C_SKIN, alpha=a * person)
        m.draw(sphere_mesh(0.135, 24), xform=T((bx, 0.63, bz - 0.75)) @ S((1.0, 0.7, 0.9)),
               color=(0.12, 0.09, 0.08), alpha=a * person)
        m.draw(box_mesh((1.02, 0.18 * br, 1.62), bevel=0.07), xform=T((bx, 0.53, bz + 0.12)),
               color=C_BLANKET, alpha=a * person)
    # chậu than
    if brazier > 0:
        X = T(BRAZIER)
        m.draw(brazier_mesh(), xform=X, color=(0.32, 0.30, 0.30), metal=0.4, alpha=a * brazier)
        for i in range(16):
            ang = i * 2.39
            rr = 0.17 * math.sqrt((i + 0.5) / 16)
            p = (BRAZIER[0] + rr * math.cos(ang), 0.2 + 0.03 * hsh(i, 2), BRAZIER[2] + rr * math.sin(ang))
            fl = 0.75 + 0.25 * math.sin(u * 3.1 + i * 1.7)
            m.draw(sphere_mesh(0.05, 12), xform=T(p), color=mix((0.15, 0.12, 0.1), C_EMBER, ember * fl),
                   glow=1.2 * ember * fl, alpha=a * brazier)
        if ember > 0.05:
            s3.glow(add, (BRAZIER[0], 0.3, BRAZIER[2]), 1.4, (1.0, 0.45, 0.12))
    if heater > 0:
        hx, hz = -1.2, -1.75
        m.draw(box_mesh((0.5, 0.6, 0.18), bevel=0.03), xform=T((hx, 0.32, hz)), color=(0.9, 0.9, 0.92),
               alpha=a * heater)
        for k in range(3):
            m.draw(cylinder_mesh(0.018, 0.42, 12), xform=T((hx, 0.18 + 0.13 * k, hz + 0.1)) @ Rz(math.pi / 2),
                   color=C_EMBER, glow=1.0, alpha=a * heater)
        s3.glow(add, (hx, 0.35, hz + 0.2), 0.9 * heater, (1.0, 0.5, 0.2))


def dam_co(s3, u, level, n=150, a=1.0, door=0.0):
    """Đám khí CO: các chấm xám mờ trôi khắp phòng; level 0..1 quyết định số chấm hiện và độ đậm."""
    if level <= 0.01:
        return
    nn = int(n * min(1.0, level))
    for i in range(nn):
        x = RX0 + 0.1 + (RX1 - RX0 - 0.2) * hsh(i, 1)
        z = RZ0 + 0.1 + (RZ1 - RZ0 - 0.2) * hsh(i, 2)
        y = 0.1 + (RH - 0.3) * hsh(i, 3)
        x += 0.15 * math.sin(u * 0.4 + i)
        y += 0.10 * math.sin(u * 0.33 + i * 1.3)
        if door > 0 and i % 9 == 0:                    # vài chấm thoát qua khe cửa
            ph = (u * 0.25 + hsh(i, 4)) % 1.0
            x, y, z = RX0 + 0.3 - 1.2 * ph, 1.0 + 0.4 * hsh(i, 5), DOOR_HINGE[2] - 0.2
        s3.sphere((x, y, z), 0.022, C_CO, a=0.45 * a * min(1.0, level * 1.3))


# =====================================================================  PHÂN TỬ
def phan_tu(s3, p, kind, a=1.0, r=0.09, rot=0.0):
    """kind: 'C', 'O2', 'CO', 'CO2'. Nguyên tử cầu: C đen, O xanh nhạt."""
    p = np.asarray(p, float)
    d = np.array([math.cos(rot), 0.0, math.sin(rot)])
    if kind == "C":
        s3.sphere(tuple(p), r, C_C, a=a)
    elif kind == "O2":
        s3.sphere(tuple(p - d * r * 0.7), r, C_O, a=a)
        s3.sphere(tuple(p + d * r * 0.7), r, C_O, a=a)
    elif kind == "CO":
        s3.sphere(tuple(p - d * r * 0.75), r, C_C, a=a)
        s3.sphere(tuple(p + d * r * 0.75), r * 0.95, C_O, a=a)
    elif kind == "CO2":
        s3.sphere(tuple(p), r, C_C, a=a)
        s3.sphere(tuple(p - d * r * 1.4), r * 0.95, C_O, a=a)
        s3.sphere(tuple(p + d * r * 1.4), r * 0.95, C_O, a=a)


@lru_cache(maxsize=None)
def rbc_mesh():
    """Hồng cầu lõm hai mặt (lathe), bán kính 1."""
    return lathe([(0.0, 0.10), (0.3, 0.16), (0.6, 0.24), (0.85, 0.22), (0.98, 0.10), (1.0, 0.0),
                  (0.98, -0.10), (0.85, -0.22), (0.6, -0.24), (0.3, -0.16), (0.0, -0.10)], 40)


HB_SITES = [np.array(v, float) / np.linalg.norm(v) for v in ((1, 1, 1), (-1, -1, 1), (-1, 1, -1), (1, -1, -1))]


def ve_hemoglobin(m, s3, add, u, a=1.0, co=(0, 0, 0, 0), o2=(1, 1, 1, 1), flash=(0, 0, 0, 0)):
    """Hemoglobin 4 tiểu phần quanh gốc toạ độ; mỗi tiểu phần có một nhóm heme (đĩa đỏ phát sáng) hướng ra ngoài.
    co[i], o2[i] ∈ 0..1: mức gắn CO / O₂ ở chỗ i."""
    for i, d in enumerate(HB_SITES):
        c = d * 0.55
        col = mix(C_RBC, C_RBC_BAD, co[i])
        m.draw(sphere_mesh(0.62, 32), xform=T(c) @ S((1.0, 0.9, 1.05)), color=col, alpha=0.9 * a, glow=0.1)
        hp = d * 1.12
        m.draw(cylinder_mesh(0.16, 0.05, 24), xform=T(hp) @ align_y(d), color=(1.2, 0.25, 0.2),
               glow=0.6 + 0.8 * flash[i], alpha=a)
        site = d * 1.36
        if co[i] > 0.01:
            phan_tu(s3, site + d * 0.25 * (1 - co[i]) * 4, "CO", a=a * min(1, co[i] * 2), r=0.1,
                    rot=math.atan2(d[2], d[0]))
        if o2[i] > 0.01:
            phan_tu(s3, site + d * 0.25 * (1 - o2[i]) * 4, "O2", a=a * min(1, o2[i] * 2), r=0.1,
                    rot=math.atan2(d[2], d[0]) + 1.2)
        if flash[i] > 0.01:
            s3.glow(add, tuple(site), 0.9 * flash[i], (1.0, 0.9, 0.5))


# =====================================================================  MÁY BÁO CO
@lru_cache(maxsize=None)
def det_body():
    return box_mesh((0.5, 0.5, 0.16), bevel=0.06)


def ve_may_bao(m, s3, add, X, u, a=1.0, alarm=0.0):
    """Máy báo CO trắng gắn tường; X: ma trận đặt (mặt trước hướng +z cục bộ)."""
    m.draw(det_body(), xform=X, color=(0.93, 0.93, 0.95), alpha=a)
    for k in range(5):
        m.draw(box_mesh((0.22, 0.015, 0.02)), xform=X @ T((0.06, -0.06 + 0.035 * k, 0.085)),
               color=(0.5, 0.5, 0.55), alpha=a)
    on = alarm * (0.5 + 0.5 * math.sin(u * 14))
    m.draw(sphere_mesh(0.03, 12), xform=X @ T((-0.17, 0.15, 0.085)), color=mix((0.3, 0.05, 0.05), C_RED, on),
           glow=1.5 * on, alpha=a)
    m.draw(sphere_mesh(0.025, 12), xform=X @ T((-0.17, 0.06, 0.085)), color=C_OK, glow=0.6, alpha=a)
    if on > 0.05:
        s3.glow(add, tuple(apply(X, (-0.17, 0.15, 0.12))), 0.5 * on, (1.0, 0.2, 0.15))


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
