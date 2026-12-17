"""Thư viện hình DOODLE (minh hoạ dự phòng) trên BangVe: hàng icon minh hoạ số liệu, biểu đồ cột/tròn/đường
phác tay, sơ đồ quy trình 2–4 bước, và doodle() chọn icon theo từ khoá tiếng Việt.
Chữ đi kèm (nhãn bước, nhãn cột...) dùng thẻ chữ / typography hiện có của kênh."""
import math
import re
import unicodedata

import numpy as np

from ..engine import W
from .. import the_chu, typography
from .bang import BangVe
from .svg import THU_MUC

# ------------------------------------------------------------------ từ khoá tiếng Việt -> icon Tabler
TU_KHOA = {
    "người": "user", "dân": "users", "gia đình": "users", "nhóm": "users", "trẻ em": "mood-kid", "học sinh": "school",
    "tiền": "coin", "giá": "coin", "lương": "cash", "ngân hàng": "building-bank", "đầu tư": "trending-up",
    "tăng": "trending-up", "giảm": "trending-down", "kinh tế": "chart-line", "biểu đồ": "chart-bar",
    "mua sắm": "shopping-cart", "chợ": "building-store", "cửa hàng": "building-store",
    "nhà máy": "building-factory-2", "công nghiệp": "building-factory-2", "công ty": "building-skyscraper",
    "nhà": "home", "thành phố": "building-skyscraper", "trường": "school", "bệnh viện": "building-hospital",
    "bác sĩ": "stethoscope", "thuốc": "pill", "sức khoẻ": "heartbeat", "sức khỏe": "heartbeat", "tim": "heart",
    "virus": "virus", "não": "brain",
    "nước": "droplet", "mưa": "cloud-rain", "bão": "storm", "nắng": "sun", "mặt trời": "sun", "nhiệt độ": "temperature",
    "nóng": "temperature", "lửa": "flame", "cháy": "flame", "gió": "wind", "cây": "plant-2", "rừng": "trees",
    "nông nghiệp": "plant", "lúa": "plant", "cá": "fish", "biển": "ripple", "rác": "trash", "tái chế": "recycle",
    "ô nhiễm": "cloud", "khí thải": "cloud",
    "trái đất": "world", "thế giới": "world", "quốc tế": "world", "bản đồ": "map", "vị trí": "map-pin",
    "xe máy": "motorbike", "xe buýt": "bus", "ô tô": "car", "xe": "car", "máy bay": "plane", "tàu": "ship",
    "đường": "road", "xăng": "gas-station", "điện": "bolt", "pin": "battery", "năng lượng": "bolt",
    "điện thoại": "device-mobile", "máy tính": "device-laptop", "internet": "wifi", "mạng": "wifi",
    "ai": "robot", "robot": "robot", "dữ liệu": "database", "bảo mật": "lock", "an toàn": "shield-check",
    "tin tức": "news", "báo": "news", "tìm": "search", "kiểm tra": "search", "nguồn": "book",
    "ý tưởng": "bulb", "giải thích": "bulb", "khoa học": "flask", "thí nghiệm": "flask", "nguyên tử": "atom",
    "tên lửa": "rocket", "vũ trụ": "planet", "vệ tinh": "satellite", "sách": "book", "luật": "scale",
    "thời gian": "clock", "giờ": "clock", "lịch": "calendar", "ngày": "calendar",
    "cảnh báo": "alert-triangle", "nguy hiểm": "alert-triangle", "đúng": "check", "sai": "x", "hỏi": "help",
    "nói": "message-circle", "ý kiến": "message-circle", "mắt": "eye", "xem": "eye", "ăn": "tools-kitchen-2",
    "thực phẩm": "salad",
}


def _bo_dau(s):
    s = unicodedata.normalize("NFD", s.lower()).replace("đ", "d")
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def tim_tu_khoa(tu_khoa):
    """Từ khoá tiếng Việt (có hoặc không dấu) -> tên icon. Khớp cụm dài nhất có mặt; không thấy -> None."""
    s = " " + re.sub(r"\s+", " ", tu_khoa.lower().strip()) + " "
    s0 = _bo_dau(s)
    khoa = sorted(TU_KHOA, key=len, reverse=True)
    for co_dau in (True, False):              # khớp đúng dấu trước ("tìm" ≠ "tim"), rồi mới bỏ dấu
        for k in khoa:
            if ((" " + k + " ") in s) if co_dau else ((" " + _bo_dau(k) + " ") in s0):
                ten = TU_KHOA[k]
                if (THU_MUC / "tabler" / (ten + ".svg")).exists() or (THU_MUC / "lucide" / (ten + ".svg")).exists():
                    return ten
    t = tu_khoa.strip()
    if (THU_MUC / "tabler" / (t + ".svg")).exists():
        return t
    return None


def doodle(img, add, u, tu_khoa, vi_tri=(540, 960), t0=0.0, D=60.0, co=220, to=True, mau=None, nen=None,
           kieu_to="dac", dur=None):
    """Một hình minh hoạ theo từ khoá: tìm icon Tabler hợp nghĩa, vẽ dần rồi tô màu nhấn.
    vi_tri = tâm. Trả Muc (có .t1, .hop) hoặc None nếu không có icon hợp (khung tự xử lý)."""
    ten = tim_tu_khoa(tu_khoa)
    if ten is None:
        return None
    b = BangVe(img, add, u, D, nen=nen)
    m = b.ve_svg(ten, vi_tri[0], vi_tri[1], co, mau=mau, t0=t0, dur=dur)
    if to:
        t = b.to_mau(m, t0=m.t1 + 0.05, kieu=kieu_to)
        m.t1 = t.t1
    b.xong()
    return m


# ------------------------------------------------------------------ hàng icon minh hoạ số liệu
def hang_icon(b, ten, n, to, x, y, co=110, khoang=None, t0=0.0, nhip=0.22, kieu_to="dac", mau=None,
              mau_to=None, so_cot=None):
    """n icon theo hàng (tâm hàng tại x, y), tô `to` icon đầu bằng màu nhấn. so_cot: xuống dòng sau mỗi so_cot.
    Mỗi icon bắt đầu sau icon trước `nhip` giây (vẽ nối tiếp, nhanh). -> list Muc (icon rồi phần tô)."""
    so_cot = so_cot or n
    khoang = khoang or co * 1.12
    hang = math.ceil(n / so_cot)
    ra, t = [], t0
    for i in range(n):
        r, c = divmod(i, so_cot)
        con = min(so_cot, n - r * so_cot)
        xi = x + (c - (con - 1) / 2) * khoang
        yi = y + (r - (hang - 1) / 2) * khoang * 1.15
        m = b.ve_svg(ten, xi, yi, co, mau=mau, t0=t, dur=0.42)
        ra.append(m)
        t = t + nhip
    t_to = max(m.t1 for m in ra) + 0.15
    for i in range(min(to, n)):
        f = b.to_mau(ra[i], mau=mau_to, t0=t_to + i * 0.18, dur=0.35, kieu=kieu_to)
        ra.append(f)
    return ra


# ------------------------------------------------------------------ biểu đồ phác tay
def bieu_do_cot(b, gia_tri, x0, y0, x1, y1, t0=0.0, nhan=None, nhan_style="label", noi_bat=None,
                khoanh=True, to=True, dur_cot=0.45, mau=None, mau_noi=None):
    """Cột phác tay trong hộp (x0, y0)-(x1, y1): trục đáy, viền cột vẽ lần lượt, tô gạch chéo; cột `noi_bat`
    (mặc định cột cao nhất) tô màu nhấn và được khoanh tròn. nhan: nhãn dưới cột (typography.line).
    -> dict(cot=[(cx, top, w, h)], muc=[...], t1)."""
    v = np.asarray(gia_tri, float)
    n = len(v)
    noi_bat = int(np.argmax(v)) if noi_bat is None else noi_bat
    day = b.ve_hinh("duong", (x0 - 20, y1), (x1 + 20, y1), t0=t0, dur=0.45, do_day=5, doi=False)
    o = (x1 - x0) / n
    w = o * 0.58
    cot, muc, t = [], [day], day.t1 + 0.1
    for i, gv in enumerate(v):
        h = (y1 - y0) * gv / v.max()
        cx = x0 + o * (i + 0.5)
        k = b.ve_hinh("khung", cx - w / 2, y1 - h, cx + w / 2, y1, t0=t, dur=dur_cot, do_day=4.5, mau=mau, seed=i)
        muc.append(k)
        cot.append((cx, y1 - h, w, h))
        if to:
            f = b.to_mau(k, mau=(mau_noi or b.NHAN) if i == noi_bat else b.PHU, t0=k.t1, dur=0.3,
                         khoang=11 if i == noi_bat else 15)
            muc.append(f)
            t = f.t1 + 0.05
        else:
            t = k.t1 + 0.05
        if nhan:
            typography.line(b.img, str(nhan[i]), cx, y1 + 40, b.u, k.t0, style=nhan_style,
                            color=b.MUC)
    if khoanh:
        cx, top, ww, hh = cot[noi_bat]
        kh = b.ve_hinh("khoanh", cx, top - 8, ww * 0.95, ww * 0.62, t0=t + 0.2, dur=0.6, do_day=5,
                       mau=mau_noi or b.NHAN)
        muc.append(kh)
        t = kh.t1
    return dict(cot=cot, muc=muc, t1=t)


def bieu_do_duong(b, gia_tri, x0, y0, x1, y1, t0=0.0, dur=1.6, mau=None, cham=True):
    """Đường phác tay qua các điểm (trục đáy + trục trái), chấm tròn nhỏ ở mỗi điểm. -> (danh sách điểm, t1)."""
    v = np.asarray(gia_tri, float)
    lo, hi = v.min(), v.max()
    xs = np.linspace(x0, x1, len(v))
    ys = y1 - (v - lo) / max(hi - lo, 1e-9) * (y1 - y0) * 0.9 - (y1 - y0) * 0.05
    ax = b.ve_hinh("duong", (x0 - 30, y1 + 10), (x1 + 30, y1 + 10), t0=t0, dur=0.4, doi=False)
    ay = b.ve_hinh("duong", (x0 - 30, y1 + 10), (x0 - 30, y0 - 20), t0=ax.t1, dur=0.35, doi=False)
    t = ay.t1 + 0.1
    seg = dur / max(len(v) - 1, 1)
    for i in range(len(v) - 1):
        d = b.ve_hinh("duong", (xs[i], ys[i]), (xs[i + 1], ys[i + 1]), t0=t, dur=seg, do_day=6, doi=False,
                      mau=mau or b.NHAN, seed=i)
        if cham:
            b.ve_hinh("khoanh", xs[i], ys[i], 9, 9, t0=t, dur=0.12, do_day=5, mau=mau or b.NHAN, seed=i)
        t = d.t1
    if cham:
        b.ve_hinh("khoanh", xs[-1], ys[-1], 9, 9, t0=t, dur=0.12, do_day=5, mau=mau or b.NHAN)
    return list(zip(xs, ys)), t + 0.12


def bieu_do_tron(b, ti_le, cx, cy, r, t0=0.0, noi_bat=0, to=True):
    """Biểu đồ tròn phác tay: vòng tròn, các đường bán kính, tô gạch chéo phần `noi_bat`. ti_le: list (tổng 1)."""
    p = np.asarray(ti_le, float)
    p = p / p.sum()
    vong = b.ve_hinh("khoanh", cx, cy, r, r, t0=t0, dur=0.7, do_day=5, chong=0.25)
    goc = -math.pi / 2 + np.concatenate([[0], np.cumsum(p)]) * 2 * math.pi
    t = vong.t1
    for g in goc[:-1]:
        d = b.ve_hinh("duong", (cx, cy), (cx + r * math.cos(g), cy + r * math.sin(g)), t0=t, dur=0.22, doi=False)
        t = d.t1
    if to:
        yy, xx = np.mgrid[-int(r):int(r) + 1, -int(r):int(r) + 1]
        a = np.mod(np.arctan2(yy, xx) - goc[noi_bat], 2 * math.pi)
        m = (xx ** 2 + yy ** 2 <= (r - 6) ** 2) & (a <= (goc[noi_bat + 1] - goc[noi_bat]))
        f = b.to_mau((m, cx - int(r), cy - int(r)), t0=t + 0.05, dur=0.6, khoang=13)
        t = f.t1
    return t


def hop_the(im):
    """(rộng, cao) thật của thẻ chữ (không tính lề bóng đổ): vùng alpha >= 150."""
    from PIL import Image
    k = im.info.get("scale", 1)
    bb = Image.fromarray((np.asarray(im.getchannel("A")) >= 150).astype(np.uint8) * 255).getbbox()
    return ((bb[2] - bb[0]) / k, (bb[3] - bb[1]) / k) if bb else (im.width / k, im.height / k)


# ------------------------------------------------------------------ sơ đồ quy trình
def so_do_buoc(b, buoc, y, x0=150, x1=930, t0=0.0, co=150, khoanh=None, nhan_style="label", doc=False,
               to=None):
    """Sơ đồ 2–4 bước: icon (vẽ dần) + nhãn thẻ chữ (chip) + mũi tên phác nối. buoc = [(icon/từ khoá, nhãn)].
    doc=True: xếp dọc (x0 = tâm x, y = y đầu, x1 = y cuối). khoanh: chỉ số bước được khoanh tròn.
    to: chỉ số bước được tô màu nhấn. -> dict(tam=[...], t1)."""
    n = len(buoc)
    if doc:
        tam = [(x0, y + (x1 - y) * i / max(n - 1, 1)) for i in range(n)]
    else:
        tam = [(x0 + (x1 - x0) * i / max(n - 1, 1), y) for i in range(n)]
    t, ra = t0, []
    for i, ((ten, nhan), (x, yy)) in enumerate(zip(buoc, tam)):
        ten = tim_tu_khoa(ten) or ten
        m = b.ve_svg(ten, x, yy, co, t0=t, dur=0.8)
        if to == i:
            m2 = b.to_mau(m, t0=m.t1, dur=0.3)
            t_lab = m2.t1
        else:
            t_lab = m.t1
        im = the_chu.chip(nhan, 34)
        the_chu.pop_in(b.img, im, x, yy + co * 0.5 + 52, b.u, t_lab)
        ra.append(m)
        t = t_lab + 0.25
        if i < n - 1:
            nx, ny = tam[i + 1]
            if doc:
                a, c = (x, yy + co * 0.5 + 95), (nx, ny - co * 0.62)
            else:
                a, c = (x + co * 0.55, yy), (nx - co * 0.6, ny)
            mt = b.ve_hinh("mui_ten", a, c, t0=t, dur=0.45, do_day=5, cong_than=0.12)
            t = mt.t1 + 0.1
    if khoanh is not None:
        x, yy = tam[khoanh]
        cw, ch = hop_the(the_chu.chip(buoc[khoanh][1], 34))
        tren, duoi = yy - co * 0.5, yy + co * 0.5 + 52 + ch / 2
        A, B = max(cw, co) / 2, (duoi - tren) / 2              # ellipse bao trọn hộp: bán trục = nửa cạnh × √2
        k = b.ve_hinh("khoanh", x, (tren + duoi) / 2, A * 1.414 + 12, B * 1.414 + 12,
                      t0=t + 0.15, dur=0.65, do_day=5, mau=b.NHAN)
        t = k.t1
    return dict(tam=tam, t1=t)


# gắn làm phương thức BangVe cho tiện: b.hang_icon(...), b.bieu_do_cot(...)
for _f in (hang_icon, bieu_do_cot, bieu_do_duong, bieu_do_tron, so_do_buoc):
    setattr(BangVe, _f.__name__, _f)
