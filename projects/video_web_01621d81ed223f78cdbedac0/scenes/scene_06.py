from ..chung import *


def ban_chan(d, x, y, r, q, siet):
    """Bàn chân trước quặp quanh đầu cành, xoay góc q."""
    with d.group(x, y, q):
        for i, t in enumerate((-2.55, -2.1, -1.65, -1.2)):
            P = [(-60+34*i, -r-150), ((r+34)*cos(t)*1.0, (r+40)*sin(t)-10)]
            e = t+mix(.15, .62, siet)*(1 if i > 1 else .8)
            P += [((r+22)*cos((t+e)/2+.05), (r+22)*sin((t+e)/2+.05)), ((r+12)*cos(e), (r+12)*sin(e))]
            day_(d, "8A4A22", P, (66, 58, 50, 36))
            day_(d, "F0A060", P, (54, 46, 40, 26))
            d.oval("FFC9A0", (r+7)*cos(e-.06), (r+7)*sin(e-.06), 19, 15)
            d.oval("FFC9A0", (r+10)*cos(t+.02), (r+10)*sin(t+.02), 22, 15)
            c = ((r+12)*cos(e+.13), (r+12)*sin(e+.13))
            d.line("2A1A10", (10, 3) if False else 8, ((r+14)*cos(e+.06), (r+14)*sin(e+.06)), c)
        day_(d, "8A4A22", [(-20, -r-900), (-14, -r-300), (-8, -r-120)], (170, 160, 178))
        day_(d, "B07A48", [(-20, -r-900), (-14, -r-300), (-8, -r-124)], (150, 140, 158))
        for i in range(34):
            px = -70+rnd(i)*120
            py = -r-700+rnd(i, 1)*560
            d.line("E0B078", 4, (px, py), (px+4, py+34), a=.5)


def khung6(img, add, u, D):
    tui_, thua, nguoc, dem, van, tac, thieu, doi = (at(6, "Nhưng"), at(6, "Nếu thân"), at(6, "xoay ngược"), at(6, "Những đệm"), at(6, "nắm cành"), at(6, "Cành cũng"), at(6, "nếu cú"), at(6, "chiều cần"))
    B = (540, 850)
    gan = ease(u, dem-.3, dem+.4)*(1-ease(u, thieu-.35, thieu+.3))
    with vector_layer(img) as d:
        rung(d, u, 320)
        xa = 1-gan
        if xa > .01:
            z = 1+1.1*gan
            with d.group(B[0], B[1], 0, z, anchor=B):
                hai = u > thieu-.1
                canh(d, B[0], B[1]+52, 52, 520, -120)
                if not hai:
                    q = mix(1.45, 2.05, ease(u, 0, nguoc))-.22*ease(u, nguoc, dem)
                    col = 1
                else:
                    q = mix(.30, -.12, ease(u, thieu, doi))+.16*ease(u, doi, D)
                    col = -1
                r = 178
                sx, sy = B[0]+r*cos(pi+q-.3), B[1]+r*sin(pi+q-.3)
                soc(d, sx, sy, q, (B[0]-2, B[1]-2), None, 1.0, duoi=.9 if not hai else .3, a=xa)
                R = 350
                if not hai:
                    carr(d, LUC, 13, B[0], B[1], R+90, -1.75, -.75, f=ease(u, thua, thua+.8), a=xa)
                    carr(d, XOAY, 20, B[0], B[1]+52, 130, 1.4, -.9, f=ease(u, nguoc-.4, nguoc+.4), a=xa)
                else:
                    carr(d, LUC, 13, B[0], B[1], R+60, pi+.32, pi-.45, f=ease(u, thieu+.6, thieu+1.5), a=xa)
                    carr(d, XOAY, 20, B[0], B[1]+52, 130, pi-1.0, pi+1.5, f=ease(u, doi-.2, doi+.7), a=xa)
        if gan > .01:
            d.rect("0A1814", 0, 0, 1080, 1920, a=.45*gan)
            s = mix(.6, 1, gan)
            with d.group(540, 900, 0, s):
                r = 170
                if gan > .5:
                    canh(d, 0, 0, r, 620, -170)
                    w = ease(u, van, van+.4)
                    t = mix(0, .30, ease(u, van+.45, tac))-.05*sin((u-van)*3)*w
                    ban_chan(d, 0, 0, r, t, w)
                    carr(d, LUC, 18, 0, 0, r+92, .35, 1.65, f=ease(u, van+.4, van+1.1))
                    carr(d, XOAY, 18, 0, 0, r*.56, 1.7, -.9, f=ease(u, tac, tac+.8))
