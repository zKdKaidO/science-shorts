"""Khung 1–4: cháy lúc nửa đêm · bên trong một viên pin · khi màng ngăn bị thủng · thoát nhiệt dây chuyền.
khungN(img, add, u, D): u = giây hoạt hình gốc (3,5 tiếng/giây). Mốc hình bám mốc cụm phụ đề PDn[i][1]."""

import math

import numpy as np

from core.engine import RECT
from core.hoat_hinh import out_back
from core.khong_gian import cam_path
from am_thanh.am_thanh import impact_shake
import the_gioi as G
from the_gioi import T, S, Rx, Ry, Rz, seg, smooth, lk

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


def khung1(img, add, u, D):
    """Toàn cảnh thật."""
    b = [-0.4, t(PD1, 3), t(PD1, 5), t(PD1, 9), D + 0.5]
    a0 = G.clip(img, "phong_khach", u, b[0], b[1] + 0.3, toc=0.75, zoom=(1.0, 1.06))
    a1 = G.clip(img, "bep_chay", u, b[1], b[2] + 0.3, toc=0.75, zoom=(1.02, 1.08))
    a2 = G.clip(img, "xe_chay", u, b[2], b[3] + 0.3, toc=0.45, zoom=(1.0, 1.08))
    a3 = G.anh(img, "pin_chay_ntsb.jpg", u, b[3], b[4], cx=0.5, cy=0.5, z=(0.96, 1.08))
    for tb in b[1:4]:
        k = 1 - seg(u, tb, tb + 0.18)
        if 0 < k < 1:
            img.put(RECT, 540, 960, 540, 960, (1, 1, 1), 0.18 * k)
    G.toi_duoi(img, 1.0)
    G.nguon(img, N_KSL, max(a0, a1, a2))
    G.nguon(img, N_NTSB, a3)
    G.chu_tren(img, "9/10, TP.HCM:", u, t(PD1, 0), t(PD1, 5), y=360, size=70)
    G.chu_tren(img, "[nghi do sạc xe điện]", u, t(PD1, 3), t(PD1, 5), y=460, size=74, width=1000)
    G.chu_tren(img, "Hải Phòng: [bé 16 tháng]", u, t(PD1, 5), t(PD1, 9), y=380, size=66, width=1040)
    G.chu_tren(img, "tử vong", u, t(PD1, 6) + 0.3, t(PD1, 9), y=480, size=64)
    G.chu_tren(img, "vì sao [1 cục pin]", u, t(PD1, 9), None, y=380, size=92, width=1000)
    G.chu_tren(img, "thiêu rụi cả nhà?", u, t(PD1, 10), None, y=490, size=70, width=1000)
    G.phu_de_khung(img, u, PD1)
    return impact_shake(u, t(PD1, 2) + 0.4, 4.0)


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


def khung2(img, add, u, D):
    t2, t3, t4, t6, t7 = t(PD2, 2), t(PD2, 3), t(PD2, 4), t(PD2, 6), t(PD2, 7)
    ak = 1 - smooth(seg(u, t3 - 0.3, t3 + 0.4))
    al = 1 - ak
    if ak > 0.01:
        cam = cam_khoi(u, 0.0, t3 + 0.4)
        m, s3 = G.scene(cam, 10, 80)
        G.ve_khoi_pin(m, s3, add, a=ak, skip=CELL_RA)
        lift = smooth(seg(u, t2 - 0.2, t3))
        p = np.array(G.pack_pos(*CELL_RA)) + (0, 4.2 * lift, 0)
        G.ve_cell(m, s3, add, T(tuple(p)) @ Rz(0.4 * lift), a=ak)
        G.flush(img, m, s3)
    if al > 0.01:
        cam = cam_lop(u, t3 - 0.3, D)
        m, s3 = G.scene(cam, 10, 60)
        charge = smooth(seg(u, t7, D - 0.4))
        G.ve_lop(m, s3, add, u, a=al, charge=charge, flow=hien(u, t7, None), dich=hien(u, t6, t7 + 0.3),
                 sep_a=1.0)
        G.flush(img, m, s3)
        G.nhan(img, cam, (-1.3, G.Y_AN + 0.6, 0.6), "cực âm (graphit)", u, t3 + 0.3, t7, dy=-20, size=40)
        G.nhan(img, cam, (-1.3, G.Y_CA - 0.6, 0.6), "cực dương", u, t3 + 0.5, t7, dy=60, size=40)
        G.nhan(img, cam, (1.6, 0.0, 1.3), "[màng ngăn]", u, t4, t6, dy=0, dx=120, size=44)
        G.nhan(img, cam, (1.4, G.Y_AN + 0.6, 0.6), "[ion lithium]", u, t7 + 0.3, None, dy=-40, size=44)
        G.thanh_do(img, 110, 1110, 700, charge, [], a=al * hien(u, t7, None), mau=(1.0, 0.85, 0.15))
        G.chu_tren(img, "năng lượng", u, t7, None, y=1180, size=38, width=400)
    G.chu_tren(img, "[hàng chục] viên pin ghép lại", u, 0.2, t3, y=380, size=72, width=1000)
    G.chu_tren(img, "màng ngăn [mỏng hơn sợi tóc]", u, t4, t6, y=380, size=70, width=1000)
    G.chu_tren(img, "dung dịch [dễ cháy]", u, t6, t7, y=380, size=78, width=1000)
    G.chu_tren(img, "ion [dồn sang cực âm]", u, t7, None, y=380, size=76, width=1000)
    G.phu_de_khung(img, u, PD2)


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


def khung3(img, add, u, D):
    t1, t3, t4, t5, t7, t8 = t(PD3, 1), t(PD3, 3), t(PD3, 4), t(PD3, 5), t(PD3, 7), t(PD3, 8)
    ac = hien(u, t3 - 0.2, t8 + 0.2, 0.45)          # cận một viên pin: các nguyên nhân
    al = 1 - ac
    if al > 0.01:
        cam = cam_path(u, [(0.0, lk((1.8, 1.0, 6.4), (0.3, 0, 0.3), 40)), (t3, lk((0.9, 0.5, 4.6), (0.4, 0, 0.6), 40)),
                           (t8, lk((1.6, 0.9, 6.0), (0.4, 0, 0.4), 40)), (D, lk((0.6, 0.4, 4.2), (0.4, 0, 0.8), 40))])
        m, s3 = G.scene(cam, 10, 60)
        hole = smooth(seg(u, 0.4, t1))
        hot = 0.25 * smooth(seg(u, t1, t3)) if u < t8 else 0.25 + 0.75 * smooth(seg(u, t8, D - 0.6))
        G.ve_lop(m, s3, add, u, a=al, charge=1.0, hole=hole, hot=hot)
        G.flush(img, m, s3)
        if u >= t8 - 0.2:
            G.thanh_do(img, 110, 1110, 700, 0.15 + 0.85 * smooth(seg(u, t8, D - 0.4)),
                       [(0.5, "nóng"), (0.9, "rất nóng")], a=al, mau=(1.0, 0.35, 0.15))
            G.chu_tren(img, "nhiệt độ", u, t8, None, y=1180, size=38, width=400)
    if ac > 0.01:
        cam = cam_path(u, [(t3 - 0.3, lk((3.0, 2.2, 8.5), (0, 0.4, 0), 36)), (t8, lk((-3.2, 2.6, 8.2), (0, 0.4, 0), 36))])
        m, s3 = G.scene(cam, 10, 60)
        wob = 0.0
        if u > t3 + 0.6:
            wob = 0.15 * math.exp(-(u - t3 - 0.6) * 5) * math.sin((u - t3 - 0.6) * 40)
        G.ve_cell(m, s3, add, T((0, 0, 0)) @ Rz(wob), a=ac, heat=0.15 * seg(u, t5, t8))
        # búa va đập
        k = seg(u, t3, t3 + 0.6)
        if t3 - 0.2 < u < t4 + 0.3:
            ang = 1.3 * (1 - out_back(k)) if k < 1 else 0.0
            X = T((1.6, 1.0, 0.0)) @ Rz(ang) @ T((0, 0, 0)) @ T((-0.9, 0.0, 0))
            ve_bua(m, X, ac * hien(u, t3 - 0.2, t4 + 0.3, 0.2))
        # giọt nước
        if t4 - 0.1 < u < t5 + 0.4:
            for i in range(14):
                ph = (u * 1.1 + G.hsh(i, 41)) % 1.0
                q = ((G.hsh(i, 42) - 0.5) * 1.3, 3.6 - 4.2 * ph, (G.hsh(i, 43) - 0.5) * 1.3)
                s3.sphere(q, 0.08, (0.4, 0.7, 1.2), a=ac * hien(u, t4 - 0.1, t5 + 0.4, 0.2) * 0.9)
        # sạc quá áp: tia lửa điện ở cực trên
        if t5 < u < t7 + 0.2:
            fl = 0.5 + 0.5 * math.sin(u * 23)
            s3.glow(add, (0, G.CELL_H / 2 + 0.3, 0), (0.8 + 0.8 * fl) * ac, (0.5, 0.7, 1.4))
            for i in range(6):
                a0 = i * 1.05 + u * 7
                s3.line((0, G.CELL_H / 2 + 0.25, 0), (0.6 * math.cos(a0), G.CELL_H / 2 + 0.3 + 0.4 * G.hsh(i, int(u * 9)),
                                                      0.6 * math.sin(a0)), (0.7, 0.85, 1.6), width=0.03, a=ac * fl)
        # lỗi sản xuất: hạt kim loại lạ trong viên pin
        if u > t7 - 0.1:
            s3.sphere((0.0, 0.3, G.CELL_R + 0.02), 0.09, (1.4, 0.3, 0.25), a=ac * hien(u, t7, None, 0.2))
            s3.glow(add, (0.0, 0.3, G.CELL_R + 0.05), 0.5 * ac, (1.0, 0.3, 0.2))
        G.flush(img, m, s3)
        if u > t7:
            G.nhan(img, cam, (0.0, 0.3, G.CELL_R), "[hạt kim loại lạ]", u, t7 + 0.1, t8, dx=170, dy=-40, size=40)
    G.chu_tren(img, "[chập ngay trong] viên pin", u, 0.2, t3, y=380, size=64, width=1000)
    G.chu_tren(img, "va đập, [ngấm nước]", u, t3, t5, y=380, size=80, width=1000)
    G.chu_tren(img, "[sạc không đúng loại]", u, t5, t7, y=380, size=80, width=1000)
    G.chu_tren(img, "[lỗi] sản xuất", u, t7, t8, y=380, size=80, width=1000)
    G.chu_tren(img, "điểm chập [nóng rực]", u, t8, None, y=380, size=80, width=1000)
    G.phu_de_khung(img, u, PD3)
    return impact_shake(u, t3 + 0.6, 7.0)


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


def khung4(img, add, u, D):
    t1, t2, t4, t6, t8 = t(PD4, 1), t(PD4, 2), t(PD4, 4), t(PD4, 6), t(PD4, 8)
    if u < t6 + 0.4:
        a = 1 - smooth(seg(u, t6 - 0.1, t6 + 0.4))
        cam = cam_path(u, [(0.0, lk((2.6, 1.6, 8.8), (0, 0.2, 0), 36)), (t6, lk((-2.4, 1.0, 8.0), (0, 0.2, 0), 36))])
        m, s3 = G.scene(cam, 10, 60)
        h = 0.3 + 0.7 * smooth(seg(u, 0.2, t6))
        G.ve_cell(m, s3, add, T((0, 0, 0)) @ Ry(u * 0.3), a=a, heat=h, swell=smooth(seg(u, t4, t6)))
        G.flush(img, m, s3)
        if u < t2:
            v = 60 + 140 * smooth(seg(u, 0.3, t1 + 0.6))
            G.dem_so(img, u, 0.2, round(v / 5) * 5, 3, "nhiệt độ", "°C", 1120, size=84, t1=t2)
        if u >= t2:
            toc = 0.25 + 1.2 * smooth(seg(u, t2, t6))
            ph = 0.25 * (u - t2) + 0.6 * smooth(seg(u, t2, t6)) * (u - t2)
            G.vong_lap(img, 540, 900, 330, ph, 1.0, a=a * hien(u, t2, None))
    a_th = hien(u, t6 - 0.1, t8 + 0.2, 0.3)
    if a_th > 0.01:
        G.clip(img, "nhiet", u, t6 - 0.1, t8 + 0.2, toc=1.5, zoom=(1.0, 1.05))
        G.toi_duoi(img, a_th)
        G.nguon(img, N_NHIET, a_th)
    if u > t8 - 0.2:
        a = smooth(seg(u, t8 - 0.2, t8 + 0.3))
        cam = cam_path(u, [(t8 - 0.2, lk((6.0, 7.5, 10.5), (0, 0, 0), 38)), (D, lk((8.0, 9.0, 12.5), (0, 0, 0), 38))])
        m, s3 = G.scene(cam, 10, 80)

        def heat(i, j):
            d = math.hypot(i - GOC[0], j - GOC[1])
            t0 = t8 + 1.1 * d
            return smooth(seg(u, t0 - 0.9, t0 + 0.3))

        G.ve_khoi_pin(m, s3, add, a=a, heat=heat)
        for i in range(G.PACK_NX):
            for j in range(G.PACK_NZ):
                h = heat(i, j)
                if h > 0.85 and (i + j) % 2 == 0:
                    x, _, z = G.pack_pos(i, j)
                    G.tia_phun(s3, add, (x, G.CELL_H / 2 + 0.3, z), (0.0, 1.0, 0.0), u + i * 0.37, a=a * (h - 0.85) / 0.15,
                               size=0.7, n=22)
        G.flush(img, m, s3)
        for k, (i, j) in enumerate([GOC, (1, 1), (2, 1)]):
            G.nhan(img, cam, G.pack_pos(i, j)[:1] + (G.CELL_H / 2 + 0.6,) + G.pack_pos(i, j)[2:], "[%d]" % (k + 1),
                   u, t8 + 1.1 * math.hypot(i - GOC[0], j - GOC[1]) - 0.2, None, dy=-70, size=56)
    G.chu_tren(img, "trên [150–200°C]", u, 0.2, t2, y=380, size=84, width=1000)
    G.chu_tren(img, "[càng nóng] càng nóng hơn", u, t2, t6, y=380, size=76, width=1000)
    G.chu_tren(img, "[lửa và khói độc]", u, t(PD4, 7), t8, y=380, size=80, width=1000)
    G.chu_tren(img, "lan [từng viên một]", u, t8, None, y=380, size=80, width=1000)
    G.phu_de_khung(img, u, PD4)
    return impact_shake(u, t(PD4, 7), 5.0)
