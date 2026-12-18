"""Khung 1–4: ba vụ nổ trong ba tuần · vũng nước vô hình · từ 2 đến 10 phần trăm · vì sao sập cả căn nhà.
khungN(img, add, u, D): u = giây hoạt hình gốc (nhịp 3,5 tiếng/giây). Mốc hình bám theo mốc cụm phụ đề
(PDn[i][1]) nên khi CUES kéo phụ đề khớp voice thật thì hình cũng khớp theo."""

import math

import numpy as np

from core.engine import RECT
from core.hoat_hinh import out_back, out_cubic
from core.khong_gian import cam_path
from core.the_chu import phu_de, phu_de_in
from audio.am_thanh import impact_shake
from geometry.hinh_hoc import arrow3d, cylinder_mesh, sphere_mesh
from .. import visuals as G
from ..visuals import T, S, Rz, seg, smooth, lk

# ghi nguồn (đúng assets/CREDIT.txt); "\n" = xuống dòng
N_AN_DO = "Video minh hoạ: nổ bình gas ở Ấn Độ\nclash with Amish, CC BY 3.0, Wikimedia Commons"
N_KAZAN = "Ảnh minh hoạ: nhà sập do nổ gas ở Kazan, Nga\nMChS Tatarstan, CC BY 4.0, Wikimedia Commons"
N_NGA = "Ảnh minh hoạ: nổ gas trong nhà ở, Nga\nDemien arh, CC BY-SA 3.0, Wikimedia Commons"
N_TBILISI = "Ảnh minh hoạ: nổ gas ở Tbilisi, Georgia\nAlexandreAssatiani, CC BY 4.0, Wikimedia Commons"
N_DIEN_CAT = "Ảnh minh hoạ: quán ăn sau vụ nổ gas ở Diên Cát, Trung Quốc\nTheodore Xu, CC BY-SA 4.0, Wikimedia Commons"
N_BINH_BEP = "Ảnh: bình gas trong bếp\nPalagiri, CC BY-SA 3.0, Wikimedia Commons"


def t(ds, i):
    """Giây hoạt hình bắt đầu cụm phụ đề thứ i."""
    return ds[i][1]


# =====================================================================  KHUNG 1 — ba vụ nổ trong ba tuần
PD1 = G.cum(0.2, [
    "Chỉ trong [ba tuần],",
    "ba vụ nổ khí gas ở [Hà Nội]",
    "và [Thành phố Hồ Chí Minh]",
    "làm [sập nhà],",
    "nhiều người [thương vong].",
    "Riêng vụ trên phố [Nguyễn Văn Tuyết], Hà Nội,",
    "[bảy người] đã chết.",
    "Vậy vì sao khí gas trong [một căn bếp]",
    "lại có thể làm [sập cả một ngôi nhà]?",
])


# =====================================================================  KHUNG 2 — vũng nước vô hình
PD2 = G.cum(0.2, [
    "Gas trong bình là [propan] và [butan],",
    "bị nén thành [chất lỏng].",
    "Một lít gas lỏng thoát ra",
    "sẽ bung thành khoảng [250 lít khí].",
    "Khí này [nặng hơn không khí],",
    "nên nó không bay lên mà [tràn xuống sàn],",
    "đọng ở góc bếp, gầm tủ,",
    "như một [vũng nước vô hình].",
])


def ve_binh_cat(m, s3, add, u, a, t_open):
    """Bình gas nhìn xuyên: lỏng tím đậm phía dưới, hơi phía trên, van mở → sương xì ra."""
    Xc = T(G.CYL_POS)
    m.draw(G.cyl_mesh(), xform=Xc, color=G.C_CYL, metal=0.3, alpha=0.28 * a)
    m.draw(G.cyl_ring(), xform=Xc, color=G.C_CYL, metal=0.3, alpha=0.5 * a)
    lv = 0.36 - 0.04 * seg(u, t_open, t_open + 6)
    m.draw(cylinder_mesh(0.145, lv - 0.07, 32), xform=Xc @ T((0, 0.07 + (lv - 0.07) / 2, 0)),
           color=G.C_LIQ, glow=0.35, alpha=0.85 * a)
    m.draw(G.valve_mesh(), xform=Xc @ T((0, 0.62, 0)) @ G.Ry(1.6 * smooth(seg(u, t_open - 0.4, t_open))),
           color=G.C_STEEL, metal=0.8, alpha=a)
    for i in range(14):                                   # bọt sôi trong lỏng
        ph = (u * 0.7 + G.hsh(i, 1)) % 1.0
        p = np.array(G.CYL_POS) + (0.11 * math.cos(i * 2.4), 0.08 + (lv - 0.1) * ph, 0.11 * math.sin(i * 2.4))
        s3.sphere(tuple(p), 0.012, (0.9, 0.8, 1.2), a=0.7 * a * (1 - ph))
    if u > t_open:
        p = np.array(G.CYL_POS) + (0.05, 0.64, 0.02)
        G.tia_xi(s3, add, p, (0.5, -0.2, 0.6), u, k=smooth(seg(u, t_open, t_open + 0.6)), n=14)


# =====================================================================  KHUNG 3 — từ 2 đến 10 phần trăm
PD3 = G.cum(0.2, [
    "Gas chỉ nổ khi trộn với không khí",
    "trong khoảng [từ 2 đến 10%].",
    "Một bình [12 ký] nếu xì hết",
    "có thể tạo ra [hàng trăm mét khối]",
    "hỗn hợp như vậy.",
    "Lúc đó chỉ cần [một tia lửa rất nhỏ],",
    "như tia lửa trong [công tắc điện],",
    "là đủ [châm ngòi].",
])


def thuoc_nong_do(img, u, v, a=1.0, x=930, y0=1080, y1=600):
    """Thước nồng độ 0–15 % dọc bên phải; v = nồng độ hiện tại (%)."""
    if a < 0.01:
        return
    def yy(p):
        return y0 + (y1 - y0) * p / 15.0
    img.put(RECT, x, (y0 + y1) / 2, 30, (y0 - y1) / 2 + 8, (0.06, 0.06, 0.08), 0.8 * a)
    for p0, p1, c in [(0, 2, (0.55, 0.55, 0.6)), (2, 10, (1.0, 0.55, 0.12)), (10, 15, (0.45, 0.25, 0.7))]:
        img.put(RECT, x, (yy(p0) + yy(p1)) / 2, 22, abs(yy(p1) - yy(p0)) / 2, c, 0.95 * a)
    for p, txt in [(0, "0%"), (2, "2%"), (10, "10%")]:
        im = phu_de(txt, 34)
        phu_de_in(img, im, x - 90, yy(p), 1.0, 0.0, a=a)
    phu_de_in(img, phu_de("[vùng nổ]", 40), x - 150, yy(6), 1.0, 0.0, a=a)
    yk = yy(min(15, v))
    img.quad((x + 34, yk), (x + 70, yk - 20), (x + 70, yk + 20), (x + 70, yk + 20), (1, 1, 1), a)


# =====================================================================  KHUNG 4 — vì sao sập cả căn nhà
PD4 = G.cum(0.2, [
    "Đám hỗn hợp [bùng cháy]",
    "gần như [cùng một lúc].",
    "Khí nóng [giãn nở đột ngột],",
    "trong phòng kín [không kịp thoát ra],",
    "áp suất dồn lên [đẩy bật cửa],",
    "[xô đổ tường].",
    "Vì thế [một căn bếp]",
    "có thể làm [sập cả ngôi nhà].",
])
