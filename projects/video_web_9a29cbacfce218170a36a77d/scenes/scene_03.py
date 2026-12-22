from ..chung import *


def khung3(img, add, u, D):
    nam, tau_, sau, truoc, sau2, doan = at(3, "Năm hai nghìn"), at(3, "một chiếc tàu"), at(3, "ở độ sâu"), at(3, "Phía trước"), at(3, "Phía sau"), at(3, "Bạn đoán")
    if u < nam-.1:
        anh(img, "bien.jpg", u, -1, nam+1, MAX, focus=(.52, .5), zoom=(1.0, 1.08))
        with vector_layer(img) as d:
            mo_tren(d, 700, .74, "06203A")
        return
    p = ease(u, nam-.1, sau+1.4)
    with vector_layer(img) as d:
        k = max(0, 1-p*2.2)
        bien(d, u, .30)
        d.rect("3AA0C8/1F6A94/0C2840", 0, 0, 1080, 1920, a=k)
        for i in range(30):
            y = (rnd(i)*2200-p*6000) % 2200-100
            d.oval("CFE8F2", rnd(i, 1)*1080, y, 4, 4+40*(1-abs(2*p-1))*(0 < p < 1), a=.4*(0 < p < 1))
        # thước độ sâu
        for i in range(-2, 40):
            yy = 700+i*70-(p*2614 % 100)*.7
            if 690 < yy < 1700:
                d.line("FFFFFF", 5, (1000 if (i+int(p*26)) % 5 else 960, yy), (1040, yy), a=.55)
        d.shape("FFE6A0", (1046, 1180), (1086, 1156), (1086, 1204))
        b = ease(u, tau_, tau_+.6)
        x = mix(-200, 140, b)
        tau_lan(d, x, 1000, .92, b, .26)
        c = ease(u, sau+.6, sau+1.6)
        sx, sy = 560, 1270
        z = 1+.10*win(u, truoc, D+1)
        sen(d, sx, sy+12*sin(u*1.1), -.10, 1.15*z, u, .8+.2*sin(u*1.6), c, uon=.45)
        for t0, t1, X, Y, rx, ry in ((truoc, sau2, 740, 1250, 150, 230), (sau2, doan, 250, 1300, 150, 190)):
            e = win(u, t0, t1, .3)
            ring(d, "FFE6A0", 10, X, Y+12*sin(u*1.1), rx, ry, a=e, f=ease(u, t0, t0+.6))
        hoi(d, 540, 1630, 1.2*pop(u, doan), 1, "FFE6A0")
    lab(img, f"{round(p*2614):,} m".replace(",", "."), 850, 770, 66, "FFE6A0", ease(u, tau_, tau_+.3)*(1-ease(u, truoc+3, truoc+3.5)), black=True)
