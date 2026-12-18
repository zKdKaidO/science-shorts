from .helpers_b import (
    G,
    N_DAI_LOAN,
    N_HAN_QUOC,
    PD7,
    S,
    T,
    box_mesh,
    cam_path,
    lk,
    out_back,
    seg,
    smooth,
    t,
    ve_sang_chiet,
)


def khung7(img, add, u, D):
    t1, t3, t5, t6, t7 = t(PD7, 1), t(PD7, 3), t(PD7, 5), t(PD7, 6), t(PD7, 7)
    if t1 - 0.4 < u < t3 + 0.4:
        cam = cam_path(u, [(t1 - 0.4, lk((1.4, 1.3, 2.6), (0.0, 0.5, 0.0), 38)),
                           (t3 + 0.4, lk((0.6, 1.0, 1.9), (0.0, 0.5, 0.1), 38))])
        m, s3 = G.scene(cam, 8, 40)
        ve_sang_chiet(m, s3, add, u)
        G.flush(img, m, s3)
        s3.flush(img)
        G.nhan(img, cam, (-0.1, 0.55, 0.2), "khớp nối [tự chế]", u, t(PD7, 2), t3 + 0.3, dy=-140)
    if u > t5 - 0.4:                                     # 29 bình bị tạm giữ
        cam = cam_path(u, [(t5 - 0.4, lk((0.0, 3.4, 5.2), (0.0, 0.2, 0.0), 40)),
                           (D, lk((0.4, 3.0, 4.4), (0.0, 0.2, 0.0), 40))])
        m, s3 = G.scene(cam, 8, 40)
        for i in range(29):
            r, c = divmod(i, 6)
            x, z = -1.5 + 0.6 * c, -1.2 + 0.6 * r
            tp = t5 + 0.04 * i
            k = out_back(seg(u, tp, tp + 0.35))
            if k <= 0:
                continue
            het = i >= 13 and u > t6 + 0.8
            col = G.mix(G.C_CYL, (0.35, 0.35, 0.38), smooth(seg(u, t6 + 0.8, t6 + 1.4))) if het else G.C_CYL
            m.draw(G.cyl_mesh(), xform=T((x, 0, z)) @ S(0.9 * k), color=col, metal=0.35)
        m.draw(box_mesh((4.2, 0.04, 3.6), 0.0), xform=T((0, -0.02, 0.0)), color=(0.25, 0.24, 0.24))
        G.flush(img, m, s3)
        n = min(29, int(29 * seg(u, t5, t5 + 0.04 * 29 + 0.3)))
        if u > t6 + 0.8:
            G.chu_tren(img, "13 còn gas, [16 đã hết]", u, t6 + 0.8, None, y=1080, size=54)
        G.chu_tren(img, "[%d] bình gas" % n, u, t5, t6, y=400)
    a0 = G.anh(img, "giao_gas_dai_loan.jpg", u, -0.4, t1 + 0.2, cx=0.5, cy=0.5, z=(0.95, 1.08), pan=(40, 0))
    a1 = G.anh(img, "binh_gas_han_quoc.jpg", u, t3, t5, cx=0.4, cy=0.55, z=(1.06, 0.95))
    G.toi_duoi(img, max(0.6, a0, a1))
    G.nguon(img, N_DAI_LOAN, a0)
    G.nguon(img, N_HAN_QUOC, a1)
    G.chu_tren(img, "[sang chiết] trái phép", u, t1, t3)
    G.chu_tren(img, "bình [không rõ nguồn gốc]", u, t3, t5)
    G.chu_tren(img, "7/12: tạm giữ [29 bình]", u, t6, t7, y=400)
    G.chu_tren(img, "[không có] máy báo gas", u, t7, None, y=400)
    G.phu_de_khung(img, u, PD7)
