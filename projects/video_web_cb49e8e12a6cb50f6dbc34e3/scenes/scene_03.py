from ..chung import *


def khung3(img, add, u, D):
    do_, co, khong, nhan_, sang, con = at(3, "Đó là"), at(3, "có thể xuất hiện"), at(3, "Trong không khí"), at(3, "Khi nhận"), at(3, "phát sáng"), at(3, "Còn cái vòng")
    if u < khong-.1:
        if u < do_+.6:
            anh(img, "s3.jpg", u, -1, do_+1.6, "Ảnh: P. Horálek/ESO, CC BY 4.0", focus=(.5, .5), zoom=(1., 1.1))
            with vector_layer(img) as d:
                mo_tren(d, 720, .6, "0A0E24")
        if u >= do_+.3:
            anh(img, "s1.jpg", u, do_+.3, khong+1, "Ảnh: NASA/M. Dominick, S. Schmauß", focus=(.5, .6), zoom=(1., 1.18))
        return
    g = ease(u, con-.3, con+.5)
    with vector_layer(img) as d:
        nen(d, u)
        if g < 1:
            with d.group(-1150*g, 0):
                w = (u-nhan_)*560
                e = ease(u, nhan_-.2, nhan_+.2)*(1-ease(u, sang+1.6, sang+2.2))
                for i in range(11):
                    x = 190+(i % 3)*350+(60 if (i//3) % 2 else -40)
                    y = 850+(i//3)*250
                    if x > 1010:
                        continue
                    t = u-nhan_-(y-760)*-.0006-(1650-y)/900
                    s = max(0, min(1, t*4))*exp(-max(0, t-.6)*.55) if u > nhan_ else 0
                    s = max(s, .75*ease(u, sang, sang+.4)*(.6+.4*sin(u*4+i)))
                    nito(d, x+9*sin(u*1.2+i), y+9*cos(u*1.4+i*2), i*.8+.12*sin(u+i), .86*pop(u, khong+.05*i-.1), s)
                if e > 0:
                    for q in range(3):
                        yy = 1760-(w*1.1+q*420) % 1260
                        d.line("FFE08A", 14, *[(x, yy+34*sin(x*.022+u*8)) for x in range(-20, 1110, 22)], a=.75*e)
        if g > 0:
            with d.group(1150*(1-g), 0):
                bien_(d, u, 1600)
                giong(d, 540, 1535, .5, choc(u, 1))
                f = .8+.2*sin(u*11)
                tua(d, 540, 1100, .82, .30)
                e = ease(u, con, con+1.)
                vanh(d, 540, 1000, 440, 128, e*f, 22)
                for sx in (-1, 1):
                    arr(d, "FFFFFF", 14, (540+sx*440, 800), (540+sx*440, 950), ease(u, con+.7, con+1.2), 1)
