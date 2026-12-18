from .helpers_a import (
    G,
    PD1,
    T,
    XUONG,
    cam_path,
    lk,
    math,
    out_back,
    seg,
    smooth,
    t,
)


def khung1(img, add, u, D):
    tb1, tb2 = t(PD1, 4), t(PD1, 6)
    tcut = t(PD1, 1) + 0.9
    if G.dang(u, None, tb1):                                  # dãy xưởng ban đêm, tắt đèn lần lượt
        G.nen_doc(img, (0.03, 0.04, 0.10), (0.01, 0.01, 0.03))
        cam = cam_path(u, [(0.0, lk((0.0, 3.6, 10.5), (0, 0.6, 0), 40)),
                           (tb1, lk((1.2, 2.4, 8.4), (0.3, 0.5, 0), 40))])
        m, s3 = G.scene(cam, 8, 40)
        m.draw(G.box_mesh((14, 0.05, 8)), xform=T((0, -0.03, 0)), color=(0.10, 0.10, 0.12))
        for i, p in enumerate(XUONG):
            den = 1 - smooth(seg(u, tcut + 0.32 * i, tcut + 0.32 * i + 0.12))
            G.xuong(m, s3, add, p, u, den=den, i=i, nhua=i >= 3)
        G.flush(img, m, s3)
        G.nhan_2d(img, "[3] xưởng giặt jean", cam.p((-1.65, 0.5, 0))[0], 640, u, t(PD1, 2), tb1, size=46)
        G.nhan_2d(img, "[2] xưởng xay rửa nhựa", cam.p((2.5, 0.5, 0))[0], 1130, u, t(PD1, 3), tb1, size=46)
        G.chu_tren(img, "cắt điện [5 cơ sở]", u, t(PD1, 1), tb1, y=400, size=90)
    if G.dang(u, tb1, tb2):                                    # ống cống đổ nước sẫm ra kênh
        G.nen_doc(img, (0.04, 0.05, 0.10), (0.02, 0.03, 0.04))
        cam = cam_path(u, [(tb1, lk((3.6, 2.4, 7.4), (0, -0.2, 0.0), 40)),
                           (tb2, lk((1.6, 1.2, 5.0), (0, -0.6, 0.2), 42))])
        m, s3 = G.scene(cam, 6, 30)
        G.kenh(m, u, mau=(0.05, 0.06, 0.07))
        m.draw(G.box_mesh((12, 1.6, 0.6)), xform=T((0, -0.1, -1.75)), color=G.C_CONC)
        G.ong_cong(m, s3, (0, 0.25, -1.3), u, chay=1.0)
        for i in range(40):                                    # váng sẫm loang trên mặt kênh
            ph = (u * 0.15 + G.hsh(i, 1)) % 1.0
            p = (3.0 * (G.hsh(i, 2) - 0.5) * (0.3 + ph), -0.58, -0.6 + 2.6 * ph)
            s3.sphere(p, 0.07 + 0.05 * G.hsh(i, 3), (0.03, 0.03, 0.035), a=0.7 * (1 - ph))
        G.flush(img, m, s3)
        G.chu_tren(img, "nước thải [đen ngòm]", u, t(PD1, 4), t(PD1, 5), y=400, size=74, width=1000)
        G.chu_tren(img, "= [chất độc]?", u, t(PD1, 5), tb2, y=400, size=96)
    if G.dang(u, tb2, None):                                   # dưới nước: một hạt trắng kem phát sáng
        G.nen_doc(img, (0.04, 0.09, 0.10), (0.0, 0.02, 0.02))
        cam = cam_path(u, [(tb2, lk((0, 0.4, 6.5), (0, 0, 0), 38)), (D, lk((0.4, 0.2, 4.6), (0, 0, 0), 38))])
        m, s3 = G.scene(cam, 3, 14)
        for i in range(70):
            p = (6 * (G.hsh(i, 1) - 0.5), 8 * (G.hsh(i, 2) - 0.5) + 0.2 * math.sin(u * 0.4 + i),
                 -6 * G.hsh(i, 3) + 1.0)
            s3.sphere(p, 0.03 + 0.04 * G.hsh(i, 4), (0.15, 0.17, 0.16), a=0.6)
        k = out_back(seg(u, tb2 + 0.2, tb2 + 0.9))
        G.hat_tinh_bot(m, s3, add, (0, 0.05 * math.sin(u * 1.3), 0), r=0.38 * max(0.01, k), glow=0.5)
        if k > 0.05:
            s3.glow(add, (0, 0, 0), 2.4 * k, (0.55, 0.5, 0.35))
        G.flush(img, m, s3)
        G.chu_tren(img, "[ăn được]", u, t(PD1, 7), t(PD1, 8), y=420, size=110)
        G.chu_tren(img, "ăn được mà", u, t(PD1, 8), None, y=360, size=74)
        G.chu_tren(img, "[giết cả dòng kênh]?", u, t(PD1, 8) + 0.25, None, y=470, size=82, width=1000)
    G.toi(img, u, tb1)
    G.toi(img, u, tb2)
    G.phu_de_khung(img, u, PD1)
    return None
