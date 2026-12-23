from ..chung import *


def khung3(img, add, u, D):
    cha, dua, cui, dung, bat, chua, cai = at(3, "chà lên vải"), at(3, "đưa lại gần"), at(3, "Bạn cúi"), at(3, "Đầu giấy"), at(3, "bật hẳn"), at(3, "Chiếc thước còn"), at(3, "Vậy cái gì")
    ban = 1520
    with vector_layer(img) as d:
        vuon(d, u, ban)
        v = 1-ease(u, dua-.4, dua+.2)
        if v > 0:
            with d.group(0, 500*(1-v)):
                P = smooth([(120, ban+20), (260, ban-120), (540, ban-150), (820, ban-120), (960, ban+20)], 8)
                d.shape("7A3A9A/5A2A78", *P, a=1)
                for i in range(5):
                    d.line("A86AC8", 8, (220+150*i, ban-60), (300+150*i, ban-20), a=.7)
        f = ease(u, dua-.2, cui+.5)
        x = 540+(120*sin(u*8)*win(u, cha-.2, dua-.3, .3))*(1-f)
        Y = mix(ban-170, 1210, ease(u, dua-.4, dua+.3))
        for i in range(11):
            x0 = 160+76*i
            k = ease(u, dua-.1, dua+.4)
            du = ease(u, dung-.1+.12*rnd(i), dung+.7+.12*rnd(i))
            q = (-1.15 if i % 2 else 1.15)*du+.08*sin(u*7+i)*du
            y = ban-14-22*du
            if i in (2, 5, 8):
                b = ease(u, bat-.05+.22*(i//3), bat+.20+.22*(i//3))
                y = mix(y, Y+30, b*b)
                q = mix(q, .1*sin(i), b)
            vun(d, x0, y, q, 1.15, i, k)
        thuoc(d, x, Y, .03*sin(u*8)*(1-f), 1.0, 1)
        e = ease(u, chua, chua+.4)
        if e > 0:
            for xx in (120, 950):
                arr(d, "FFFFFF", 10, (xx, 1365), (xx, Y+16), a=e, head=26)
                arr(d, "FFFFFF", 10, (xx, 1365), (xx, ban-16), a=e, head=26)
        e = ease(u, cai, cai+.6)
        d.rect(PHAN, 120, Y+10, 840, ban-Y-14, a=.22*e*(.7+.3*sin(u*4)))
