"""Đạo cụ riêng của video "Nước thải giặt jean và rửa nhựa".

- Không có ảnh thật (chưa tải tư liệu): mọi cảnh là 3D + doodle vẽ tay (core/ve_tay) làm hình minh hoạ.
- Màu cố định: ô-xi xanh lam sáng; tinh bột trắng kem; vi khuẩn hiếu khí xanh lá; vi khuẩn khử sun-phát và
  khí trứng thối vàng lục; màu chàm xanh đậm; nhựa cam; sắt gỉ cam nâu; FeS đen.
Trục: x phải, y lên, z về phía máy quay (mét). Phần chung (ma trận, phụ đề, đếm tiếng) chép từ video khí CO.
"""
import math
import re
from functools import lru_cache
from pathlib import Path

import numpy as np

from core.engine import IMAGE, W, H, blit, size_of
from core.khong_gian import Scene3
from core.luoi_3d import Mesh3D
from core.the_chu import ghi_nguon, phu_de, phu_de_in
from geometry.hinh_hoc import Mesh, _merge, box_mesh, cylinder_mesh, sphere_mesh, tube_along
from geometry.hinh_hoc import lathe as _lathe


def lathe(profile, n=32):
    """lathe của thư viện có lru_cache → đổi list sang tuple."""
    return _lathe(tuple(tuple(float(v) for v in p) for p in profile), n)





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


# =====================================================================  PHỤ ĐỀ
PD_Y = 1335          # phụ đề thấp hơn (góp ý 11/12), vẫn trên dòng ghi nguồn ở 1500–1560


EXTRA_TIENG = {"co": 2, "co2": 3, "co₂": 3, "o2": 2, "o₂": 2, "ma": 1}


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






# =====================================================================  MÀU
C_O = (0.45, 0.85, 1.35)          # ô-xi xanh lam sáng
C_STARCH = (1.05, 0.98, 0.82)     # tinh bột trắng kem
C_BAC = (0.30, 1.00, 0.45)        # vi khuẩn hiếu khí xanh lá
C_SRB = (0.85, 0.95, 0.20)        # vi khuẩn khử sun-phát, khí trứng thối: vàng lục
C_H = (0.92, 0.92, 0.95)          # hiđro
C_FE = (0.95, 0.45, 0.15)         # ion sắt gỉ
C_FES = (0.06, 0.06, 0.07)        # sắt sunfua đen
C_INDIGO = (0.10, 0.16, 0.55)     # màu chàm
C_PLASTIC = (1.25, 0.50, 0.10)    # nhựa cam
C_C = (0.20, 0.20, 0.23)          # các-bon
C_RBC = (0.85, 0.08, 0.10)
C_STEEL = (0.62, 0.64, 0.68)
C_CONC = (0.52, 0.52, 0.55)       # bê tông
C_WEED = (0.25, 0.75, 0.30)
C_FISH = (0.70, 0.78, 0.88)
C_WATER = (0.10, 0.30, 0.38)
C_DIRTY = (0.06, 0.07, 0.07)
C_RED = (1.30, 0.20, 0.18)


# =====================================================================  NỀN 2D
def _lin(c):
    from core.bang_mau import tuyen_tinh_tu_srgb
    return tuple(float(tuyen_tinh_tu_srgb(min(1.0, max(0.0, v)))) for v in c)


def nen_doc(img, tren, duoi, a=1.0, u=0.0, vig=0.35):
    """Nền GPU (vẽ DƯỚI lưới 3D): sáng tren phía trên-trái, duoi phía dưới-phải, vignette.
    Không dùng hình chữ nhật 2D làm nền vì lớp 2D luôn vẽ đè lên Mesh3D."""
    img.nen = (1, _lin(mix(tren, duoi, 0.55)), _lin(tren), _lin(duoi), float(u), 1.0, vig)


def tia_nang(add, u, a=1.0, n=6, x0=540, top=-80, dai=1500, mau=(0.55, 0.75, 0.8)):
    """Tia nắng xiên xuống nước (2D, cộng sáng); dai = độ dài tia (px)."""
    from core.engine import line
    if a <= 0.01 or dai <= 5:
        return
    for i in range(n):
        x = x0 - 420 + 840 * (i + 0.5) / n + 40 * math.sin(u * 0.4 + i)
        w = 70 + 40 * hsh(i, 3)
        k = 0.10 + 0.06 * math.sin(u * 0.8 + i * 2.1)
        for j in range(4):                               # nhạt dần theo độ sâu
            y0 = top + dai * j / 4
            y1 = top + dai * (j + 1) / 4
            line(add, (x + 0.18 * (y0 - top), y0), (x + 0.18 * (y1 - top), y1), mau, width=w,
                 a=a * k * (1 - j / 4.5))


# =====================================================================  HẠT, PHÂN TỬ
def phan_tu(s3, p, kind, a=1.0, r=0.09, rot=0.0):
    """kind: 'O2', 'CO', 'CO2', 'H2S', 'FeS', 'Fe'. Nguyên tử cầu."""
    p = np.asarray(p, float)
    d = np.array([math.cos(rot), 0.0, math.sin(rot)])
    up = np.array([0.0, 1.0, 0.0])
    if kind == "O2":
        s3.sphere(tuple(p - d * r * 0.7), r, C_O, a=a)
        s3.sphere(tuple(p + d * r * 0.7), r, C_O, a=a)
    elif kind == "CO":
        s3.sphere(tuple(p - d * r * 0.75), r, C_C, a=a)
        s3.sphere(tuple(p + d * r * 0.75), r * 0.95, C_O, a=a)
    elif kind == "CO2":
        s3.sphere(tuple(p), r, C_C, a=a)
        s3.sphere(tuple(p - d * r * 1.4), r * 0.95, C_O, a=a)
        s3.sphere(tuple(p + d * r * 1.4), r * 0.95, C_O, a=a)
    elif kind == "H2S":
        s3.sphere(tuple(p), r * 1.15, C_SRB, a=a)
        s3.sphere(tuple(p + (d * 0.8 + up * 0.6) * r * 1.1), r * 0.6, C_H, a=a)
        s3.sphere(tuple(p + (-d * 0.8 + up * 0.6) * r * 1.1), r * 0.6, C_H, a=a)
    elif kind == "Fe":
        s3.sphere(tuple(p), r * 1.1, C_FE, a=a)
    elif kind == "FeS":
        s3.sphere(tuple(p - d * r * 0.6), r, C_FES, a=a)
        s3.sphere(tuple(p + d * r * 0.6), r, (0.12, 0.12, 0.10), a=a)


@lru_cache(maxsize=None)
def vi_khuan_mesh():
    """Vi khuẩn hình que (thân trụ bo hai đầu) dọc trục x, dài 1, rộng 0,4."""
    return loft_t(((-0.5, 0, 0, 0.02, 0.02), (-0.47, 0, 0, 0.12, 0.12), (-0.38, 0, 0, 0.19, 0.19),
                   (-0.2, 0, 0, 0.2, 0.2), (0.2, 0, 0, 0.2, 0.2), (0.38, 0, 0, 0.19, 0.19),
                   (0.47, 0, 0, 0.12, 0.12), (0.5, 0, 0, 0.02, 0.02)))


def loft_t(stations, n=24, fine=2):
    from geometry.hinh_hoc import loft
    return loft(tuple(tuple(float(v) for v in s) for s in stations), n, fine)


def vi_khuan(m, p, u, i, mau=C_BAC, a=1.0, k=1.0, tach=0.0, goc=0.0):
    """Một vi khuẩn (hoặc đang nhân đôi: tach 0..1 tách thành hai con dọc trục)."""
    if a <= 0.01:
        return
    wob = 0.15 * math.sin(u * 2.3 + i * 1.7)
    R = Ry(goc + wob) @ Rz(0.3 * math.sin(u * 1.1 + i))
    if tach <= 0.0:
        m.draw(vi_khuan_mesh(), xform=T(p) @ R @ S(k), color=mau, alpha=a, glow=0.25)
        return
    d = 0.32 * k * smooth(tach)
    for sg in (-1, 1):
        X = T(p) @ R @ T((sg * d, 0, 0)) @ S((k * (0.75 + 0.25 * smooth(tach)), k, k))
        m.draw(vi_khuan_mesh(), xform=X, color=mau, alpha=a, glow=0.25)


def vi_khuan_nhan_doi(m, goc_p, u, t0, nhip=0.9, toi_da=8, mau=C_BAC, a=1.0, k=0.6, r=0.9, i0=0):
    """Đàn vi khuẩn 1 → 2 → 4 → 8 từ t0; mỗi đời dài nhip giây; trả số con hiện tại."""
    doi = 0 if u < t0 else min(int(math.log2(toi_da)), int((u - t0) / nhip))
    n = 2 ** doi
    tach = 0.0
    if u >= t0 and n < toi_da:
        tach = seg(u, t0 + (doi + 1) * nhip - 0.35, t0 + (doi + 1) * nhip)
    for j in range(n):
        ang = j * 2.39996 + i0
        rr = r * math.sqrt(j / max(1, toi_da)) * 1.3
        p = (goc_p[0] + rr * math.cos(ang), goc_p[1] + 0.25 * math.sin(ang * 1.7), goc_p[2] + rr * math.sin(ang))
        vi_khuan(m, p, u, j + i0, mau, a, k, tach, goc=ang)
    return n


def hat_tinh_bot(m, s3, add, p, r=0.12, a=1.0, glow=0.35, i=0):
    if a <= 0.01:
        return
    m.draw(sphere_mesh(r, 20), xform=T(p) @ S((1.0, 0.85 + 0.1 * hsh(i, 1), 1.0)), color=C_STARCH, alpha=a,
           glow=glow)


# =====================================================================  CÁ
@lru_cache(maxsize=None)
def ca_than():
    """Thân cá dọc trục x (đầu về +x), dài ~1,2."""
    return loft_t(((-0.62, 0.0, 0, 0.02, 0.01), (-0.45, 0.0, 0, 0.10, 0.04), (-0.25, 0.01, 0, 0.18, 0.08),
                   (0.0, 0.02, 0, 0.23, 0.11), (0.25, 0.02, 0, 0.21, 0.11), (0.45, 0.0, 0, 0.14, 0.09),
                   (0.58, -0.02, 0, 0.05, 0.04), (0.6, -0.02, 0, 0.01, 0.01)), 28, 3)


@lru_cache(maxsize=None)
def ca_duoi():
    return loft_t(((0.0, 0, 0, 0.02, 0.01), (0.12, 0, 0, 0.16, 0.012), (0.2, 0, 0, 0.24, 0.008)), 16, 2)


def ca(m, p, u, huong=0.0, a=1.0, k=1.0, boi=1.0, mau=C_FISH, nghieng=0.0):
    """Cá 3D: thân loft + đuôi vẫy; huong = góc quay quanh y (0: đầu về +x)."""
    if a <= 0.01:
        return
    X = T(p) @ Ry(huong) @ Rz(nghieng) @ S(k)
    m.draw(ca_than(), xform=X, color=mau, alpha=a, metal=0.3)
    vay = 0.45 * math.sin(u * 9.0) * boi
    m.draw(ca_duoi(), xform=X @ T((-0.6, 0, 0)) @ Ry(math.pi + vay), color=mix(mau, (0.4, 0.5, 0.7), 0.4),
           alpha=a, metal=0.2)
    m.draw(sphere_mesh(0.035, 10), xform=X @ T((0.42, 0.05, 0.085)), color=(0.02, 0.02, 0.03), alpha=a)
    m.draw(sphere_mesh(0.035, 10), xform=X @ T((0.42, 0.05, -0.085)), color=(0.02, 0.02, 0.03), alpha=a)


# =====================================================================  RONG
def rong(m, goc_p, u, i, cao=1.6, a=1.0, mau=C_WEED, song=1.0):
    """Cọng rong uốn lượn theo dòng nước."""
    if a <= 0.01:
        return
    n = 12
    P = []
    for j in range(n):
        y = cao * j / (n - 1)
        x = goc_p[0] + 0.18 * math.sin(u * 1.2 + i + j * 0.5) * (j / n) * song
        P.append((x, goc_p[1] + y, goc_p[2] + 0.05 * math.sin(j + i)))
    rr = tuple(0.05 * (1 - 0.7 * j / n) for j in range(n))
    m.draw(tube_along(P, np.asarray(rr), 8), color=mau, alpha=a, glow=0.05)


# =====================================================================  XƯỞNG, KÊNH, ỐNG
@lru_cache(maxsize=None)
def mai_xuong():
    """Mái răng cưa của nhà xưởng (lăng trụ tam giác ghép)."""
    from geometry.hinh_hoc import Mesh, _merge
    parts = []
    for k in range(3):
        x0 = -0.75 + 0.5 * k
        v = np.array([[x0, 0, -0.6], [x0 + 0.5, 0, -0.6], [x0 + 0.5, 0.35, -0.6],
                      [x0, 0, 0.6], [x0 + 0.5, 0, 0.6], [x0 + 0.5, 0.35, 0.6]], float)
        f = [(0, 2, 1), (3, 4, 5), (0, 3, 5), (0, 5, 2), (1, 2, 5), (1, 5, 4), (0, 1, 4), (0, 4, 3)]
        n = np.zeros_like(v)
        parts.append(_from(v, f))
    return _merge(parts)


def _from(v, f):
    from geometry.hinh_hoc import _from_faces
    return _from_faces(v, f)


def xuong(m, s3, add, p, u, den=1.0, a=1.0, i=0, nhua=False):
    """Một nhà xưởng nhỏ: thân hộp + mái răng cưa + dãy cửa sổ sáng (den 0..1)."""
    X = T(p)
    m.draw(box_mesh((1.5, 0.9, 1.2), bevel=0.02), xform=X @ T((0, 0.45, 0)),
           color=(0.42, 0.44, 0.50) if not nhua else (0.48, 0.42, 0.40), alpha=a)
    m.draw(mai_xuong(), xform=X @ T((0, 0.9, 0)), color=(0.30, 0.32, 0.38), alpha=a)
    for k in range(4):
        fl = den * (0.85 + 0.15 * math.sin(u * 7 + k * 3 + i))
        m.draw(box_mesh((0.22, 0.2, 0.02)), xform=X @ T((-0.5 + 0.33 * k, 0.5, 0.61)),
               color=mix((0.06, 0.07, 0.09), (1.4, 1.1, 0.6), fl), glow=1.2 * fl, alpha=a)
    if den > 0.05:
        s3.glow(add, (p[0], p[1] + 0.5, p[2] + 0.7), 0.9 * den, (0.9, 0.7, 0.35))


def kenh(m, u, x0=-6, x1=6, z0=-1.5, z1=3.5, y=-0.6, mau=C_WATER, a=1.0):
    """Mặt kênh (tấm mỏng) và hai bờ bê tông."""
    m.draw(box_mesh((x1 - x0, 0.02, z1 - z0)), xform=T(((x0 + x1) / 2, y, (z0 + z1) / 2)), color=mau,
           metal=0.6, alpha=a)
    m.draw(box_mesh((x1 - x0, 0.6, 0.3)), xform=T(((x0 + x1) / 2, y + 0.2, z0 - 0.15)), color=C_CONC, alpha=a)


def ong_cong(m, s3, p, u, chay=1.0, a=1.0, mau_nuoc=(0.10, 0.11, 0.14)):
    """Ống cống nằm ngang ló ra bờ kênh tại p (miệng ống hướng +z), nước sẫm đổ xuống."""
    m.draw(cylinder_mesh(0.16, 0.8, 24, caps=False), xform=T(p) @ Rx(math.pi / 2), color=C_STEEL, metal=0.6,
           alpha=a)
    if chay <= 0.01:
        return
    mo = np.asarray(p, float) + (0, 0, 0.4)
    for i in range(36):
        ph = (u * 1.2 + i / 36) % 1.0
        q = mo + (0.06 * (hsh(i, 1) - 0.5), -1.1 * ph * ph - 0.02, 0.35 * ph + 0.05 * hsh(i, 2))
        s3.sphere(tuple(q), 0.05 + 0.03 * hsh(i, 3), mau_nuoc, a=a * chay * 0.95)


# =====================================================================  SỢI VẢI, LỒNG GIẶT
@lru_cache(maxsize=None)
def soi_mesh(R=0.09, length=4.0, pha=0.0):
    """Một sợi chỉ xoắn 3 tao dọc trục x."""
    from geometry.hinh_hoc import _merge
    parts = []
    for k in range(3):
        th = np.linspace(0, 2 * math.pi * 7, 220) + k * 2 * math.pi / 3 + pha
        P = np.column_stack((np.linspace(-length / 2, length / 2, 220), R * np.cos(th), R * np.sin(th)))
        parts.append(tube_along(P, 0.075, 10))
    return _merge(parts)


@lru_cache(maxsize=None)
def long_giat():
    """Lồng giặt trụ đột lỗ, trục z."""
    return cylinder_mesh(1.3, 1.4, 48, caps=False)


# =====================================================================  NHỰA, DAO XAY
@lru_cache(maxsize=None)
def manh_nhua(i):
    """Mảnh nhựa dẹt méo (hộp xoay ngẫu nhiên)."""
    return box_mesh((0.5 + 0.3 * hsh(i, 1), 0.06, 0.35 + 0.25 * hsh(i, 2)), bevel=0.02)


def chuoi_pe(s3, p0, u, n=16, a=1.0, r=0.1, k_song=1.0):
    """Mạch polyetylen: các-bon zíc zắc dọc x, mỗi các-bon 2 hiđro; uốn lượn nhẹ."""
    for j in range(n):
        x = p0[0] + (j - n / 2) * r * 1.6
        y = p0[1] + (0.12 if j % 2 else -0.12) * r * 2 + 0.25 * math.sin(u * 0.7 + j * 0.45) * k_song
        z = p0[2] + 0.12 * math.sin(u * 0.5 + j * 0.3) * k_song
        s3.sphere((x, y, z), r, C_C, a=a)
        sg = 1 if j % 2 else -1
        s3.sphere((x, y + sg * r * 1.35, z + r * 0.8), r * 0.55, C_H, a=a)
        s3.sphere((x, y + sg * r * 1.35, z - r * 0.8), r * 0.55, C_H, a=a)
        if j:
            xp = p0[0] + (j - 1 - n / 2) * r * 1.6
            yp = p0[1] + (0.12 if (j - 1) % 2 else -0.12) * r * 2 + 0.25 * math.sin(u * 0.7 + (j - 1) * 0.45) * k_song
            zp = p0[2] + 0.12 * math.sin(u * 0.5 + (j - 1) * 0.3) * k_song
            s3.line((xp, yp, zp), (x, y, z), (0.55, 0.55, 0.6), width=r * 0.35, a=a)


@lru_cache(maxsize=None)
def hong_cau():
    """Hồng cầu lõm hai mặt (lathe), bán kính 1, trục y."""
    return lathe([(0.0, 0.10), (0.3, 0.16), (0.6, 0.24), (0.85, 0.22), (0.98, 0.10), (1.0, 0.0),
                  (0.98, -0.10), (0.85, -0.22), (0.6, -0.24), (0.3, -0.16), (0.0, -0.10)], 40)


# =====================================================================  2D
def thanh_do(img, x, y0, y1, v, nhan_moc, a=1.0, mau=(0.45, 0.85, 1.35), w=56, chu_ben=True):
    """Thanh đo dọc 2D (y0 đáy, y1 đỉnh), v 0..1; nhan_moc = [(v, chữ)] luôn hiện."""
    from core.engine import RECT
    if a <= 0.01:
        return
    h = y0 - y1
    img.put(RECT, x, (y0 + y1) / 2, w / 2 + 6, h / 2 + 6, (0.03, 0.04, 0.06), 0.8 * a)
    vv = min(1.0, max(0.0, v))
    if vv > 0:
        img.put(RECT, x, y0 - h * vv / 2, w / 2, h * vv / 2, mau, 0.95 * a)
    for mv, txt in nhan_moc:
        yy = y0 - h * mv
        img.put(RECT, x, yy, w / 2 + 14, 3, (1, 1, 1), 0.8 * a)
        if chu_ben and txt:
            im = phu_de(txt, 36, width=420)
            phu_de_in(img, im, x - w / 2 - 24 - size_of(im)[0] / 2 + 24, yy, 1.0, 0.0, a=a)


def dau_x(img, x, y, r, a=1.0, w=16):
    from core.engine import line
    line(img, (x - r, y - r), (x + r, y + r), (1.0, 0.18, 0.15), width=w, a=a)
    line(img, (x - r, y + r), (x + r, y - r), (1.0, 0.18, 0.15), width=w, a=a)


def kinh_lup(img, x, y, r, a=1.0):
    """Vòng kính lúp 2D (viền + cán)."""
    from core.engine import circle, line
    circle(img, (x, y), r, (0.92, 0.94, 0.98), width=12, a=a)
    line(img, (x + r * 0.72, y + r * 0.72), (x + r * 1.25, y + r * 1.25), (0.92, 0.94, 0.98), width=26, a=a)


from core.khong_gian import look_at  # noqa: E402


def lk(eye, tgt, fov=38):
    return look_at(eye, tgt, fov)


def toi(img, u, tb, f=0.28, a=1.0):
    """Chớp tối khi đổi cảnh ở mốc tb (đen đậm nhất đúng tb)."""
    from core.engine import RECT
    k = 1 - min(1.0, abs(u - tb) / f)
    if k > 0:
        img.put(RECT, W / 2, H / 2, W / 2 + 4, H / 2 + 4, (0, 0, 0), a * smooth(k))


def vao_ra(u, t0, t1, f=0.28):
    """Độ hiện của một cảnh nằm giữa hai mốc đổi cảnh (khớp với toi())."""
    return (1.0 if t0 is None else smooth(seg(u, t0 - f, t0))) * (1.0 if t1 is None else 1 - smooth(seg(u, t1, t1 + f)))


def dang(u, t0, t1):
    """Cảnh [t0, t1) đang chiếu không (cắt cảnh nằm dưới chớp tối toi())."""
    return (t0 is None or u >= t0) and (t1 is None or u < t1)


def nhan_2d(img, text, x, y, u, t0, t1=None, size=44):
    """Nhãn phụ đề nhỏ tại toạ độ khung (kẹp trong vùng an toàn)."""
    if u < t0 or (t1 is not None and u >= t1):
        return
    im = phu_de(text, size, width=600)
    half = size_of(im)[0] / 2
    phu_de_in(img, im, min(max(x, half + 70), W - half - 70), y, u, t0, t1)
