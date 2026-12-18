from .helpers_a import (
    G,
    PD1,
    in_out_sine,
    khoanh,
    out_cubic,
    seg,
)


def khung1(img, add, u, D):
    tc = PD1[5][1]
    if u < tc + 0.5:
        G.phong_sau(img, 0.04 + 0.96 * in_out_sine(seg(u, -1.0, tc + 1.2)))
    a2 = G.clip(img, "nhap_nhay", u, tc, D + 2, toc=3.2, zoom=(1.0, 1.12), f=0.45)
    G.toi_duoi(img, 0.9)
    G.nguon(img, G.NGUON_ROMAN)
    G.ghi_chu(img, "Màu được gán cho ánh sáng hồng ngoại", u, 0.3, tc)
    G.ghi_chu(img, "Sao biến quang thật, Roman chụp tháng 11/2026, tua nhanh", u, tc + 0.4)
    if a2 > 0:
        k = 1.0 + 0.12 * seg(u, tc, D + 2)
        khoanh(img, 540 + (541 - 540) * k, 960 + (950 - 960) * k, 92, u, tc + 0.7)
    t = PD1[3][1]
    if u > t:
        v = 10_000_000 * out_cubic(seg(u, t, t + 2.0))
        G.dem_so(img, u, t, v, 10, "hơn", "ngôi sao", 400, size=58, t1=tc + 0.2)
    G.chu(img, "Sao nhấp nháy [đo vũ trụ]?", u, PD1[6][1], y=400, size=84, width=800)
    G.phu_de_khung(img, u, PD1)
