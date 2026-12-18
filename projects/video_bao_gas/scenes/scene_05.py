from .helpers_b import (
    G,
    PD5,
    RECT,
    cam_dich,
    cam_path,
    lk,
    nhiet_ke,
    np,
    phu_de,
    phu_de_in,
    seg,
    smooth,
    t,
)


def khung5(img, add, u, D):
    t_hot = t(PD5, 4)
    t_T = t(PD5, 5)
    t_P = t(PD5, 6)
    cold = lk((1.2, 1.5, 2.6), (-1.3, 0.8, -0.8), 40)
    hot = lk((1.55, 0.95, -0.4), (0.5, 0.42, -1.62), 34)
    cam = cam_dich(u, t_hot, cam_path(u, [(0.0, lk((1.6, 1.8, 3.2), (-1.0, 0.8, -0.7), 42)), (t_hot, cold)]), hot)
    m, s3 = G.scene(cam, 10, 60)
    gas_h = 0.15 + 0.7 * smooth(seg(u, t(PD5, 2), t_hot)) if u < t_hot + 0.5 else 0.15
    leak = 0.35 + 0.9 * smooth(seg(u, t(PD5, 7), t(PD5, 7) + 1.2))
    G.ve_bep(m, gas_h=gas_h, gas_a=1.0 - 0.6 * seg(u, t_hot, t_hot + 0.6), u=u, valve_open=1.0)
    G.flush(img, m, s3)
    if u > t_hot:
        s3.glow(add, (1.6, 2.4, -0.6), 2.2 * smooth(seg(u, t_hot, t_hot + 1.0)), (0.55, 0.35, 0.08))
        G.tia_xi(s3, add, np.array(G.CYL_POS) + (0.05, 0.64, 0.02), (0.5, -0.1, 0.6), u, k=leak, n=16)
        s3.flush(img)
    # màu không khí: lạnh xanh / nóng cam
    kc = 1 - smooth(seg(u, t_hot - 0.3, t_hot + 0.5))
    img.put(RECT, 540, 960, 540, 960, (0.25, 0.45, 0.9), 0.10 * kc)
    img.put(RECT, 540, 960, 540, 960, (1.0, 0.55, 0.15), 0.08 * (1 - kc))
    if u < t_hot + 0.3:
        G.nhan(img, cam, (-1.95, 1.55, -0.75), "cửa [đóng kín]", u, t(PD5, 1), t_hot + 0.3, dx=180)
    # nhiệt kế + đồng hồ áp suất
    if u > t_T - 0.2:
        a = smooth(seg(u, t_T - 0.2, t_T + 0.3))
        vT = smooth(seg(u, t_T + 0.2, t_T + 1.6))
        nhiet_ke(img, 150, 1060, 640, 0.35 + 0.45 * vT, a)
        phu_de_in(img, phu_de("[%d°C]" % round(20 + 20 * vT), 56), 150, 560, 1.0, 0.0, a=a)
        vP = 0.42 + 0.30 * smooth(seg(u, t_P, t_P + 1.6))
        G.gauge(img, 880, 800, 130, vP, "áp suất", a=a)
    G.chu_tren(img, "trời lạnh: [đóng kín cửa]", u, t(PD5, 1), t_hot)
    G.chu_tren(img, "trời nóng: [áp suất tăng]", u, t_hot, t_P)
    G.chu_tren(img, "từ 20°C lên 40°C", u, t_P, None, y=340, size=62)
    G.chu_tren(img, "áp suất [tăng 60–80%]", u, t_P + 0.3, None, y=440, size=62, width=1040)
    G.phu_de_khung(img, u, PD5)
