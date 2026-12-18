from .helpers_b import (
    G,
    PD5,
    PIN_W,
    cam_path,
    hien,
    impact_shake,
    lk,
    seg,
    smooth,
    t,
    ve_tang_tret,
)


def khung5(img, add, u, D):
    t1, t2, t3, t4, t5, t6, t7 = (t(PD5, i) for i in range(1, 8))
    ap = 1 - smooth(seg(u, t2 - 0.2, t2 + 0.4))
    if ap > 0.01:
        cam = cam_path(u, [(0.0, lk((7.0, 7.0, 11.0), (0, 0.3, 0), 38)), (t2, lk((5.0, 5.5, 9.0), (0, 0.3, 0), 38))])
        m, s3 = G.scene(cam, 10, 80)
        # dập bằng nước: lửa nhỏ dần, rồi bùng lại
        lua_k = 1.0 - 0.85 * smooth(seg(u, 0.4, t1 - 0.2)) + 0.85 * smooth(seg(u, t1 + 0.2, t1 + 0.7))
        G.ve_khoi_pin(m, s3, add, a=ap, heat=lambda i, j: 0.55 + 0.45 * lua_k)
        for k, (i, j) in enumerate([(1, 1), (3, 2), (4, 0)]):
            x, _, z = G.pack_pos(i, j)
            G.lua(s3, add, (x, G.CELL_H / 2 + 0.3, z), u + k * 0.31, a=ap * lua_k, size=1.4, n=26, seed=k * 3)
        if u < t1 + 0.3:
            for i in range(30):
                ph = (u * 1.5 + G.hsh(i, 51)) % 1.0
                q = (-2 + 4 * G.hsh(i, 52) - 1.5 * ph, 7.0 - 6.0 * ph, -1 + 2 * G.hsh(i, 53))
                s3.sphere(q, 0.1, (0.45, 0.7, 1.2), a=ap * hien(u, 0.3, t1 + 0.3, 0.3) * 0.8)
        G.flush(img, m, s3)
    ah = 1 - ap
    if ah > 0.01:
        cam = cam_path(u, [(t2 - 0.3, lk((-4.2, 2.2, 5.2), (-1.6, 0.7, -1.2), 42)),
                           (t4, lk((-4.6, 2.0, 5.6), (-2.2, 0.9, -1.2), 42)),
                           (t5, lk((-5.5, 5.5, 13.5), (0.0, 4.0, -1.0), 40)),
                           (D, lk((-3.5, 6.0, 14.5), (0.3, 4.4, -1.0), 40))])
        m, s3 = G.scene(cam, 10, 90)
        lv = smooth(seg(u, t6 - 0.6, D + 0.5))
        dem = smooth(seg(u, t5, t5 + 0.8))
        toi = (min(1.0, 0.45 * dem + 0.6 * smooth(seg(lv, 0.0, 0.4))), min(1.0, 0.45 * dem + 0.6 * smooth(seg(lv, 0.3, 0.7))),
               min(1.0, 0.45 * dem + 0.6 * smooth(seg(lv, 0.55, 0.95))))
        chay = smooth(seg(u, t5 + 0.6, t6))
        ve_tang_tret(m, s3, add, u, a=ah, toi=toi, led=1.0 - chay, burn=0.6 * chay)
        G.lua(s3, add, PIN_W, u, a=ah * chay, size=1.0, n=36)
        G.khoi_nha(s3, u, lv, a=ah)
        G.flush(img, m, s3)
        G.nhan(img, cam, (G.XE_O[0], 1.3, G.XE_O[2]), "xe đang sạc", u, t2 + 0.2, t4, dy=-60, size=42)
        G.nhan(img, cam, (G.HX0, 1.3, -1.1), "[cửa ra duy nhất]", u, t4, t5 + 0.6, dx=60, dy=-120, size=44)
        if u > t7 - 0.2:
            x, y, z = cam.p((1.65, G.FH * 0.6, G.STAIR_Z))
            if z > 0:
                G.dau_x(img, x, y, 55, a=ah * hien(u, t7 - 0.1, None, 0.25))
    G.chu_tren(img, "[khó dập], dễ bùng lại", u, 0.2, t2, y=380, size=78, width=1000)
    G.chu_tren(img, "xe chặn [lối ra duy nhất]", u, t(PD5, 4), t6, y=380, size=74, width=1000)
    G.chu_tren(img, "khói [lên cầu thang]", u, t6, None, y=380, size=80, width=1000)
    G.phu_de_khung(img, u, PD5)
    return impact_shake(u, t1 + 0.25, 5.0)
