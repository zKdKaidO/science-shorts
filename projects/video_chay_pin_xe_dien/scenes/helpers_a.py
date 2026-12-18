"""Khung 1–4: cháy lúc nửa đêm · bên trong một viên pin · khi màng ngăn bị thủng · thoát nhiệt dây chuyền.
khungN(img, add, u, D): u = giây hoạt hình gốc (3,5 tiếng/giây). Mốc hình bám mốc cụm phụ đề PDn[i][1]."""

import math

import numpy as np

from core.engine import RECT
from core.hoat_hinh import out_back
from core.khong_gian import cam_path
from audio.am_thanh import impact_shake
from .. import visuals as G
from ..visuals import T, S, Rx, Ry, Rz, seg, smooth, lk

N_KSL = "Video minh hoạ: cháy pin xe đạp điện tại nhà ở Mỹ\nKSL News Utah, CC BY 3.0, Wikimedia Commons"
N_NTSB = "Ảnh minh hoạ: khối pin lithium-ion sau khi cháy (Mỹ, 2013)\nNTSB, phạm vi công cộng, Wikimedia Commons"
N_NHIET = "Video: ảnh nhiệt một viên pin lúc thoát nhiệt\nFinegan và cộng sự, Nat. Commun. 2015, CC BY 4.0"


def t(ds, i):
    return ds[i][1]


def hien(u, t0, t1=None, f=0.4):
    return smooth(seg(u, t0, t0 + f)) * (1.0 if t1 is None else 1 - smooth(seg(u, t1 - f, t1)))


# =====================================================================  KHUNG 1
PD1 = G.cum(0.2, [
    "Đêm [9 tháng 10],",
    "ở [Thành phố Hồ Chí Minh],",
    "một cụ bà [tử vong] trong vụ cháy",
    "mà người nhà [nghi] bắt đầu",
    "từ chiếc [xe điện đang sạc].",
    "Vài tuần sau, ở [Hải Phòng],",
    "một [bé 16 tháng tuổi]",
    "mất trong vụ cháy",
    "cũng [nghi] liên quan sạc xe.",
    "Vì sao [một cục pin]",
    "có thể [thiêu rụi] cả căn nhà?",
])


# =====================================================================  KHUNG 2
PD2 = G.cum(0.2, [
    "Pin xe điện gồm [hàng chục],",
    "có khi [hàng trăm] viên pin",
    "[lithium-ion] nhỏ ghép lại.",
    "Mỗi viên có [hai cực],",
    "ngăn cách bởi một [màng nhựa]",
    "[mỏng hơn sợi tóc],",
    "ngâm trong dung dịch [dễ cháy].",
    "Khi sạc, [ion lithium] chạy qua màng,",
    "chất dồn vào [cực âm],",
    "giống như nén [một chiếc lò xo].",
])

CELL_RA = (2, 1)          # viên được tách khỏi khối


def cam_khoi(u, t0, t1):
    return cam_path(u, [(t0, lk((7.5, 8.5, 12.0), (0, 0, 0), 38)), (t1, lk((-3.0, 6.5, 11.5), (0, 0.5, 0), 38))])


def cam_lop(u, t0, t1):
    return cam_path(u, [(t0, lk((2.2, 1.2, 7.2), (0, 0, 0), 40)), (t1, lk((-1.6, 0.8, 6.6), (0.2, 0, 0), 40))])


# =====================================================================  KHUNG 3
PD3 = G.cum(0.2, [
    "Nếu màng ngăn [bị thủng],",
    "hai cực [chạm nhau]",
    "ngay trong viên pin.",
    "Nguyên nhân có thể là pin từng [bị va đập],",
    "[ngấm nước],",
    "sạc quá đầy bằng",
    "[bộ sạc không đúng loại],",
    "hay [lỗi] từ lúc sản xuất.",
    "Toàn bộ năng lượng tích trữ",
    "xả ra ở [một điểm nhỏ],",
    "[nóng lên] rất nhanh.",
])


def ve_bua(m, X, a):
    """Búa đơn giản: cán gỗ + đầu thép."""
    m.draw(G.cylinder_mesh(0.09, 2.2, 16), xform=X @ T((0, -1.1, 0)), color=G.C_WOOD, alpha=a)
    m.draw(G.box_mesh((0.9, 0.42, 0.42), bevel=0.06), xform=X, color=G.C_STEEL, metal=0.7, alpha=a)


# =====================================================================  KHUNG 4
PD4 = G.cum(0.2, [
    "Khi nóng quá khoảng [một trăm rưỡi]",
    "đến [hai trăm độ],",
    "bên trong viên pin bắt đầu những phản ứng",
    "[tự sinh ra nhiệt]:",
    "[càng nóng], phản ứng càng nhanh,",
    "lại [càng nóng hơn].",
    "Dung dịch [hoá hơi],",
    "phun thành [lửa và khói độc].",
    "Viên bên cạnh [bị nung theo],",
    "rồi [viên tiếp theo],",
    "như những quân cờ [đô-mi-nô].",
])

GOC = (0, 1)
