from .helpers_b import (
    CHIA,
    G,
    MAU_CHIA,
    PD7,
    Ry,
    S,
    T,
    cam_path,
    chu_thap,
    hien,
    lk,
    math,
    seg,
    smooth,
    t,
    ve_ban,
)


def khung7(img, add, u, D):
    tk = [t(PD7, i) for i in range(2, 7)]
    t7, t8, t10 = t(PD7, 7), t(PD7, 8), t(PD7, 10)
    ak = 1 - smooth(seg(u, t7 - 0.3, t7 + 0.2))
    if ak > 0.01:
        cam = lk((0.0, 0.0, 12.0), (0.0, 0.0, 0), 40)
        m, s3 = G.scene(cam, 12, 50)
        for i in range(5):
            k = smooth(seg(u, tk[i] - 0.2, tk[i] + 0.4))
            if k <= 0.01:
                continue
            y = 2.5 - 0.8 * i
            quay = 0.6 * math.sin(u * 1.2 + i) + (1 - k) * 3.0
            G.ve_chia_khoa(m, T((1.6 + 2.0 * (1 - k), y, 0)) @ Ry(quay) @ S(0.42), a=ak * k, color=MAU_CHIA[i],
                           glow=0.25 + 0.5 * hien(u, tk[i], tk[i] + 1.0, 0.2))
        G.flush(img, m, s3)
        for i in range(5):
            x, y, z = cam.p((0.0, 2.5 - 0.8 * i, 0))
            if u > tk[i] - 0.1:
                im = G.phu_de(CHIA[i], 52, width=820)
                al = ak * smooth(seg(u, tk[i] - 0.1, tk[i] + 0.3))
                G.blit(img, im, 420, y, al)
    ab = smooth(seg(u, t7 - 0.3, t7 + 0.2)) * (1 - smooth(seg(u, t8 - 0.2, t8 + 0.3)))
    if ab > 0.01:
        cam = cam_path(u, [(t7 - 0.3, lk((0.0, 3.8, 5.0), (0, 0.9, 0), 40)), (t8, lk((1.2, 3.2, 4.2), (0, 1.0, 0), 40))])
        m, s3 = G.scene(cam, 10, 50)
        ve_ban(m, y=-0.45)
        G.ve_noi(m, s3, add, T((0, -0.35, 0)), u, a=ab, soi=1.0, lua=1.0)
        G.flush(img, m, s3)
    ac = smooth(seg(u, t8 - 0.2, t8 + 0.3))
    if ac > 0.01:
        cam = cam_path(u, [(t8, lk((0.0, 0.5, 7.0), (0, 0.3, 0), 40)), (D, lk((0.6, 0.6, 6.0), (0, 0.3, 0), 40))])
        m, s3 = G.scene(cam, 10, 50)
        for j in range(5):                        # nhiều người (mô hình mượt, đơn giản), cùng một bữa
            x = -2.4 + 1.2 * j
            c = (0.55 + 0.1 * G.hsh(j, 81), 0.62, 0.72 + 0.1 * G.hsh(j, 82))
            m.draw(G.lathe(((0.0, 0.0), (0.3, 0.02), (0.32, 0.9), (0.36, 1.3), (0.2, 1.5), (0.0, 1.52)), 24),
                   xform=T((x, -1.6, -0.5 * (j % 2))), color=c, alpha=ac)
            m.draw(G.sphere_mesh(0.22, 20), xform=T((x, 0.15, -0.5 * (j % 2))), color=(0.88, 0.68, 0.55), alpha=ac)
            s3.sphere((x + 0.25, -0.75, 0.3 - 0.5 * (j % 2)), 0.09, (1.3, 0.3, 0.25), a=ac * hien(u, t8 + 0.2 * j, None, 0.3))
        G.flush(img, m, s3)
        chu_thap(img, 540, 640, 120, a=hien(u, t10, None, 0.35))
    G.chu_tren(img, "[5 chìa khoá] của WHO", u, 0.3, t7, y=300, size=72, width=1040)
    G.chu_tren(img, "hâm lại: [sôi đều]", u, t7, t8, y=350, size=86, width=1040)
    G.chu_tren(img, "nhiều người cùng bị:", u, t8, None, y=330, size=66, width=1040)
    G.chu_tren(img, "[đến cơ sở y tế]", u, t10, None, y=880, size=84, width=1040)
    G.phu_de_khung(img, u, PD7)
