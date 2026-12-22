from ..chung import *


def khung4(img, add, u, D):
    bot, duoi_, not_, dan, xe, cua = at(4, "chỗ bọt"), at(4, "Lúc đuôi"), at(4, "Trong lúc"), at(4, "đàn cá"), at(4, "con vật to"), at(4, "một cú cua")
    C = (540, 1040)
    R = 310
    q0 = -2.2
    with vector_layer(img) as d:
        bien(d, u, .35)
        ring(d, "BFF5F0", 5, *C, R, a=.28)
        k = np.interp(u, [0, bot, duoi_, not_, xe, D], [-.25, .0, 1.25, 2.1, 4.35, 5.35])
        q = q0+k
        # bọt nhả từ mõm về phía sau, bọt cũ to hơn vì đã nổi lên
        n = 40
        for i in range(n):
            z = i/n*5.6
            if z < k-.55:
                tuoi = min(1, (k-z-.4)/2.6)
                ve_bot(d, C[0]+R*cos(q0+z), C[1]+R*sin(q0+z), 9+25*tuoi, .45+.55*tuoi, i)
        px, py = C[0]+R*cos(q0), C[1]+R*sin(q0)
        e = pop(u, bot)
        ring(d, CAM, 9, px, py, (46+16*sin(u*3)*.3)*e, a=min(1, e))
        m = ease(u, dan, dan+2.2)
        ca_con(d, C[0]+mix(-60, 50, m), C[1]+mix(30, -20, m), 120, u, 70)
        a = win(u, dan, xe, .3)
        arr(d, "BFF5F0", 9, (C[0]-90, C[1]+170), (C[0]+80, C[1]+170), f=ease(u, dan, dan+.7), a=a)
        voi(d, *C, R, q, .92, 1, vay=ease(u, cua-.4, cua+.4), sang=ease(u, cua-.4, cua+.4))
        # xe buýt cùng cỡ
        b = ease(u, xe+.4, xe+1.1)
        if b > 0:
            with d.group(mix(-300, 540, b), 1560, 0, 1):
                shade(d, 6, 62, 230, 24, .6)
                rrect(d, "8A4A12", -200, -52, 400, 104, 22)
                rrect(d, "FFD070/F2A03A/C46E1E", -196, -48, 392, 96, 20)
                rrect(d, "FFE9B8", -150, -30, 270, 60, 12, a=.6)
                for i in range(3):
                    rrect(d, "B9701F", -128+88*i, -18, 56, 36, 6)
                rrect(d, "163040", 146, -40, 30, 80, 8)
        c = ease(u, cua, cua+.8)
        carr(d, CAM, 16, *C, R+105, q-.2, q+.85, f=c)
