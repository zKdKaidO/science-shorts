from .helpers_a import (
    G,
    PD4,
    S,
    T,
    cam_path,
    hien,
    impact_shake,
    lk,
    seg,
    smooth,
    t,
    ve_ban,
)


def khung4(img, add, u, D):
    t1, t3, t4, t5, t6, t7, t8 = (t(PD4, i) for i in (1, 3, 4, 5, 6, 7, 8))
    cam = cam_path(u, [(0.0, lk((0.0, 4.4, 5.6), (0, 0.9, 0), 40)), (t3, lk((1.4, 3.6, 4.8), (0, 1.0, 0), 40)),
                       (t6, lk((-1.0, 3.4, 4.2), (0, 1.1, 0), 40)), (D, lk((0.3, 3.0, 3.4), (0, 1.2, 0), 40))])
    m, s3 = G.scene(cam, 10, 50)
    ve_ban(m, y=-0.45)
    soi = smooth(seg(u, t6 - 0.5, t6 + 0.5))
    G.ve_noi(m, s3, add, T((0, -0.35, 0)), u, soi=max(soi, 0.25 * smooth(seg(u, 0.3, t1 + 0.4))), lua=1.0)
    chet = smooth(seg(u, t6 + 0.2, t6 + 1.8))
    G.ve_vi_khuan(m, T((0, 1.06, 0)) @ S(0.28), 4.0, a=hien(u, 0.3, None), mo=chet)
    dt = smooth(seg(u, t5, t5 + 0.8))
    G.ve_doc_to(m, s3, add, T((0, -0.35, 0)), u, n=16, a=dt, y0=0.9, y1=1.4)
    G.flush(img, m, s3)
    G.nhan(img, cam, (0.9, 1.3, 0.3), "[S. aureus]", u, t3, t4, dy=-90, size=40)
    G.nhan(img, cam, (-0.8, 1.3, 0.3), "[B. cereus]", u, t4, t5 + 0.6, dy=-90, size=40)
    G.nhan(img, cam, (0.5, 1.4, 0.5), "[độc tố]", u, t5 + 0.6, t6 + 0.2, dx=120, dy=-60, size=44)
    G.chu_tren(img, "đun sôi lại [là an toàn]?", u, t1, t3, y=350, size=74, width=1040)
    G.chu_tren(img, "[cơm nguội] để lâu", u, t4, t6, y=350, size=80, width=1040)
    G.chu_tren(img, "đun sôi: [vi khuẩn chết]", u, t6, t7, y=350, size=72, width=1040)
    G.chu_tren(img, "nhưng [độc tố vẫn còn]", u, t7, None, y=350, size=76, width=1040)
    G.phu_de_khung(img, u, PD4)
    return impact_shake(u, t7, 4.0)
