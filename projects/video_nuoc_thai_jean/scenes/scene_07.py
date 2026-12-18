from .helpers_b import (
    BangVe,
    CHON13,
    G,
    PD7,
    Rx,
    Ry,
    Rz,
    S,
    T,
    cam_path,
    circle,
    lk,
    math,
    phu_de,
    phu_de_in,
    seg,
    smooth,
    t,
)


def khung7(img, add, u, D):
    tb1, tb2 = t(PD7, 2), t(PD7, 5)
    if G.dang(u, None, tb1):                                   # vi khuẩn cắn thử mảnh nhựa rồi bỏ đi
        G.nen_doc(img, (0.04, 0.10, 0.11), (0.0, 0.02, 0.03))
        cam = cam_path(u, [(0, lk((0, 0.5, 6.4), (0, 0, 0), 40)), (tb1, lk((0.5, 0.3, 5.6), (0, 0, 0), 40))])
        m, s3 = G.scene(cam, 3, 14)
        m.draw(G.manh_nhua(3), xform=T((0.3, -0.1, 0)) @ Rx(1.2) @ Ry(u * 0.2) @ S(1.3), color=G.C_PLASTIC, glow=0.1)
        ph = seg(u, 0.2, tb1)
        x = -1.8 + 1.3 * smooth(ph / 0.5) if ph < 0.5 else -0.5 - 1.6 * smooth((ph - 0.5) / 0.5)
        G.vi_khuan(m, (x, 0.3, 0.5), u, 0, k=0.7, goc=0 if ph < 0.5 else math.pi)
        G.flush(img, m, s3)
        G.chu_tren(img, "vi khuẩn [không ăn nổi] nhựa", u, t(PD7, 0), tb1, y=400, size=66, width=1000)
    if G.dang(u, tb1, tb2):                                    # dao xay: mảnh nhựa vỡ dần thành hạt li ti
        G.nen_doc(img, (0.05, 0.05, 0.08), (0.01, 0.01, 0.02))
        cam = cam_path(u, [(tb1, lk((0, 0.6, 9.0), (0, -0.2, 0), 40)), (tb2, lk((0.5, 0.2, 7.6), (0, -0.8, 0), 40))])
        m, s3 = G.scene(cam, 4, 20)
        for sx in (-0.55, 0.55):
            for k in range(4):
                ang = (u * 5 if sx < 0 else -u * 5) + k * math.pi / 2
                m.draw(G.box_mesh((0.9, 0.08, 0.5), bevel=0.02), xform=T((sx, 0.4, 0)) @ Rz(ang) @ T((0.4, 0, 0)),
                       color=G.C_STEEL, metal=0.8)
            m.draw(G.cylinder_mesh(0.1, 0.8, 16), xform=T((sx, 0.4, 0)) @ Rx(math.pi / 2), color=(0.3, 0.3, 0.33))
        for i in range(8):                                     # mảnh to rơi vào
            ph = ((u - tb1) * 0.5 + i / 8) % 1.0
            if ph < 0.5:
                X = T((0.6 * (G.hsh(i, 1) - 0.5), 2.8 - 2.4 * ph * 2, 0)) @ G.R_axis((1, G.hsh(i, 2), 0.3), u + i)
                m.draw(G.manh_nhua(i), xform=X @ S(0.8), color=G.C_PLASTIC)
        for i in range(90):                                    # hạt nhỏ rơi ra dưới
            ph = ((u - tb1) * 0.45 + G.hsh(i, 3)) % 1.0
            nho = 0.06 * (1 - 0.7 * seg(u, t(PD7, 3), tb2)) * (0.5 + G.hsh(i, 4))
            s3.sphere((1.6 * (G.hsh(i, 5) - 0.5), -0.1 - 2.6 * ph, 0.6 * (G.hsh(i, 6) - 0.5)), nho, G.C_PLASTIC, a=0.95)
        G.flush(img, m, s3)
        if u >= t(PD7, 3):
            k = smooth(seg(u, t(PD7, 3), t(PD7, 3) + 0.4))
            G.kinh_lup(img, 760, 1060, 150 * k, a=k)
        G.chu_tren(img, "xay và rửa", u, tb1, t(PD7, 3), y=400, size=96)
        G.chu_tren(img, "[hạt li ti]", u, t(PD7, 3), tb2, y=400, size=110)
    if G.dang(u, tb2, None):                                   # 100 hạt, 13 hạt lọt xuống cống
        G.nen_doc(img, (0.04, 0.05, 0.10), (0.01, 0.01, 0.03))
        b = BangVe(img, add, u, D, ten="cong")
        t_roi = t(PD7, 9)
        for i in range(100):
            r_, c_ = divmod(i, 10)
            x, y = 540 - 300 + 66.6 * c_, 620 + 52 * r_
            hien = smooth(seg(u, tb2 + 0.012 * i, tb2 + 0.012 * i + 0.3))
            if i in CHON13:
                j = CHON13.index(i)
                ph = seg(u, t_roi + 0.06 * j, t_roi + 0.06 * j + 0.8)
                tx = 450 + 180 * (j / 12)
                x = x + (tx - x) * smooth(ph)
                y = y + (1235 - y) * ph * ph
                col = (1.6, 0.6, 0.15)
            else:
                col = G.mix(G.C_PLASTIC, (0.35, 0.3, 0.3), seg(u, t_roi, t_roi + 0.6) * 0.6)
            circle(img, (x, y), 17, col, a=hien)
        b.ve_hinh("duong", (400, 1255), (680, 1255), t0=t(PD7, 7), dur=0.4, do_day=8)
        b.ve_hinh("duong", (400, 1255), (400, 1215), t0=t(PD7, 7) + 0.35, dur=0.15, do_day=8)
        b.ve_hinh("duong", (680, 1255), (680, 1215), t0=t(PD7, 7) + 0.45, dur=0.15, do_day=8)
        b.xong()
        G.chu_tren(img, "nhà máy tái chế ở Anh", u, tb2, t(PD7, 7), y=400, size=64, width=1000)
        G.chu_tren(img, "không lọc: có thể", u, t(PD7, 7), None, y=350, size=70)
        if u >= t_roi:
            G.dem_so(img, u, t_roi, 13 * smooth(seg(u, t_roi, t_roi + 1.0)), 2, "tới", "[%]", 470, size=120)
        if u >= t(PD7, 10):
            phu_de_in(img, phu_de("Ước tính cao nhất, một nhà máy ở Anh, 2023", 30, width=900, upper=False),
                      540, 1290, u, t(PD7, 10))
    for tb in (tb1, tb2):
        G.toi(img, u, tb)
    G.phu_de_khung(img, u, PD7, y=1400 if u >= tb2 else G.PD_Y)
    return None
