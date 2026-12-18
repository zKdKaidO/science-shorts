"""Khung 5–7: dây tiếp địa · bên trong aptomat chống giật · lắp gì, giá bao nhiêu, làm gì."""

import math

from core.khong_gian import cam_path
from audio.am_thanh import impact_shake
from .. import visuals as G
from ..visuals import T, S, Rx, Ry, Rz, seg, smooth, lk
from .helpers_a import hien, t, cam_nha_tam, CAM_RONG

N_RCD = "Ảnh minh hoạ: aptomat chống giật (RCD)\nDiermaier, CC0, Wikimedia Commons"
N_RCDMO = "Ảnh minh hoạ: bên trong một RCD, vòng từ ở giữa\nSzab, theo Dmitry G, CC BY-SA 3.0, Wikimedia Commons"


# =====================================================================  KHUNG 5
PD5 = G.cum(0.2, [
    "Lớp bảo vệ thứ nhất là [dây tiếp địa]:",
    "một sợi dây nối [vỏ bình và đường ống]",
    "xuống đất.",
    "Khi điện rò ra,",
    "nó chạy theo [sợi dây này],",
    "vì [dễ đi hơn nhiều]",
    "so với qua người.",
    "Nhưng nhiều nhà lắp bình",
    "mà [không có dây tiếp địa],",
    "hoặc dây [đã đứt từ lâu].",
])


# =====================================================================  KHUNG 6
PD6 = G.cum(0.2, [
    "Lớp thứ hai là [aptomat chống giật].",
    "Bên trong, [dây đi] và [dây về]",
    "cùng luồn qua [một vòng từ].",
    "Bình thường, [dòng đi bằng dòng về],",
    "từ trường của chúng [triệt tiêu nhau].",
    "Khi có [điện rò qua người],",
    "dòng về [bị hụt],",
    "vòng từ [lệch đi],",
    "và aptomat [ngắt điện]",
    "trong [chưa tới một phần ba giây].",
])


# =====================================================================  KHUNG 7
PD7 = G.cum(0.2, [
    "Một [aptomat chống giật 30 mA]",
    "giá khoảng [300 nghìn] đến [hơn 1 triệu đồng],",
    "nhờ [thợ điện] lắp cùng dây tiếp địa.",
    "Mỗi tháng bấm [nút test] một lần",
    "xem nó [còn nhảy] không.",
    "[Tắt bình] trước khi tắm,",
    "[bảo dưỡng bình] định kỳ.",
    "Thấy [tê] khi chạm vòi:",
    "[ngắt điện ngay].",
    "Nếu có người bị giật:",
    "[ngắt điện trước],",
    "[không chạm tay trần],",
    "rồi gọi [115].",
])
