"""Khung 5–7: vì sao bữa ăn đông người dễ ngộ độc · lây chéo từ thớt và dao · năm chìa khoá của WHO."""

import math

from core.engine import RECT
from core.khong_gian import cam_path
from am_thanh.am_thanh import impact_shake
import the_gioi as G
from the_gioi import T, S, Rx, Ry, Rz, seg, smooth, lk
from canh_a import hien, t, ve_ban


# =====================================================================  KHUNG 5
PD5 = G.cum(0.2, [
    "Đó là lý do [bếp tập thể]",
    "và hàng quán đông khách",
    "dễ xảy ra ngộ độc.",
    "Để kịp giờ, đồ ăn được [nấu từ rất sớm],",
    "bày ra nhiệt độ phòng [hàng giờ liền],",
    "chia ra [hàng trăm phần].",
    "Chỉ [một nồi] bị nhiễm,",
    "[hàng trăm người] cùng bị ngộ độc một lúc.",
])

LUOI = [(c, r) for r in range(8) for c in range(12)]


def khung5(img, add, u, D):
    t3, t4, t5, t6, t7 = (t(PD5, i) for i in (3, 4, 5, 6, 7))
    chia = smooth(seg(u, t5, t5 + 1.4))
    cam = cam_path(u, [(0.0, lk((0.0, 3.6, 6.6), (0, 1.0, 0), 40)), (t3, lk((1.2, 3.2, 5.8), (0, 1.0, 0), 40)),
                       (t5, lk((0.0, 5.0, 8.0), (0, 0.6, -0.5), 40)), (t6, lk((0.0, 9.0, 11.0), (0, 0, -1.5), 40)),
                       (D, lk((0.6, 9.8, 12.0), (0, 0, -1.5), 40))])
    m, s3 = G.scene(cam, 12, 60)
    ve_ban(m, y=-0.02)
    an_noi = 1 - smooth(seg(u, t6 - 0.3, t6 + 0.4))
    vk = 1.0 + 3.0 * smooth(seg(u, t4, t5 + 0.3))
    G.ve_noi(m, s3, add, T((0, 0, 0)), u, a=an_noi, soi=1.0 - smooth(seg(u, t3 + 0.6, t3 + 1.2)),
             lua=1.0 - smooth(seg(u, t3 + 0.6, t3 + 1.0)))
    G.ve_vi_khuan(m, T((0, 1.4, 0)) @ S(0.22), vk, a=an_noi * hien(u, t4, None), k_max=16)
    for i, (c, r) in enumerate(LUOI):
        k = smooth(seg(chia, i / len(LUOI) * 0.6, i / len(LUOI) * 0.6 + 0.4))
        if k <= 0.01:
            continue
        x, z = -4.4 + 0.8 * c, -4.0 + 0.75 * r
        p = (x * k, 1.4 * (1 - k) + 0.25 * math.sin(math.pi * k) * 2, z * k)
        m.draw(G.box_mesh((0.6, 0.22, 0.5), bevel=0.04), xform=T(p), color=G.C_XOP, alpha=1.0)
        if u > t6:
            s3.sphere((p[0] + 0.1 * (G.hsh(i, 3) - 0.5), p[1] + 0.13, p[2]), 0.07, G.C_VK, a=hien(u, t6 + 0.02 * c, None, 0.3))
    G.flush(img, m, s3)
    if t3 - 0.2 < u < t6:
        gio = 5 + 6 * smooth(seg(u, t3 + 0.6, t5))
        G.dong_ho(img, 880, 560, 90, gio, a=hien(u, t3, t6), nhan="%d:00" % int(gio))
    G.chu_tren(img, "[bếp tập thể], hàng quán", u, 0.2, t3, y=350, size=70, width=1040)
    G.chu_tren(img, "nấu [từ rất sớm]", u, t3, t4, y=350, size=84, width=1040)
    G.chu_tren(img, "bày [hàng giờ liền]", u, t4, t5, y=350, size=84, width=1040)
    G.chu_tren(img, "chia [hàng trăm phần]", u, t5, t6, y=350, size=74, width=1040)
    G.chu_tren(img, "1 nồi nhiễm:", u, t6, None, y=330, size=76, width=1040)
    G.chu_tren(img, "[hàng trăm người]", u, t6 + 0.3, None, y=430, size=90, width=1040)
    G.phu_de_khung(img, u, PD5)
    return impact_shake(u, t6 + 0.4, 4.0)


# =====================================================================  KHUNG 6
PD6 = G.cum(0.2, [
    "Ở nhà, đường lây hay gặp nhất",
    "là [lây chéo]:",
    "cùng [một con dao], [một cái thớt]",
    "vừa thái [thịt sống],",
    "lại thái tiếp [đồ chín] ăn ngay.",
    "Vi khuẩn trên thịt sống,",
    "đáng lẽ [sẽ chết khi nấu],",
    "nay chuyển thẳng sang món",
    "[không cần nấu] nữa.",
])


def _cham_thot(s3, u, t0, n, a=1.0):
    """Chấm vi khuẩn bám trên mặt thớt (xuất hiện dần từ t0)."""
    for i in range(n):
        k = hien(u, t0 + 0.05 * i, None, 0.2)
        if k > 0.01:
            s3.sphere((-0.9 + 1.8 * G.hsh(i, 61), 0.19, -0.6 + 1.2 * G.hsh(i, 62)), 0.045, G.C_VK, a=a * k)


def khung6(img, add, u, D):
    t2, t3, t4, t5, t7, t8 = (t(PD6, i) for i in (2, 3, 4, 5, 7, 8))
    tach = smooth(seg(u, t8 + 0.6, t8 + 1.4))
    cam = cam_path(u, [(0.0, lk((0.0, 4.4, 4.4), (0, 0.2, 0), 40)), (t3, lk((1.2, 3.8, 3.8), (0, 0.2, 0), 40)),
                       (t5, lk((-0.8, 3.6, 3.6), (0, 0.2, 0), 40)), (t8 + 0.6, lk((0.0, 4.0, 4.4), (0, 0.2, 0), 40)),
                       (D, lk((0.0, 5.6, 6.0), (0, 0.2, 0), 40))])
    m, s3 = G.scene(cam, 10, 50)
    ve_ban(m, y=0.0)
    a1 = 1 - tach
    G.ve_thot(m, T((0, 0, 0)), a=a1)
    # thịt sống (tới t4) rồi gà luộc đã thái (từ t4)
    a_song = hien(u, -1, t4 + 0.2, 0.3)
    m.draw(G.box_mesh((1.3, 0.3, 0.8), bevel=0.08), xform=T((-0.6 - 2.5 * smooth(seg(u, t4 - 0.3, t4 + 0.2)), 0.31, 0)),
           color=G.C_SONG, alpha=a_song)
    for i in range(10):
        s3.sphere((-1.1 + 1.0 * G.hsh(i, 71) - 2.5 * smooth(seg(u, t4 - 0.3, t4 + 0.2)), 0.47, -0.3 + 0.6 * G.hsh(i, 72)),
                  0.045, G.C_VK, a=a_song * hien(u, 0.5, None))
    a_chin = hien(u, t4 - 0.1, None, 0.3) * a1
    for i in range(5):
        m.draw(G.box_mesh((0.22, 0.26, 0.7), bevel=0.05), xform=T((0.1 + 0.26 * i, 0.29, 0.05)) @ Ry(0.05 * i),
               color=G.C_CHIN, alpha=a_chin)
    # dao thái lên xuống
    if u < t4:
        xd = -0.6
    else:
        xd = -0.6 + 1.1 * smooth(seg(u, t4, t4 + 0.6))
    chat = abs(math.sin(u * 7.0)) * (1 if (t3 - 0.3 < u < t8 + 0.5) else 0)
    G.ve_dao(m, T((xd, 0.42 + 0.35 * chat, 0.0)) @ Ry(math.pi / 2), a=a1)
    _cham_thot(s3, u, t3 + 0.4, 12, a=a1)
    for i in range(6):                         # chấm trên lưỡi dao
        s3.sphere((xd + 0.05, 0.6 + 0.35 * chat + 0.25 * G.hsh(i, 75), -0.5 + G.hsh(i, 76)), 0.04, G.C_VK,
                  a=a1 * hien(u, t3 + 0.6, None))
    nhay = smooth(seg(u, t5, t5 + 1.2))         # chấm nhảy sang đồ chín
    for i in range(10):
        k = smooth(seg(nhay, i * 0.06, i * 0.06 + 0.4))
        p0 = (-0.9 + 1.8 * G.hsh(i, 61), 0.19, -0.6 + 1.2 * G.hsh(i, 62))
        p1 = (0.1 + 0.26 * (i % 5), 0.44, -0.25 + 0.6 * G.hsh(i, 77))
        if k > 0.01:
            p = tuple(p0[j] + (p1[j] - p0[j]) * k + (0.5 * math.sin(math.pi * k) if j == 1 else 0) for j in range(3))
            s3.sphere(p, 0.05, G.C_VK, a=a1 * a_chin)
    # cuối: hai thớt riêng
    if tach > 0.01:
        G.ve_thot(m, T((-1.0, 0, 0)) @ S((0.55, 1, 1)), a=tach, mau=(1.0, 0.35, 0.35))
        G.ve_thot(m, T((1.0, 0, 0)) @ S((0.55, 1, 1)), a=tach, mau=(0.35, 0.85, 0.45))
        m.draw(G.box_mesh((1.0, 0.3, 0.7), bevel=0.08), xform=T((-1.0, 0.31, 0)), color=G.C_SONG, alpha=tach)
        for i in range(4):
            m.draw(G.box_mesh((0.2, 0.26, 0.6), bevel=0.05), xform=T((0.65 + 0.24 * i, 0.29, 0)), color=G.C_CHIN, alpha=tach)
    G.flush(img, m, s3)
    G.nhan(img, cam, (-0.6, 0.5, 0.0), "[thịt sống]", u, t3, t4, dy=-110, size=44)
    G.nhan(img, cam, (0.6, 0.45, 0.0), "[đồ chín]", u, t4 + 0.2, t5 + 0.4, dy=-110, size=44)
    if t5 + 1.0 < u < t8 + 0.6:
        x, y, z = cam.p((0.6, 0.5, 0.0))
        if z > 0:
            G.dau_x(img, x, y - 120, 50, a=hien(u, t5 + 1.0, t8 + 0.6, 0.25))
    if tach > 0.01:
        G.nhan(img, cam, (-1.0, 0.5, 0), "sống", u, t8 + 1.0, None, dy=-100, size=44)
        G.nhan(img, cam, (1.0, 0.5, 0), "chín", u, t8 + 1.0, None, dy=-100, size=44)
        x, y, z = cam.p((0.0, 0.6, 0.0))
        G.dau_tich(img, x, y - 260, 50, a=hien(u, t8 + 1.3, None, 0.25))
    G.chu_tren(img, "[lây chéo]", u, 0.6, t2, y=350, size=110, width=1040)
    G.chu_tren(img, "dao thớt [dùng chung]", u, t2, t7, y=350, size=80, width=1040)
    G.chu_tren(img, "vi khuẩn [sang đồ chín]", u, t7, t8 + 0.8, y=350, size=76, width=1040)
    G.chu_tren(img, "sống, chín [tách riêng]", u, t8 + 0.8, None, y=350, size=78, width=1040)
    G.phu_de_khung(img, u, PD6)
    return impact_shake(u, t5 + 1.0, 3.0)


# =====================================================================  KHUNG 7
PD7 = G.cum(0.2, [
    "Tổ chức Y tế Thế giới",
    "tóm lại [năm chìa khoá]:",
    "[giữ sạch],",
    "[tách riêng] sống và chín,",
    "[nấu chín kỹ],",
    "giữ đồ ăn ở [nhiệt độ an toàn],",
    "và dùng [nước, nguyên liệu an toàn].",
    "Hâm lại thì đun cho [nóng đều tới sôi].",
    "Nếu [nhiều người] cùng nôn, đau bụng",
    "sau một bữa ăn,",
    "hãy đến [cơ sở y tế]",
    "và [báo cho y tế] địa phương.",
])

CHIA = ["[1] giữ sạch", "[2] tách sống, chín", "[3] nấu chín kỹ", "[4] nhiệt độ an toàn", "[5] nước, nguyên liệu sạch"]
MAU_CHIA = [(0.45, 0.85, 1.25), (0.35, 1.0, 0.5), (1.3, 0.45, 0.15), (1.25, 0.95, 0.3), (0.35, 0.65, 1.3)]


def chu_thap(img, x, y, r, a=1.0):
    if a > 0.01:
        img.put(RECT, x, y, r * 1.15, r * 1.15, (0.97, 0.97, 0.97), a * 0.95)
        img.put(RECT, x, y, r * 0.28, r * 0.85, (0.9, 0.12, 0.14), a)
        img.put(RECT, x, y, r * 0.85, r * 0.28, (0.9, 0.12, 0.14), a)


def khung7(img, add, u, D):
    tk = [t(PD7, i) for i in range(2, 7)]
    t7, t8, t10 = t(PD7, 7), t(PD7, 8), t(PD7, 10)
    ak = 1 - smooth(seg(u, t7 - 0.3, t7 + 0.2))
    if ak > 0.01:
        cam = lk((0.0, 0.0, 12.0), (0.0, 0.0, 0), 40)
        m, s3 = G.scene(cam, 12, 50)
        for i in range(5):
            k = smooth(seg(u, tk[i] - 0.2, tk[i] + 0.4))
            if k <= 0.01:
                continue
            y = 2.5 - 0.8 * i
            quay = 0.6 * math.sin(u * 1.2 + i) + (1 - k) * 3.0
            G.ve_chia_khoa(m, T((1.6 + 2.0 * (1 - k), y, 0)) @ Ry(quay) @ S(0.42), a=ak * k, color=MAU_CHIA[i],
                           glow=0.25 + 0.5 * hien(u, tk[i], tk[i] + 1.0, 0.2))
        G.flush(img, m, s3)
        for i in range(5):
            x, y, z = cam.p((0.0, 2.5 - 0.8 * i, 0))
            if u > tk[i] - 0.1:
                im = G.phu_de(CHIA[i], 52, width=820)
                al = ak * smooth(seg(u, tk[i] - 0.1, tk[i] + 0.3))
                G.blit(img, im, 420, y, al)
    ab = smooth(seg(u, t7 - 0.3, t7 + 0.2)) * (1 - smooth(seg(u, t8 - 0.2, t8 + 0.3)))
    if ab > 0.01:
        cam = cam_path(u, [(t7 - 0.3, lk((0.0, 3.8, 5.0), (0, 0.9, 0), 40)), (t8, lk((1.2, 3.2, 4.2), (0, 1.0, 0), 40))])
        m, s3 = G.scene(cam, 10, 50)
        ve_ban(m, y=-0.45)
        G.ve_noi(m, s3, add, T((0, -0.35, 0)), u, a=ab, soi=1.0, lua=1.0)
        G.flush(img, m, s3)
    ac = smooth(seg(u, t8 - 0.2, t8 + 0.3))
    if ac > 0.01:
        cam = cam_path(u, [(t8, lk((0.0, 0.5, 7.0), (0, 0.3, 0), 40)), (D, lk((0.6, 0.6, 6.0), (0, 0.3, 0), 40))])
        m, s3 = G.scene(cam, 10, 50)
        for j in range(5):                        # nhiều người (mô hình mượt, đơn giản), cùng một bữa
            x = -2.4 + 1.2 * j
            c = (0.55 + 0.1 * G.hsh(j, 81), 0.62, 0.72 + 0.1 * G.hsh(j, 82))
            m.draw(G.lathe(((0.0, 0.0), (0.3, 0.02), (0.32, 0.9), (0.36, 1.3), (0.2, 1.5), (0.0, 1.52)), 24),
                   xform=T((x, -1.6, -0.5 * (j % 2))), color=c, alpha=ac)
            m.draw(G.sphere_mesh(0.22, 20), xform=T((x, 0.15, -0.5 * (j % 2))), color=(0.88, 0.68, 0.55), alpha=ac)
            s3.sphere((x + 0.25, -0.75, 0.3 - 0.5 * (j % 2)), 0.09, (1.3, 0.3, 0.25), a=ac * hien(u, t8 + 0.2 * j, None, 0.3))
        G.flush(img, m, s3)
        chu_thap(img, 540, 640, 120, a=hien(u, t10, None, 0.35))
    G.chu_tren(img, "[5 chìa khoá] của WHO", u, 0.3, t7, y=300, size=72, width=1040)
    G.chu_tren(img, "hâm lại: [sôi đều]", u, t7, t8, y=350, size=86, width=1040)
    G.chu_tren(img, "nhiều người cùng bị:", u, t8, None, y=330, size=66, width=1040)
    G.chu_tren(img, "[đến cơ sở y tế]", u, t10, None, y=880, size=84, width=1040)
    G.phu_de_khung(img, u, PD7)
