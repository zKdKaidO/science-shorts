"""Khung 1–4: tăng 182% · cứ 20 phút gấp đôi · vùng nhiệt nguy hiểm · vì sao đun lại vẫn ngộ độc.
khungN(img, add, u, D): u = giây hoạt hình gốc (3,5 tiếng/giây). Mốc hình bám mốc cụm phụ đề PDn[i][1]."""

import math

from core.engine import RECT
from core.khong_gian import cam_path
from am_thanh.am_thanh import impact_shake
import the_gioi as G
from the_gioi import T, S, Rx, Ry, Rz, seg, smooth, lk

N_CHO = "Ảnh minh hoạ: hàng thức ăn đường phố, Việt Nam\nDieglop, CC BY-SA 4.0, Wikimedia Commons"
N_HUE = "Ảnh minh hoạ: quầy thức ăn đường phố ở Huế\nChristophe95, CC BY-SA 4.0, Wikimedia Commons"
N_COM = "Ảnh minh hoạ: cơm tấm trong hộp xốp\nCamNhung87, CC BY-SA 4.0, Wikimedia Commons"
N_TC = "Ảnh minh hoạ: tụ cầu vàng dưới kính hiển vi điện tử\nCDC/Matthew J. Arduino, phạm vi công cộng, Wikimedia Commons"
N_DIA = "Video minh hoạ: khuẩn lạc B. cereus mọc trên đĩa thạch, quay tua nhanh\nokimotor, CC BY 3.0, Wikimedia Commons"


def t(ds, i):
    return ds[i][1]


def hien(u, t0, t1=None, f=0.4):
    return smooth(seg(u, t0, t0 + f)) * (1.0 if t1 is None else 1 - smooth(seg(u, t1 - f, t1)))


BAN = (0.30, 0.28, 0.26)


def ve_ban(m, a=1.0, y=0.0, mau=BAN):
    m.draw(G.box_mesh((14.0, 0.2, 9.0)), xform=T((0, y - 0.1, 0)), color=mau, alpha=a)


# =====================================================================  KHUNG 1
PD1 = G.cum(0.2, [
    "Mười tháng đầu năm nay,",
    "cả nước có [gần 4.000 người]",
    "bị [ngộ độc thực phẩm],",
    "tăng [182%] so với cùng kỳ,",
    "[14 người] đã chết.",
    "Phần lớn đến từ [bếp ăn tập thể]",
    "và [thức ăn đường phố].",
    "Một [hộp cơm] trông vẫn ngon lành,",
    "bên trong đang xảy ra [chuyện gì]?",
])


def khung1(img, add, u, D):
    b = [-0.4, t(PD1, 3), t(PD1, 5), t(PD1, 7), t(PD1, 8), D + 0.5]
    a0 = G.anh(img, "cho_thuc_an.jpg", u, b[0], b[1] + 0.3, cx=0.5, cy=0.45, z=(0.96, 1.08))
    a1 = G.anh(img, "tu_cau.jpg", u, b[1], b[2] + 0.3, cx=0.5, cy=0.5, z=(1.0, 1.12))
    a2 = G.anh(img, "quan_hue.jpg", u, b[2], b[3] + 0.3, cx=0.5, cy=0.5, z=(1.08, 0.96))
    a3 = G.anh(img, "com_hop.jpg", u, b[3], b[5], cx=0.5, cy=0.5, z=(0.96, 1.1))
    for tb in b[1:4]:
        k = 1 - seg(u, tb, tb + 0.18)
        if 0 < k < 1:
            img.put(RECT, 540, 960, 540, 960, (1, 1, 1), 0.18 * k)
    G.toi_duoi(img, 1.0)
    for a, n in [(a0, N_CHO), (a1, N_TC), (a2, N_HUE), (a3, N_COM)]:
        G.nguon(img, n, a)
    G.chu_tren(img, "10 tháng 2026", u, 0.2, t(PD1, 3), y=330, size=58, width=1040)
    v = 3956 * smooth(seg(u, t(PD1, 1), t(PD1, 1) + 1.4))
    G.dem_so(img, u, t(PD1, 1), round(v), 5, "", "người", 430, size=86, t1=t(PD1, 3))
    G.chu_tren(img, "ngộ độc thực phẩm", u, t(PD1, 2), t(PD1, 3), y=530, size=58, width=1040)
    G.chu_tren(img, "[tăng 182%]", u, t(PD1, 3), t(PD1, 5), y=380, size=120, width=1040)
    G.chu_tren(img, "[14 người] tử vong", u, t(PD1, 4), t(PD1, 5), y=520, size=66, width=1040)
    G.chu_tren(img, "bếp tập thể", u, t(PD1, 5), t(PD1, 7), y=360, size=76, width=1040)
    G.chu_tren(img, "[thức ăn đường phố]", u, t(PD1, 6), t(PD1, 7), y=460, size=72, width=1040)
    G.chu_tren(img, "trong hộp cơm", u, t(PD1, 7), None, y=360, size=80, width=1040)
    G.chu_tren(img, "[có gì]?", u, t(PD1, 8), None, y=470, size=96, width=1040)
    G.phu_de_khung(img, u, PD1)
    return impact_shake(u, t(PD1, 3), 5.0)


# =====================================================================  KHUNG 2
PD2 = G.cum(0.2, [
    "Trong điều kiện [ấm và ẩm],",
    "có những loài vi khuẩn",
    "cứ khoảng [20 phút]",
    "lại [phân đôi] một lần.",
    "Một con thành hai,",
    "hai thành bốn.",
    "Sau [2 giờ] là [64 con].",
    "Sau [6 giờ], đã hơn [200 nghìn con].",
    "Và đồ ăn trông, ngửi",
    "vẫn [hoàn toàn bình thường].",
])


def khung2(img, add, u, D):
    t2, t4, t6, t7, t8 = (t(PD2, i) for i in (2, 4, 6, 7, 8))
    # thế hệ: 0 tới t2, rồi 1 lần/ ~1,1 s tới 6 (64 con) ở t7, sau đó lên 8 (256 con hiện, số đếm thật chạy riêng)
    if u < t2:
        g = 0.0
    elif u < t7:
        g = 6.0 * seg(u, t2, t7 - 0.2)
    else:
        g = 6.0 + 2.0 * smooth(seg(u, t7, t7 + 1.6))
    ab = 1 - smooth(seg(u, t7 + 1.6, t7 + 2.1))
    if ab > 0.01:
        zoom = 0.75 * smooth(seg(u, t4, t7 + 1.5))
        cam = cam_path(u, [(0.0, lk((0.0, 2.4, 1.8), (0, 0, 0), 40)), (t4, lk((0.3, 3.0, 2.4), (0, 0, 0), 40)),
                           (t7, lk((0.4, 3.8 + 1.5 * zoom, 3.0), (0, 0, 0), 40)), (t8, lk((0.4, 5.6, 3.8), (0, 0, 0), 40))])
        m, s3 = G.scene(cam, 10, 50)
        m.draw(G.sphere_mesh(1.0, 48), xform=T((0, -0.25, 0)) @ S((9.0, 0.25, 6.5)), color=(0.95, 0.92, 0.84), alpha=ab)
        G.ve_vi_khuan(m, T((0, 0.06, 0)) @ S(0.4), g, a=ab)
        G.flush(img, m, s3)
        n = 2 ** int(g) if u < t7 + 0.2 else int(64 * 2 ** (12 * smooth(seg(u, t7, t7 + 1.6))))
        n = min(n, 262144)
        G.dem_so(img, u, t2, n, 7, "", "con", 1130, size=72, t1=t7 + 2.0)
        phut = 20 * g if u < t7 else 120 + 240 * smooth(seg(u, t7, t7 + 1.6))
        G.dong_ho(img, 880, 600, 110, 12 + phut / 60, a=hien(u, t2, t7 + 2.0), nhan="%d:%02d" % (phut // 60, phut % 60))
    aa = smooth(seg(u, t7 + 1.6, t7 + 2.1))
    if aa > 0.01:
        G.clip(img, "dia_thach", u, t7 + 1.6, D + 0.5, toc=6.0, zoom=(1.0, 1.06), a=aa)
        G.toi_duoi(img, aa)
        G.nguon(img, N_DIA, aa)
    G.chu_tren(img, "[20 phút] gấp đôi", u, t2, t6, y=360, size=96, width=1040)
    G.chu_tren(img, "2 giờ: [64 con]", u, t6, t7, y=360, size=96, width=1040)
    G.chu_tren(img, "6 giờ: [hơn 200.000]", u, t7, t8, y=360, size=86, width=1040)
    G.chu_tren(img, "[vẫn thơm, vẫn ngon]", u, t8, None, y=360, size=84, width=1040)
    G.phu_de_khung(img, u, PD2)


# =====================================================================  KHUNG 3
PD3 = G.cum(0.2, [
    "Vi khuẩn sinh sôi mạnh nhất",
    "trong khoảng [từ 5 đến 60 độ],",
    "đúng bằng [nhiệt độ phòng] ở nước ta.",
    "Tổ chức Y tế Thế giới khuyên",
    "không để đồ ăn đã nấu chín",
    "ở nhiệt độ phòng [quá 2 giờ].",
    "Dưới 5 độ, chúng [chậm lại].",
    "Trên 60 độ, chúng [không sinh sôi được].",
])


def khung3(img, add, u, D):
    t1, t2, t3, t5, t6, t7 = (t(PD3, i) for i in (1, 2, 3, 5, 6, 7))
    tc = 30.0
    if u > t6:
        tc = 30 + (2 - 30) * smooth(seg(u, t6, t6 + 0.8))
    if u > t7:
        tc = 2 + (75 - 2) * smooth(seg(u, t7, t7 + 0.9))
    cam = cam_path(u, [(0.0, lk((1.2, 2.6, 11.0), (0.7, 2.3, 0), 40)), (t3, lk((0.0, 2.5, 11.4), (0.7, 2.3, 0), 40)),
                       (t6, lk((1.0, 2.4, 11.0), (0.7, 2.2, 0), 40)), (D, lk((1.6, 2.6, 10.6), (0.7, 2.4, 0), 40))])
    m, s3 = G.scene(cam, 10, 50)
    G.ve_nhiet_ke(m, T((-0.5, 0.0, 0)), tc)
    # đĩa vi khuẩn bên cạnh: tốc độ nhân theo nhiệt độ
    ab = hien(u, 0.3, None)
    m.draw(G.cylinder_mesh(1.4, 0.12, 40), xform=T((1.9, 2.4, 0)) @ Rx(1.15) @ S((0.75, 1, 0.75)), color=(0.9, 0.88, 0.75), alpha=0.9 * ab)
    if tc < 5:
        g, mo = 3.0, 0.0
    elif tc > 60:
        g, mo = 4.0, smooth(seg(u, t7 + 0.6, t7 + 1.6)) * 0.85
    else:
        g, mo = min(4.0, 1.0 + 3.0 * seg(u, 0.4, t2 + 2.5)), 0.0
    G.ve_vi_khuan(m, T((1.9, 2.4, 0)) @ Rx(1.15) @ T((0, 0.07, 0)) @ S(0.4), g, a=ab, mo=mo)
    G.flush(img, m, s3)
    for tk, txt, dy in [(5, "5°C", 0), (60, "60°C", 0)]:
        G.nhan(img, cam, (-0.25, G.y_nhiet(tk), 0), txt, u, t1, None, dx=70, dy=dy, size=44)
    if t5 - 0.6 < u < t6 + 0.2:
        G.dong_ho(img, 840, 1170, 90, 2 * smooth(seg(u, t(PD3, 4), t5 + 0.8)), a=hien(u, t(PD3, 4), t6 + 0.2),
                  mau=(1.0, 0.7, 0.3))
    G.chu_tren(img, "vùng nguy hiểm: [5–60°C]", u, t1, t3, y=350, size=72, width=1040)
    G.chu_tren(img, "đồ chín để ngoài", u, t3, t6, y=350, size=72, width=1040)
    G.chu_tren(img, "[tối đa 2 giờ]", u, t(PD3, 4), t6, y=450, size=84, width=1040)
    G.chu_tren(img, "dưới 5°C: [chậm lại]", u, t6, t7, y=350, size=80, width=1040)
    G.chu_tren(img, "trên 60°C: [ngừng sinh sôi]", u, t7, None, y=350, size=68, width=1040)
    G.phu_de_khung(img, u, PD3)


# =====================================================================  KHUNG 4
PD4 = G.cum(0.2, [
    "Nhiều người nghĩ",
    "cứ [đun sôi lại] là an toàn.",
    "Nhưng vài loại vi khuẩn,",
    "như [tụ cầu vàng],",
    "hay vi khuẩn hay gặp trong [cơm để nguội lâu],",
    "tiết ra [độc tố chịu được nhiệt].",
    "Đun sôi có thể [giết vi khuẩn],",
    "nhưng độc tố chúng để lại [vẫn còn nguyên],",
    "và vẫn khiến bạn [ngộ độc].",
])


def khung4(img, add, u, D):
    t1, t3, t4, t5, t6, t7, t8 = (t(PD4, i) for i in (1, 3, 4, 5, 6, 7, 8))
    cam = cam_path(u, [(0.0, lk((0.0, 4.4, 5.6), (0, 0.9, 0), 40)), (t3, lk((1.4, 3.6, 4.8), (0, 1.0, 0), 40)),
                       (t6, lk((-1.0, 3.4, 4.2), (0, 1.1, 0), 40)), (D, lk((0.3, 3.0, 3.4), (0, 1.2, 0), 40))])
    m, s3 = G.scene(cam, 10, 50)
    ve_ban(m, y=-0.45)
    soi = smooth(seg(u, t6 - 0.5, t6 + 0.5))
    G.ve_noi(m, s3, add, T((0, -0.35, 0)), u, soi=max(soi, 0.25 * smooth(seg(u, 0.3, t1 + 0.4))), lua=1.0)
    chet = smooth(seg(u, t6 + 0.2, t6 + 1.8))
    G.ve_vi_khuan(m, T((0, 1.06, 0)) @ S(0.28), 4.0, a=hien(u, 0.3, None), mo=chet)
    dt = smooth(seg(u, t5, t5 + 0.8))
    G.ve_doc_to(m, s3, add, T((0, -0.35, 0)), u, n=16, a=dt, y0=0.9, y1=1.4)
    G.flush(img, m, s3)
    G.nhan(img, cam, (0.9, 1.3, 0.3), "[S. aureus]", u, t3, t4, dy=-90, size=40)
    G.nhan(img, cam, (-0.8, 1.3, 0.3), "[B. cereus]", u, t4, t5 + 0.6, dy=-90, size=40)
    G.nhan(img, cam, (0.5, 1.4, 0.5), "[độc tố]", u, t5 + 0.6, t6 + 0.2, dx=120, dy=-60, size=44)
    G.chu_tren(img, "đun sôi lại [là an toàn]?", u, t1, t3, y=350, size=74, width=1040)
    G.chu_tren(img, "[cơm nguội] để lâu", u, t4, t6, y=350, size=80, width=1040)
    G.chu_tren(img, "đun sôi: [vi khuẩn chết]", u, t6, t7, y=350, size=72, width=1040)
    G.chu_tren(img, "nhưng [độc tố vẫn còn]", u, t7, None, y=350, size=76, width=1040)
    G.phu_de_khung(img, u, PD4)
    return impact_shake(u, t7, 4.0)
