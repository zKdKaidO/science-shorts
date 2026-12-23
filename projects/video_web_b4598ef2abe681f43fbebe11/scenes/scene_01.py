from ..chung import *


def khung1(img, add, u, D):
    ban1, kia, gan, che = at(1, "một bản của"), at(1, "bản kia"), at(1, "gần năm trăm"), at(1, "Mình che")
    with vector_layer(img) as d:
        nen(d, u)
        a = ease(u, -.2, .4)
        giay(d, 980, a=a)
        ghi(d, 980, 0, BIEN, max(.02, ease(u, .1, kia+.3)), a=a)
        # thước triều cạnh bản thứ nhất
        e = ease(u, ban1, ban1+.4)
        b = ease(u, kia-.1, kia+.4)
        giay(d, 1420, a=b)
        ghi(d, 1420, 0, "8A6AE8", max(.02, ease(u, kia, che+.2)), 70, a=b)
        with d.group(260, 1185, 0, .62*max(.01, pop(u, ban1))):
            d.oval("0A0C28", 0, 20, 104, 42)
            d.oval(VANG, 0, 12, 92, 32)
            d.line("0A0C28", 20, (0, 0), (0, -84))
            d.oval("FF6A5A", 0, -90, 22)
        e = pop(u, kia+.4)
        k = pop(u, che)
        if e > 0:
            with d.group(560, 1670, -.06, .8*e):
                vt(d)
        if k > 0:
            with d.group(600, 1690, -.02+.03*sin(u*2), k):
                rrect(d, "0A0C28", -290, -96, 580, 192, 24)
                rrect(d, "F4C45A/D8963A", -280, -86, 560, 172, 18)
                P = arc(0, -24, 34, -pi, .62, n=20)+[(8, 28), (0, 48)]
                d.line("3A2A5C", 20, *P)
                d.oval("3A2A5C", 0, 72, 13)
