from .helpers_b import (
    G,
    PD7,
    Rx,
    Ry,
    Rz,
    S,
    add_glow,
    cam_path,
    in_out_sine,
    khoanh,
    line,
    lk,
    math,
    out_back,
    out_cubic,
    seg,
    smooth,
)


def khung7(img, add, u, D):
    t3, t4, t5, t6 = (PD7[i][1] for i in (3, 4, 5, 6))
    if u < t3 + 0.35:
        a = 1 - smooth(seg(u, t3 - 0.1, t3 + 0.35))
        cam = cam_path(u, [(0, lk((7.6, 2.9, 11.4), (0, -0.3, 0), 40, -190)), (t3 + 0.3, lk((3.8, 5.6, 10.4), (0, -0.3, 0), 40, -190))])
        m, s3 = G.scene(cam)
        m.draw(G.stars_mesh(), color=(1, 1, 1), glow=1.0, alpha=a)
        G.ve_kinh(m, Ry(0.5 + 0.08 * u) @ Rz(-0.38) @ Rx(0.25) @ S(1.12))
        G.flush(img, m, s3)
        G.chu(img, "Kính thiên văn [Roman]", u, 0.3, t3, y=340, size=64)
        G.ghi_chu(img, "Mô hình đơn giản hoá", u, 0.3, t3, y=1560)
    a2 = G.win(u, t3 - 0.1, t5 + 0.3, 0.4)
    if a2 > 0:
        G.phong_sau(img, 0.10 + 0.05 * seg(u, t3, t5), a2)
        # 18 cảm biến của Roman (3 hàng × 6 cột) và ô nhìn Hubble bằng 1/100 diện tích
        cx, cy, rw, rh = 540, 720, 840, 420
        k = out_cubic(seg(u, t3 + 0.3, t3 + 1.1)) * a2
        for i in range(6):
            for j in range(3):
                q = smooth(seg(u, t3 + 0.3 + 0.05 * (i + j), t3 + 0.8 + 0.05 * (i + j))) * a2
                w, h = rw / 6 - 10, rh / 3 - 10
                x, y = cx - rw / 2 + rw / 6 * (i + 0.5), cy - rh / 2 + rh / 3 * (j + 0.5)
                img.quad((x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2),
                         (1.0, 0.82, 0.30), 0.20 * q)
                for p0, p1 in (((-1, -1), (1, -1)), ((1, -1), (1, 1)), ((1, 1), (-1, 1)), ((-1, 1), (-1, -1))):
                    line(img, (x + p0[0] * w / 2, y + p0[1] * h / 2), (x + p1[0] * w / 2, y + p1[1] * h / 2),
                         (1.0, 0.84, 0.35), 4, q)
        c = math.sqrt(rw * rh / 100)                            # cạnh ô Hubble
        kh = out_back(seg(u, t4 + 0.2, t4 + 0.7)) if u > t4 + 0.2 else 0.0
        if kh > 0:
            x, y, h = cx, 1040, c / 2 * kh
            img.quad((x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h), (0.35, 0.80, 1.0), 0.85 * a2)
            add_glow(add, x, y, 170 * kh, (0.12 * a2, 0.30 * a2, 0.42 * a2))
        G.toi_duoi(img, 0.9 * a2)
        G.nguon(img, G.NGUON_ROMAN, a2)
        G.ghi_chu(img, "Khung nhìn vẽ minh hoạ theo tỉ lệ diện tích 100 : 1", u, t3 + 0.3, t5 + 0.1)
        G.chu(img, "Roman", u, t3 + 0.5, t5 + 0.1, y=462, size=54)
        G.chu(img, "[Hubble]", u, t4 + 0.4, t5 + 0.1, y=1040, size=44, x=720)
        G.chu(img, "Rộng gấp [ít nhất 100 lần]", u, t4 + 0.5, t5 + 0.1, y=340, size=58)
    a3 = G.clip(img, "nhap_nhay", u, t5, t6 + 0.5, toc=3.2, zoom=(1.12, 1.0), f=0.35)
    if u > t6:
        G.phong_sau(img, 1.0 - 0.92 * in_out_sine(seg(u, t6, D + 0.8)), smooth(seg(u, t6, t6 + 0.5)))
    if u > t5:
        G.toi_duoi(img, max(a3, smooth(seg(u, t6, t6 + 0.4))))
        G.nguon(img, G.NGUON_ROMAN, max(a3, seg(u, t6, t6 + 0.4)))
        khoanh(img, 541, 950, 95, u, t5 + 0.3, t6)
        G.chu(img, "Sao nhấp nháy: [thước đo vũ trụ]", u, t6 + 0.2, y=390, size=76)
    G.phu_de_khung(img, u, PD7)
