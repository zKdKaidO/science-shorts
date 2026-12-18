from .helpers_a import (
    CELL_RA,
    G,
    PD2,
    Rz,
    T,
    cam_khoi,
    cam_lop,
    hien,
    np,
    seg,
    smooth,
    t,
)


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
