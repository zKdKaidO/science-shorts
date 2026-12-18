from .helpers_b import (
    G,
    PD6,
    cam_dich,
    dau_x,
    lk,
    math,
    np,
    out_back,
    seg,
    smooth,
    t,
)


def khung6(img, add, u, D):
    t1, t2, t4, t5 = t(PD6, 1), t(PD6, 2), t(PD6, 4), t(PD6, 5)
    c0 = lk((2.2, 1.8, 2.8), (-0.1, 0.6, -0.9), 42)
    c_van = lk((1.05, 1.0, -1.05), (0.55, 0.62, -1.62), 32)
    hp = G.hose_point(0.62)
    c_day = lk((hp[0] + 0.35, hp[1] + 0.35, hp[2] + 0.75), hp, 30)
    c_nam = lk((1.9, 0.9, 0.2), (0.4, 0.2, -1.5), 36)
    c_den = lk((1.6, 1.35, -0.9), G.SWITCH_POS, 32)
    cam = cam_dich(u, t1, c0, c_van)
    cam = cam_dich(u, t2, cam, c_day)
    cam = cam_dich(u, t4, cam, c_nam)
    cam = cam_dich(u, t5, cam, c_den)
    m, s3 = G.scene(cam, 10, 60)
    tilt = -1.15 * out_back(seg(u, t4 + 0.1, t4 + 0.8)) if t4 < u < t5 + 0.2 else 0.0
    G.ve_bep(m, gas_h=0.12, gas_a=0.8, u=u, valve_open=1.0, cyl_tilt=tilt)
    G.flush(img, m, s3)
    if t1 < u < t2 + 0.3:                                 # van bình để mở
        p = np.array(G.CYL_POS) + (0.0, 0.66, 0.0)
        s3.glow(add, tuple(p), 0.18 * (0.6 + 0.4 * math.sin(u * 8)), (0.6, 0.08, 0.05))
        G.tia_xi(s3, add, p + (0.04, 0, 0.02), (0.4, -0.1, 0.5), u, 0.6)
    if t2 < u < t4 + 0.3:                                 # dây nứt
        G.tia_xi(s3, add, hp, (0.0, 0.2, 0.6), u, k=0.8 * smooth(seg(u, t2 + 0.2, t2 + 0.8)))
        s3.glow(add, hp, 0.12, (0.5, 0.2, 0.8))
    s3.flush(img)
    if u > t5 + 0.3:
        x, y, z = cam.p(G.SWITCH_POS)
        if z > 0:
            dau_x(img, x, y, 120 * out_back(seg(u, t5 + 0.3, t5 + 0.7)), 1.0)
    # danh sách 4 thói quen phía trên
    for i, (txt, tt) in enumerate([("[1] quên khoá van", t1), ("[2] dây dẫn nứt, chuột cắn", t2),
                                   ("[3] đặt bình nằm, nghiêng", t4), ("[4] bật đèn khi có mùi gas", t5)]):
        G.chu_tren(img, txt, u, tt, None, y=290 + 92 * i, size=50, width=1000)
    G.chu_tren(img, "[thói quen nhỏ]", u, t(PD6, 0), t1, y=400, size=92)
    G.phu_de_khung(img, u, PD6)
