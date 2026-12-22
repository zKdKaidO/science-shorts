from ..chung import *


def khung4(img, add, u, D):
    nho, xuong, moi, neu, nguoi, nua = at(4, "chỉ cần"), at(4, "Nhưng xuống"), at(4, "mỗi lần"), at(4, "Nếu bản"), at(4, "người đứng"), at(4, "bằng nửa")
    if xuong-.1 <= u < moi+.5:
        anh(img, "in1.jpg", u, xuong-1.1, moi+1.5, MIS, focus=(.50, .5), zoom=(1.0, 1.08))
        with vector_layer(img) as d:
            mo_tren(d, 720, .75, "0A1E36")
        return
    with vector_layer(img) as d:
        ban_ve(d, u)
        if u < xuong:
            rrect(d, "0C1626", 60, 760, 960, 760, 40)
            rrect(d, "1F5488/163C66", 84, 784, 912, 712, 24)
            d.shape("0C1626", (440, 1520), (640, 1520), (690, 1640), (390, 1640))
            with d.group(540, 1140, 0, .84, anchor=(540, 1160)):
                cau(d, mix(44, 7, ease(u, nho, nho+1.4)))
            return
        k = ease(u, moi+.4, neu-.2)
        x0, w = 540, 250
        y1 = mix(1900, 1020, k)
        rrect(d, tone(VUA, -.6), x0-w/2-8, y1-60, w+16, 1100, 90)
        rrect(d, tone(VUA, .1)+"/"+VUA, x0-w/2, y1-52, w, 1100, 84)
        for i in range(60):
            yy = 900+1000*rnd(i, 1)
            if yy > y1:
                d.oval("9A9082", x0+(rnd(i)-.5)*(w-40), yy, 5+5*rnd(i, 2), a=.7)
        for i in range(8):
            yy = 1100+110*i
            if yy > y1+20:
                d.line(tone(VUA, -.18), 7, *arc(x0, yy-60, w/2-14, .25, pi-.25, 60), a=.6)
        m = ease(u, neu, neu+.8)
        if k < 1 or m < 1:
            with d.group(0, 0):
                but(d, x0, y1-20-700*m, 0, 1.25, 1, a=1, nho=2.6)
        if m > 0:
            wt = 104
            e = ease(u, nguoi-.2, nguoi+.4)
            for g in (-1, 1):
                x = x0+g*(wt/2+(w-wt)/4)
                d.rect("FF6A4A", x-(w-wt)/4, y1+20, (w-wt)/2, 1000, a=.55*e*(.7+.3*sin(u*5)))
            d.rect("1F5488", x0-wt/2, y1-10, wt, 1000*m, a=.9)
            for g in (-1, 1):
                dash(d, "FFFFFF", 9, (x0+g*wt/2, y1-10), (x0+g*wt/2, y1-10+1000*m))
            for ww, yy, c in ((w, y1-120, VUA), (wt, y1-200, "FFFFFF")):
                d.line(c, 10, (x0-ww/2, yy), (x0+ww/2, yy), a=m)
                for g in (-1, 1):
                    d.line(c, 10, (x0+g*ww/2, yy-22), (x0+g*ww/2, yy+22), a=m)
            k = ease(u, nua-.1, nua+.3)
            d.line(CAM, 14, (x0, y1-250), (x0, 1900), a=k*(.6+.4*sin(u*7)))
