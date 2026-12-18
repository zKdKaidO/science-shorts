from .helpers_b import (
    G,
    LUOI,
    PD5,
    S,
    T,
    cam_path,
    hien,
    impact_shake,
    lk,
    math,
    seg,
    smooth,
    t,
    ve_ban,
)


def khung5(img, add, u, D):
    t3, t4, t5, t6, t7 = (t(PD5, i) for i in (3, 4, 5, 6, 7))
    chia = smooth(seg(u, t5, t5 + 1.4))
    cam = cam_path(u, [(0.0, lk((0.0, 3.6, 6.6), (0, 1.0, 0), 40)), (t3, lk((1.2, 3.2, 5.8), (0, 1.0, 0), 40)),
                       (t5, lk((0.0, 5.0, 8.0), (0, 0.6, -0.5), 40)), (t6, lk((0.0, 9.0, 11.0), (0, 0, -1.5), 40)),
                       (D, lk((0.6, 9.8, 12.0), (0, 0, -1.5), 40))])
    m, s3 = G.scene(cam, 12, 60)
    ve_ban(m, y=-0.02)
    an_noi = 1 - smooth(seg(u, t6 - 0.3, t6 + 0.4))
    vk = 1.0 + 3.0 * smooth(seg(u, t4, t5 + 0.3))
    G.ve_noi(m, s3, add, T((0, 0, 0)), u, a=an_noi, soi=1.0 - smooth(seg(u, t3 + 0.6, t3 + 1.2)),
             lua=1.0 - smooth(seg(u, t3 + 0.6, t3 + 1.0)))
    G.ve_vi_khuan(m, T((0, 1.4, 0)) @ S(0.22), vk, a=an_noi * hien(u, t4, None), k_max=16)
    for i, (c, r) in enumerate(LUOI):
        k = smooth(seg(chia, i / len(LUOI) * 0.6, i / len(LUOI) * 0.6 + 0.4))
        if k <= 0.01:
            continue
        x, z = -4.4 + 0.8 * c, -4.0 + 0.75 * r
        p = (x * k, 1.4 * (1 - k) + 0.25 * math.sin(math.pi * k) * 2, z * k)
        m.draw(G.box_mesh((0.6, 0.22, 0.5), bevel=0.04), xform=T(p), color=G.C_XOP, alpha=1.0)
        if u > t6:
            s3.sphere((p[0] + 0.1 * (G.hsh(i, 3) - 0.5), p[1] + 0.13, p[2]), 0.07, G.C_VK, a=hien(u, t6 + 0.02 * c, None, 0.3))
    G.flush(img, m, s3)
    if t3 - 0.2 < u < t6:
        gio = 5 + 6 * smooth(seg(u, t3 + 0.6, t5))
        G.dong_ho(img, 880, 560, 90, gio, a=hien(u, t3, t6), nhan="%d:00" % int(gio))
    G.chu_tren(img, "[bếp tập thể], hàng quán", u, 0.2, t3, y=350, size=70, width=1040)
    G.chu_tren(img, "nấu [từ rất sớm]", u, t3, t4, y=350, size=84, width=1040)
    G.chu_tren(img, "bày [hàng giờ liền]", u, t4, t5, y=350, size=84, width=1040)
    G.chu_tren(img, "chia [hàng trăm phần]", u, t5, t6, y=350, size=74, width=1040)
    G.chu_tren(img, "1 nồi nhiễm:", u, t6, None, y=330, size=76, width=1040)
    G.chu_tren(img, "[hàng trăm người]", u, t6 + 0.3, None, y=430, size=90, width=1040)
    G.phu_de_khung(img, u, PD5)
    return impact_shake(u, t6 + 0.4, 4.0)
