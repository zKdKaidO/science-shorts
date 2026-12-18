"""Khung 5–9: thời tiết · thói quen · người bán tiết kiệm · bên trong máy báo gas · lắp ở đâu, giá bao nhiêu.
Mốc hình bám theo mốc cụm phụ đề (PDn[i][1])."""

import math

import numpy as np

from core.engine import RECT, circle, line
from core.hoat_hinh import out_back, out_cubic
from core.khong_gian import cam_path
from core.the_chu import phu_de, phu_de_in
from audio.am_thanh import impact_shake
from geometry.hinh_hoc import box_mesh, cylinder_mesh, helix_tube, sphere_mesh, tube_along
from .. import visuals as G
from ..visuals import T, S, Rx, Ry, Rz, seg, smooth, lk

N_DAI_LOAN = "Ảnh minh hoạ: giao gas ở Lộc Cảng, Đài Loan\nmisco, CC0, Wikimedia Commons"
N_HAN_QUOC = "Ảnh minh hoạ: bình gas ở Hàn Quốc\nMykim5902, CC BY-SA 4.0, Wikimedia Commons"


def t(ds, i):
    return ds[i][1]


def cam_dich(u, t0, a, b, dur=0.9):
    """Chuyển máy mượt từ a sang b quanh mốc t0."""
    from core.khong_gian import cam_mix
    return cam_mix(a, b, smooth(seg(u, t0 - dur / 2, t0 + dur / 2)))


# =====================================================================  KHUNG 5 — thời tiết cũng góp tay
PD5 = G.cum(0.2, [
    "Thời tiết cũng [góp tay].",
    "Trời lạnh, nhà [đóng kín cửa],",
    "gas rò ra [khó thoát đi]",
    "và [tích tụ dần].",
    "Trời nóng, hay bình đặt [sát bếp], [dưới nắng],",
    "thì từ [20] lên [40 độ],",
    "áp suất trong bình [tăng hơn một nửa],",
    "chỗ hở ở van và dây dẫn [xì mạnh hơn].",
])


def nhiet_ke(img, x, y0, y1, v, a=1.0):
    """Nhiệt kế 2D, v = 0..1."""
    img.put(RECT, x, (y0 + y1) / 2, 20, (y0 - y1) / 2 + 10, (0.9, 0.9, 0.95), 0.9 * a)
    img.put(RECT, x, (y0 + y1) / 2, 12, (y0 - y1) / 2 + 2, (0.15, 0.15, 0.18), a)
    yv = y0 + (y1 - y0) * v
    img.put(RECT, x, (y0 + yv) / 2, 11, max(1, (y0 - yv) / 2), (1.0, 0.25 + 0.3 * (1 - v), 0.15), a)
    circle(img, (x, y0 + 30), 34, (1.0, 0.3, 0.15), a=a)


# =====================================================================  KHUNG 6 — thói quen nhỏ, hậu quả lớn
PD6 = G.cum(0.2, [
    "Nhiều vụ bắt đầu từ [thói quen nhỏ]:",
    "nấu xong [không khoá van bình],",
    "dây dẫn cao su dùng lâu [bị nứt]",
    "hay [bị chuột cắn],",
    "đặt bình [nằm hoặc nghiêng],",
    "và [bật đèn] khi đã ngửi thấy mùi gas.",
])


def dau_x(img, x, y, r, a):
    line(img, (x - r, y - r), (x + r, y + r), (1.0, 0.2, 0.2), width=16, a=a)
    line(img, (x - r, y + r), (x + r, y - r), (1.0, 0.2, 0.2), width=16, a=a)


# =====================================================================  KHUNG 7 — tiết kiệm từ phía người bán
PD7 = G.cum(0.2, [
    "Phía người bán cũng có những kiểu [tiết kiệm nguy hiểm]:",
    "[sang chiết gas trái phép]",
    "bằng [dụng cụ tự chế],",
    "dùng bình [không rõ nguồn gốc],",
    "van [kém chất lượng].",
    "Ngày [7 tháng 12], ở Thành phố Hồ Chí Minh,",
    "công an tạm giữ [29 bình gas] không rõ nguồn gốc,",
    "kho chứa [không có cả máy báo rò rỉ].",
])


def ve_sang_chiet(m, s3, add, u, a=1.0):
    """Bình lớn dốc ngược nối ống tự chế sang bình mini đặt trong khay đá; khớp nối rò."""
    big = T((-0.6, 1.25, 0.0)) @ Rz(math.pi) @ S(1.0)
    small = T((0.55, 0.0, 0.1)) @ S(0.55)
    m.draw(G.cyl_mesh(), xform=big, color=G.C_CYL, metal=0.35, alpha=a)
    m.draw(G.cyl_ring(), xform=big, color=G.C_CYL, metal=0.35, alpha=a)
    m.draw(G.cyl_mesh(), xform=small, color=(0.75, 0.75, 0.78), metal=0.6, alpha=a)
    m.draw(box_mesh((0.7, 0.12, 0.6), 0.02), xform=T((0.55, 0.06, 0.1)), color=(0.5, 0.8, 1.0), metal=0.5,
           alpha=0.6 * a)
    pts = [(-0.6, 0.62, 0.0), (-0.55, 0.35, 0.1), (-0.1, 0.5, 0.2), (0.4, 0.55, 0.15), (0.55, 0.36, 0.1)]
    m.draw(tube_along(pts, r=0.02, n=10), color=(0.15, 0.6, 0.25), metal=0.1, alpha=a)
    m.draw(box_mesh((0.07, 0.07, 0.07), 0.01), xform=T((-0.1, 0.5, 0.2)), color=(0.7, 0.6, 0.3), metal=0.8,
           alpha=a)
    G.tia_xi(s3, add, (-0.1, 0.5, 0.2), (0.3, 0.1, 0.6), u, 0.8 * a)


# =====================================================================  KHUNG 8 — bên trong máy báo gas
PD8 = G.cum(0.2, [
    "Máy báo gas phổ biến dùng một viên cảm biến",
    "[thiếc điôxit]",
    "được nung nóng tới [vài trăm độ].",
    "Trong [không khí sạch],",
    "[ô-xi] bám trên bề mặt",
    "[giữ electron lại],",
    "nên [điện trở rất cao].",
    "Khi [gas] tới,",
    "gas phản ứng với lớp ô-xi đó,",
    "[trả electron về],",
    "điện trở [tụt mạnh],",
    "mạch điện lập tức [hú còi].",
])

GRAINS = [(-1.6 + 0.8 * i, 0.0 + 0.12 * math.sin(i * 1.7), 0.0) for i in range(5)]


# =====================================================================  KHUNG 9 — lắp ở đâu, giá bao nhiêu
PD9 = G.cum(0.2, [
    "Với gas bình, máy nên [đặt thấp],",
    "cách sàn [30 đến 50 phân],",
    "cách bình chừng [mét rưỡi đến 2 mét].",
    "Loại gắn tường giá khoảng",
    "[200 đến 750 nghìn đồng],",
    "có loại nối được [van tự ngắt gas].",
    "Nhưng máy [chỉ báo động].",
    "Khi ngửi thấy mùi gas:",
    "[khoá van], [mở cửa],",
    "[không bật tắt điện],",
    "ra ngoài rồi [gọi 114].",
])
