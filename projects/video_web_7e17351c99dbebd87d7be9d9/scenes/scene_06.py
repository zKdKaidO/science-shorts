from ..chung import *


def khung6(img, add, u, D):
    xuong, ba, moi, no, dau, di = at(6, "mang xuống"), at(6, "cả ba giới"), at(6, "Mỗi phương"), at(6, "Nó còn"), at(6, "và đầu in"), at(6, "thực sự")
    with vector_layer(img) as d:
        ban_ve(d, u)
        # cây cầu thật đẹp trên giấy, rồi vòi in ướm thử
        g = ease(u, ba-.8, ba-.1)
        if g < 1:
            with d.group(-1150*g, 40):
                ke(d)
                cau(d, 13, "FFFFFF", vien=False)
                v = ease(u, xuong-.2, xuong+.6)
                if v > 0:
                    P = smooth([(190, 1370), (330, 1190), (540, 1105), (750, 1190), (890, 1370)], 12)
                    q = part(P, max(.02, .82*ease(u, xuong+.2, ba-.9)))
                    d.line(tone(VUA, -.6), 78, *q, a=v)
                    d.line(VUA, 66, *q, a=.9*v)
                    x, y = q[-1]
                    but(d, x, y+6-500*(1-v), 0, .52, 1, nho=1.9)
        # ba biểu tượng: bề rộng, khúc cua, đường liền
        hh = ease(u, moi-.4, moi+.3)
        for i, x in enumerate((210, 540, 870)):
            k = pop(u, ba-.3+.28*i)
            if k <= 0:
                continue
            y = mix(1000, 800, hh)
            with d.group(x, y, 0, k*mix(1.15, .82, hh)):
                rrect(d, "0C1626", -140, -140, 280, 280, 40)
                rrect(d, "2F78B4", -130, -130, 260, 260, 32)
                if i == 0:
                    rrect(d, VUA, -46, -100, 92, 200, 34)
                    d.line(CAM, 11, (-46, 0), (46, 0))
                    d.line(CAM, 11, (-46, -24), (-46, 24))
                    d.line(CAM, 11, (46, -24), (46, 24))
                elif i == 1:
                    d.line(VUA, 46, *smooth([(-70, 92), (-64, -10), (-10, -60), (90, -66)], 8))
                    d.line(CAM, 9, *smooth([(-70, 92), (-64, -10), (-10, -60), (90, -66)], 8))
                else:
                    P = [(92*sin(t), 70*sin(2*t)) for t in [tau*j/50 for j in range(51)]]
                    d.line(VUA, 34, *P)
                    d.oval(CAM, *on(P, (u*.35) % 1), 17)
        if hh > 0:
            # hai cửa kiểm tra và dãy phương án
            loai = ((7, (), 0), (22, (), 1), (22, (1, 3, 5), 2), (24, (), 3))
            t = np.interp(u, [moi-.2, no, dau, di+.4], [0, 1, 2, 3])
            for g, x in enumerate((0,)):
                pass
            for i, (w, bo, lydo) in enumerate(loai):
                q = t-i
                if not -1 < q < 1.0 and not (i == 3 and q > -1):
                    continue
                q = min(q, 0) if i == 3 else q
                x = 540-1100*ease(q, .45, 1) if q > 0 else 540-1100*ease(q, -1, -.45)+1100*0 if False else (540+1100*(1-ease(q, -1, -.5)) if q < 0 else 540-1100*ease(q, .55, .95))
                with d.group(x-540, 330, 0, 1):
                    ke(d)
                    c = VUA
                    cau(d, w, c, bo=bo)
                    if lydo == 1:
                        d.line(tone(c, -.6), 30, (335, 985), (400, 1220), (440, 985))
                        d.line(c, 21, (335, 985), (400, 1220), (440, 985))
                    e = ease(q, -.35, -.2) if i < 3 else 0
                    if e > 0:
                        cx, cy = ((540, 1050), (400, 1200), (540, 1045))[lydo]
                        d.line("0C1626", 44, (cx-90, cy-90), (cx+90, cy+90), a=e*.6)
                        d.line("0C1626", 44, (cx+90, cy-90), (cx-90, cy+90), a=e*.6)
                        d.line("FF6A4A", 28, (cx-86, cy-86), (cx+86, cy+86), a=e)
                        d.line("FF6A4A", 28, (cx+86, cy-86), (cx-86, cy+86), a=e)
                    if i == 3:
                        e = ease(u, di, di+.5)
                        d.line("7CF0A0", 32, (440, 1190), (520, 1270), (660, 1080), a=e)
                        tai(d, u, no if False else dau-.2, 0, 7, 1, 976)
