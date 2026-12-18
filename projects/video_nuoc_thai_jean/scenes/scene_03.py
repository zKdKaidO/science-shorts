from .helpers_a import (
    G,
    HAT3,
    PD3,
    T,
    cam_path,
    formula_card,
    lk,
    math,
    pop_in,
    seg,
    smooth,
    t,
)


def khung3(img, add, u, D):
    tb1, tb2 = t(PD3, 3), t(PD3, 7)
    if G.dang(u, None, tb1):                                   # vi khuẩn ăn hạt tinh bột, nhân đôi, hút ô-xi
        G.nen_doc(img, (0.04, 0.10, 0.11), (0.0, 0.02, 0.03))
        cam = cam_path(u, [(0, lk((0, 0.6, 7.6), (0, 0, 0), 40)), (tb1, lk((0.8, 0.4, 6.6), (0, 0, 0), 40))])
        m, s3 = G.scene(cam, 3, 15)
        an = smooth(seg(u, 0.4, tb1))
        for i, p in enumerate(HAT3):
            G.hat_tinh_bot(m, s3, add, p, r=0.16 * (1 - 0.8 * an * G.hsh(i, 9)), i=i)
        n = G.vi_khuan_nhan_doi(m, (0, 0, 0.3), u, t(PD3, 1) - 0.3, nhip=0.7, toi_da=8, k=0.55, r=1.6)
        o2_con = 1 - smooth(seg(u, t(PD3, 1), tb1))
        for i in range(22):
            if G.hsh(i, 6) > o2_con:
                continue
            p = (4 * (G.hsh(i, 1) - 0.5), 3.4 * (G.hsh(i, 2) - 0.5) + 0.2 * math.sin(u + i), -1.5 * G.hsh(i, 3))
            G.phan_tu(s3, p, "O2", r=0.07, rot=u * 0.5 + i)
        G.ca(m, (-1.9, 1.3, -1.2), u, huong=0.3, k=0.9)
        G.flush(img, m, s3)
        G.chu_tren(img, "vi khuẩn [ăn và thở]", u, t(PD3, 0), tb1, y=400, size=76, width=1000)
        pop_in(img, formula_card("tinh bột + O₂ → CO₂ + H₂O", 46, "vi khuẩn ăn và thở"), 540, 1110, u,
               t(PD3, 1) + 0.2, tb1)
        G.nhan(img, cam, (-1.9, 1.3, -1.2), "[ô-xi] của cá", u, t(PD3, 2), tb1, dy=-110)
    if G.dang(u, tb1, tb2):                                    # 1 lít không khí ↔ 1 lít nước
        G.nen_doc(img, (0.03, 0.05, 0.10), (0.01, 0.01, 0.03))
        cam = cam_path(u, [(tb1, lk((0, 1.8, 12.0), (0, 0, 0), 38)), (tb2, lk((0, 1.2, 11.0), (0, 0, 0), 38))])
        m, s3 = G.scene(cam, 4, 20)
        for sx, nuoc in ((-1.25, False), (1.25, True)):
            m.draw(G.box_mesh((1.9, 1.9, 1.9), bevel=0.03), xform=T((sx, 0, 0)), color=(0.3, 0.55, 0.75) if nuoc else (0.8, 0.85, 0.95),
                   alpha=0.22 if nuoc else 0.10)
            n = 1 if nuoc else 30
            hien = smooth(seg(u, t(PD3, 4) + (0.6 if nuoc else 0), t(PD3, 5) + 0.4))
            for i in range(n):
                q = (sx + 1.5 * (G.hsh(i, 1) - 0.5) + 0.08 * math.sin(u + i), 1.5 * (G.hsh(i, 2) - 0.5),
                     1.5 * (G.hsh(i, 3) - 0.5))
                if nuoc:
                    q = (sx, 0.1 * math.sin(u), 0)
                G.phan_tu(s3, q, "O2", a=hien, r=0.075, rot=u * 0.6 + i)
        G.flush(img, m, s3)
        G.nhan(img, cam, (-1.25, -1.1, 0), "1 lít [không khí]", u, t(PD3, 4), tb2, dy=90)
        G.nhan(img, cam, (1.25, -1.1, 0), "1 lít [nước]", u, t(PD3, 4), tb2, dy=90)
        G.chu_tren(img, "nước [rất nghèo ô-xi]", u, tb1, t(PD3, 5), y=400, size=72, width=1000)
        G.chu_tren(img, "ô-xi trong nước", u, t(PD3, 5), tb2, y=350, size=64)
        G.chu_tren(img, "chỉ khoảng [1/30] không khí", u, t(PD3, 5) + 0.2, tb2, y=450, size=60, width=1000)
    if G.dang(u, tb2, None):                                   # cá ngoi đớp khí rồi chìm; ô-xi tụt dưới 2
        k_toi = smooth(seg(u, t(PD3, 8), D))
        G.nen_doc(img, G.mix((0.05, 0.12, 0.14), (0.02, 0.03, 0.03), k_toi), (0.0, 0.01, 0.01))
        cam = cam_path(u, [(tb2, lk((0, 0.2, 7.0), (0, 0.3, 0), 40)), (D, lk((0.3, -0.1, 8.0), (0, -0.3, 0), 40))])
        m, s3 = G.scene(cam, 3, 14)
        m.draw(G.box_mesh((12, 0.02, 6)), xform=T((0, 1.75, -1)), color=(0.35, 0.5, 0.55), alpha=0.45, metal=0.5)
        chim = smooth(seg(u, t(PD3, 9) - 0.2, D))
        y = 1.35 - 2.6 * chim
        G.ca(m, (-0.2, y, 0), u, huong=-0.15, nghieng=0.9 - 1.3 * chim, k=1.0, boi=1 - chim * 0.8)
        if chim < 0.3 and math.sin(u * 4) > 0.6:                 # đớp khí
            s3.sphere((0.55, 1.7, 0.05), 0.05, (0.8, 0.9, 1.0), a=0.7)
        G.flush(img, m, s3)
        v = 0.8 - 0.65 * smooth(seg(u, tb2, t(PD3, 9)))
        G.thanh_do(img, 930, 1080, 560, v, [(0.2, "2 mg/L")], a=smooth(seg(u, tb2, tb2 + 0.4)))
        G.chu_tren(img, "[không trúng độc]", u, t(PD3, 8), t(PD3, 9), y=400, size=80, width=1000)
        G.chu_tren(img, "cá [chết ngạt]", u, t(PD3, 9), None, y=400, size=104)
        G.nhan(img, cam, (0.6, 1.4, 0), "ô-xi tụt dưới [2 mg/L]", u, tb2 + 0.6, t(PD3, 8), dy=-160, size=40)
    for tb in (tb1, tb2):
        G.toi(img, u, tb)
    G.phu_de_khung(img, u, PD3)
    return None
