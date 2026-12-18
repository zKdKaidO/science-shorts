from .helpers_a import (
    G,
    PD2,
    bat_com,
    cam_path,
    lk,
    long_giat,
    math,
    seg,
    smooth,
    soi_vai,
    t,
)


def khung2(img, add, u, D):
    tb1, tb2, tb3 = t(PD2, 2), t(PD2, 5), t(PD2, 7)
    if G.dang(u, None, tb1):
        G.nen_doc(img, (0.08, 0.07, 0.06), (0.02, 0.02, 0.02))
        cam = cam_path(u, [(0, lk((0, 3.6, 5.6), (0, -0.1, 0), 36)), (tb1, lk((0.8, 2.8, 4.8), (0, -0.05, 0), 36))])
        m, s3 = G.scene(cam, 4, 20)
        bat_com(m, s3, add, u)
        s3.glow(add, (0, 0.3, 0), 1.6, (0.35, 0.32, 0.25))
        G.flush(img, m, s3)
        G.chu_tren(img, "[tinh bột]", u, t(PD2, 0), tb1, y=400, size=110)
        G.chu_tren(img, "như trong bát cơm", u, t(PD2, 1), tb1, y=510, size=60)
    if G.dang(u, tb1, tb2):
        G.nen_doc(img, (0.03, 0.04, 0.09), (0.01, 0.01, 0.03))
        cam = cam_path(u, [(tb1, lk((-2.4, 0.9, 5.4), (0.2, -0.1, 0), 40)), (tb2, lk((1.4, 0.5, 4.2), (0.4, -0.1, 0), 40))])
        m, s3 = G.scene(cam, 3, 14)
        ho = smooth(seg(u, t(PD2, 3), t(PD2, 3) + 1.2))
        soi_vai(m, s3, add, u, ho, thoi=seg(u, tb1 + 0.3, tb1 + 1.3))
        G.flush(img, m, s3)
        G.chu_tren(img, "sợi jean", u, tb1, t(PD2, 3), y=400, size=86)
        G.chu_tren(img, "hồ vải = [tinh bột]", u, t(PD2, 3), tb2, y=400, size=86)
        G.chu_tren(img, "cho cứng, khỏi đứt", u, t(PD2, 4), tb2, y=505, size=56)
    if G.dang(u, tb2, tb3):
        G.nen_doc(img, (0.05, 0.06, 0.08), (0.01, 0.01, 0.02))
        cam = cam_path(u, [(tb2, lk((0, 0, 6.4), (0, 0, 0), 40)), (tb3, lk((0.4, 0.3, 5.0), (0, 0, 0), 40))])
        m, s3 = G.scene(cam, 3, 20)
        long_giat(m, s3, add, u, 1.0, smooth(seg(u, t(PD2, 6), t(PD2, 6) + 1.0)))
        G.flush(img, m, s3)
        G.chu_tren(img, "lớp hồ [bị rửa trôi]", u, t(PD2, 6), tb3, y=400, size=86)
    if G.dang(u, tb3, None):                                   # dòng nước đục như cháo đổ ra kênh
        G.nen_doc(img, (0.10, 0.11, 0.10), (0.03, 0.03, 0.03))
        cam = cam_path(u, [(tb3, lk((0, 0.5, 6.0), (0, 0, 0), 42)), (D, lk((-0.8, 0.2, 4.4), (0.3, 0, 0), 42))])
        m, s3 = G.scene(cam, 3, 16)
        for i in range(240):
            ph = (u * 0.18 + G.hsh(i, 1)) % 1.0
            x = -5 + 10 * ph
            y = 3.2 * (G.hsh(i, 2) - 0.5) + 0.25 * math.sin(u + i)
            z = -3 * G.hsh(i, 3) + 1.0
            s3.sphere((x, y, z), 0.035 + 0.05 * G.hsh(i, 4), G.C_STARCH, a=0.75)
        G.flush(img, m, s3)
        G.chu_tren(img, "nước thải như", u, t(PD2, 8), None, y=360, size=70)
        G.chu_tren(img, "[cháo loãng]", u, t(PD2, 8) + 0.2, None, y=470, size=110)
    for tb in (tb1, tb2, tb3):
        G.toi(img, u, tb)
    G.phu_de_khung(img, u, PD2)
    return None
