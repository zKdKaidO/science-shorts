from .helpers_b import (
    BangVe,
    G,
    PD6,
    Rx,
    Rz,
    S,
    T,
    cam_path,
    chip,
    co2,
    impact_shake,
    lk,
    math,
    out_back,
    phu_de,
    phu_de_in,
    pop_in,
    seg,
    smooth,
    t,
)


def khung6(img, add, u, D):
    tb1, tb2, tb3 = t(PD6, 1), t(PD6, 6), t(PD6, 10)
    if G.dang(u, None, tb1):                                   # xưởng nhựa với đống nhựa cam
        G.nen_doc(img, (0.04, 0.04, 0.09), (0.01, 0.01, 0.02))
        cam = cam_path(u, [(0, lk((3.2, 2.0, 5.0), (0, 0.6, 0), 40)), (tb1, lk((2.0, 1.4, 3.8), (0, 0.5, 0), 40))])
        m, s3 = G.scene(cam, 5, 25)
        m.draw(G.box_mesh((10, 0.05, 6)), xform=T((0, -0.03, 0)), color=(0.12, 0.12, 0.14))
        G.xuong(m, s3, add, (0, 0, -1.2), u, den=0.0, nhua=True)
        for i in range(30):
            X = T((1.0 + 1.2 * (G.hsh(i, 1) - 0.5), 0.05 + 0.08 * (i % 5), 0.4 + 1.0 * (G.hsh(i, 2) - 0.5))) @ \
                G.R_axis((G.hsh(i, 3), 1, G.hsh(i, 4)), i)
            m.draw(G.manh_nhua(i % 8), xform=X @ S(0.6), color=G.mix(G.C_PLASTIC, (0.9, 0.9, 0.95), 0.4 * (i % 3 == 0)))
        G.flush(img, m, s3)
        G.chu_tren(img, "xưởng [nhựa]", u, 0.2, tb1, y=400, size=100)
    if G.dang(u, tb1, tb2):                                    # CO₂ đã no
        G.nen_doc(img, (0.05, 0.05, 0.11), (0.01, 0.01, 0.03))
        cam = cam_path(u, [(tb1, lk((0, 0.4, 5.0), (0, 0, 0), 38)), (tb2, lk((0.8, 0.6, 4.2), (0, 0, 0), 38))])
        m, s3 = G.scene(cam, 3, 15)
        hien = out_back(seg(u, t(PD6, 3) - 0.2, t(PD6, 3) + 0.4))
        if hien > 0.02:
            co2(s3, (0, -0.1, 0), u, a=min(1, hien), r=0.34 * hien, rot=0.15 * math.sin(u * 0.5))
        for i in range(8):                                     # chất "no" khác trôi lờ đờ
            p = (3.4 * (G.hsh(i, 1) - 0.5), 4.0 * (G.hsh(i, 2) - 0.5) + 0.2 * math.sin(u * 0.4 + i), -2 * G.hsh(i, 3) - 0.6)
            if abs(p[1]) > 0.8:
                G.phan_tu(s3, p, "CO2", r=0.08, rot=i + u * 0.2, a=0.6 * (1 - hien * 0.4))
        G.flush(img, m, s3)
        G.chu_tren(img, "chất [đã no]", u, tb1, t(PD6, 3), y=400, size=96)
        G.chu_tren(img, "chẳng buồn phản ứng", u, t(PD6, 2), t(PD6, 3), y=505, size=58)
        G.chu_tren(img, "CO₂: [đã no]", u, t(PD6, 3), tb2, y=400, size=100)
        b = BangVe(img, add, u, D, ten="lua")
        if u >= t(PD6, 5):
            b.ve_svg("flame", 540, 1060, co=170, mau=(255, 160, 60), t0=t(PD6, 5), dur=0.7, do_day=1.3)
            b.ve_hinh("duong", (440, 960), (640, 1160), mau=(255, 70, 60), t0=t(PD6, 5) + 0.7, dur=0.3, do_day=10)
        b.xong()
        if u >= t(PD6, 4) + 0.3:
            phu_de_in(img, phu_de("CO₂ vẫn làm Trái Đất nóng lên, và gây ngạt khi quá đậm đặc", 36, width=900,
                                   upper=False), 540, 1150, u, t(PD6, 4) + 0.3, tb2)
    if G.dang(u, tb2, tb3):                                    # CO còn đói lao vào hồng cầu
        G.nen_doc(img, (0.20, 0.06, 0.09), (0.04, 0.01, 0.02))
        cam = cam_path(u, [(tb2, lk((0, 0.6, 9.5), (0.4, 0, 0), 40)), (tb3, lk((0.8, 0.8, 8.0), (0.8, 0, 0), 40))])
        m, s3 = G.scene(cam, 3, 18)
        X = T((1.6, 0, -0.3)) @ Rx(1.2) @ Rz(0.2 * math.sin(u * 0.5)) @ S(1.3)
        m.draw(G.hong_cau(), xform=X, color=G.C_RBC, glow=0.12)
        lao = smooth(seg(u, t(PD6, 8) - 0.3, t(PD6, 8) + 0.5))
        px = -1.8 + 2.3 * lao
        co2(s3, (px, 0.1, 0.4), u, r=0.26, rot=0.0, tay=1.0)
        if lao >= 1:
            s3.glow(add, (0.75, 0.1, 0.4), 0.9 * (1 - seg(u, t(PD6, 8) + 0.5, t(PD6, 8) + 1.2)) + 0.3, (1.0, 0.4, 0.3))
        G.flush(img, m, s3)
        G.chu_tren(img, "CO: [còn đói]", u, tb2, tb3, y=400, size=100)
        G.chu_tren(img, "[bám chặt] vào máu", u, t(PD6, 8), tb3, y=505, size=64)
        if u >= t(PD6, 9):
            pop_in(img, chip("CỰC ĐỘC", 64, fg=(176, 22, 30), angle=-4), 540, 1130, u, t(PD6, 9), tb3)
    if G.dang(u, tb3, None):                                   # mạch PE trơ, phân tử khác va vào bật ra
        G.nen_doc(img, (0.04, 0.05, 0.10), (0.01, 0.01, 0.03))
        cam = cam_path(u, [(tb3, lk((0, 0.5, 5.6), (0, 0, 0), 40)), (D, lk((-0.6, 0.3, 4.6), (0, 0, 0), 40))])
        m, s3 = G.scene(cam, 3, 15)
        G.chuoi_pe(s3, (0, 0, 0), u, n=16, r=0.12)
        for i in range(5):                                     # O₂ bay tới rồi bật ra
            ph = ((u - tb3) * 0.6 + i / 5) % 1.0
            x0 = -1.6 + 0.8 * i
            y = 1.8 - 3.0 * ph if ph < 0.5 else 0.3 + 3.0 * (ph - 0.5)
            G.phan_tu(s3, (x0 + 0.4 * ph, y, 0.3), "O2", r=0.09, rot=u + i, a=min(1, (u - tb3) * 3))
        G.flush(img, m, s3)
        G.chu_tren(img, "nhựa: [gần như trơ]", u, tb3, t(PD6, 12), y=400, size=80, width=1000)
        G.chu_tren(img, "hiền [chưa chắc vô hại]", u, t(PD6, 12), None, y=400, size=68, width=1000)
    for tb in (tb1, tb2, tb3):
        G.toi(img, u, tb)
    G.phu_de_khung(img, u, PD6)
    return impact_shake(u, t(PD6, 8) + 0.5, 4.0)
