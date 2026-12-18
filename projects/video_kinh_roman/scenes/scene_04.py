from .helpers_a import (
    G,
    PD4,
    Rz,
    S,
    bong_den,
    cam_path,
    formula_card,
    lk,
    np,
    out_cubic,
    pop_in,
    seg,
    smooth,
)


def khung4(img, add, u, D):
    t1, t2, t3, t4, t5, t6 = (PD4[i][1] for i in (1, 2, 3, 4, 5, 6))
    if u < t3 - 0.1:                                # cắt gọn trước khi bóng đèn hiện
        a = 1 - smooth(seg(u, t3 - 0.4, t3 - 0.1))
        A, B = np.array([-0.75, 0.2, -4.0]), np.array([1.5, 0.4, -8.0])     # gần và yếu / xa và sáng
        cam = cam_path(u, [(0.0, lk((0, 0, 0.0), (0.0, 0.3, -6.0), 46, -170)), (t1 - 0.2, lk((0, 0.05, 0.2), (0, 0.3, -6.0), 46, -170)),
                           (t2 + 0.2, lk((-9.0, 24.0, 9.0), (0.3, 0.0, -3.6), 46, -190)),
                           (t3 + 0.3, lk((-10.5, 23.5, 8.0), (0.3, 0.0, -3.6), 46, -190))])
        m, s3 = G.scene(cam, 60, 200)
        m.draw(G.stars_mesh(), color=(1, 1, 1), glow=1.0, alpha=0.5 * a)
        G.ngoi_sao(m, s3, add, A, 0.14 if u < t1 else 0.14 + 0.10 * smooth(seg(u, t1, t2)), G.C_XANH, 0.6 * a, 0.8)
        G.ngoi_sao(m, s3, add, B, 0.28 + 0.20 * smooth(seg(u, t1, t2)), G.C_XANH, (0.6 + 0.4 * smooth(seg(u, t1, t2))) * a, 1.0)
        k = smooth(seg(u, t1, t1 + 1.2)) * a
        for p in (A, B):
            s3.strip([np.zeros(3), p], G.C_DO, px=4, a=0.75 * k)
        G.flush(img, m, s3)
        if k > 0:
            s3.glow(add, (0, 0, 0), 0.9, (0.2 * k, 0.5 * k, 0.9 * k))
            G.nhan(img, cam, (0, 0, 0), "Ta ở đây", u, t1 + 0.9, t3, dx=190, dy=0, size=38)
        G.nhan(img, cam, A, "Yếu, ở gần", u, t1 + 1.3, t3, dx=-210, dy=0, size=44)
        G.nhan(img, cam, B, "Sáng, ở xa", u, t2 + 0.2, t3, dx=-260, dy=0, size=44)
        G.chu(img, "Nhìn từ Trái Đất: [giống hệt nhau]", u, 0.5, t1 + 0.1, y=390, size=70)
        G.chu(img, "Mờ vì [yếu] hay vì [xa]?", u, t1 + 0.4, t3, y=350, size=64)
    if u > t3 - 0.1:
        a = smooth(seg(u, t3 - 0.1, t3 + 0.4))
        cam = cam_path(u, [(t3 - 0.1, lk((-1.0, 1.0, 5.6), (0.0, 0.0, 0.0), 40, -190)), (t4 + 0.1, lk((-3.6, 2.8, 10.4), (2.0, 0.0, 0.0), 42, -170)),
                           (t5 + 0.5, lk((-5.6, 3.2, 10.8), (2.3, 0.0, 0.0), 44, -150)), (D, lk((-4.8, 3.4, 11.6), (2.3, 0.0, 0.0), 44, -150))])
        m, s3 = G.scene(cam, 60, 200)
        m.draw(G.stars_mesh(), color=(1, 1, 1), glow=1.0, alpha=0.35 * a)
        kinh, dui = bong_den()
        X = Rz(0.0) @ S(0.8)
        m.draw(dui, xform=X, color=(0.7, 0.7, 0.74), metal=0.7)
        ks = smooth(seg(u, t6 + 0.3, t6 + 1.4))               # cuối khung: bóng đèn thành ngôi sao
        m.draw(kinh, xform=X, color=(1.2, 1.0, 0.62), glow=0.95, alpha=0.95 * a * (1 - 0.6 * ks))
        # lưới ô sáng: 1 ô ở khoảng cách d, 4 ô ở khoảng cách 2d; tổng ánh sáng như nhau
        d, h = 2.4, 0.55
        k1, k2 = out_cubic(seg(u, t3 + 0.7, t3 + 1.3)), out_cubic(seg(u, t4 + 0.2, t4 + 1.0))
        def o(x, y0, z0, c, sang, al):
            e = 0.02
            Q = [[(x, y0 + e, z0 + e), (x, y0 + c - e, z0 + e), (x, y0 + c - e, z0 + c - e), (x, y0 + e, z0 + c - e)]]
            s3.quads(np.array(Q), (1.0 * sang, 0.86 * sang, 0.45 * sang), a=al, two_sided=True, glow=1.0)
        if k1 > 0:
            o(d, -h, -h, 2 * h, 1.0, 0.80 * k1 * a)
        for i in range(4):
            kk = seg(k2 * 1.6, 0.15 * i, 0.15 * i + 1.0)
            if kk > 0:
                o(2 * d, -2 * h + 2 * h * (i % 2), -2 * h + 2 * h * (i // 2), 2 * h, 0.36, 0.85 * kk * a)
        for sy, sz in ((-1, -1), (-1, 1), (1, -1), (1, 1)):
            e1 = np.array([d, sy * h, sz * h])
            q = k1 + k2
            s3.strip([np.zeros(3), e1 * min(1.0, q) * (1 if q <= 1 else 1) * (1 + max(0.0, q - 1))], G.C_DO, px=3, a=0.6 * a)
        G.flush(img, m, s3)
        s3.glow(add, (0, 0.1, 0), 3.2 + 0.8 * ks, tuple(a * c for c in (0.50 + 0.2 * ks, 0.40 + 0.2 * ks, 0.20 + 0.25 * ks)))
        s3.glow(add, (0, 0.1, 0), 1.1 + 0.6 * ks, tuple(a * c for c in (0.5, 0.45, 0.35)))
        G.nhan(img, cam, (d, h, 0), "1 ô", u, t3 + 1.1, dy=-75, size=46)
        G.nhan(img, cam, (2 * d, 2 * h, 0), "Xa gấp đôi: 4 ô", u, t4 + 0.7, dy=-85, size=44)
        G.chu(img, "Xa gấp 2, sáng còn [1/4]", u, t5, t6, y=390, size=62)
        G.chu(img, "Cần biết sao [sáng thật] cỡ nào", u, t6 + 0.2, y=390, size=72)
        pop_in(img, formula_card("b = L / 4πd²", 54, "độ sáng nhìn thấy"), 540, 1500, u, t5 + 0.6)
    G.phu_de_khung(img, u, PD4)
