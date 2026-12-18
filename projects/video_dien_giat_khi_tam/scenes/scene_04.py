from .helpers_a import (
    G,
    PD4,
    S,
    T,
    impact_shake,
    lk,
    seg,
    smooth,
    t,
)


def khung4(img, add, u, D):
    t2, t5, t7, t9 = t(PD4, 2), t(PD4, 5), t(PD4, 7), t(PD4, 9)
    cam = lk((0, 0.3, 6.0), (0.55, 0.3, 0), 40)
    m, s3 = G.scene(cam, 10, 40)
    rung = smooth(seg(u, t7, t7 + 0.6))
    G.ve_tim(m, s3, add, T((1.1, 0.3, 0)) @ S(0.9), u, rung=rung)
    G.flush(img, m, s3)
    v = 0.05
    for tk, vk in [(0.3, 0.22), (t2, 0.48), (t5, 0.74), (t9, 0.97)]:
        v += (vk - v) * smooth(seg(u, tk, tk + 0.9))
    G.thanh_do(img, 120, 1150, 600, v, [(0.2, "1 mA: [tê]"), (0.46, "10 mA: [không buông được]"),
                                        (0.72, "30–50 mA: [tim rung loạn]"), (0.95, "quạt bàn: 230 mA")],
               mau=(1.0, 0.55, 0.15))
    G.chu_tren(img, "dòng qua người", u, 0.2, None, y=1220, size=36, width=400)
    G.chu_tren(img, "1 mA: [tê]", u, 0.2, t2, y=380, size=90, width=1040)
    G.chu_tren(img, "10 mA: [không buông được]", u, t2, t5, y=380, size=68, width=1040)
    G.chu_tren(img, "vài chục mA: [tim rung loạn]", u, t5, t9, y=380, size=64, width=1040)
    G.chu_tren(img, "quạt bàn: [hơn 200 mA]", u, t9, None, y=380, size=72, width=1040)
    G.phu_de_khung(img, u, PD4)
    return impact_shake(u, t7, 4.0)
