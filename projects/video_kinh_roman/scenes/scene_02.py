from .helpers_a import (
    G,
    PD2,
    TD,
    cam_path,
    lk,
    np,
    seg,
    smooth,
    vt_lmc,
)


def khung2(img, add, u, D):
    t1, t2, t3 = PD2[1][1], PD2[2][1], PD2[3][1]
    a1 = G.anh(img, "n119.jpg", u, -1, t1 + 0.3, cx=0.48, cy=0.5, crop=0.33, z=(0.93, 1.08), f=0.4)
    G.toi_duoi(img, a1)
    G.nguon(img, G.NGUON_ROMAN, a1)
    if u > t1 - 0.15:
        k = smooth(seg(u, t1 - 0.1, t1 + 0.4))
        g = 0.55 + 0.45 * smooth(seg(u, t1 - 0.5, t2 + 0.4)) + 0.012 * (u - t1)
        L = vt_lmc(g)
        cam = cam_path(u, [(t1 - 0.2, lk((1.0, 7.5, 18.0), (0.6, 0.9, 0.0), 46, -130)),
                           (t2 + 0.6, lk((4.0, 6.0, 21.0), (1.5, 1.2, 1.0), 46, -130)),
                           (D, lk((6.5, 5.0, 20.0), (1.5, 1.2, 1.2), 46, -130))])
        m, s3 = G.scene(cam, 30, 120)
        m.draw(G.stars_mesh(), color=(1, 1, 1), glow=1.0, alpha=k)
        G.flush(img, m, s3)
        G.ve_thien_ha(add, cam, G.thien_ha_xoan(), (0, 0, 0), 4.2, quay=0.05 * u, a=k * 1.25)
        G.ve_thien_ha(add, cam, G.thien_ha_meo(), L, 1.0, quay=0.6, nghieng=0.9, a=2.0 * k)
        _, s4 = G.scene(cam, 60, 200)
        qd = np.array([vt_lmc(g - 1.6 + 1.6 * i / 60) for i in range(61)])
        s4.strip(qd, G.C_LMC, px=3, a=0.6 * k, ramp=(0.0, 1.0))
        p = smooth(seg(u, t2, t2 + 1.0))
        if p > 0:
            s4.strip([TD, TD + (L - TD) * p], G.C_DO, px=5, a=0.9 if u < t3 else 0.35)
        s4.flush(img)
        s4.glow(add, TD, 0.5, (0.25, 0.55, 0.95))
        if u > t3:                                  # hạt sáng rời thiên hà nhỏ, bay về Trái Đất
            q = smooth(seg(u, t3 + 0.1, D - 0.9))
            for j in range(9):
                qq = max(0.0, q - 0.012 * j)
                s4.glow(add, L + (TD - L) * qq, 0.75 - 0.06 * j, tuple(c * (0.9 - 0.09 * j) for c in (1.0, 0.9, 0.6)))
        G.nhan(img, cam, (-1.5, 0.0, 0.0), "Ngân Hà", u, t1 + 0.6, dy=-105, size=44)
        G.nhan(img, cam, L, "Đám Mây Magellan Lớn", u, t1 + 1.2, dx=-330, dy=30, size=38)
        G.nhan(img, cam, TD, "Trái Đất", u, t2 + 0.2, dy=60, size=38)
        G.ghi_chu(img, "Hình mô phỏng, không đúng tỉ lệ", u, t1 + 0.4, y=1560)
    G.chu(img, "Cách ta [160.000 năm ánh sáng]", u, t2 + 0.3, t3, y=390, size=76)
    if u > t3:
        v = 160000 * (1 - smooth(seg(u, t3 + 0.1, D - 0.9)))
        if v >= 10000:
            G.dem_so(img, u, t3, round(v / 100) * 100, 7, "còn", "năm bay", 390, size=66)
        else:
            G.chu(img, "Ánh sáng [tới Trái Đất]", u, 0.0, y=390, size=62)
    G.phu_de_khung(img, u, PD2)
