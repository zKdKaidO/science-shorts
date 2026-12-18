from .helpers_a import (
    G,
    N_DIA,
    PD2,
    S,
    T,
    cam_path,
    hien,
    lk,
    seg,
    smooth,
    t,
)


def khung2(img, add, u, D):
    t2, t4, t6, t7, t8 = (t(PD2, i) for i in (2, 4, 6, 7, 8))
    # thế hệ: 0 tới t2, rồi 1 lần/ ~1,1 s tới 6 (64 con) ở t7, sau đó lên 8 (256 con hiện, số đếm thật chạy riêng)
    if u < t2:
        g = 0.0
    elif u < t7:
        g = 6.0 * seg(u, t2, t7 - 0.2)
    else:
        g = 6.0 + 2.0 * smooth(seg(u, t7, t7 + 1.6))
    ab = 1 - smooth(seg(u, t7 + 1.6, t7 + 2.1))
    if ab > 0.01:
        zoom = 0.75 * smooth(seg(u, t4, t7 + 1.5))
        cam = cam_path(u, [(0.0, lk((0.0, 2.4, 1.8), (0, 0, 0), 40)), (t4, lk((0.3, 3.0, 2.4), (0, 0, 0), 40)),
                           (t7, lk((0.4, 3.8 + 1.5 * zoom, 3.0), (0, 0, 0), 40)), (t8, lk((0.4, 5.6, 3.8), (0, 0, 0), 40))])
        m, s3 = G.scene(cam, 10, 50)
        m.draw(G.sphere_mesh(1.0, 48), xform=T((0, -0.25, 0)) @ S((9.0, 0.25, 6.5)), color=(0.95, 0.92, 0.84), alpha=ab)
        G.ve_vi_khuan(m, T((0, 0.06, 0)) @ S(0.4), g, a=ab)
        G.flush(img, m, s3)
        n = 2 ** int(g) if u < t7 + 0.2 else int(64 * 2 ** (12 * smooth(seg(u, t7, t7 + 1.6))))
        n = min(n, 262144)
        G.dem_so(img, u, t2, n, 7, "", "con", 1130, size=72, t1=t7 + 2.0)
        phut = 20 * g if u < t7 else 120 + 240 * smooth(seg(u, t7, t7 + 1.6))
        G.dong_ho(img, 880, 600, 110, 12 + phut / 60, a=hien(u, t2, t7 + 2.0), nhan="%d:%02d" % (phut // 60, phut % 60))
    aa = smooth(seg(u, t7 + 1.6, t7 + 2.1))
    if aa > 0.01:
        G.clip(img, "dia_thach", u, t7 + 1.6, D + 0.5, toc=6.0, zoom=(1.0, 1.06), a=aa)
        G.toi_duoi(img, aa)
        G.nguon(img, N_DIA, aa)
    G.chu_tren(img, "[20 phút] gấp đôi", u, t2, t6, y=360, size=96, width=1040)
    G.chu_tren(img, "2 giờ: [64 con]", u, t6, t7, y=360, size=96, width=1040)
    G.chu_tren(img, "6 giờ: [hơn 200.000]", u, t7, t8, y=360, size=86, width=1040)
    G.chu_tren(img, "[vẫn thơm, vẫn ngon]", u, t8, None, y=360, size=84, width=1040)
    G.phu_de_khung(img, u, PD2)
