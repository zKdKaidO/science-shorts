from .helpers_b import (
    CAM_RONG,
    G,
    PD7,
    T,
    cam_nha_tam,
    cam_path,
    hien,
    lk,
    seg,
    smooth,
    t,
)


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
