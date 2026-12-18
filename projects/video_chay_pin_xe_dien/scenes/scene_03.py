from .helpers_a import (
    G,
    PD3,
    Rz,
    T,
    cam_path,
    hien,
    impact_shake,
    lk,
    math,
    out_back,
    seg,
    smooth,
    t,
    ve_bua,
)


def khung3(img, add, u, D):
    t1, t3, t4, t5, t7, t8 = t(PD3, 1), t(PD3, 3), t(PD3, 4), t(PD3, 5), t(PD3, 7), t(PD3, 8)
    ac = hien(u, t3 - 0.2, t8 + 0.2, 0.45)          # cận một viên pin: các nguyên nhân
    al = 1 - ac
    if al > 0.01:
        cam = cam_path(u, [(0.0, lk((1.8, 1.0, 6.4), (0.3, 0, 0.3), 40)), (t3, lk((0.9, 0.5, 4.6), (0.4, 0, 0.6), 40)),
                           (t8, lk((1.6, 0.9, 6.0), (0.4, 0, 0.4), 40)), (D, lk((0.6, 0.4, 4.2), (0.4, 0, 0.8), 40))])
        m, s3 = G.scene(cam, 10, 60)
        hole = smooth(seg(u, 0.4, t1))
        hot = 0.25 * smooth(seg(u, t1, t3)) if u < t8 else 0.25 + 0.75 * smooth(seg(u, t8, D - 0.6))
        G.ve_lop(m, s3, add, u, a=al, charge=1.0, hole=hole, hot=hot)
        G.flush(img, m, s3)
        if u >= t8 - 0.2:
            G.thanh_do(img, 110, 1110, 700, 0.15 + 0.85 * smooth(seg(u, t8, D - 0.4)),
                       [(0.5, "nóng"), (0.9, "rất nóng")], a=al, mau=(1.0, 0.35, 0.15))
            G.chu_tren(img, "nhiệt độ", u, t8, None, y=1180, size=38, width=400)
    if ac > 0.01:
        cam = cam_path(u, [(t3 - 0.3, lk((3.0, 2.2, 8.5), (0, 0.4, 0), 36)), (t8, lk((-3.2, 2.6, 8.2), (0, 0.4, 0), 36))])
        m, s3 = G.scene(cam, 10, 60)
        wob = 0.0
        if u > t3 + 0.6:
            wob = 0.15 * math.exp(-(u - t3 - 0.6) * 5) * math.sin((u - t3 - 0.6) * 40)
        G.ve_cell(m, s3, add, T((0, 0, 0)) @ Rz(wob), a=ac, heat=0.15 * seg(u, t5, t8))
        # búa va đập
        k = seg(u, t3, t3 + 0.6)
        if t3 - 0.2 < u < t4 + 0.3:
            ang = 1.3 * (1 - out_back(k)) if k < 1 else 0.0
            X = T((1.6, 1.0, 0.0)) @ Rz(ang) @ T((0, 0, 0)) @ T((-0.9, 0.0, 0))
            ve_bua(m, X, ac * hien(u, t3 - 0.2, t4 + 0.3, 0.2))
        # giọt nước
        if t4 - 0.1 < u < t5 + 0.4:
            for i in range(14):
                ph = (u * 1.1 + G.hsh(i, 41)) % 1.0
                q = ((G.hsh(i, 42) - 0.5) * 1.3, 3.6 - 4.2 * ph, (G.hsh(i, 43) - 0.5) * 1.3)
                s3.sphere(q, 0.08, (0.4, 0.7, 1.2), a=ac * hien(u, t4 - 0.1, t5 + 0.4, 0.2) * 0.9)
        # sạc quá áp: tia lửa điện ở cực trên
        if t5 < u < t7 + 0.2:
            fl = 0.5 + 0.5 * math.sin(u * 23)
            s3.glow(add, (0, G.CELL_H / 2 + 0.3, 0), (0.8 + 0.8 * fl) * ac, (0.5, 0.7, 1.4))
            for i in range(6):
                a0 = i * 1.05 + u * 7
                s3.line((0, G.CELL_H / 2 + 0.25, 0), (0.6 * math.cos(a0), G.CELL_H / 2 + 0.3 + 0.4 * G.hsh(i, int(u * 9)),
                                                      0.6 * math.sin(a0)), (0.7, 0.85, 1.6), width=0.03, a=ac * fl)
        # lỗi sản xuất: hạt kim loại lạ trong viên pin
        if u > t7 - 0.1:
            s3.sphere((0.0, 0.3, G.CELL_R + 0.02), 0.09, (1.4, 0.3, 0.25), a=ac * hien(u, t7, None, 0.2))
            s3.glow(add, (0.0, 0.3, G.CELL_R + 0.05), 0.5 * ac, (1.0, 0.3, 0.2))
        G.flush(img, m, s3)
        if u > t7:
            G.nhan(img, cam, (0.0, 0.3, G.CELL_R), "[hạt kim loại lạ]", u, t7 + 0.1, t8, dx=170, dy=-40, size=40)
    G.chu_tren(img, "[chập ngay trong] viên pin", u, 0.2, t3, y=380, size=64, width=1000)
    G.chu_tren(img, "va đập, [ngấm nước]", u, t3, t5, y=380, size=80, width=1000)
    G.chu_tren(img, "[sạc không đúng loại]", u, t5, t7, y=380, size=80, width=1000)
    G.chu_tren(img, "[lỗi] sản xuất", u, t7, t8, y=380, size=80, width=1000)
    G.chu_tren(img, "điểm chập [nóng rực]", u, t8, None, y=380, size=80, width=1000)
    G.phu_de_khung(img, u, PD3)
    return impact_shake(u, t3 + 0.6, 7.0)
