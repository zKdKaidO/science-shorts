"""Đạo cụ riêng của video "Nổ khí gas và máy báo gas".

- Cảnh thật (Wikimedia Commons, giấy phép CC/CC0): chuỗi ảnh cắt sẵn (chuan_bi_canh_that.py), ảnh tĩnh
  chạy Ken Burns, dòng ghi nguồn. Phụ đề tiếng Việt theo lời đọc (cum + CUES ở video.py).
- Căn bếp 3D cắt ngang: sàn, 2 tường, tủ bếp, bếp, bình gas đỏ, dây dẫn, công tắc, cửa sổ, máy báo gas.
- Lớp gas rò rỉ: tím nhạt mờ, đọng sát sàn và dâng dần.

Màu cố định: gas tím nhạt; vùng nổ cam; tia lửa vàng trắng; bình gas đỏ; ô-xi xanh nhạt; electron xanh lam;
cảnh báo đỏ. Trục: x phải, y lên, z về phía máy quay (đơn vị mét). Ma trận chép theo video trước.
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
FPS_SRC = 353 / 12          # clip nổ bình gas (Ấn Độ) 29,42 hình/giây

# ---------------------------------------------------------------- màu
C_GAS = (0.78, 0.55, 1.10)
C_LIQ = (0.55, 0.32, 0.85)
C_FIRE = (1.40, 0.62, 0.18)
C_SPARK = (1.6, 1.4, 0.8)
C_CYL = (0.85, 0.10, 0.10)
C_O2 = (0.55, 0.85, 1.10)
C_E = (0.30, 0.65, 1.50)
C_RED = (1.30, 0.20, 0.18)
C_OK = (0.25, 0.95, 0.60)
C_WALL = (0.80, 0.78, 0.74)
C_FLOOR = (0.42, 0.36, 0.32)
C_WOOD = (0.62, 0.45, 0.30)
C_TOP = (0.30, 0.30, 0.32)
C_STEEL = (0.75, 0.77, 0.80)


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
            n += {"sno2": 4, "pccc": 4, "điôxit": 3, "electron": 3, "propan": 2, "butan": 2}.get(w, 1)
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


# =====================================================================  CĂN BẾP 3D
from geometry.hinh_hoc import arrow3d  # noqa: E402
from core.khong_gian import look_at  # noqa: E402

ROOM_X, ROOM_Z, ROOM_H = 2.0, 2.0, 2.7        # nửa rộng x, nửa sâu z, cao (m)
CYL_POS = (0.55, 0.0, -1.62)                  # bình gas 12 kg đứng cạnh tủ bếp
STOVE_POS = (-0.45, 0.9, -1.65)
SWITCH_POS = (1.35, 1.25, -1.985)             # công tắc trên tường sau
DET_POS = (1.95, 0.42, -1.985)                # máy báo gas: cách sàn ~0,4 m, cách bình ~1,5 m
WIN_Z = (-1.25, -0.25)


def lk(eye, tgt, fov=38):
    return look_at(np.asarray(eye, float), np.asarray(tgt, float), fov)


@lru_cache(maxsize=None)
def cyl_mesh():
    """Bình gas 12 kg: thân trụ bo tròn, chân đế, quai và cổ van (cao ~0,6 m)."""
    prof = [(0.0, 0.0), (0.13, 0.0), (0.14, 0.03), (0.13, 0.05), (0.15, 0.08), (0.155, 0.12), (0.155, 0.44),
            (0.14, 0.50), (0.10, 0.54), (0.04, 0.56), (0.035, 0.6), (0.0, 0.6)]
    return lathe(prof, 36)


@lru_cache(maxsize=None)
def cyl_ring():
    return lathe([(0.10, 0.52), (0.115, 0.52), (0.115, 0.66), (0.10, 0.66), (0.10, 0.52)], 28)


@lru_cache(maxsize=None)
def valve_mesh():
    return _merge([cylinder_mesh(0.03, 0.08, 16), box_mesh((0.1, 0.035, 0.035), 0.005)])


@lru_cache(maxsize=None)
def hose_mesh():
    a = np.array(CYL_POS) + (0, 0.64, 0)
    pts = [a, a + (0.0, 0.10, 0.08), a + (-0.25, 0.12, 0.18), a + (-0.6, 0.05, 0.12),
           (STOVE_POS[0] + 0.25, 0.55, -1.55), (STOVE_POS[0] + 0.2, 0.85, -1.62)]
    pts = [np.asarray(p, float) for p in pts]
    # nội suy mượt
    out = []
    for i in range(len(pts) - 1):
        for t in np.linspace(0, 1, 8, endpoint=False):
            out.append(pts[i] * (1 - t) + pts[i + 1] * t)
    out.append(pts[-1])
    sm = [out[0]] + [(out[i - 1] + 2 * out[i] + out[i + 1]) / 4 for i in range(1, len(out) - 1)] + [out[-1]]
    return tube_along([tuple(p) for p in sm], r=0.018, n=10)


def hose_point(k):
    """Điểm trên dây dẫn (0 = cổ bình, 1 = bếp) — dùng đặt chỗ nứt."""
    a = np.array(CYL_POS) + (0, 0.64, 0)
    pts = [a, a + (0.0, 0.10, 0.08), a + (-0.25, 0.12, 0.18), a + (-0.6, 0.05, 0.12)]
    i = min(2, int(k * 3))
    t = k * 3 - i
    return tuple(pts[i] * (1 - t) + pts[i + 1] * t)


@lru_cache(maxsize=None)
def detector_mesh():
    body = box_mesh((0.16, 0.10, 0.05), 0.015)
    grill = cylinder_mesh(0.03, 0.02, 20)
    return body, grill


def ve_may_bao(m, X, a=1.0, alarm=0.0, u=0.0):
    body, grill = detector_mesh()
    m.draw(body, xform=X, color=(0.92, 0.93, 0.95), metal=0.1, alpha=a)
    m.draw(grill, xform=X @ T((0, 0.0, 0.03)) @ Rx(math.pi / 2), color=(0.55, 0.57, 0.6), metal=0.6, alpha=a)
    led = alarm * (0.5 + 0.5 * math.sin(u * 14)) if alarm > 0 else 0.0
    m.draw(sphere_mesh(0.012, 10), xform=X @ T((0.055, 0.03, 0.03)),
           color=mix((0.2, 0.9, 0.3), C_RED, alarm), glow=0.6 + 1.2 * led, alpha=a)


def ve_bep(m, a=1.0, cyl_tilt=0.0, valve_open=0.0, gas_h=0.0, gas_a=0.0, hide_back=0.0, wall_tilt=0.0,
           detector=False, alarm=0.0, u=0.0, window_open=0.0, hose_crack=0.0, flame_tint=0.0):
    """Vẽ căn bếp cắt ngang. gas_h: độ cao lớp gas (m); wall_tilt: góc đổ tường (rad) khi nổ."""
    tint = lambda c: mix(c, (1.3, 0.55, 0.2), flame_tint * 0.6)  # noqa: E731
    # sàn
    m.draw(box_mesh((2 * ROOM_X, 0.08, 2 * ROOM_Z), 0.0), xform=T((0, -0.04, 0)), color=tint(C_FLOOR), alpha=a)
    # tường sau (đổ ra sau quanh mép dưới khi nổ)
    Wb = T((0, 0, -ROOM_Z)) @ Rx(-wall_tilt) @ T((0, ROOM_H / 2, -0.04))
    m.draw(box_mesh((2 * ROOM_X, ROOM_H, 0.08), 0.0), xform=Wb, color=tint(C_WALL), alpha=a * (1 - hide_back))
    # tường trái + cửa sổ
    Wl = T((-ROOM_X, 0, 0)) @ Rz(wall_tilt * 0.8) @ T((-0.04, 0, 0))
    z0, z1 = WIN_Z
    for zc, zl, yc, yl in [(-ROOM_Z + (z0 + ROOM_Z) / 2, z0 + ROOM_Z, ROOM_H / 2, ROOM_H),
                           ((z1 + ROOM_Z) / 2, ROOM_Z - z1, ROOM_H / 2, ROOM_H),
                           ((z0 + z1) / 2, z1 - z0, 0.55, 1.1), ((z0 + z1) / 2, z1 - z0, 2.35, 0.7)]:
        m.draw(box_mesh((0.08, yl, zl), 0.0), xform=Wl @ T((0, yc, zc)), color=tint(C_WALL), alpha=a)
    # khung kính cửa sổ (mở = quay cánh)
    m.draw(box_mesh((0.02, 0.9, z1 - z0), 0.0),
           xform=Wl @ T((0, 1.55, z1)) @ Ry(-1.3 * window_open) @ T((0, 0, -(z1 - z0) / 2)),
           color=(0.55, 0.75, 0.95), metal=0.8, alpha=a * 0.35)
    # tủ bếp + mặt đá + bếp
    m.draw(box_mesh((2.2, 0.86, 0.62), 0.01), xform=T((-0.85, 0.43, -1.67)), color=C_WOOD, alpha=a)
    m.draw(box_mesh((2.24, 0.05, 0.66), 0.005), xform=T((-0.85, 0.885, -1.67)), color=C_TOP, metal=0.3, alpha=a)
    m.draw(box_mesh((0.7, 0.06, 0.42), 0.01), xform=T(STOVE_POS), color=(0.12, 0.12, 0.13), metal=0.6, alpha=a)
    for dx in (-0.17, 0.17):
        m.draw(cylinder_mesh(0.07, 0.02, 20), xform=T((STOVE_POS[0] + dx, 0.94, STOVE_POS[2])),
               color=(0.3, 0.3, 0.3), metal=0.8, alpha=a)
    # tủ treo
    m.draw(box_mesh((1.6, 0.6, 0.35), 0.01), xform=T((-1.1, 2.0, -1.8)), color=C_WOOD, alpha=a * (1 - hide_back))
    # bình gas (+ nghiêng/nằm)
    Xc = T(CYL_POS) @ Rz(cyl_tilt)
    m.draw(cyl_mesh(), xform=Xc, color=C_CYL, metal=0.35, alpha=a)
    m.draw(cyl_ring(), xform=Xc, color=C_CYL, metal=0.35, alpha=a)
    m.draw(valve_mesh(), xform=Xc @ T((0, 0.62, 0)) @ Ry(valve_open * 1.6), color=C_STEEL, metal=0.8, alpha=a)
    if cyl_tilt == 0.0:
        m.draw(hose_mesh(), color=(0.15, 0.15, 0.16), metal=0.1, alpha=a)
    # công tắc
    m.draw(box_mesh((0.09, 0.12, 0.02), 0.005), xform=T(SWITCH_POS), color=(0.95, 0.95, 0.93), alpha=a)
    if detector:
        ve_may_bao(m, T(DET_POS) @ S(1.0), a, alarm, u)
    # lớp gas sát sàn
    if gas_h > 0.01 and gas_a > 0.01:
        m.draw(box_mesh((2 * ROOM_X - 0.1, gas_h, 2 * ROOM_Z - 0.1), 0.0), xform=T((0, gas_h / 2, 0)),
               color=C_GAS, glow=0.25, alpha=gas_a * 0.32)
        for i in range(26):          # cuộn sương sát sàn
            x = -1.8 + 3.6 * hsh(i, 1)
            z = -1.8 + 3.6 * hsh(i, 2)
            r = 0.18 + 0.25 * hsh(i, 3)
            yy = min(gas_h, 0.05 + gas_h * 0.8 * hsh(i, 4)) + 0.05 * math.sin(u * 0.9 + i)
            m.draw(sphere_mesh(1.0, 12), xform=T((x + 0.12 * math.sin(u * 0.5 + i), yy, z)) @ S((r, r * 0.35, r)),
                   color=C_GAS, glow=0.3, alpha=gas_a * 0.18)
    return Xc


def tia_xi(s3, add, p, d, u, k=1.0, n=10):
    """Tia gas xì ra tại p theo hướng d (sương tím)."""
    d = np.asarray(d, float)
    for i in range(n):
        ph = (u * 1.6 + i / n) % 1.0
        q = np.asarray(p, float) + d * ph * 0.5 * k + np.array([0, -0.25 * ph * ph, 0])
        s3.sphere(tuple(q), (0.02 + 0.07 * ph) * k, C_GAS, a=0.45 * (1 - ph) * k)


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
