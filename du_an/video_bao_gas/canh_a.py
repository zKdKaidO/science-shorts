"""Khung 1–4: ba vụ nổ trong ba tuần · vũng nước vô hình · từ 2 đến 10 phần trăm · vì sao sập cả căn nhà.
khungN(img, add, u, D): u = giây hoạt hình gốc (nhịp 3,5 tiếng/giây). Mốc hình bám theo mốc cụm phụ đề
(PDn[i][1]) nên khi CUES kéo phụ đề khớp voice thật thì hình cũng khớp theo."""

import math

import numpy as np

from core.engine import RECT
from core.hoat_hinh import out_back, out_cubic
from core.khong_gian import cam_path
from core.the_chu import phu_de, phu_de_in
from am_thanh.am_thanh import impact_shake
from thu_vien_3d.hinh_hoc import arrow3d, cylinder_mesh, sphere_mesh
import the_gioi as G
from the_gioi import T, S, Rz, seg, smooth, lk

# ghi nguồn (đúng assets/CREDIT.txt); "\n" = xuống dòng
N_AN_DO = "Video minh hoạ: nổ bình gas ở Ấn Độ\nclash with Amish, CC BY 3.0, Wikimedia Commons"
N_KAZAN = "Ảnh minh hoạ: nhà sập do nổ gas ở Kazan, Nga\nMChS Tatarstan, CC BY 4.0, Wikimedia Commons"
N_NGA = "Ảnh minh hoạ: nổ gas trong nhà ở, Nga\nDemien arh, CC BY-SA 3.0, Wikimedia Commons"
N_TBILISI = "Ảnh minh hoạ: nổ gas ở Tbilisi, Georgia\nAlexandreAssatiani, CC BY 4.0, Wikimedia Commons"
N_DIEN_CAT = "Ảnh minh hoạ: quán ăn sau vụ nổ gas ở Diên Cát, Trung Quốc\nTheodore Xu, CC BY-SA 4.0, Wikimedia Commons"
N_BINH_BEP = "Ảnh: bình gas trong bếp\nPalagiri, CC BY-SA 3.0, Wikimedia Commons"


def t(ds, i):
    """Giây hoạt hình bắt đầu cụm phụ đề thứ i."""
    return ds[i][1]


# =====================================================================  KHUNG 1 — ba vụ nổ trong ba tuần
PD1 = G.cum(0.2, [
    "Chỉ trong [ba tuần],",
    "ba vụ nổ khí gas ở [Hà Nội]",
    "và [Thành phố Hồ Chí Minh]",
    "làm [sập nhà],",
    "nhiều người [thương vong].",
    "Riêng vụ trên phố [Nguyễn Văn Tuyết], Hà Nội,",
    "[bảy người] đã chết.",
    "Vậy vì sao khí gas trong [một căn bếp]",
    "lại có thể làm [sập cả một ngôi nhà]?",
])


def khung1(img, add, u, D):
    """Toàn cảnh thật (ảnh/video có giấy phép), không có cảnh code."""
    tH = t(PD1, 5)
    tQ = t(PD1, 7)
    b = [-0.4, 4.6, tH, tH + 2.3, tQ + 0.2, D + 0.5]                  # mốc đổi cảnh
    a0 = G.clip(img, "no_an_do", u, b[0], b[1] + 0.3, toc=1.0, zoom=(1.0, 1.07))
    a1 = G.anh(img, "no_kazan.jpg", u, b[1], b[2] + 0.3, cx=0.62, cy=0.5, z=(0.95, 1.08), pan=(-90, 0))
    a2 = G.anh(img, "no_nga_chung_cu.jpg", u, b[2], b[3] + 0.3, cx=0.42, cy=0.5, z=(1.06, 0.95), pan=(60, 0))
    a3 = G.anh(img, "no_tbilisi.jpg", u, b[3], b[4] + 0.3, cx=0.5, cy=0.55, z=(0.95, 1.07), pan=(0, -60))
    a4 = G.anh(img, "no_quan_an_trung_quoc.jpg", u, b[4], b[5], cx=0.55, cy=0.55, z=(1.05, 0.93), pan=(-70, 0))
    # nháy trắng nhẹ khi đổi cảnh, như rung máy
    for tb in b[1:5]:
        k = 1 - seg(u, tb, tb + 0.18)
        if 0 < k < 1:
            img.put(RECT, 540, 960, 540, 960, (1, 1, 1), 0.22 * k)
    G.toi_duoi(img, 1.0)
    for a, n in [(a0, N_AN_DO), (a1, N_KAZAN), (a2, N_NGA), (a3, N_TBILISI), (a4, N_DIEN_CAT)]:
        G.nguon(img, n, a)

    # chữ lớn phía trên
    G.chu_tren(img, "[3 vụ nổ] trong 3 tuần", u, t(PD1, 0), t(PD1, 1) + 0.1, y=380)
    for i, txt in enumerate(["13/11 TP.HCM: [2 người chết]", "24/11 Hà Nội: [7 người chết]",
                             "5/12 TP.HCM: [5 người bị thương]"]):
        G.chu_tren(img, txt, u, t(PD1, 1) + 0.55 * i, tH, y=330 + 82 * i, size=52, width=1000)
    G.chu_tren(img, "Hà Nội: [7 người chết]", u, tH, tQ, y=400, size=92)
    G.chu_tren(img, "[vì sao?]", u, tQ, None, y=400, size=120)
    G.phu_de_khung(img, u, PD1)
    return impact_shake(u, 1.4, 7.0)


# =====================================================================  KHUNG 2 — vũng nước vô hình
PD2 = G.cum(0.2, [
    "Gas trong bình là [propan] và [butan],",
    "bị nén thành [chất lỏng].",
    "Một lít gas lỏng thoát ra",
    "sẽ bung thành khoảng [250 lít khí].",
    "Khí này [nặng hơn không khí],",
    "nên nó không bay lên mà [tràn xuống sàn],",
    "đọng ở góc bếp, gầm tủ,",
    "như một [vũng nước vô hình].",
])


def ve_binh_cat(m, s3, add, u, a, t_open):
    """Bình gas nhìn xuyên: lỏng tím đậm phía dưới, hơi phía trên, van mở → sương xì ra."""
    Xc = T(G.CYL_POS)
    m.draw(G.cyl_mesh(), xform=Xc, color=G.C_CYL, metal=0.3, alpha=0.28 * a)
    m.draw(G.cyl_ring(), xform=Xc, color=G.C_CYL, metal=0.3, alpha=0.5 * a)
    lv = 0.36 - 0.04 * seg(u, t_open, t_open + 6)
    m.draw(cylinder_mesh(0.145, lv - 0.07, 32), xform=Xc @ T((0, 0.07 + (lv - 0.07) / 2, 0)),
           color=G.C_LIQ, glow=0.35, alpha=0.85 * a)
    m.draw(G.valve_mesh(), xform=Xc @ T((0, 0.62, 0)) @ G.Ry(1.6 * smooth(seg(u, t_open - 0.4, t_open))),
           color=G.C_STEEL, metal=0.8, alpha=a)
    for i in range(14):                                   # bọt sôi trong lỏng
        ph = (u * 0.7 + G.hsh(i, 1)) % 1.0
        p = np.array(G.CYL_POS) + (0.11 * math.cos(i * 2.4), 0.08 + (lv - 0.1) * ph, 0.11 * math.sin(i * 2.4))
        s3.sphere(tuple(p), 0.012, (0.9, 0.8, 1.2), a=0.7 * a * (1 - ph))
    if u > t_open:
        p = np.array(G.CYL_POS) + (0.05, 0.64, 0.02)
        G.tia_xi(s3, add, p, (0.5, -0.2, 0.6), u, k=smooth(seg(u, t_open, t_open + 0.6)), n=14)


def khung2(img, add, u, D):
    t_open = t(PD2, 2)
    t_heavy = t(PD2, 4)
    cam = cam_path(u, [(0.0, lk((1.55, 0.95, -0.35), (0.5, 0.32, -1.62), 34)),
                       (t_heavy - 0.3, lk((1.75, 1.05, -0.15), (0.45, 0.35, -1.55), 36)),
                       (t_heavy + 2.0, lk((2.7, 2.4, 3.4), (-0.1, 0.4, -0.6), 40)),
                       (D, lk((2.3, 1.9, 3.0), (-0.2, 0.3, -0.7), 40))])
    m, s3 = G.scene(cam, 10, 60)
    gas_h = 0.26 * smooth(seg(u, t_heavy, D - 1.0))
    G.ve_bep(m, gas_h=gas_h, gas_a=smooth(seg(u, t_heavy, t_heavy + 1.2)), u=u, hide_back=0.0,
             valve_open=1.0 if u > t_open else 0.0)
    ve_binh_cat(m, s3, add, u, 1.0 - smooth(seg(u, t_heavy + 0.8, t_heavy + 1.8)), t_open)
    G.flush(img, m, s3)
    if t_open < u < t_heavy + 0.5:
        G.nhan(img, cam, (G.CYL_POS[0], 0.25, G.CYL_POS[2]), "gas [lỏng]", u, t(PD2, 1), t_heavy + 0.5, dx=-200,
               dy=0)
        G.nhan(img, cam, (G.CYL_POS[0], 0.5, G.CYL_POS[2]), "[hơi] gas", u, t(PD2, 1) + 0.3, t_heavy + 0.5,
               dx=-200, dy=-30)

    a0 = G.anh(img, "binh_gas_trong_bep.jpg", u, -0.4, t(PD2, 2) + 0.2, cx=0.5, cy=0.5, z=(0.95, 1.08))
    G.toi_duoi(img, 0.5 + 0.5 * a0)
    G.nguon(img, N_BINH_BEP, a0)

    G.chu_tren(img, "1 lít lỏng ≈ [250 lít khí]", u, t(PD2, 3), t_heavy)
    G.chu_tren(img, "propan [nặng gấp 1,5]", u, t_heavy, t(PD2, 7), y=340, size=60)
    G.chu_tren(img, "butan [nặng gấp 2]", u, t_heavy + 0.5, t(PD2, 7), y=445, size=60)
    G.chu_tren(img, "lần không khí", u, t_heavy + 0.9, t(PD2, 7), y=540, size=44)
    G.chu_tren(img, "[vũng nước] vô hình", u, t(PD2, 7), None, y=400, size=92)
    G.phu_de_khung(img, u, PD2)


# =====================================================================  KHUNG 3 — từ 2 đến 10 phần trăm
PD3 = G.cum(0.2, [
    "Gas chỉ nổ khi trộn với không khí",
    "trong khoảng [từ 2 đến 10%].",
    "Một bình [12 ký] nếu xì hết",
    "có thể tạo ra [hàng trăm mét khối]",
    "hỗn hợp như vậy.",
    "Lúc đó chỉ cần [một tia lửa rất nhỏ],",
    "như tia lửa trong [công tắc điện],",
    "là đủ [châm ngòi].",
])


def thuoc_nong_do(img, u, v, a=1.0, x=930, y0=1080, y1=600):
    """Thước nồng độ 0–15 % dọc bên phải; v = nồng độ hiện tại (%)."""
    if a < 0.01:
        return
    def yy(p):
        return y0 + (y1 - y0) * p / 15.0
    img.put(RECT, x, (y0 + y1) / 2, 30, (y0 - y1) / 2 + 8, (0.06, 0.06, 0.08), 0.8 * a)
    for p0, p1, c in [(0, 2, (0.55, 0.55, 0.6)), (2, 10, (1.0, 0.55, 0.12)), (10, 15, (0.45, 0.25, 0.7))]:
        img.put(RECT, x, (yy(p0) + yy(p1)) / 2, 22, abs(yy(p1) - yy(p0)) / 2, c, 0.95 * a)
    for p, txt in [(0, "0%"), (2, "2%"), (10, "10%")]:
        im = phu_de(txt, 34)
        phu_de_in(img, im, x - 90, yy(p), 1.0, 0.0, a=a)
    phu_de_in(img, phu_de("[vùng nổ]", 40), x - 150, yy(6), 1.0, 0.0, a=a)
    yk = yy(min(15, v))
    img.quad((x + 34, yk), (x + 70, yk - 20), (x + 70, yk + 20), (x + 70, yk + 20), (1, 1, 1), a)


def khung3(img, add, u, D):
    t_mix = t(PD3, 0)
    t_spark = t(PD3, 6) + 0.6
    cam = cam_path(u, [(0.0, lk((2.3, 1.9, 3.0), (-0.2, 0.4, -0.7), 40)),
                       (t(PD3, 5), lk((2.6, 1.8, 2.6), (0.2, 0.7, -1.0), 40)),
                       (t_spark - 0.3, lk((1.55, 1.35, -0.9), G.SWITCH_POS, 34)),
                       (D, lk((1.45, 1.32, -1.25), G.SWITCH_POS, 32))])
    m, s3 = G.scene(cam, 10, 60)
    gas_h = 0.26 + 1.15 * smooth(seg(u, t(PD3, 2), t(PD3, 5)))
    G.ve_bep(m, gas_h=gas_h, gas_a=1.0, u=u, valve_open=1.0)
    G.tia_xi(s3, add, np.array(G.CYL_POS) + (0.05, 0.64, 0.02), (0.5, -0.2, 0.6), u, n=12)
    G.flush(img, m, s3)
    if u > t_spark:                                       # tia lửa trong công tắc
        k = 1 - seg(u, t_spark, t_spark + 0.5)
        p = np.array(G.SWITCH_POS) + (0, 0, 0.04)
        s3.glow(add, tuple(p), 0.12 + 0.25 * k, G.C_SPARK)
        for i in range(8):
            ang = i * 0.785 + u * 3
            r = 0.03 + 0.12 * seg(u, t_spark, t_spark + 0.3)
            q = p + (r * math.cos(ang), r * math.sin(ang), 0.02)
            s3.line(tuple(p), tuple(q), G.C_SPARK, width=0.006, a=k)
        s3.flush(img)
    # thước nồng độ
    v = 7.0 * smooth(seg(u, t_mix + 0.3, t(PD3, 2)))
    thuoc_nong_do(img, u, v, a=G.win(u, t_mix, t(PD3, 5), 0.4))
    G.chu_tren(img, "chỉ nổ trong khoảng [2–10%]", u, t(PD3, 1), t(PD3, 2))
    G.chu_tren(img, "1 bình [12 kg] xì hết", u, t(PD3, 2), t(PD3, 5), y=340, size=70)
    G.chu_tren(img, "tạo [hàng trăm m³] hỗn hợp nổ", u, t(PD3, 3), t(PD3, 5), y=440, size=52, width=1040)
    G.chu_tren(img, "[1 tia lửa nhỏ] là đủ", u, t(PD3, 5), None)
    if u > t_spark:
        G.nhan(img, cam, G.SWITCH_POS, "công tắc", u, t_spark - 0.2, None, dy=-150)
    G.phu_de_khung(img, u, PD3)


# =====================================================================  KHUNG 4 — vì sao sập cả căn nhà
PD4 = G.cum(0.2, [
    "Đám hỗn hợp [bùng cháy]",
    "gần như [cùng một lúc].",
    "Khí nóng [giãn nở đột ngột],",
    "trong phòng kín [không kịp thoát ra],",
    "áp suất dồn lên [đẩy bật cửa],",
    "[xô đổ tường].",
    "Vì thế [một căn bếp]",
    "có thể làm [sập cả ngôi nhà].",
])


def khung4(img, add, u, D):
    t0 = 0.25                                             # bén lửa
    t_p = t(PD4, 2)
    t_win = t(PD4, 4)
    t_wall = t(PD4, 5)
    t_end = t(PD4, 6)
    cam = cam_path(u, [(0.0, lk((3.6, 2.8, 4.6), (0.0, 0.9, -0.9), 44)),
                       (t_wall, lk((4.4, 3.4, 6.0), (-0.2, 1.0, -1.0), 44)),
                       (D, lk((5.0, 3.8, 7.0), (-0.3, 1.0, -1.2), 46))])
    m, s3 = G.scene(cam, 12, 70)
    R = 3.4 * out_cubic(seg(u, t0, t0 + 1.6))             # mặt lửa lan (chiếu chậm)
    burn = smooth(seg(u, t0 + 0.3, t0 + 1.6))
    wall = 0.55 * out_cubic(seg(u, t_wall, t_wall + 1.2))
    G.ve_bep(m, gas_h=1.4, gas_a=1 - burn, u=u, valve_open=1.0, wall_tilt=wall,
             window_open=out_back(seg(u, t_win, t_win + 0.5)), flame_tint=0.6 * burn * (1 - 0.7 * seg(u, t_wall, D)))
    sw = np.array(G.SWITCH_POS)
    if u > t0 and u < t_end + 1.0:
        fade = 1 - seg(u, t_wall + 0.6, t_end + 1.0)
        m.draw(sphere_mesh(1.0, 28), xform=T(tuple(sw)) @ S(max(0.01, R)), color=G.C_FIRE, glow=0.9,
               alpha=0.16 * fade)
        m.draw(sphere_mesh(1.0, 28), xform=T(tuple(sw)) @ S(max(0.01, R * 0.7)), color=(1.5, 0.9, 0.3), glow=1.0,
               alpha=0.10 * fade)
    if u > t_p:                                           # mũi tên áp suất ra tường
        ka = smooth(seg(u, t_p, t_p + 0.5)) * (1 - seg(u, t_end, t_end + 0.6))
        c = np.array((0.0, 1.0, -0.8))
        for d in [(0, 0, -1), (-1, 0, 0), (-0.7, 0, -0.7), (0, 1, 0), (0.7, 0, -0.7), (-1, 0.4, 0.2)]:
            d = np.asarray(d, float) / np.linalg.norm(d)
            L = 0.6 + 0.35 * math.sin(u * 6 + d[0] * 3)
            m.draw(arrow3d(tuple(c + d * 0.5), tuple(c + d * (0.5 + L)), 0.05, 0.22, 0.13), color=(1.4, 0.35, 0.2),
                   glow=0.6, alpha=ka)
    G.flush(img, m, s3)
    if t0 < u < t_wall + 1.5:
        s3.glow(add, tuple(sw), 0.8 * (1 - seg(u, t0 + 1.0, t_wall + 1.5)), (0.7, 0.35, 0.1))
        s3.flush(img)
    # kết bằng ảnh thật: nhà sập sau nổ gas
    a1 = G.anh(img, "no_kazan.jpg", u, t_end - 0.1, D + 0.5, cx=0.35, cy=0.5, z=(1.08, 0.96))
    G.toi_duoi(img, 0.6 + 0.4 * a1)
    G.nguon(img, N_KAZAN, a1)
    G.chu_tren(img, "khí nóng [giãn nở đột ngột]", u, t_p, t_win)
    G.chu_tren(img, "áp suất [xô đổ tường]", u, t_win, t_end)
    G.phu_de_khung(img, u, PD4)
    return impact_shake(u, t0 + 0.1, 10.0) if u < t_wall else impact_shake(u, t_wall, 12.0)
