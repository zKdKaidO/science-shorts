"""Khung 5–7: dây tiếp địa · bên trong aptomat chống giật · lắp gì, giá bao nhiêu, làm gì."""

import math

from core.khong_gian import cam_path
from am_thanh.am_thanh import impact_shake
import the_gioi as G
from the_gioi import T, S, Rx, Ry, Rz, seg, smooth, lk
from canh_a import hien, t, cam_nha_tam, CAM_RONG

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


def khung5(img, add, u, D):
    t1, t3, t4, t7, t8, t9 = (t(PD5, i) for i in (1, 3, 4, 7, 8, 9))
    cam = cam_nha_tam(u, [(0.0, (-0.6, 1.6, 2.4), (1.3, 1.2, -1.4)), (t3, (-1.8, 2.0, 3.4), (0.7, 1.0, -1.0)),
                          (t7, CAM_RONG[0], CAM_RONG[1]), (D, (-2.2, 2.0, 3.0), (0.4, 1.0, -0.8))])
    m, s3 = G.scene(cam, 10, 40)
    dut = 1.0 if u > t9 else 0.0
    G.ve_nha_tam(m, s3, add, u, pe=hien(u, 0.2, t7 + 0.2) + (smooth(seg(u, t9 - 0.3, t9)) if u > t8 else 0.0),
                 pe_dut=dut, run=smooth(seg(u, t9 + 0.3, t9 + 0.8)))
    ro = smooth(seg(u, t3, t3 + 0.6))
    if u < t7 or u > t9:
        qua_pe = ro if u < t7 else 0.0
        qua_nguoi = ro * 0.15 if u < t7 else smooth(seg(u, t9, t9 + 0.5))
        G.cham_chay(s3, add, [G.HEATER] + G.DAY_PE, u, n=int(18 * qua_pe), toc=0.55, a=1.0)
        G.cham_chay(s3, add, G.DUONG_NGUOI, u, n=max(1, int(24 * qua_nguoi)), toc=0.45, a=1.0)
    G.flush(img, m, s3)
    G.nhan(img, cam, (1.5, 1.0, -1.57), "[dây tiếp địa]", u, t1 - 0.6, t4, dx=-60, dy=0, size=44)
    if u > t9:
        x, y, z = cam.p((1.5, 1.15, -1.57))
        if z > 0:
            G.dau_x(img, x, y, 40, a=hien(u, t9, None, 0.25))
    G.chu_tren(img, "[dây tiếp địa]", u, 0.2, t3, y=380, size=96, width=1040)
    G.chu_tren(img, "dòng rò [xuống đất]", u, t3, t7, y=380, size=84, width=1040)
    G.chu_tren(img, "nhiều nhà [không có]", u, t7, t9, y=380, size=84, width=1040)
    G.chu_tren(img, "dây đứt: [qua người]", u, t9, None, y=380, size=84, width=1040)
    G.phu_de_khung(img, u, PD5)
    return impact_shake(u, t9 + 0.3, 4.0)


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


def khung6(img, add, u, D):
    t1, t2, t3, t5, t7, t8 = (t(PD6, i) for i in (1, 2, 3, 5, 7, 8))
    a0 = G.anh(img, "rcd.jpg", u, -0.4, t1 + 0.3, cx=0.5, cy=0.5, z=(0.96, 1.08))
    a1 = G.anh(img, "rcd_mo.jpg", u, t1, t2 + 0.3, cx=0.3, cy=0.5, z=(1.0, 1.1))
    if max(a0, a1) > 0.01:
        G.toi_duoi(img, max(a0, a1))
    G.nguon(img, N_RCD, a0)
    G.nguon(img, N_RCDMO, a1)
    if u > t2 - 0.2:
        a = smooth(seg(u, t2 - 0.2, t2 + 0.3))
        cam = cam_path(u, [(t2, lk((2.2, 2.6, 4.6), (0.3, 0.2, 0), 40)), (t5, lk((-1.8, 1.8, 4.6), (0.3, 0.2, 0), 40)),
                           (D, lk((1.8, 2.2, 4.8), (0.6, 0.4, 0), 40))])
        m, s3 = G.scene(cam, 10, 40)
        ro = smooth(seg(u, t5, t5 + 0.5))
        lech = smooth(seg(u, t7, t7 + 0.4))
        ngat = smooth(seg(u, t8, t8 + 0.25))
        G.ve_aptomat_trong(m, s3, add, u, a=a, can_bang=1 - ro, ro=ro, lech=lech, ngat=ngat)
        G.flush(img, m, s3)
        G.nhan(img, cam, (-0.22, 1.6, 0), "[dây đi]", u, t2, t5, dx=-90, dy=0, size=42, a=a)
        G.nhan(img, cam, (0.22, 1.6, 0), "[dây về]", u, t2 + 0.2, t5, dx=90, dy=0, size=42, a=a)
        G.nhan(img, cam, (0.8, 0.0, 0.8), "[vòng từ]", u, t2 + 0.4, t3, dy=80, size=42, a=a)
        G.nhan(img, cam, (1.6, 1.8, -0.6), "[OFF]", u, t8 + 0.2, None, dy=-60, size=56, a=a)
    G.chu_tren(img, "[aptomat chống giật]", u, 0.2, t2, y=380, size=72, width=1040)
    G.chu_tren(img, "dòng đi = [dòng về]", u, t3, t5, y=380, size=84, width=1040)
    G.chu_tren(img, "rò điện: [lệch dòng]", u, t5, t8, y=380, size=84, width=1040)
    G.chu_tren(img, "[ngắt] dưới 0,3 giây", u, t8, None, y=380, size=84, width=1040)
    G.phu_de_khung(img, u, PD6)
    return impact_shake(u, t8 + 0.2, 5.0)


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


def khung7(img, add, u, D):
    t1, t3, t4, t5, t7, t9, t12 = (t(PD7, i) for i in (1, 3, 4, 5, 7, 9, 12))
    aa = 1 - smooth(seg(u, t5 - 0.3, t5 + 0.2))
    if aa > 0.01:
        cam = cam_path(u, [(0.0, lk((0.9, 0.5, 4.2), (0, 0.1, 0), 40)), (t3, lk((-0.5, 0.4, 3.6), (0, 0.2, 0), 40)),
                           (t5, lk((0.4, 0.8, 2.8), (0.1, 0.4, 0), 40))])
        m, s3 = G.scene(cam, 10, 40)
        bam = hien(u, t3 + 0.6, t3 + 1.2, 0.15)
        ngat = smooth(seg(u, t3 + 0.9, t3 + 1.1))
        m.draw(G.box_mesh((3.0, 0.2, 0.1)), xform=T((0, 0, -0.33)), color=G.C_STEEL, metal=0.6, alpha=aa)
        G.ve_aptomat_mat(m, s3, add, T((0, 0, 0)), u, a=aa, ngat=ngat, bam=bam)
        G.ve_aptomat_mat(m, s3, add, T((-0.8, 0, 0)), u, a=aa)
        G.ve_aptomat_mat(m, s3, add, T((0.8, 0, 0)), u, a=aa)
        G.flush(img, m, s3)
        G.nhan(img, cam, (0.2, 0.62, 0.35), "[nút test]", u, t3, t5, dx=150, dy=-40, size=44, a=aa)
    ab = smooth(seg(u, t5 - 0.3, t5 + 0.2))
    if ab > 0.01:
        cam = cam_nha_tam(u, [(t5, (-1.2, 1.7, 1.6), (-0.4, 1.3, -1.4)), (t7, CAM_RONG[0], CAM_RONG[1]),
                              (D, (-2.8, 2.6, 4.0), (0.2, 1.1, -0.8))])
        m, s3 = G.scene(cam, 10, 40)
        tat = smooth(seg(u, t5 + 0.4, t5 + 0.7))
        toi = smooth(seg(u, t(PD7, 8), t(PD7, 8) + 0.5)) * 0.5
        G.ve_nha_tam(m, s3, add, u, a=ab, binh_on=1 - tat if u < t7 else 0.0, nuoc=1.0, pe=1.0, toi=toi,
                     nguoi=1.0 if u > t7 else 0.0)
        G.flush(img, m, s3)
        if t5 < u < t7:
            G.nhan(img, cam, (-0.6, 1.3, -1.59), "[công tắc bình]", u, t5 + 0.2, t7, dy=-60, size=42, a=ab)
    G.chu_tren(img, "aptomat chống giật [30 mA]", u, 0.2, t3, y=350, size=64, width=1040)
    G.chu_tren(img, "giá ≈ [300.000–1.100.000 đ]", u, t1, t3, y=440, size=62, width=1040)
    G.chu_tren(img, "giá rao bán lẻ tham khảo, 12/2026", u, t1 + 0.3, t3, y=520, size=34, width=900)
    G.chu_tren(img, "bấm [nút test] mỗi tháng", u, t3, t5, y=380, size=62, width=1040)
    G.chu_tren(img, "[tắt bình] trước khi tắm", u, t5, t7, y=380, size=76, width=1040)
    G.chu_tren(img, "thấy tê: [ngắt điện]", u, t7, t9, y=380, size=80, width=1040)
    G.chu_tren(img, "ngắt điện trước", u, t9, None, y=350, size=76, width=1040)
    G.chu_tren(img, "gọi [115]", u, t12, None, y=500, size=110, width=1040)
    G.phu_de_khung(img, u, PD7)
