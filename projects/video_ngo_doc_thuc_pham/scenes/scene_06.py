from .helpers_b import (
    G,
    PD6,
    Ry,
    S,
    T,
    _cham_thot,
    cam_path,
    hien,
    impact_shake,
    lk,
    math,
    seg,
    smooth,
    t,
    ve_ban,
)


def khung6(img, add, u, D):
    t2, t3, t4, t5, t7, t8 = (t(PD6, i) for i in (2, 3, 4, 5, 7, 8))
    tach = smooth(seg(u, t8 + 0.6, t8 + 1.4))
    cam = cam_path(u, [(0.0, lk((0.0, 4.4, 4.4), (0, 0.2, 0), 40)), (t3, lk((1.2, 3.8, 3.8), (0, 0.2, 0), 40)),
                       (t5, lk((-0.8, 3.6, 3.6), (0, 0.2, 0), 40)), (t8 + 0.6, lk((0.0, 4.0, 4.4), (0, 0.2, 0), 40)),
                       (D, lk((0.0, 5.6, 6.0), (0, 0.2, 0), 40))])
    m, s3 = G.scene(cam, 10, 50)
    ve_ban(m, y=0.0)
    a1 = 1 - tach
    G.ve_thot(m, T((0, 0, 0)), a=a1)
    # thịt sống (tới t4) rồi gà luộc đã thái (từ t4)
    a_song = hien(u, -1, t4 + 0.2, 0.3)
    m.draw(G.box_mesh((1.3, 0.3, 0.8), bevel=0.08), xform=T((-0.6 - 2.5 * smooth(seg(u, t4 - 0.3, t4 + 0.2)), 0.31, 0)),
           color=G.C_SONG, alpha=a_song)
    for i in range(10):
        s3.sphere((-1.1 + 1.0 * G.hsh(i, 71) - 2.5 * smooth(seg(u, t4 - 0.3, t4 + 0.2)), 0.47, -0.3 + 0.6 * G.hsh(i, 72)),
                  0.045, G.C_VK, a=a_song * hien(u, 0.5, None))
    a_chin = hien(u, t4 - 0.1, None, 0.3) * a1
    for i in range(5):
        m.draw(G.box_mesh((0.22, 0.26, 0.7), bevel=0.05), xform=T((0.1 + 0.26 * i, 0.29, 0.05)) @ Ry(0.05 * i),
               color=G.C_CHIN, alpha=a_chin)
    # dao thái lên xuống
    if u < t4:
        xd = -0.6
    else:
        xd = -0.6 + 1.1 * smooth(seg(u, t4, t4 + 0.6))
    chat = abs(math.sin(u * 7.0)) * (1 if (t3 - 0.3 < u < t8 + 0.5) else 0)
    G.ve_dao(m, T((xd, 0.42 + 0.35 * chat, 0.0)) @ Ry(math.pi / 2), a=a1)
    _cham_thot(s3, u, t3 + 0.4, 12, a=a1)
    for i in range(6):                         # chấm trên lưỡi dao
        s3.sphere((xd + 0.05, 0.6 + 0.35 * chat + 0.25 * G.hsh(i, 75), -0.5 + G.hsh(i, 76)), 0.04, G.C_VK,
                  a=a1 * hien(u, t3 + 0.6, None))
    nhay = smooth(seg(u, t5, t5 + 1.2))         # chấm nhảy sang đồ chín
    for i in range(10):
        k = smooth(seg(nhay, i * 0.06, i * 0.06 + 0.4))
        p0 = (-0.9 + 1.8 * G.hsh(i, 61), 0.19, -0.6 + 1.2 * G.hsh(i, 62))
        p1 = (0.1 + 0.26 * (i % 5), 0.44, -0.25 + 0.6 * G.hsh(i, 77))
        if k > 0.01:
            p = tuple(p0[j] + (p1[j] - p0[j]) * k + (0.5 * math.sin(math.pi * k) if j == 1 else 0) for j in range(3))
            s3.sphere(p, 0.05, G.C_VK, a=a1 * a_chin)
    # cuối: hai thớt riêng
    if tach > 0.01:
        G.ve_thot(m, T((-1.0, 0, 0)) @ S((0.55, 1, 1)), a=tach, mau=(1.0, 0.35, 0.35))
        G.ve_thot(m, T((1.0, 0, 0)) @ S((0.55, 1, 1)), a=tach, mau=(0.35, 0.85, 0.45))
        m.draw(G.box_mesh((1.0, 0.3, 0.7), bevel=0.08), xform=T((-1.0, 0.31, 0)), color=G.C_SONG, alpha=tach)
        for i in range(4):
            m.draw(G.box_mesh((0.2, 0.26, 0.6), bevel=0.05), xform=T((0.65 + 0.24 * i, 0.29, 0)), color=G.C_CHIN, alpha=tach)
    G.flush(img, m, s3)
    G.nhan(img, cam, (-0.6, 0.5, 0.0), "[thịt sống]", u, t3, t4, dy=-110, size=44)
    G.nhan(img, cam, (0.6, 0.45, 0.0), "[đồ chín]", u, t4 + 0.2, t5 + 0.4, dy=-110, size=44)
    if t5 + 1.0 < u < t8 + 0.6:
        x, y, z = cam.p((0.6, 0.5, 0.0))
        if z > 0:
            G.dau_x(img, x, y - 120, 50, a=hien(u, t5 + 1.0, t8 + 0.6, 0.25))
    if tach > 0.01:
        G.nhan(img, cam, (-1.0, 0.5, 0), "sống", u, t8 + 1.0, None, dy=-100, size=44)
        G.nhan(img, cam, (1.0, 0.5, 0), "chín", u, t8 + 1.0, None, dy=-100, size=44)
        x, y, z = cam.p((0.0, 0.6, 0.0))
        G.dau_tich(img, x, y - 260, 50, a=hien(u, t8 + 1.3, None, 0.25))
    G.chu_tren(img, "[lây chéo]", u, 0.6, t2, y=350, size=110, width=1040)
    G.chu_tren(img, "dao thớt [dùng chung]", u, t2, t7, y=350, size=80, width=1040)
    G.chu_tren(img, "vi khuẩn [sang đồ chín]", u, t7, t8 + 0.8, y=350, size=76, width=1040)
    G.chu_tren(img, "sống, chín [tách riêng]", u, t8 + 0.8, None, y=350, size=78, width=1040)
    G.phu_de_khung(img, u, PD6)
    return impact_shake(u, t5 + 1.0, 3.0)
