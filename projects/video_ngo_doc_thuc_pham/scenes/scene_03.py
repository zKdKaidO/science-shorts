from .helpers_a import (
    G,
    PD3,
    Rx,
    S,
    T,
    cam_path,
    hien,
    lk,
    seg,
    smooth,
    t,
)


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
