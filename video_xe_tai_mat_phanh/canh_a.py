"""Khung 1–4: lao xuống đèo · núi năng lượng phải đổ vào đâu · phanh "mỏi" vì nóng · để động cơ phanh giúp.
khungN(img, add, u, D): u = giây hoạt hình gốc (3,5 tiếng/giây). Mốc hình bám mốc cụm phụ đề PDn[i][1]."""

import math

import numpy as np

from core.engine import RECT, line
from core.khong_gian import cam_path
from am_thanh.am_thanh import impact_shake
import the_gioi as G
from the_gioi import T, S, Rx, Ry, Rz, seg, smooth, lk
from thu_vien_3d.hinh_hoc import arrow3d

N_FLY = "Ảnh minh hoạ: đèo Mã Pí Lèng, Hà Giang\nCat Studio, CC BY 3.0, Wikimedia Commons"
N_MPL = "Ảnh minh hoạ: đèo Mã Pí Lèng, Hà Giang\nKhánh Hmoong, CC BY 2.0, Wikimedia Commons"
N_HV = "Ảnh minh hoạ: đèo Hải Vân\nVyacheslav Argenberg, CC BY 4.0, Wikimedia Commons"


def t(ds, i):
    return ds[i][1]


def hien(u, t0, t1=None, f=0.4):
    return smooth(seg(u, t0, t0 + f)) * (1.0 if t1 is None else 1 - smooth(seg(u, t1 - f, t1)))


def cam_theo_xe(s, xa=1.0, cao=1.0, ben=1.0):
    """Máy quay bám theo xe tải ở vị trí s trên đường đèo."""
    p = G.duong(s)
    d = G.huong(s)
    n = np.array([-d[2], 0, d[0]])
    eye = p - d * 4.5 * xa + n * 3.2 * ben + np.array([0, 2.6 * cao, 0])
    return lk(tuple(eye), tuple(p + d * 1.5 + np.array([0, 0.4, 0])), 40)


# =====================================================================  KHUNG 1
PD1 = G.cum(0.2, [
    "Đầu [tháng 11],",
    "một xe khách [nghi mất phanh]",
    "khi đổ đèo ở [Lào Cai],",
    "lao vào [ô tô con] phía trước.",
    "Đầu [tháng 2],",
    "một xe tải [nghi mất phanh]",
    "trên đèo [Đá Trắng] ở Phú Thọ,",
    "rồi [đâm vào vách núi].",
    "Nếu phanh [vẫn còn đó],",
    "vì sao chúng lại có thể [không ăn]?",
])


def khung1(img, add, u, D):
    b = [-0.4, t(PD1, 2), t(PD1, 4), t(PD1, 8), D + 0.5]
    a0 = G.anh(img, "flycam_ma_pi_leng.png", u, b[0], b[1] + 0.3, cx=0.42, cy=0.5, z=(1.0, 1.1))
    a1 = G.anh(img, "ma_pi_leng.jpg", u, b[1], b[2] + 0.3, cx=0.55, cy=0.5, z=(0.96, 1.08), pan=(-60, 0))
    a2 = G.anh(img, "hai_van_duong.jpg", u, b[2], b[3] + 0.3, cx=0.55, cy=0.5, z=(1.08, 0.96))
    a3 = G.anh(img, "hai_van_suong.jpg", u, b[3], b[4], cx=0.5, cy=0.5, z=(0.95, 1.07))
    for tb in b[1:4]:
        k = 1 - seg(u, tb, tb + 0.18)
        if 0 < k < 1:
            img.put(RECT, 540, 960, 540, 960, (1, 1, 1), 0.18 * k)
    G.toi_duoi(img, 1.0)
    for a, n in [(a0, N_FLY), (a1, N_MPL), (a2, N_HV), (a3, N_HV)]:
        G.nguon(img, n, a)
    G.chu_tren(img, "1/11, Lào Cai:", u, t(PD1, 0), t(PD1, 4), y=360, size=70)
    G.chu_tren(img, "xe khách [nghi mất phanh]", u, t(PD1, 1), t(PD1, 4), y=460, size=66, width=1040)
    G.chu_tren(img, "1/2, đèo Đá Trắng:", u, t(PD1, 4), t(PD1, 8), y=360, size=70)
    G.chu_tren(img, "[đâm vào vách núi]", u, t(PD1, 7), t(PD1, 8), y=460, size=70, width=1040)
    G.chu_tren(img, "vì sao phanh [không ăn]?", u, t(PD1, 8), None, y=400, size=72, width=1040)
    G.phu_de_khung(img, u, PD1)
    return impact_shake(u, t(PD1, 7) + 0.3, 5.0)


# =====================================================================  KHUNG 2
PD2 = G.cum(0.2, [
    "Một xe tải [30 tấn]",
    "đổ xuống con đèo cao [300 mét]",
    "mang theo năng lượng",
    "đủ [đun sôi] hơn [200 lít nước].",
    "Muốn giữ tốc độ,",
    "toàn bộ năng lượng đó",
    "phải [biến thành nhiệt] ở đâu đó.",
    "Nếu chỉ [dồn vào phanh],",
    "các tang trống phanh",
    "có thể bị nung lên [hàng trăm độ].",
])


def khung2(img, add, u, D):
    t1, t3, t4, t6, t7 = t(PD2, 1), t(PD2, 3), t(PD2, 4), t(PD2, 6), t(PD2, 7)
    s = 0.03 + 0.55 * smooth(seg(u, 0.5, t7 + 0.5))
    hot = smooth(seg(u, t4, D))
    ad = 1 - smooth(seg(u, t7 - 0.2, t7 + 0.4))
    if ad > 0.01:
        cam = cam_path(u, [(0.0, lk((-22, 13, 18), (-6, 4, 0), 40)), (t3, lk((-19, 12, 17), (-3, 3.5, 0), 40)),
                           (t4 + 0.5, lk((-12, 10, 15), (-2, 3.5, 0), 40)), (t7, lk((-4, 7, 12), (2, 2.5, 0.5), 40))])
        m, s3 = G.scene(cam, 20, 120)
        G.ve_deo(m, s3, add, u, a=ad)
        X = G.dat_xe(s, k=0.6)
        G.ve_xe_tai(m, s3, add, X, u, a=ad, hot=hot * 0.8, spin=-u * 6)
        # năng lượng xanh chảy vào các bánh
        if u > t4:
            for i in range(24):
                ph = (u * 0.9 + G.hsh(i, 5)) % 1.0
                w = G.TRUCK_WHEELS[i % 6]
                p0 = G.apply(X, (0.2, 1.8, 0)) + np.array([0, 1.2, 0])
                p1 = G.apply(X, w)
                q = p0 * (1 - ph) + p1 * ph
                s3.sphere(tuple(q), 0.07, G.mix(G.C_E, G.C_HOT, ph), a=ad * hien(u, t4, None) * (1 - ph * 0.3))
        # thước độ cao
        a_th = ad * hien(u, t1, t4)
        if a_th > 0.01:
            s3.line((-G.DEO_L / 2 - 1.5, 6.5, -4.0), (-G.DEO_L / 2 - 1.5, 0.0, -4.0), (1.0, 0.85, 0.2), width=0.12, a=a_th)
            s3.line((-G.DEO_L / 2 - 1.5, 0.0, -4.0), (G.DEO_L / 2, 0.0, -4.0), (1.0, 0.85, 0.2), width=0.06, a=a_th * 0.6)
        G.flush(img, m, s3)
        if a_th > 0.01:
            G.nhan(img, cam, (-G.DEO_L / 2 - 1.5, 3.2, -4.0), "[300 m]", u, t1, t3, dx=-10, dy=0, size=56)
        G.nhan(img, cam, tuple(G.apply(X, (0, 2.6, 0))), "[30 tấn]", u, 0.3, t1 + 0.6, dy=-70, size=52)
        if t3 - 0.1 <= u < t4 + 0.4:
            v = 260 * smooth(seg(u, t3, t4 - 0.2))
            G.dem_so(img, u, t3, round(v / 10) * 10, 3, "≈", "lít nước sôi", 1110, size=72, t1=t4 + 0.4)
    at = 1 - ad
    if at > 0.01:
        cam = cam_path(u, [(t7 - 0.3, lk((0.9, 0.4, 7.2), (0, 0, 0), 40)), (D, lk((-0.7, 0.3, 6.4), (0, 0, 0), 40))])
        m, s3 = G.scene(cam, 10, 40)
        h = 0.45 + 0.55 * smooth(seg(u, t7, D - 0.5))
        G.ve_tang_trong(m, s3, add, T((0, 0, 0)), u, a=at, heat=h, spin=-u * 3)
        G.flush(img, m, s3)
        G.nhan(img, cam, (0.0, -1.05, 0.3), "tang trống", u, t(PD2, 8), None, dy=70, size=42)
    G.chu_tren(img, "30 tấn, đèo [300 m]", u, 0.2, t3, y=380, size=84, width=1040)
    G.chu_tren(img, "đủ đun sôi [khoảng 260 lít]", u, t3, t4 + 0.4, y=380, size=62, width=1040)
    G.chu_tren(img, "năng lượng [thành nhiệt]", u, t4 + 0.4, t7, y=380, size=64, width=1040)
    G.chu_tren(img, "tang trống [hàng trăm °C]", u, t7, None, y=380, size=66, width=1040)
    G.phu_de_khung(img, u, PD2)


# =====================================================================  KHUNG 3
PD3 = G.cum(0.2, [
    "Khi quá nóng,",
    "[tang trống] bằng gang [nở ra],",
    "rời xa [má phanh].",
    "Vật liệu má phanh cũng biến đổi,",
    "ma sát [giảm hẳn].",
    "Tài xế [đạp càng mạnh],",
    "xe [càng ít chậm lại].",
    "Người ta gọi đó là [phanh bị mỏi].",
    "Với xe phanh hơi,",
    "rà phanh liên tục",
    "còn làm [hao hụt hơi nén].",
])


def mui_ten(img, x0, y0, x1, y1, color, w=14, a=1.0):
    line(img, (x0, y0), (x1, y1), color, width=w, a=a)
    d = np.array([x1 - x0, y1 - y0], float)
    L = np.linalg.norm(d)
    if L < 1:
        return
    d /= L
    n = np.array([-d[1], d[0]])
    for sg in (-1, 1):
        q = np.array([x1, y1]) - d * 34 + n * 24 * sg
        line(img, (x1, y1), tuple(q), color, width=w, a=a)


def khung3(img, add, u, D):
    t1, t2, t3, t5, t7, t8 = t(PD3, 1), t(PD3, 2), t(PD3, 3), t(PD3, 5), t(PD3, 7), t(PD3, 8)
    cam = cam_path(u, [(0.0, lk((0.0, 0.2, 7.0), (0, 0, 0), 40)), (t2, lk((0.8, 1.0, 4.2), (0.35, 0.55, 0), 40)),
                       (t3 + 0.5, lk((0.8, 1.0, 4.2), (0.35, 0.55, 0), 40)), (t5, lk((0.0, 0.1, 7.2), (0, -0.3, 0), 40)),
                       (D, lk((-0.5, 0.2, 7.6), (0, -0.3, 0), 40))])
    m, s3 = G.scene(cam, 10, 40)
    no = smooth(seg(u, t1, t2 + 0.3))
    G.ve_tang_trong(m, s3, add, T((0, 0, 0)), u, heat=0.85 + 0.15 * math.sin(u * 2), no=no, spin=-u * 2.0)
    if t3 <= u:
        for i in range(10):              # khói mỏng bốc lên từ má phanh biến đổi
            ph = (u * 0.7 + G.hsh(i, 9)) % 1.0
            s3.sphere((0.5 * math.cos(i) * 0.8, 0.5 + 1.4 * ph, 0.35), 0.08 + 0.1 * ph, (0.6, 0.58, 0.55),
                      a=0.35 * (1 - ph) * hien(u, t3, t5 + 0.5))
    G.flush(img, m, s3)
    if t2 - 0.2 < u < t3 + 0.6:
        G.nhan(img, cam, (0.62, 0.62, 0.3), "[khe hở]", u, t2, t3 + 0.6, dx=170, dy=-60, size=48)
    if u >= t5 - 0.2:
        a = hien(u, t5 - 0.2, t8)
        luc = 1.0 - 0.75 * smooth(seg(u, t5, t7))
        dap = smooth(seg(u, t5, t7))
        G.gauge(img, 830, 770, 110, luc, "lực phanh", red_from=1.1, a=a)
        mui_ten(img, 140, 1120, 140 + 120 + 200 * dap, 1120, (1.0, 0.85, 0.2), a=a)
        G.chu_tren(img, "chân đạp", u, t5, t8, y=1190, size=38, width=400)
    if u >= t8 - 0.2:
        a = hien(u, t8 - 0.2, None)
        G.gauge(img, 830, 770, 110, 0.85 - 0.35 * smooth(seg(u, t(PD3, 9), D)), "áp suất hơi", red_from=1.1, a=a)
        for i in range(12):
            ph = (u * 1.6 + G.hsh(i, 11)) % 1.0
            img.put(RECT, 200 + 380 * ph, 1080 - 60 * ph * math.sin(i), 10 - 6 * ph, 10 - 6 * ph, (0.9, 0.95, 1.0),
                    0.6 * (1 - ph) * a)
    G.chu_tren(img, "tang trống [nở ra]", u, t1, t3, y=380, size=84, width=1040)
    G.chu_tren(img, "ma sát [giảm hẳn]", u, t3, t7, y=380, size=84, width=1040)
    G.chu_tren(img, "phanh [bị mỏi]", u, t7, t8, y=380, size=96, width=1040)
    G.chu_tren(img, "phanh hơi: [hụt hơi nén]", u, t8, None, y=380, size=76, width=1040)
    G.phu_de_khung(img, u, PD3)


# =====================================================================  KHUNG 4
PD4 = G.cum(0.2, [
    "Vì thế, tài xế được dạy",
    "về [số thấp] ngay từ [đỉnh đèo],",
    "để [động cơ ghìm xe lại],",
    "phanh chỉ là [phần hỗ trợ].",
    "Khi cần, đạp phanh [dứt khoát]",
    "cho xe chậm hẳn",
    "rồi [nhả ra] cho phanh nguội,",
    "[không rà phanh] suốt cả con dốc.",
    "Và đừng chờ xe [đã lao nhanh]",
    "mới cố [về số].",
])


def khung4(img, add, u, D):
    t1, t2, t4, t7, t8 = t(PD4, 1), t(PD4, 2), t(PD4, 4), t(PD4, 7), t(PD4, 8)
    ad = 1 - smooth(seg(u, t4 - 0.3, t4 + 0.3)) + smooth(seg(u, t8 - 0.3, t8 + 0.3))
    ad = min(1.0, ad)
    if ad > 0.01:
        s = 0.05 + 0.12 * seg(u, 0, t4) if u < t8 - 0.3 else 0.45 + 0.25 * smooth(seg(u, t8, D))
        cam = cam_theo_xe(s, xa=1.0, cao=1.0, ben=1.0)
        m, s3 = G.scene(cam, 20, 120)
        G.ve_deo(m, s3, add, u, a=ad)
        X = G.dat_xe(s, k=0.38)
        G.ve_xe_tai(m, s3, add, X, u, a=ad, hot=0.0 if u < t8 else 0.4 * seg(u, t8, D), spin=-u * 4)
        if t2 - 0.2 < u < t4:
            k = hien(u, t2, t4, 0.3)
            p0 = G.apply(X, (2.4, 1.2, 0))
            p1 = G.apply(X, (2.4 - 3.2 * (0.6 + 0.4 * k), 1.2, 0))
            m.draw(arrow3d(tuple(p0), tuple(p1), r_shaft=0.08, head_len=0.35, head_r=0.2), color=G.C_E, glow=0.8, alpha=ad * k)
        G.flush(img, m, s3)
        if t2 - 0.2 < u < t4:
            G.nhan(img, cam, tuple(G.apply(X, (1.0, 2.8, 0))), "[động cơ] ghìm xe", u, t2 + 0.2, t4, dy=-80, size=46)
    a_sp = 1 - ad
    if a_sp > 0.01:
        cam = lk((0, 0, 6.6), (0, 0, 0), 40)
        m, s3 = G.scene(cam, 10, 40)
        tt = max(0.0, u - t4)
        h_trai = 0.25 + 0.75 * smooth(seg(u, t4, t8))
        nhip = 0.5 + 0.5 * math.sin(tt * 3.2)
        h_phai = 0.25 + 0.25 * nhip
        G.ve_tang_trong(m, s3, add, T((-0.82, -0.1, 0)) @ S(0.5), u, a=a_sp, heat=h_trai, spin=-u * 3)
        G.ve_tang_trong(m, s3, add, T((0.82, -0.1, 0)) @ S(0.5), u, a=a_sp, heat=h_phai, ep=0.3 + 0.7 * nhip,
                        spin=-u * 3)
        G.flush(img, m, s3)
        G.chu_xy(img, "rà phanh suốt dốc", 280, 650, u, t4, t8, size=44, a=a_sp, width=440)
        G.chu_xy(img, "phanh [dứt khoát] rồi nhả", 800, 650, u, t4, t8, size=44, a=a_sp, width=440)
        if u > t7:
            G.dau_x(img, 280, 960, 60, a=a_sp * hien(u, t7, t8, 0.25))
    G.chu_tren(img, "về [số thấp] từ đỉnh đèo", u, 0.2, t4, y=380, size=74, width=1040)
    G.chu_tren(img, "phanh [dứt khoát] rồi nhả", u, t4, t7, y=380, size=64, width=1040)
    G.chu_tren(img, "[không rà phanh] suốt dốc", u, t7, t8, y=380, size=64, width=1040)
    G.chu_tren(img, "[về số sớm], đừng chờ", u, t8, None, y=380, size=78, width=1040)
    G.phu_de_khung(img, u, PD4)
