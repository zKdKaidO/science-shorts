"""Khung 5–9: thời tiết · thói quen · người bán tiết kiệm · bên trong máy báo gas · lắp ở đâu, giá bao nhiêu.
Mốc hình bám theo mốc cụm phụ đề (PDn[i][1])."""

import math

import numpy as np

from core.engine import RECT, circle, line
from core.hoat_hinh import out_back, out_cubic
from core.khong_gian import cam_path
from core.the_chu import phu_de, phu_de_in
from am_thanh.am_thanh import impact_shake
from thu_vien_3d.hinh_hoc import box_mesh, cylinder_mesh, helix_tube, sphere_mesh, tube_along
import the_gioi as G
from the_gioi import T, S, Rx, Ry, Rz, seg, smooth, lk

N_DAI_LOAN = "Ảnh minh hoạ: giao gas ở Lộc Cảng, Đài Loan\nmisco, CC0, Wikimedia Commons"
N_HAN_QUOC = "Ảnh minh hoạ: bình gas ở Hàn Quốc\nMykim5902, CC BY-SA 4.0, Wikimedia Commons"


def t(ds, i):
    return ds[i][1]


def cam_dich(u, t0, a, b, dur=0.9):
    """Chuyển máy mượt từ a sang b quanh mốc t0."""
    from core.khong_gian import cam_mix
    return cam_mix(a, b, smooth(seg(u, t0 - dur / 2, t0 + dur / 2)))


# =====================================================================  KHUNG 5 — thời tiết cũng góp tay
PD5 = G.cum(0.2, [
    "Thời tiết cũng [góp tay].",
    "Trời lạnh, nhà [đóng kín cửa],",
    "gas rò ra [khó thoát đi]",
    "và [tích tụ dần].",
    "Trời nóng, hay bình đặt [sát bếp], [dưới nắng],",
    "thì từ [20] lên [40 độ],",
    "áp suất trong bình [tăng hơn một nửa],",
    "chỗ hở ở van và dây dẫn [xì mạnh hơn].",
])


def nhiet_ke(img, x, y0, y1, v, a=1.0):
    """Nhiệt kế 2D, v = 0..1."""
    img.put(RECT, x, (y0 + y1) / 2, 20, (y0 - y1) / 2 + 10, (0.9, 0.9, 0.95), 0.9 * a)
    img.put(RECT, x, (y0 + y1) / 2, 12, (y0 - y1) / 2 + 2, (0.15, 0.15, 0.18), a)
    yv = y0 + (y1 - y0) * v
    img.put(RECT, x, (y0 + yv) / 2, 11, max(1, (y0 - yv) / 2), (1.0, 0.25 + 0.3 * (1 - v), 0.15), a)
    circle(img, (x, y0 + 30), 34, (1.0, 0.3, 0.15), a=a)


def khung5(img, add, u, D):
    t_hot = t(PD5, 4)
    t_T = t(PD5, 5)
    t_P = t(PD5, 6)
    cold = lk((1.2, 1.5, 2.6), (-1.3, 0.8, -0.8), 40)
    hot = lk((1.55, 0.95, -0.4), (0.5, 0.42, -1.62), 34)
    cam = cam_dich(u, t_hot, cam_path(u, [(0.0, lk((1.6, 1.8, 3.2), (-1.0, 0.8, -0.7), 42)), (t_hot, cold)]), hot)
    m, s3 = G.scene(cam, 10, 60)
    gas_h = 0.15 + 0.7 * smooth(seg(u, t(PD5, 2), t_hot)) if u < t_hot + 0.5 else 0.15
    leak = 0.35 + 0.9 * smooth(seg(u, t(PD5, 7), t(PD5, 7) + 1.2))
    G.ve_bep(m, gas_h=gas_h, gas_a=1.0 - 0.6 * seg(u, t_hot, t_hot + 0.6), u=u, valve_open=1.0)
    G.flush(img, m, s3)
    if u > t_hot:
        s3.glow(add, (1.6, 2.4, -0.6), 2.2 * smooth(seg(u, t_hot, t_hot + 1.0)), (0.55, 0.35, 0.08))
        G.tia_xi(s3, add, np.array(G.CYL_POS) + (0.05, 0.64, 0.02), (0.5, -0.1, 0.6), u, k=leak, n=16)
        s3.flush(img)
    # màu không khí: lạnh xanh / nóng cam
    kc = 1 - smooth(seg(u, t_hot - 0.3, t_hot + 0.5))
    img.put(RECT, 540, 960, 540, 960, (0.25, 0.45, 0.9), 0.10 * kc)
    img.put(RECT, 540, 960, 540, 960, (1.0, 0.55, 0.15), 0.08 * (1 - kc))
    if u < t_hot + 0.3:
        G.nhan(img, cam, (-1.95, 1.55, -0.75), "cửa [đóng kín]", u, t(PD5, 1), t_hot + 0.3, dx=180)
    # nhiệt kế + đồng hồ áp suất
    if u > t_T - 0.2:
        a = smooth(seg(u, t_T - 0.2, t_T + 0.3))
        vT = smooth(seg(u, t_T + 0.2, t_T + 1.6))
        nhiet_ke(img, 150, 1060, 640, 0.35 + 0.45 * vT, a)
        phu_de_in(img, phu_de("[%d°C]" % round(20 + 20 * vT), 56), 150, 560, 1.0, 0.0, a=a)
        vP = 0.42 + 0.30 * smooth(seg(u, t_P, t_P + 1.6))
        G.gauge(img, 880, 800, 130, vP, "áp suất", a=a)
    G.chu_tren(img, "trời lạnh: [đóng kín cửa]", u, t(PD5, 1), t_hot)
    G.chu_tren(img, "trời nóng: [áp suất tăng]", u, t_hot, t_P)
    G.chu_tren(img, "từ 20°C lên 40°C", u, t_P, None, y=340, size=62)
    G.chu_tren(img, "áp suất [tăng 60–80%]", u, t_P + 0.3, None, y=440, size=62, width=1040)
    G.phu_de_khung(img, u, PD5)


# =====================================================================  KHUNG 6 — thói quen nhỏ, hậu quả lớn
PD6 = G.cum(0.2, [
    "Nhiều vụ bắt đầu từ [thói quen nhỏ]:",
    "nấu xong [không khoá van bình],",
    "dây dẫn cao su dùng lâu [bị nứt]",
    "hay [bị chuột cắn],",
    "đặt bình [nằm hoặc nghiêng],",
    "và [bật đèn] khi đã ngửi thấy mùi gas.",
])


def dau_x(img, x, y, r, a):
    line(img, (x - r, y - r), (x + r, y + r), (1.0, 0.2, 0.2), width=16, a=a)
    line(img, (x - r, y + r), (x + r, y - r), (1.0, 0.2, 0.2), width=16, a=a)


def khung6(img, add, u, D):
    t1, t2, t4, t5 = t(PD6, 1), t(PD6, 2), t(PD6, 4), t(PD6, 5)
    c0 = lk((2.2, 1.8, 2.8), (-0.1, 0.6, -0.9), 42)
    c_van = lk((1.05, 1.0, -1.05), (0.55, 0.62, -1.62), 32)
    hp = G.hose_point(0.62)
    c_day = lk((hp[0] + 0.35, hp[1] + 0.35, hp[2] + 0.75), hp, 30)
    c_nam = lk((1.9, 0.9, 0.2), (0.4, 0.2, -1.5), 36)
    c_den = lk((1.6, 1.35, -0.9), G.SWITCH_POS, 32)
    cam = cam_dich(u, t1, c0, c_van)
    cam = cam_dich(u, t2, cam, c_day)
    cam = cam_dich(u, t4, cam, c_nam)
    cam = cam_dich(u, t5, cam, c_den)
    m, s3 = G.scene(cam, 10, 60)
    tilt = -1.15 * out_back(seg(u, t4 + 0.1, t4 + 0.8)) if t4 < u < t5 + 0.2 else 0.0
    G.ve_bep(m, gas_h=0.12, gas_a=0.8, u=u, valve_open=1.0, cyl_tilt=tilt)
    G.flush(img, m, s3)
    if t1 < u < t2 + 0.3:                                 # van bình để mở
        p = np.array(G.CYL_POS) + (0.0, 0.66, 0.0)
        s3.glow(add, tuple(p), 0.18 * (0.6 + 0.4 * math.sin(u * 8)), (0.6, 0.08, 0.05))
        G.tia_xi(s3, add, p + (0.04, 0, 0.02), (0.4, -0.1, 0.5), u, 0.6)
    if t2 < u < t4 + 0.3:                                 # dây nứt
        G.tia_xi(s3, add, hp, (0.0, 0.2, 0.6), u, k=0.8 * smooth(seg(u, t2 + 0.2, t2 + 0.8)))
        s3.glow(add, hp, 0.12, (0.5, 0.2, 0.8))
    s3.flush(img)
    if u > t5 + 0.3:
        x, y, z = cam.p(G.SWITCH_POS)
        if z > 0:
            dau_x(img, x, y, 120 * out_back(seg(u, t5 + 0.3, t5 + 0.7)), 1.0)
    # danh sách 4 thói quen phía trên
    for i, (txt, tt) in enumerate([("[1] quên khoá van", t1), ("[2] dây dẫn nứt, chuột cắn", t2),
                                   ("[3] đặt bình nằm, nghiêng", t4), ("[4] bật đèn khi có mùi gas", t5)]):
        G.chu_tren(img, txt, u, tt, None, y=290 + 92 * i, size=50, width=1000)
    G.chu_tren(img, "[thói quen nhỏ]", u, t(PD6, 0), t1, y=400, size=92)
    G.phu_de_khung(img, u, PD6)


# =====================================================================  KHUNG 7 — tiết kiệm từ phía người bán
PD7 = G.cum(0.2, [
    "Phía người bán cũng có những kiểu [tiết kiệm nguy hiểm]:",
    "[sang chiết gas trái phép]",
    "bằng [dụng cụ tự chế],",
    "dùng bình [không rõ nguồn gốc],",
    "van [kém chất lượng].",
    "Ngày [7 tháng 12], ở Thành phố Hồ Chí Minh,",
    "công an tạm giữ [29 bình gas] không rõ nguồn gốc,",
    "kho chứa [không có cả máy báo rò rỉ].",
])


def ve_sang_chiet(m, s3, add, u, a=1.0):
    """Bình lớn dốc ngược nối ống tự chế sang bình mini đặt trong khay đá; khớp nối rò."""
    big = T((-0.6, 1.25, 0.0)) @ Rz(math.pi) @ S(1.0)
    small = T((0.55, 0.0, 0.1)) @ S(0.55)
    m.draw(G.cyl_mesh(), xform=big, color=G.C_CYL, metal=0.35, alpha=a)
    m.draw(G.cyl_ring(), xform=big, color=G.C_CYL, metal=0.35, alpha=a)
    m.draw(G.cyl_mesh(), xform=small, color=(0.75, 0.75, 0.78), metal=0.6, alpha=a)
    m.draw(box_mesh((0.7, 0.12, 0.6), 0.02), xform=T((0.55, 0.06, 0.1)), color=(0.5, 0.8, 1.0), metal=0.5,
           alpha=0.6 * a)
    pts = [(-0.6, 0.62, 0.0), (-0.55, 0.35, 0.1), (-0.1, 0.5, 0.2), (0.4, 0.55, 0.15), (0.55, 0.36, 0.1)]
    m.draw(tube_along(pts, r=0.02, n=10), color=(0.15, 0.6, 0.25), metal=0.1, alpha=a)
    m.draw(box_mesh((0.07, 0.07, 0.07), 0.01), xform=T((-0.1, 0.5, 0.2)), color=(0.7, 0.6, 0.3), metal=0.8,
           alpha=a)
    G.tia_xi(s3, add, (-0.1, 0.5, 0.2), (0.3, 0.1, 0.6), u, 0.8 * a)


def khung7(img, add, u, D):
    t1, t3, t5, t6, t7 = t(PD7, 1), t(PD7, 3), t(PD7, 5), t(PD7, 6), t(PD7, 7)
    if t1 - 0.4 < u < t3 + 0.4:
        cam = cam_path(u, [(t1 - 0.4, lk((1.4, 1.3, 2.6), (0.0, 0.5, 0.0), 38)),
                           (t3 + 0.4, lk((0.6, 1.0, 1.9), (0.0, 0.5, 0.1), 38))])
        m, s3 = G.scene(cam, 8, 40)
        ve_sang_chiet(m, s3, add, u)
        G.flush(img, m, s3)
        s3.flush(img)
        G.nhan(img, cam, (-0.1, 0.55, 0.2), "khớp nối [tự chế]", u, t(PD7, 2), t3 + 0.3, dy=-140)
    if u > t5 - 0.4:                                     # 29 bình bị tạm giữ
        cam = cam_path(u, [(t5 - 0.4, lk((0.0, 3.4, 5.2), (0.0, 0.2, 0.0), 40)),
                           (D, lk((0.4, 3.0, 4.4), (0.0, 0.2, 0.0), 40))])
        m, s3 = G.scene(cam, 8, 40)
        for i in range(29):
            r, c = divmod(i, 6)
            x, z = -1.5 + 0.6 * c, -1.2 + 0.6 * r
            tp = t5 + 0.04 * i
            k = out_back(seg(u, tp, tp + 0.35))
            if k <= 0:
                continue
            het = i >= 13 and u > t6 + 0.8
            col = G.mix(G.C_CYL, (0.35, 0.35, 0.38), smooth(seg(u, t6 + 0.8, t6 + 1.4))) if het else G.C_CYL
            m.draw(G.cyl_mesh(), xform=T((x, 0, z)) @ S(0.9 * k), color=col, metal=0.35)
        m.draw(box_mesh((4.2, 0.04, 3.6), 0.0), xform=T((0, -0.02, 0.0)), color=(0.25, 0.24, 0.24))
        G.flush(img, m, s3)
        n = min(29, int(29 * seg(u, t5, t5 + 0.04 * 29 + 0.3)))
        if u > t6 + 0.8:
            G.chu_tren(img, "13 còn gas, [16 đã hết]", u, t6 + 0.8, None, y=1080, size=54)
        G.chu_tren(img, "[%d] bình gas" % n, u, t5, t6, y=400)
    a0 = G.anh(img, "giao_gas_dai_loan.jpg", u, -0.4, t1 + 0.2, cx=0.5, cy=0.5, z=(0.95, 1.08), pan=(40, 0))
    a1 = G.anh(img, "binh_gas_han_quoc.jpg", u, t3, t5, cx=0.4, cy=0.55, z=(1.06, 0.95))
    G.toi_duoi(img, max(0.6, a0, a1))
    G.nguon(img, N_DAI_LOAN, a0)
    G.nguon(img, N_HAN_QUOC, a1)
    G.chu_tren(img, "[sang chiết] trái phép", u, t1, t3)
    G.chu_tren(img, "bình [không rõ nguồn gốc]", u, t3, t5)
    G.chu_tren(img, "7/12: tạm giữ [29 bình]", u, t6, t7, y=400)
    G.chu_tren(img, "[không có] máy báo gas", u, t7, None, y=400)
    G.phu_de_khung(img, u, PD7)


# =====================================================================  KHUNG 8 — bên trong máy báo gas
PD8 = G.cum(0.2, [
    "Máy báo gas phổ biến dùng một viên cảm biến",
    "[thiếc điôxit]",
    "được nung nóng tới [vài trăm độ].",
    "Trong [không khí sạch],",
    "[ô-xi] bám trên bề mặt",
    "[giữ electron lại],",
    "nên [điện trở rất cao].",
    "Khi [gas] tới,",
    "gas phản ứng với lớp ô-xi đó,",
    "[trả electron về],",
    "điện trở [tụt mạnh],",
    "mạch điện lập tức [hú còi].",
])

GRAINS = [(-1.6 + 0.8 * i, 0.0 + 0.12 * math.sin(i * 1.7), 0.0) for i in range(5)]


def khung8(img, add, u, D):
    t1, t3, t7, t8, t9, t10, t11 = (t(PD8, i) for i in (1, 3, 7, 8, 9, 10, 11))
    if u < t3 or u > t11:
        # máy báo gas phóng to, xuyên vào trong
        tt = u if u < t3 else u - t11
        cam = cam_path(tt, [(0.0, lk((0.9, 0.5, 2.4), (0, 0, 0), 36)), (3.0, lk((0.35, 0.25, 0.9), (0, 0, 0), 36)),
                            (6.0, lk((0.2, 0.18, 0.55), (0, 0, 0), 34))]) if u < t3 else \
            lk((0.9, 0.5, 2.6), (0, 0, 0), 36)
        m, s3 = G.scene(cam, 6, 30)
        alarm = 1.0 if u > t11 else 0.0
        X = S(6.0)
        body, grill = G.detector_mesh()
        xr = smooth(seg(u, 1.2, 2.6)) if u < t3 else 0.0
        m.draw(body, xform=X, color=(0.92, 0.93, 0.95), metal=0.1, alpha=1 - 0.8 * xr)
        m.draw(grill, xform=X @ T((0, 0, 0.03)) @ Rx(math.pi / 2), color=(0.55, 0.57, 0.6), metal=0.6,
               alpha=1 - 0.7 * xr)
        led = alarm * (0.5 + 0.5 * math.sin(u * 14))
        m.draw(sphere_mesh(0.07, 14), xform=T((0.33, 0.18, 0.17)), color=G.mix((0.2, 0.9, 0.3), G.C_RED, alarm),
               glow=0.6 + 1.4 * led)
        if xr > 0:
            heat = smooth(seg(u, t(PD8, 2), t(PD8, 2) + 1.0))
            m.draw(sphere_mesh(0.07, 20), xform=T((0, 0, 0.05)), color=(0.85, 0.82, 0.78), alpha=xr)
            m.draw(helix_tube(0.075, 0.006, 5, 0.12, 8), xform=T((0, -0.06, 0.05)),
                   color=G.mix((0.5, 0.5, 0.5), (1.6, 0.5, 0.1), heat), glow=heat, alpha=xr)
        G.flush(img, m, s3)
        if xr > 0.5 and u < t3:
            G.nhan(img, cam, (0, 0.06, 0.05), "[thiếc điôxit]", u, t1, t3, dy=-200)
        if alarm:
            for k in range(3):
                ph = (u * 1.2 + k / 3) % 1.0
                circle(img, (540, 900), 120 + 420 * ph, (1.0, 0.25, 0.2), width=10, a=0.7 * (1 - ph))
    else:
        cam = cam_path(u, [(t3, lk((0.6, 1.4, 4.6), (0, 0.2, 0), 38)), (t11, lk((-0.4, 1.0, 4.0), (0, 0.2, 0), 38))])
        m, s3 = G.scene(cam, 8, 40)
        for g in GRAINS:
            m.draw(sphere_mesh(0.42, 28), xform=T(g), color=(0.78, 0.76, 0.72), metal=0.2)
        free = smooth(seg(u, t9, t9 + 1.0))
        for i, g in enumerate(GRAINS):
            for j in range(4):
                ang = 0.5 + j * 0.75
                n = np.array((math.cos(ang), math.sin(ang), 0.35))
                n /= np.linalg.norm(n)
                po = np.array(g) + n * 0.46
                # ô-xi rời đi cùng gas khi gas tới
                tk = t8 + 0.15 * (i * 4 + j) / 4
                leave = smooth(seg(u, tk, tk + 0.8))
                pO = po + n * 1.6 * leave
                s3.sphere(tuple(pO), 0.09, G.C_O2, a=1 - leave)
                if u > t7 - 0.2:                         # phân tử gas bay tới
                    pg = po + n * (1.8 * (1 - smooth(seg(u, t7 - 0.2, tk))) + 1.6 * leave) + (0.05, 0.05, 0)
                    s3.sphere(tuple(pg), 0.11, G.C_GAS, a=smooth(seg(u, t7 - 0.2, t7 + 0.3)) * (1 - leave))
                # electron: bị giữ cạnh ô-xi, rồi chảy dọc chuỗi hạt
                if free < 1:
                    pe = po - n * 0.08
                    s3.glow(add, tuple(pe), 0.07 * (1 - free), G.C_E)
        if free > 0:
            for k in range(14):
                ph = (u * 0.45 + k / 14) % 1.0
                x = -2.0 + 4.0 * ph
                s3.glow(add, (x, 0.1 * math.sin(x * 2.2), 0.43), 0.08 * free, G.C_E)
        G.flush(img, m, s3)
        s3.flush(img)
        G.nhan(img, cam, (GRAINS[1][0], GRAINS[1][1] - 0.45, 0.4), "hạt [thiếc điôxit]", u, t3, t8, dy=100)
        G.nhan(img, cam, np.array(GRAINS[2]) + (0.3, 0.6, 0.3), "[ô-xi]", u, t(PD8, 4), t7, dy=-60)
        G.nhan(img, cam, np.array(GRAINS[3]) + (0.0, 0.9, 0.3), "[gas]", u, t7, t9, dy=-60)
        r = 0.88 - 0.72 * smooth(seg(u, t10 - 0.3, t10 + 0.8))
        G.gauge(img, 870, 980, 105, r, "điện trở")
    G.chu_tren(img, "cảm biến [thiếc điôxit]", u, t1, t3, y=340, size=70)
    G.chu_tren(img, "nung [vài trăm °C]", u, t(PD8, 2), t3, y=440, size=70)
    G.chu_tren(img, "không khí sạch: [điện trở cao]", u, t(PD8, 6), t7, y=380, size=62)
    G.chu_tren(img, "có gas: [điện trở tụt]", u, t10, t11, y=380, size=70)
    G.chu_tren(img, "báo khi gas [còn rất loãng]", u, t11, None, y=400, size=74)
    G.phu_de_khung(img, u, PD8)


# =====================================================================  KHUNG 9 — lắp ở đâu, giá bao nhiêu
PD9 = G.cum(0.2, [
    "Với gas bình, máy nên [đặt thấp],",
    "cách sàn [30 đến 50 phân],",
    "cách bình chừng [mét rưỡi đến 2 mét].",
    "Loại gắn tường giá khoảng",
    "[200 đến 750 nghìn đồng],",
    "có loại nối được [van tự ngắt gas].",
    "Nhưng máy [chỉ báo động].",
    "Khi ngửi thấy mùi gas:",
    "[khoá van], [mở cửa],",
    "[không bật tắt điện],",
    "ra ngoài rồi [gọi 114].",
])


def khung9(img, add, u, D):
    t1, t2, t3, t5, t7, t8, t9, t10 = (t(PD9, i) for i in (1, 2, 3, 5, 7, 8, 9, 10))
    c_det = lk((1.25, 1.8, 3.6), (1.25, 0.4, -1.8), 36)     # thấy cả bình (trái) và máy báo (phải)
    c_room = lk((2.4, 1.9, 2.8), (0.2, 0.6, -0.9), 42)
    cam = cam_dich(u, t3, cam_path(u, [(0.0, lk((2.2, 1.6, 2.4), (0.8, 0.4, -1.2), 42)), (t1, c_det)]),
                   cam_path(u, [(t3, c_det), (t7, c_room), (D, c_room)]))
    m, s3 = G.scene(cam, 10, 60)
    alarm = 1.0 if (t5 < u < t7 + 0.5) or u > t8 else 0.0
    shut = smooth(seg(u, t5 + 0.6, t5 + 1.2))
    G.ve_bep(m, gas_h=0.1 if u > t7 else 0.0, gas_a=1.0, u=u, valve_open=1.0 - smooth(seg(u, t8, t8 + 0.6)),
             detector=True, alarm=alarm, window_open=out_back(seg(u, t8 + 0.8, t8 + 1.4)))
    # van điện từ trên dây dẫn
    pv = np.array(G.hose_point(0.34))
    m.draw(box_mesh((0.07, 0.07, 0.07), 0.01), xform=T(tuple(pv + (0, 0.02, 0))), color=(0.85, 0.75, 0.3), metal=0.7)
    m.draw(box_mesh((0.1, 0.015, 0.02), 0.004), xform=T(tuple(pv + (0, 0.07, 0))) @ Ry(1.57 * shut),
           color=(1.2, 0.2, 0.15), glow=0.3)
    G.flush(img, m, s3)
    # thước đo
    det = np.array(G.DET_POS)
    if t1 - 0.2 < u < t3 + 0.3:
        k = smooth(seg(u, t1 - 0.2, t1 + 0.4))
        s3.line((det[0] - 0.12, 0.0, det[2] + 0.05), (det[0] - 0.12, det[1] * k, det[2] + 0.05), (1.3, 1.1, 0.3),
                width=0.012)
    if t2 - 0.2 < u < t3 + 0.3:
        k = smooth(seg(u, t2 - 0.2, t2 + 0.5))
        a = np.array(G.CYL_POS) + (0.0, 0.3, 0.0)
        b = det + (0, -0.1, 0.06)
        s3.line(tuple(a), tuple(a + (b - a) * k), (1.3, 1.1, 0.3), width=0.012)
    s3.flush(img)
    if alarm:
        x, y, z = cam.p(G.DET_POS)
        if z > 0:
            for k in range(3):
                ph = (u * 1.2 + k / 3) % 1.0
                circle(img, (x, y), 40 + 260 * ph, (1.0, 0.25, 0.2), width=8, a=0.6 * (1 - ph))
    G.nhan(img, cam, G.DET_POS, "máy báo gas", u, t(PD9, 0), t3, dy=-110)
    G.chu_tren(img, "cách sàn [30–50 cm]", u, t1, t3, y=360, size=74)
    G.chu_tren(img, "cách bình [1,5–2 m]", u, t2, t3, y=460, size=74)
    G.chu_tren(img, "giá khoảng", u, t3, t7, y=330, size=56)
    G.chu_tren(img, "[200.000–750.000 đ]", u, t3 + 0.3, t7, y=420, size=68, width=1000)
    G.chu_tren(img, "giá rao bán lẻ tham khảo, 12/2026", u, t3 + 0.6, t7, y=510, size=36)
    G.chu_tren(img, "có loại [tự ngắt van]", u, t5, t7, y=600, size=56)
    G.chu_tren(img, "máy [chỉ báo động]", u, t(PD9, 6), t7, y=700, size=56)
    for i, (txt, tt) in enumerate([("[1] khoá van", t8), ("[2] mở cửa", t8 + 0.8), ("[3] không bật tắt điện", t9)]):
        G.chu_tren(img, txt, u, tt, t10, y=320 + 84 * i, size=62)
    if u > t10:
        G.chu_tren(img, "ra ngoài, gọi [114]", u, t10, None, y=420, size=110)
    G.phu_de_khung(img, u, PD9)
