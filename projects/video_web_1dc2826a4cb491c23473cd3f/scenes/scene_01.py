from ..chung import *


def khung1(img, add, u, D):
    muon, cui, nguoi = at(1, "Mình mượn"), at(1, "cúi xuống"), at(1, "có người nhìn")
    if u < muon-.1:
        anh(img, "p1.jpg", u, -1, muon+1, MANN, focus=(.5, .5), zoom=(1., 1.08))
        with vector_layer(img) as d:
            mo_tren(d, 740, .72, "0A2A4A")
        return
    with vector_layer(img) as d:
        troi(d, u)
        # mạn tàu bên trái, vệt nước phía trước
        song_bien(d, u, 1430, vet=640)
        d.shape("06283E", (-20, 1000), (210, 1000), (120, 1700), (-20, 1760))
        d.shape("F07A3A/B84A20", (-20, 1014), (194, 1014), (108, 1690), (-20, 1744))
        d.line("FFFFFF", 14, (-20, 1080), (184, 1080))
        for x in (30, 150):
            d.line("E8F0F4", 14, (x, 1010), (x, 850))
        d.line("E8F0F4", 14, (-20, 852), (190, 852))
        y = mix(990, 1200, ease(u, cui-.2, nguoi+.2))+8*sin(u*2)
        k = pop(u, muon-.05)
        d.line("F4F8FA", 8, (150, 852), (560, 760), (560, y-196))
        with d.group(560, y, .05*sin(u*2.2), k*.9):
            chai(d, 0)
        e = pop(u, nguoi-.1)
        if e > 0:
            with d.group(860, 1060, .12, e*.95):
                dong_ho(d, u)
