from .helpers_a import (
    G,
    PD2,
    T,
    V_NASA,
    cam_path,
    lk,
    out_back,
    seg,
    soil_parts,
    sphere_mesh,
)


def khung2(img, add, u, D):
    # 3D lát cắt đất: 5.2 → 9.0
    if 4.9 < u < 9.3:
        cam = cam_path(u, [(4.9, lk((3.0, 2.8, 9.0), (0.0, 0.2, 0.0), 38)),
                           (9.3, lk((4.0, 1.8, 7.6), (0.0, 0.1, 0.0), 38))])
        m, s3 = G.scene(cam)
        G.space(m, mars=False)
        top, ice, deep = soil_parts()
        lift = 0.9 * out_back(seg(u, 5.6, 6.4))      # lớp đất mặt nhấc lên → lộ băng
        m.draw(top, xform=T((0, 0.6 + lift, 0)), color=G.C_SOIL, metal=0.05)
        m.draw(ice, xform=T((0, 0.0, 0)), color=G.C_ICE, metal=0.6, glow=0.15 + 0.2 * seg(u, 6.0, 6.8))
        m.draw(deep, xform=T((0, -0.65, 0)), color=(0.45, 0.22, 0.14), metal=0.05)
        # nơtron bật lên về phía tàu
        for i in range(14):
            t0 = 5.3 + 0.22 * i
            k = (u - t0) % 2.0 / 2.0 if u > t0 else -1
            if k < 0:
                continue
            x = -1.4 + 2.8 * G.hsh(i, 4)
            p = (x, 0.9 + lift + 3.5 * k, -0.6 + 1.2 * G.hsh(i, 5))
            m.draw(sphere_mesh(0.045, 10), xform=T(p), color=(0.6, 0.85, 1.3), glow=0.9, alpha=1 - k)
        G.flush(img, m, s3)
        G.nhan(img, cam, (1.0, 0.1, 1.0), "băng", u, 6.4, 9.0, dy=0, dx=120)
        G.nhan(img, cam, (-0.8, 2.3, 0.0), "nơtron", u, 5.8, 9.0)

    a1 = G.clip(img, "quet", u, -0.5, 5.5, toc=0.85)
    a2 = G.anh(img, "ban_do_nuoc_PIA04907.jpg", u, 8.9, 12.0, cx=0.52, cy=0.6, crop=0.42, z=(0.93, 1.05))
    a3 = G.anh(img, "curiosity_tu_chup.jpg", u, 11.7, D + 0.5, cx=0.55, cy=0.55, crop=0.75, z=(0.95, 1.06),
               pan=(0, 40))
    G.toi_duoi(img, max(a1, a2, a3))
    G.nguon(img, V_NASA, a1)
    G.nguon(img, "Ảnh: NASA/JPL/Los Alamos National Laboratory", a2)
    G.nguon(img, "Ảnh: NASA/JPL-Caltech/MSSS", a3)
    # sóng chuyển tiếp: vòng sáng đi lên từ xe tự hành
    if a3 > 0.05:
        for k in range(3):
            ph = (u * 0.8 + k / 3) % 1.0
            r = 60 + 380 * ph
            img.put(1, 560, 760 - 520 * ph, r, r * 0.35, (0.55, 0.85, 1.0), 0.55 * (1 - ph) * a3, z=5)
    G.phu_de_khung(img, u, PD2)
