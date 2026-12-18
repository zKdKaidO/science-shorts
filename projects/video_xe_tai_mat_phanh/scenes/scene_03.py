from .helpers_a import (
    G,
    PD3,
    RECT,
    T,
    cam_path,
    hien,
    lk,
    math,
    mui_ten,
    seg,
    smooth,
    t,
)


def khung3(img, add, u, D):
    t1, t2, t3, t5, t7, t8 = t(PD3, 1), t(PD3, 2), t(PD3, 3), t(PD3, 5), t(PD3, 7), t(PD3, 8)
    cam = cam_path(u, [(0.0, lk((0.0, 0.2, 7.0), (0, 0, 0), 40)), (t2, lk((0.8, 1.0, 4.2), (0.35, 0.55, 0), 40)),
                       (t3 + 0.5, lk((0.8, 1.0, 4.2), (0.35, 0.55, 0), 40)), (t5, lk((0.0, 0.1, 7.2), (0, -0.3, 0), 40)),
                       (D, lk((-0.5, 0.2, 7.6), (0, -0.3, 0), 40))])
    m, s3 = G.scene(cam, 10, 40)
    no = smooth(seg(u, t1, t2 + 0.3))
    G.ve_tang_trong(m, s3, add, T((0, 0, 0)), u, heat=0.85 + 0.15 * math.sin(u * 2), no=no, spin=-u * 2.0)
    if t3 <= u:
        for i in range(10):              # khói mỏng bốc lên từ má phanh biến đổi
            ph = (u * 0.7 + G.hsh(i, 9)) % 1.0
            s3.sphere((0.5 * math.cos(i) * 0.8, 0.5 + 1.4 * ph, 0.35), 0.08 + 0.1 * ph, (0.6, 0.58, 0.55),
                      a=0.35 * (1 - ph) * hien(u, t3, t5 + 0.5))
    G.flush(img, m, s3)
    if t2 - 0.2 < u < t3 + 0.6:
        G.nhan(img, cam, (0.62, 0.62, 0.3), "[khe hở]", u, t2, t3 + 0.6, dx=170, dy=-60, size=48)
    if u >= t5 - 0.2:
        a = hien(u, t5 - 0.2, t8)
        luc = 1.0 - 0.75 * smooth(seg(u, t5, t7))
        dap = smooth(seg(u, t5, t7))
        G.gauge(img, 830, 770, 110, luc, "lực phanh", red_from=1.1, a=a)
        mui_ten(img, 140, 1120, 140 + 120 + 200 * dap, 1120, (1.0, 0.85, 0.2), a=a)
        G.chu_tren(img, "chân đạp", u, t5, t8, y=1190, size=38, width=400)
    if u >= t8 - 0.2:
        a = hien(u, t8 - 0.2, None)
        G.gauge(img, 830, 770, 110, 0.85 - 0.35 * smooth(seg(u, t(PD3, 9), D)), "áp suất hơi", red_from=1.1, a=a)
        for i in range(12):
            ph = (u * 1.6 + G.hsh(i, 11)) % 1.0
            img.put(RECT, 200 + 380 * ph, 1080 - 60 * ph * math.sin(i), 10 - 6 * ph, 10 - 6 * ph, (0.9, 0.95, 1.0),
                    0.6 * (1 - ph) * a)
    G.chu_tren(img, "tang trống [nở ra]", u, t1, t3, y=380, size=84, width=1040)
    G.chu_tren(img, "ma sát [giảm hẳn]", u, t3, t7, y=380, size=84, width=1040)
    G.chu_tren(img, "phanh [bị mỏi]", u, t7, t8, y=380, size=96, width=1040)
    G.chu_tren(img, "phanh hơi: [hụt hơi nén]", u, t8, None, y=380, size=76, width=1040)
    G.phu_de_khung(img, u, PD3)
