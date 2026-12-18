from .helpers_a import (
    G,
    PD3,
    cam_path,
    lk,
    math,
    np,
    seg,
    smooth,
    t,
    thuoc_nong_do,
)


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
