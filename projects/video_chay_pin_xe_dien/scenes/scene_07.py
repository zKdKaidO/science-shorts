from .helpers_b import (
    DAU_BAO,
    G,
    N_PIN_HONG,
    O_HG,
    PD7,
    T,
    cam_path,
    hien,
    lk,
    seg,
    smooth,
    t,
    ve_tang_tret,
)


def khung7(img, add, u, D):
    t1, t2, t4, t6, t8, t9, t10, t12 = (t(PD7, i) for i in (1, 2, 4, 6, 8, 9, 10, 12))
    a_cell = hien(u, t10 - 0.1, t12 + 0.1, 0.3)
    a3 = 1 - a_cell if u < t12 else smooth(seg(u, t12 - 0.1, t12 + 0.3))
    if a3 > 0.01:
        cam = cam_path(u, [(0.0, lk((O_HG[0] - 0.6, 0.9, O_HG[2] + 2.2), O_HG, 38)),
                           (t2 + 1.0, lk((O_HG[0] - 1.0, 1.0, O_HG[2] + 2.6), O_HG, 38)),
                           (t4 - 0.7, lk((O_HG[0] - 1.1, 1.05, O_HG[2] + 2.7), O_HG, 38)),
                           (t4, lk((-3.6, 1.0, 3.6), (DAU_BAO[0], 2.0, DAU_BAO[2]), 42)),
                           (t8, lk((-3.6, 1.0, 3.6), (DAU_BAO[0], 2.0, DAU_BAO[2]), 42)),
                           (t9 + 0.5, lk((-5.0, 5.0, 13.0), (0.0, 4.0, -1.0), 40)),
                           (D, lk((-4.4, 5.4, 13.6), (0.2, 4.2, -1.0), 40))])
        m, s3 = G.scene(cam, 10, 90)
        # sau t8: xe dời ra xa cửa (vào sâu trong nhà, cạnh tường sau)
        dch = smooth(seg(u, t8 + 0.4, t9 + 0.6))
        ve_tang_tret(m, s3, add, u, a=a3, toi=(0.0, 0.0, 0.0), led=1.0 - smooth(seg(u, t2, t2 + 0.3)), xe_dx=1.4 * dch)
        quay = 0.35 * smooth(seg(u, 0.3, t2)) if u < t2 + 0.3 else 0.35
        G.ve_o_hen_gio(m, s3, add, T(O_HG), u, a=a3, quay=quay, tat=smooth(seg(u, t2, t2 + 0.3)))
        alarm = hien(u, t(PD7, 6), t8, 0.2)
        G.ve_dau_bao(m, s3, add, T(DAU_BAO), u, a=a3, alarm=alarm)
        if hien(u, t(PD7, 6), t8) > 0.01:
            for i in range(14):
                ph = (u * 0.5 + G.hsh(i, 61)) % 1.0
                s3.sphere((DAU_BAO[0] + 0.8 * (G.hsh(i, 62) - 0.5), 1.4 + 1.2 * ph, DAU_BAO[2] + 0.6 * (G.hsh(i, 63) - 0.5)),
                          0.18, G.C_SMOKE, a=a3 * 0.25 * (1 - ph) * alarm)
        G.flush(img, m, s3)
        if u > t(PD7, 6):
            x, y, z = cam.p(DAU_BAO)
            if z > 0:
                G.song_coi(img, x, y, u, t(PD7, 6), a=a3 * alarm, r1=420)
        if t9 - 0.1 < u < t10:
            x, y, z = cam.p((G.HX0, 1.1, -1.1))
            if z > 0:
                G.nhan(img, cam, (G.HX0, 1.6, -1.1), "[lối thoát thông]", u, t9 + 0.4, t10, dy=-80, size=44)
    if a_cell > 0.01:
        G.anh(img, "pin_hong.jpg", u, t10 - 0.1, t12 + 0.1, cx=0.5, cy=0.5, z=(1.1, 0.98), f=0.3)
        G.toi_duoi(img, a_cell)
        G.nguon(img, N_PIN_HONG, a_cell)
    G.chu_tren(img, "ổ cắm hẹn giờ ≈ [100.000 đ]", u, t1, t4, y=380, size=62, width=1040)
    G.chu_tren(img, "đầu báo khói ≈", u, t4, t8, y=350, size=62, width=1040)
    G.chu_tren(img, "[300.000–450.000 đ]", u, t4, t8, y=440, size=72, width=1040)
    G.chu_tren(img, "giá rao bán lẻ tham khảo, 12/2026", u, t1 + 0.3, t4, y=470, size=34, width=900)
    G.chu_tren(img, "giá rao bán lẻ tham khảo, 12/2026", u, t4, t8, y=530, size=34, width=900)
    G.chu_tren(img, "sạc khi [có người thức]", u, t8, t10, y=380, size=76, width=1000)
    G.chu_tren(img, "pin [phồng, nóng, mùi lạ]:", u, t10, t12, y=380, size=62, width=1000)
    G.chu_tren(img, "[ngừng sạc]", u, t(PD7, 11), t12, y=490, size=76, width=1000)
    G.chu_tren(img, "thoát ra, gọi [114]", u, t12, None, y=380, size=96, width=1000)
    G.phu_de_khung(img, u, PD7)
