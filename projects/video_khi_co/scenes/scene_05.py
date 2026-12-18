from .helpers_b import (
    G,
    N_BEP_DAT,
    PD5,
    Ry,
    cam_path,
    lk,
    seg,
    smooth,
    t,
    ve_ga_ra,
)


def khung5(img, add, u, D):
    t3, t4, t5 = t(PD5, 3), t(PD5, 4), t(PD5, 5)
    # nền: hemoglobin xoay chậm, tối (giữ mạch hình từ khung 3)
    ah = 1 - smooth(seg(u, t3 - 0.3, t3 + 0.3))
    if ah > 0.01:
        camh = lk((0.0, 0.8, 8.5), (0, -0.6, 0), 40)
        m, s3 = G.scene(camh, 3, 30)
        R = Ry(u * 0.3)
        s0 = G.HB_SITES
        G.HB_SITES = [G.apply(R, d) for d in s0]
        G.ve_hemoglobin(m, s3, add, u, a=0.55 * ah, co=(1, 0.6, 1, 0.3), o2=(0, 0.4, 0, 0.7))
        G.HB_SITES = s0
        G.flush(img, m, s3)
    for i, txt in enumerate(["[trẻ nhỏ]", "[phụ nữ mang thai]", "[người già]", "[bệnh tim, phổi]"]):
        G.chu_tren(img, txt, u, t(PD5, 0) + 0.7 * i if i < 2 else t(PD5, 1) + 0.6 * (i - 2), t3, y=330 + 92 * i,
                   size=66)
    G.chu_tren(img, "nặng hơn, [nhanh hơn]", u, t(PD5, 2), t3, y=760, size=58)
    # ảnh thật bếp than/củi
    ab = 0.0
    if u >= t5 - 0.3:
        cam = cam_path(u, [(t5, lk((4.2, 2.6, 3.4), (0.4, 0.6, -1.4), 42)),
                           (t(PD5, 6), lk((3.6, 2.0, 2.6), (0.0, 0.6, -1.3), 42)),
                           (D, lk((4.4, 2.9, 3.9), (0.0, 0.8, -1.2), 42))])
        m, s3 = G.scene(cam, 10, 60)
        ag = smooth(seg(u, t5 - 0.3, t5 + 0.3))
        ve_ga_ra(m, s3, add, u, a=ag, k_car=smooth(seg(u, t(PD5, 6), t(PD5, 6) + 0.5)),
                 k_gen=smooth(seg(u, t5 + 0.3, t5 + 0.8)))
        G.dam_co(s3, u, 0.6 * seg(u, t(PD5, 7), D), a=ag)
        G.flush(img, m, s3)
        G.nhan(img, cam, (2.0, 0.8, -1.8), "máy phát điện", u, t5 + 0.4, None, dy=-80)
        G.nhan(img, cam, (-0.6, 1.4, -1.2), "ô tô nổ máy", u, t(PD5, 6) + 0.2, None, dy=-70)
    ab = G.anh(img, "bep_dat.jpg", u, t3 - 0.3, t5 + 0.3, cx=0.5, cy=0.5, z=(0.95, 1.06))
    G.toi_duoi(img, 0.6 + 0.4 * ab)
    G.nguon(img, N_BEP_DAT, ab)
    G.chu_tren(img, "bếp than, [bếp củi]", u, t3 + 0.2, t5, y=400)
    G.chu_tren(img, "[ga ra đóng kín]", u, t(PD5, 6), t(PD5, 8), y=380)
    G.chu_tren(img, "lượng CO [chết người]", u, t(PD5, 8), None, y=380)
    G.phu_de_khung(img, u, PD5)
