"""Khung 6 · Sa mạc đang chờ: thảm hoa tàn → hạt mới nằm xuống ngủ → hai câu hỏi mở → kéo lên ảnh ISS (đối xứng khung 1)."""
import numpy as np

from core.hoat_hinh import out_back, out_cubic, seg
from .. import visuals as G
from ..visuals import E, GOLD, SNOW, vector_layer
from .scene_03 import mat_cat

D6 = 15.79
PD6 = G.cum(D6, [
    ("Giờ [hoa đã tàn],", 0.0),
    ("những hạt mới lại [nằm xuống chờ].", 0.86),
    ("Các nhà khoa học vẫn đang [tìm lời giải]:", 2.92),
    ("đây có phải lần nở hoa", 5.66),
    ("[lớn nhất từng thấy],", 7.2),
    ("và trong hàng triệu cây kia,", 8.25),
    ("có [loài nào chưa ai biết tới]?", 9.94),
    ("Hóa ra [sa mạc không chết].", 11.88),
    ("Nó chỉ đang [chờ mưa].", 13.8),
])
T_DAT, T_HOI, T_KEO = 1.0, 2.85, 11.8


def khung6(img, add, u, D):
    # A · thảm hoa ngả màu khô
    aA = 1 - E(u, T_DAT, T_DAT + .4)
    if aA > 0:
        G.anh_doc(img, "toan_canh_doc.jpg", u, 0, T_DAT + .4, aA, 1.08, 1.0, kho=E(u, 0.0, 1.0))
        G.toi(img, bot=1., top=.4, vig=.35)
        G.nguon_anh(img, "toan_canh_doc.jpg", aA)
    # B · mặt cắt đất: hạt mới rơi xuống, nằm ngủ (đối xứng khung 3)
    aB = E(u, T_DAT, T_DAT + .4) * (1 - E(u, T_HOI, T_HOI + .4))
    if aB > 0:
        G.nen(img, hz=.32, dim=.1, warm=.2)
        with vector_layer(img) as d:
            mat_cat(d, 620, aB, u)
            for k, (x, y) in enumerate(((230, 760), (420, 820), (600, 740), (780, 810), (900, 720))):
                p = out_cubic(seg(u, 1.1 + .12 * k, 1.9 + .12 * k))
                G.hat(d, x, 420 + (y - 420) * p, 1.2, aB, .8 * k + 3 * (1 - p))
        for k, (x, y) in enumerate(((230, 760), (600, 740), (900, 720))):
            G.zzz(img, x + 26, y - 30, u + .4 * k, aB * E(u, 2.1, 2.4))
        G.tieu_de(img, "HẠT MỚI [NẰM XUỐNG CHỜ]", u, 1.0, T_HOI, y=330)
        G.ghi_chu(img, "Mặt cắt minh họa", aB)
    # C · hai câu hỏi mở trên nền đồi hoa thật
    aC = E(u, T_HOI, T_HOI + .4) * (1 - E(u, T_KEO, T_KEO + .4))
    if aC > 0:
        G.anh_doc(img, "doi_nui_doc.jpg", u, T_HOI, T_KEO + .4, aC, 1.0, 1.1)
        with vector_layer(img) as d:
            d.rect("000000", 0, 0, 1080, 1920, .45 * aC)
        q1 = out_back(seg(u, 5.7, 6.1))
        q2 = out_back(seg(u, 9.9, 10.3))
        G.chu(img, "?", 300, 760, int(220 * max(q1, .01)), GOLD, aC * min(1., q1))
        G.chu(img, "?", 780, 980, int(220 * max(q2, .01)), GOLD, aC * min(1., q2))
        G.tag(img, "LỚN NHẤT TỪNG THẤY?", 380, 930, aC * E(u, 7.2, 7.5), 34)
        G.tag(img, "CÓ LOÀI MỚI?", 700, 1150, aC * E(u, 10.0, 10.3), 34, nen_c="5a1640")
        G.tieu_de(img, "VẪN ĐANG [TÌM LỜI GIẢI]", u, 3.6, T_KEO, y=330)
        G.nguon_anh(img, "doi_nui_doc.jpg", aC)
    # D · kéo lên quỹ đạo: ảnh ISS, sa mạc trở lại màu nâu
    aD = E(u, T_KEO, T_KEO + .4)
    if aD > 0:
        G.anh_doc(img, "iss_doc.jpg", u, T_KEO, D, aD, 1.35, 1.0)
        G.toi(img, bot=1., top=.6, vig=.35)
        G.tieu_de(img, "SA MẠC [KHÔNG CHẾT]", u, 12.7, 13.75, y=330)
        G.tieu_de(img, "CHỈ ĐANG [CHỜ MƯA]", u, 13.8, D, y=330)
        G.nguon(img, G.NGUON_ISS, aD)
    G.cap(img, u, PD6)
