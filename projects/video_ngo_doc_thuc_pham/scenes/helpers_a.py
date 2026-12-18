"""Khung 1–4: tăng 182% · cứ 20 phút gấp đôi · vùng nhiệt nguy hiểm · vì sao đun lại vẫn ngộ độc.
khungN(img, add, u, D): u = giây hoạt hình gốc (3,5 tiếng/giây). Mốc hình bám mốc cụm phụ đề PDn[i][1]."""

import math

from core.engine import RECT
from core.khong_gian import cam_path
from audio.am_thanh import impact_shake
from .. import visuals as G
from ..visuals import T, S, Rx, Ry, Rz, seg, smooth, lk

N_CHO = "Ảnh minh hoạ: hàng thức ăn đường phố, Việt Nam\nDieglop, CC BY-SA 4.0, Wikimedia Commons"
N_HUE = "Ảnh minh hoạ: quầy thức ăn đường phố ở Huế\nChristophe95, CC BY-SA 4.0, Wikimedia Commons"
N_COM = "Ảnh minh hoạ: cơm tấm trong hộp xốp\nCamNhung87, CC BY-SA 4.0, Wikimedia Commons"
N_TC = "Ảnh minh hoạ: tụ cầu vàng dưới kính hiển vi điện tử\nCDC/Matthew J. Arduino, phạm vi công cộng, Wikimedia Commons"
N_DIA = "Video minh hoạ: khuẩn lạc B. cereus mọc trên đĩa thạch, quay tua nhanh\nokimotor, CC BY 3.0, Wikimedia Commons"


def t(ds, i):
    return ds[i][1]


def hien(u, t0, t1=None, f=0.4):
    return smooth(seg(u, t0, t0 + f)) * (1.0 if t1 is None else 1 - smooth(seg(u, t1 - f, t1)))


BAN = (0.30, 0.28, 0.26)


def ve_ban(m, a=1.0, y=0.0, mau=BAN):
    m.draw(G.box_mesh((14.0, 0.2, 9.0)), xform=T((0, y - 0.1, 0)), color=mau, alpha=a)


# =====================================================================  KHUNG 1
PD1 = G.cum(0.2, [
    "Mười tháng đầu năm nay,",
    "cả nước có [gần 4.000 người]",
    "bị [ngộ độc thực phẩm],",
    "tăng [182%] so với cùng kỳ,",
    "[14 người] đã chết.",
    "Phần lớn đến từ [bếp ăn tập thể]",
    "và [thức ăn đường phố].",
    "Một [hộp cơm] trông vẫn ngon lành,",
    "bên trong đang xảy ra [chuyện gì]?",
])


# =====================================================================  KHUNG 2
PD2 = G.cum(0.2, [
    "Trong điều kiện [ấm và ẩm],",
    "có những loài vi khuẩn",
    "cứ khoảng [20 phút]",
    "lại [phân đôi] một lần.",
    "Một con thành hai,",
    "hai thành bốn.",
    "Sau [2 giờ] là [64 con].",
    "Sau [6 giờ], đã hơn [200 nghìn con].",
    "Và đồ ăn trông, ngửi",
    "vẫn [hoàn toàn bình thường].",
])


# =====================================================================  KHUNG 3
PD3 = G.cum(0.2, [
    "Vi khuẩn sinh sôi mạnh nhất",
    "trong khoảng [từ 5 đến 60 độ],",
    "đúng bằng [nhiệt độ phòng] ở nước ta.",
    "Tổ chức Y tế Thế giới khuyên",
    "không để đồ ăn đã nấu chín",
    "ở nhiệt độ phòng [quá 2 giờ].",
    "Dưới 5 độ, chúng [chậm lại].",
    "Trên 60 độ, chúng [không sinh sôi được].",
])


# =====================================================================  KHUNG 4
PD4 = G.cum(0.2, [
    "Nhiều người nghĩ",
    "cứ [đun sôi lại] là an toàn.",
    "Nhưng vài loại vi khuẩn,",
    "như [tụ cầu vàng],",
    "hay vi khuẩn hay gặp trong [cơm để nguội lâu],",
    "tiết ra [độc tố chịu được nhiệt].",
    "Đun sôi có thể [giết vi khuẩn],",
    "nhưng độc tố chúng để lại [vẫn còn nguyên],",
    "và vẫn khiến bạn [ngộ độc].",
])
