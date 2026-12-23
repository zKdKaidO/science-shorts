from ..chung import *


def khung6(img, add, u, D):
    dap, rung_, day, vay, can, truoc = at(6, "đập vào"), at(6, "làm vải"), at(6, "Mặt vải"), at(6, "Vậy thay"), at(6, "ta có thể can"), at(6, "hay không")
    with vector_layer(img) as d:
        phong(d, u)
        nh = .5+.5*sin(u*9)
        dan(d, 200, 1330, .88, nh)
        song(d, 220, 1230, u, .2, 430, chu=.698, qmo=.72, R=1500, toi=310)
        b = 58*ease(u, rung_-.2, rung_+.5)
        rem(d, u, b, 560, w=46)
        k = ease(u, day-.1, day+.6)
        if k > 0:
            for q in range(4):
                r = ((u*430) % 300)+q*300
                if r < 380:
                    d.line(LUA, 11, *arc(440, 1180, 190+r, -.50, .50), a=.85*k*(1-r/420))
            tai_nghe(d, 950, 1180, 1.1, k)
        e = win(u, vay, can, .3)
        for i, (x, y) in enumerate(((760, 1470), (950, 1500))):
            ghe(d, x, y, .55, e)
        e = ease(u, can-.1, can+.5)
        if e > 0:
            r = mix(420, 215, e)
            ring(d, "FFFFFF", 14, 560, 1180, r, a=e)
            for i in range(4):
                q = i*pi/2
                d.line("FFFFFF", 14, (560+(r-45)*cos(q), 1180+(r-45)*sin(q)), (560+(r+45)*cos(q), 1180+(r+45)*sin(q)), a=e)
