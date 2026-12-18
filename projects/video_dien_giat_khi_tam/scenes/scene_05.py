from .helpers_b import (
    CAM_RONG,
    G,
    PD5,
    cam_nha_tam,
    hien,
    impact_shake,
    seg,
    smooth,
    t,
)


def khung5(img, add, u, D):
    t1, t3, t4, t7, t8, t9 = (t(PD5, i) for i in (1, 3, 4, 7, 8, 9))
    cam = cam_nha_tam(u, [(0.0, (-0.6, 1.6, 2.4), (1.3, 1.2, -1.4)), (t3, (-1.8, 2.0, 3.4), (0.7, 1.0, -1.0)),
                          (t7, CAM_RONG[0], CAM_RONG[1]), (D, (-2.2, 2.0, 3.0), (0.4, 1.0, -0.8))])
    m, s3 = G.scene(cam, 10, 40)
    dut = 1.0 if u > t9 else 0.0
    G.ve_nha_tam(m, s3, add, u, pe=hien(u, 0.2, t7 + 0.2) + (smooth(seg(u, t9 - 0.3, t9)) if u > t8 else 0.0),
                 pe_dut=dut, run=smooth(seg(u, t9 + 0.3, t9 + 0.8)))
    ro = smooth(seg(u, t3, t3 + 0.6))
    if u < t7 or u > t9:
        qua_pe = ro if u < t7 else 0.0
        qua_nguoi = ro * 0.15 if u < t7 else smooth(seg(u, t9, t9 + 0.5))
        G.cham_chay(s3, add, [G.HEATER] + G.DAY_PE, u, n=int(18 * qua_pe), toc=0.55, a=1.0)
        G.cham_chay(s3, add, G.DUONG_NGUOI, u, n=max(1, int(24 * qua_nguoi)), toc=0.45, a=1.0)
    G.flush(img, m, s3)
    G.nhan(img, cam, (1.5, 1.0, -1.57), "[dây tiếp địa]", u, t1 - 0.6, t4, dx=-60, dy=0, size=44)
    if u > t9:
        x, y, z = cam.p((1.5, 1.15, -1.57))
        if z > 0:
            G.dau_x(img, x, y, 40, a=hien(u, t9, None, 0.25))
    G.chu_tren(img, "[dây tiếp địa]", u, 0.2, t3, y=380, size=96, width=1040)
    G.chu_tren(img, "dòng rò [xuống đất]", u, t3, t7, y=380, size=84, width=1040)
    G.chu_tren(img, "nhiều nhà [không có]", u, t7, t9, y=380, size=84, width=1040)
    G.chu_tren(img, "dây đứt: [qua người]", u, t9, None, y=380, size=84, width=1040)
    G.phu_de_khung(img, u, PD5)
    return impact_shake(u, t9 + 0.3, 4.0)
