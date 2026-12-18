from .helpers_a import (
    FE,
    G,
    PD4,
    RECT,
    bun,
    cam_path,
    formula_card,
    impact_shake,
    lk,
    math,
    pop_in,
    seg,
    smooth,
    t,
)


def khung4(img, add, u, D):
    tb1, tb2 = t(PD4, 4), t(PD4, 7)
    if G.dang(u, None, tb1):                                   # vi khuẩn xanh mờ đi, nhóm vàng lục trồi lên
        G.nen_doc(img, (0.04, 0.06, 0.06), (0.03, 0.02, 0.01))
        cam = cam_path(u, [(0, lk((0, -0.4, 7.2), (0, -0.3, 0), 42)), (tb1, lk((0.6, -0.7, 6.0), (0, 0.0, 0), 44))])
        m, s3 = G.scene(cam, 3, 14)
        bun(m)
        mo = 1 - smooth(seg(u, 0.2, t(PD4, 1)))
        for i in range(6):
            G.vi_khuan(m, (2.4 * (G.hsh(i, 1) - 0.5) * 1.5, 0.8 + 0.8 * G.hsh(i, 2), -0.6 * G.hsh(i, 3)), u, i,
                       a=0.15 + 0.85 * mo, k=0.5, goc=i)
        len_ = smooth(seg(u, t(PD4, 0) + 0.5, t(PD4, 2)))
        for i in range(9):
            p = (3.2 * (G.hsh(i, 4) - 0.5) * 1.4, -1.3 + 1.0 * len_ * (0.5 + 0.5 * G.hsh(i, 5)), -0.8 * G.hsh(i, 6))
            G.vi_khuan(m, p, u, i + 7, mau=G.C_SRB, a=len_, k=0.5, goc=i * 1.3)
        for i in range(26):                                    # khí trứng thối bay lên
            if u < t(PD4, 3):
                break
            ph = ((u - t(PD4, 3)) * 0.35 + G.hsh(i, 7)) % 1.0
            p = (3.4 * (G.hsh(i, 8) - 0.5) * 1.4, -1.1 + 3.4 * ph, -0.8 * G.hsh(i, 9))
            G.phan_tu(s3, p, "H2S", a=min(1, (u - t(PD4, 3)) * 2) * (1 - ph * 0.5), r=0.06, rot=u + i)
        G.flush(img, m, s3)
        G.chu_tren(img, "hết ô-xi", u, 0.2, t(PD4, 2), y=400, size=90)
        G.chu_tren(img, "vi khuẩn [khử sun-phát]", u, t(PD4, 2), t(PD4, 3), y=400, size=80)
        G.chu_tren(img, "khí [trứng thối]", u, t(PD4, 3), tb1, y=400, size=92)
    if G.dang(u, tb1, tb2):                                    # gặp sắt → hạt đen rơi, nước tối dần
        G.nen_doc(img, (0.04, 0.05, 0.05), (0.02, 0.015, 0.01))
        cam = cam_path(u, [(tb1, lk((0, 0.4, 5.2), (0, 0.4, 0), 40)), (tb2, lk((-0.5, 0.1, 4.4), (0, 0.2, 0), 40))])
        m, s3 = G.scene(cam, 3, 14)
        bun(m)
        k = smooth(seg(u, tb1 + 0.3, t(PD4, 5) + 0.6))
        for i, p in enumerate(FE):
            ph = seg(u, tb1 + 0.25 * i * 0.4, tb1 + 0.25 * i * 0.4 + 1.2)
            if ph < 1:
                G.phan_tu(s3, p, "Fe", r=0.075, a=1.0)
                s3.glow(add, p, 0.25, (0.5, 0.2, 0.05))
                h = (p[0] + 0.4 * math.cos(i), p[1] - 1.4 * (1 - ph), p[2])
                G.phan_tu(s3, h, "H2S", r=0.06, rot=u + i)
            fall = (u - (tb1 + 0.1 * i + 1.2))
            if fall > 0:
                q = (p[0], max(-1.3, p[1] - 0.45 * fall * fall - 0.3 * fall), p[2])
                G.phan_tu(s3, q, "FeS", r=0.07, rot=i)
        for i in range(80):                                    # FeS đã lắng phủ đáy
            if G.hsh(i, 20) < k:
                s3.sphere((7 * (G.hsh(i, 21) - 0.5), -1.36, -2.5 * G.hsh(i, 22) + 0.5), 0.07, G.C_FES, a=0.95)
        G.flush(img, m, s3)
        img.put(RECT, 540, 960, 544, 964, (0.0, 0.0, 0.0), 0.55 * smooth(seg(u, t(PD4, 5), tb2)))
        G.chu_tren(img, "sắt + khí trứng thối", u, tb1, tb2, y=360, size=70)
        G.chu_tren(img, "= [đen]", u, t(PD4, 5), tb2, y=470, size=110)
        pop_in(img, formula_card("Fe²⁺ + H₂S → FeS + 2H⁺", 50), 540, 1120, u, t(PD4, 5) + 0.3, tb2)
        G.chu_tren(img, "không hẳn vì [thuốc nhuộm]", u, t(PD4, 6), tb2, y=620, size=58, width=1000)
    if G.dang(u, tb2, None):                                   # nồng độ tăng, mùi tắt phụt, độc vẫn tăng
        G.nen_doc(img, (0.05, 0.06, 0.03), (0.01, 0.01, 0.0))
        from core.ve_tay import BangVe
        b = BangVe(img, add, u, D)
        v = 0.15 + 0.8 * smooth(seg(u, tb2, D - 0.3))
        G.thanh_do(img, 760, 1130, 560, v, [(0.62, "100 ppm")], mau=G.C_SRB, a=smooth(seg(u, tb2, tb2 + 0.4)))
        mui = b.ve_svg("wind", 330, 820, co=260, mau=(216, 240, 60), t0=tb2 + 0.1, dur=0.9, do_day=1.4)
        if v >= 0.62:                                          # mũi tê liệt: biểu tượng mùi tắt
            img.put(RECT, 330, 820, 170, 170, G.mix((0.05, 0.06, 0.03), (0.01, 0.01, 0.0), 0.5),
                    0.8 * smooth(seg(u, t(PD4, 8), t(PD4, 8) + 0.5)))
            b.ve_hinh("duong", (200, 950), (460, 690), mau=(255, 70, 60), t0=t(PD4, 9), dur=0.35, do_day=9)
        b.xong()
        G.chu_tren(img, "quá đậm đặc: [mũi tê liệt]", u, t(PD4, 8), t(PD4, 10), y=400, size=62, width=1000)
        G.chu_tren(img, "hết mùi", u, t(PD4, 10), None, y=340, size=76)
        G.chu_tren(img, "[không phải] hết độc", u, t(PD4, 10) + 0.2, None, y=450, size=72, width=1000)
    for tb in (tb1, tb2):
        G.toi(img, u, tb)
    G.phu_de_khung(img, u, PD4)
    return impact_shake(u, t(PD4, 10), 4.0)
