from .helpers_b import (
    G,
    PD9,
    Ry,
    T,
    box_mesh,
    cam_dich,
    cam_path,
    circle,
    lk,
    np,
    out_back,
    seg,
    smooth,
    t,
)


def khung9(img, add, u, D):
    t1, t2, t3, t5, t7, t8, t9, t10 = (t(PD9, i) for i in (1, 2, 3, 5, 7, 8, 9, 10))
    c_det = lk((1.25, 1.8, 3.6), (1.25, 0.4, -1.8), 36)     # thấy cả bình (trái) và máy báo (phải)
    c_room = lk((2.4, 1.9, 2.8), (0.2, 0.6, -0.9), 42)
    cam = cam_dich(u, t3, cam_path(u, [(0.0, lk((2.2, 1.6, 2.4), (0.8, 0.4, -1.2), 42)), (t1, c_det)]),
                   cam_path(u, [(t3, c_det), (t7, c_room), (D, c_room)]))
    m, s3 = G.scene(cam, 10, 60)
    alarm = 1.0 if (t5 < u < t7 + 0.5) or u > t8 else 0.0
    shut = smooth(seg(u, t5 + 0.6, t5 + 1.2))
    G.ve_bep(m, gas_h=0.1 if u > t7 else 0.0, gas_a=1.0, u=u, valve_open=1.0 - smooth(seg(u, t8, t8 + 0.6)),
             detector=True, alarm=alarm, window_open=out_back(seg(u, t8 + 0.8, t8 + 1.4)))
    # van điện từ trên dây dẫn
    pv = np.array(G.hose_point(0.34))
    m.draw(box_mesh((0.07, 0.07, 0.07), 0.01), xform=T(tuple(pv + (0, 0.02, 0))), color=(0.85, 0.75, 0.3), metal=0.7)
    m.draw(box_mesh((0.1, 0.015, 0.02), 0.004), xform=T(tuple(pv + (0, 0.07, 0))) @ Ry(1.57 * shut),
           color=(1.2, 0.2, 0.15), glow=0.3)
    G.flush(img, m, s3)
    # thước đo
    det = np.array(G.DET_POS)
    if t1 - 0.2 < u < t3 + 0.3:
        k = smooth(seg(u, t1 - 0.2, t1 + 0.4))
        s3.line((det[0] - 0.12, 0.0, det[2] + 0.05), (det[0] - 0.12, det[1] * k, det[2] + 0.05), (1.3, 1.1, 0.3),
                width=0.012)
    if t2 - 0.2 < u < t3 + 0.3:
        k = smooth(seg(u, t2 - 0.2, t2 + 0.5))
        a = np.array(G.CYL_POS) + (0.0, 0.3, 0.0)
        b = det + (0, -0.1, 0.06)
        s3.line(tuple(a), tuple(a + (b - a) * k), (1.3, 1.1, 0.3), width=0.012)
    s3.flush(img)
    if alarm:
        x, y, z = cam.p(G.DET_POS)
        if z > 0:
            for k in range(3):
                ph = (u * 1.2 + k / 3) % 1.0
                circle(img, (x, y), 40 + 260 * ph, (1.0, 0.25, 0.2), width=8, a=0.6 * (1 - ph))
    G.nhan(img, cam, G.DET_POS, "máy báo gas", u, t(PD9, 0), t3, dy=-110)
    G.chu_tren(img, "cách sàn [30–50 cm]", u, t1, t3, y=360, size=74)
    G.chu_tren(img, "cách bình [1,5–2 m]", u, t2, t3, y=460, size=74)
    G.chu_tren(img, "giá khoảng", u, t3, t7, y=330, size=56)
    G.chu_tren(img, "[200.000–750.000 đ]", u, t3 + 0.3, t7, y=420, size=68, width=1000)
    G.chu_tren(img, "giá rao bán lẻ tham khảo, 12/2026", u, t3 + 0.6, t7, y=510, size=36)
    G.chu_tren(img, "có loại [tự ngắt van]", u, t5, t7, y=600, size=56)
    G.chu_tren(img, "máy [chỉ báo động]", u, t(PD9, 6), t7, y=700, size=56)
    for i, (txt, tt) in enumerate([("[1] khoá van", t8), ("[2] mở cửa", t8 + 0.8), ("[3] không bật tắt điện", t9)]):
        G.chu_tren(img, txt, u, tt, t10, y=320 + 84 * i, size=62)
    if u > t10:
        G.chu_tren(img, "ra ngoài, gọi [114]", u, t10, None, y=420, size=110)
    G.phu_de_khung(img, u, PD9)
