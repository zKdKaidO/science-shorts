from .helpers_b import (
    BAC8,
    G,
    HAT8,
    PD8,
    Rx,
    T,
    cam_path,
    lk,
    math,
    seg,
    smooth,
    t,
)


def khung8(img, add, u, D):
    tb1, tb2 = t(PD8, 6), t(PD8, 8)
    if G.dang(u, None, tb1):                                   # bể sục khí: vi khuẩn ăn sạch tinh bột
        G.nen_doc(img, (0.04, 0.07, 0.09), (0.01, 0.02, 0.02))
        cam = cam_path(u, [(0, lk((0, 1.8, 11.0), (0, -0.2, 0), 40)), (t(PD8, 3), lk((0.8, 1.2, 9.4), (0, -0.2, 0), 40)),
                           (tb1, lk((0.3, 0.8, 8.4), (0, -0.2, 0), 40))])
        m, s3 = G.scene(cam, 4, 20)
        m.draw(G.box_mesh((4.2, 3.2, 2.4), bevel=0.04), xform=T((0, 0, 0)), color=(0.45, 0.7, 0.8), alpha=0.16)
        for k in range(5):
            m.draw(G.cylinder_mesh(0.05, 3.6, 12), xform=T((-1.6 + 0.8 * k, -1.5, 0)) @ Rx(math.pi / 2), color=G.C_STEEL,
                   metal=0.7)
        khi = smooth(seg(u, t(PD8, 3), t(PD8, 3) + 0.6))
        for i in range(80):
            if G.hsh(i, 50) > khi:
                continue
            ph = (u * 0.7 + G.hsh(i, 51)) % 1.0
            s3.sphere((-1.6 + 0.8 * (i % 5) + 0.12 * math.sin(u * 3 + i), -1.45 + 3.0 * ph, 1.0 * (G.hsh(i, 52) - 0.5)),
                      0.04 + 0.03 * ph, (0.75, 0.9, 1.1), a=0.7 * (1 - ph * 0.6))
        an = smooth(seg(u, t(PD8, 4), tb1 - 0.3))
        for i, p in enumerate(HAT8):
            if G.hsh(i, 47) * 0.9 + 0.1 > an:
                G.hat_tinh_bot(m, s3, add, p, r=0.11, i=i)
        hien = smooth(seg(u, t(PD8, 1) - 0.4, t(PD8, 2)))
        for i, p in enumerate(BAC8):
            q = (p[0] + 0.25 * math.sin(u * 0.8 + i), p[1] + 0.2 * math.cos(u * 0.7 + i), p[2])
            G.vi_khuan(m, q, u, i, a=hien, k=0.45, goc=i)
        G.flush(img, m, s3)
        G.chu_tren(img, "thuốc chữa = [vi khuẩn]", u, t(PD8, 0), t(PD8, 3), y=400, size=72, width=1000)
        G.chu_tren(img, "cùng vi khuẩn, [đúng chỗ]", u, t(PD8, 3), tb1, y=400, size=60, width=1000)
        G.nhan(img, cam, (0, -1.6, 1.2), "[bơm không khí]", u, t(PD8, 3), t(PD8, 4), dy=120)
    if G.dang(u, tb1, tb2):                                    # lớp lọc: đục → trong
        G.nen_doc(img, (0.04, 0.06, 0.10), (0.01, 0.02, 0.03))
        cam = cam_path(u, [(tb1, lk((0, 0.3, 6.0), (0, 0, 0), 40)), (tb2, lk((0.6, 0.1, 5.2), (0, -0.2, 0), 40))])
        m, s3 = G.scene(cam, 4, 20)
        m.draw(G.box_mesh((3.0, 0.5, 1.6)), xform=T((0, 0.0, 0)), color=(0.75, 0.68, 0.5))
        m.draw(G.box_mesh((3.0, 0.4, 1.6)), xform=T((0, -0.45, 0)), color=(0.45, 0.45, 0.48))
        for i in range(70):
            ph = ((u - tb1) * 0.45 + G.hsh(i, 61)) % 1.0
            x, z = 2.6 * (G.hsh(i, 62) - 0.5), 1.2 * (G.hsh(i, 63) - 0.5)
            mau = G.C_INDIGO if i % 3 else G.C_PLASTIC
            if i % 2:                                          # hạt màu/nhựa bị giữ trên lớp lọc
                y = max(0.32, 2.4 - 2.2 * ph * 1.4)
                s3.sphere((x, y, z), 0.06, mau, a=0.9)
            else:                                              # nước trong chảy ra dưới
                s3.sphere((x, -0.75 - 1.6 * ph, z), 0.035, (0.6, 0.85, 1.1), a=0.7 * (1 - ph))
        G.flush(img, m, s3)
        G.chu_tren(img, "màu, hạt nhựa: [lọc riêng]", u, tb1, tb2, y=400, size=66, width=1000)
    if G.dang(u, tb2, None):                                   # trồi lên: kênh trong, cá bơi, nắng
        G.nen_doc(img, (0.10, 0.32, 0.38), (0.02, 0.08, 0.10))
        cam = cam_path(u, [(tb2, lk((0, -0.6, 5.4), (0, -0.2, 0), 42)), (D, lk((0, 0.6, 5.0), (0, 0.6, 0), 42))])
        m, s3 = G.scene(cam, 4, 20)
        m.draw(G.box_mesh((12, 0.5, 6)), xform=T((0, -1.8, -1)), color=(0.35, 0.30, 0.22))
        for i in range(9):
            G.rong(m, (-2.2 + 0.55 * i, -1.55, -0.5 * G.hsh(i, 2)), u, i, cao=1.3 + 0.8 * G.hsh(i, 1))
        for i in range(4):
            x = ((u * 0.5 + i * 0.9) % 6) - 3
            G.ca(m, (x, -0.4 + 0.5 * i, -0.6 * i), u + i, huong=0.0, k=0.6 + 0.1 * i)
        G.flush(img, m, s3)
        G.tia_nang(add, u, a=1.0, n=6, x0=540, dai=1700)
        G.chu_tren(img, "ô nhiễm [không chỉ là chất độc]", u, t(PD8, 9), t(PD8, 11), y=400, size=52, width=1000)
        G.chu_tren(img, "ô nhiễm =", u, t(PD8, 11), None, y=340, size=76)
        G.chu_tren(img, "quá nhiều + [sai chỗ]", u, t(PD8, 11) + 0.2, None, y=450, size=76, width=1000)
    for tb in (tb1, tb2):
        G.toi(img, u, tb)
    G.phu_de_khung(img, u, PD8)
    return None
