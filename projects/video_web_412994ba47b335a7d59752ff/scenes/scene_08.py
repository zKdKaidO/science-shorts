from ..chung import *


def khung8(img, add, u, D):
    bang, kh, no, voi, va, duoi = at(8, "ghi lên bảng"), at(8, "Cái cân"), at(8, "Nó giúp"), at(8, "Với một kẻ"), at(8, "Và nó mang"), at(8, "dưới lớp da")
    if voi-.1 <= u < va-.1:
        anh(img, "h3.jpg", u, voi-1.1, va+.9, CGP, focus=(.46, .5), zoom=(1.0, 1.10))
        with vector_layer(img) as d:
            mo_tren(d, 720, .66, "2A1408")
        return
    with vector_layer(img) as d:
        bai(d, u)
        if u < voi:
            can(d, 540, 1550, u, .62, 820, lun=14)
            hai_cau(d, 540, 1444, 1.0, 0, .55, u, .12)
            g = ease(u, no-.2, no+.4)
            k = ease(u, .1, .6)*(1-g)
            if k > 0:
                rrect(d, "3A2418", 240, 850, 600, 360, 24, a=k)
                rrect(d, "1E4A44", 262, 872, 556, 316, 12, a=k)
                x_ = ease(u, kh+.2, kh+1.1)
                ca(d, 372, 1030, 1.5, 0, "FFFFFF", k*(1-x_))
                d.line("FFFFFF", 14, (516, 1010), (576, 1010), a=k*(1-x_))
                d.line("FFFFFF", 14, (516, 1050), (576, 1050), a=k*(1-x_))
                hoi(d, 680, 1040, 1.2, k*(1-x_))
                if 0 < x_ < 1:
                    xx = mix(300, 780, x_)
                    rrect(d, "D8C8A8", xx-50, 960+50*sin(u*18), 100, 140, 16, a=k)
        else:
            z = mix(1.05, 1.28, ease(u, va, D))
            can(d, 540, 1470, u, .62, 860, lun=14)
            e = ease(u, duoi-.2, duoi+.5)
            glow(d, MO, 540, 1290, 520, .45*e)
            hai_cau(d, 556, 1484-150*z, z, 0, .7, u, .12, mo=e)
