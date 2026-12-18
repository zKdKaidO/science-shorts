from .helpers_a import (
    G,
    PD2,
    cam_nha_tam,
    cam_path,
    hien,
    lk,
    seg,
    smooth,
    t,
)


def khung2(img, add, u, D):
    t1, t3, t4, t5, t6, t7, t8 = (t(PD2, i) for i in (1, 3, 4, 5, 6, 7, 8))
    ab = 1 - smooth(seg(u, t1 - 0.2, t1 + 0.3)) + smooth(seg(u, t7 - 0.2, t7 + 0.3))
    ab = min(1.0, ab) * (1 - smooth(seg(u, t8 - 0.2, t8 + 0.3)))
    ac = (1 - smooth(seg(u, t7 - 0.2, t7 + 0.3))) * smooth(seg(u, t1 - 0.2, t1 + 0.3))
    an = smooth(seg(u, t8 - 0.2, t8 + 0.3))
    if ab > 0.01:
        cam = cam_path(u, [(0.0, lk((1.2, 1.6, 5.6), (0, 0, 0), 40)), (t1, lk((-0.6, 1.0, 4.6), (0, 0, 0), 40)),
                           (t7, lk((1.0, 1.4, 5.4), (0, 0, 0), 40)), (D, lk((0.4, 1.0, 5.0), (0, 0, 0), 40))])
        m, s3 = G.scene(cam, 10, 40)
        G.ve_binh_cat(m, s3, add, u, a=ab, heat=0.6, leak=smooth(seg(u, t7, t8)))
        G.flush(img, m, s3)
        if u < t1:
            G.nhan(img, cam, (0.0, 0.42, 0.0), "[thanh đốt]", u, 0.4, t1, dy=-60, size=46)
    if ac > 0.01:
        cam = cam_path(u, [(t1 - 0.2, lk((-1.6, 1.4, 3.6), (0.1, 0.2, 0), 40)), (t4, lk((1.0, 1.6, 3.4), (0.1, 0.3, 0), 40)),
                           (t7, lk((0.6, 1.8, 2.6), (0.1, 0.45, 0.2), 40))])
        m, s3 = G.scene(cam, 10, 40)
        G.ve_mat_cat_thanh_dot(m, s3, add, u, a=ac, gi=smooth(seg(u, t4, t5 + 0.6)), thung=smooth(seg(u, t5 + 0.4, t6)),
                               nuoc_vao=hien(u, t6, None), leak=smooth(seg(u, t6 + 0.5, t7)))
        G.flush(img, m, s3)
        G.nhan(img, cam, (-1.2, 0.0, 0.0), "[dây điện trở]", u, t1 + 0.2, t4, dy=-170, size=40, a=ac)
        G.nhan(img, cam, (0.9, -0.42, 0.2), "ống kim loại", u, t1 + 0.4, t4, dy=110, size=40, a=ac)
        G.nhan(img, cam, (-0.6, -0.3, 0.3), "[bột cách điện]", u, t(PD2, 2), t4, dy=170, size=40, a=ac)
    if an > 0.01:
        cam = cam_nha_tam(u, [(t8 - 0.2, (-1.4, 2.2, 2.6), (0.6, 1.4, -0.9)), (D, (-1.8, 2.3, 3.0), (0.5, 1.3, -0.9))])
        m, s3 = G.scene(cam, 10, 40)
        G.ve_nha_tam(m, s3, add, u, a=an, nguoi=0.0)
        G.cham_chay(s3, add, G.DUONG_NGUOI[:7], u, n=16, toc=0.5, a=an)
        G.flush(img, m, s3)
    G.chu_tren(img, "thanh đốt [ngâm trong nước]", u, 0.2, t4, y=380, size=58, width=1040)
    G.chu_tren(img, "gỉ [ăn thủng] ống bọc", u, t4, t7, y=380, size=76, width=1040)
    G.chu_tren(img, "điện [rò ra nước]", u, t7, None, y=380, size=84, width=1040)
    G.phu_de_khung(img, u, PD2)
