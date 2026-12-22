from ..chung import *


def khung7(img, add, u, D):
    dai, nua, do, nang, dotai, may, dau_ = at(7, "dài hai"), at(7, "nửa giờ"), at(7, "Đến lúc"), at(7, "bốn trăm"), at(7, "đỡ được"), at(7, "máy đo"), at(7, "Cây cầu chịu")
    with vector_layer(img) as d:
        ban_ve(d, u)
        ke(d)
        p = np.interp(u, [.2, nua+1.0], [0, 6])
        lop = int(p)
        P = [(980-880*i/30, 985) for i in range(31)]+list(VOM)
        c = VUA
        if u < do-.2:
            with d.group(0, 0):
                w = 12+3.6*min(lop+1, 6)
                if lop > 0:
                    cau(d, 12+3.6*lop, c)
                f = p-lop
                if f > 0 and lop < 6:
                    segs = [DECK[::-1], VOM]+list(NAN)
                    n = len(segs)
                    k = f*n
                    for i, Q in enumerate(segs):
                        g = min(1, k-i)
                        if g > 0:
                            R = part(Q, g)
                            d.line(tone(c, .35), 12+3.6*(lop+1), *R)
                            if g < 1:
                                x, y = R[-1]
                    but(d, x if k < n else 540, y if k < n else 985, 0, .72, 1, a=1-ease(u, do-.7, do-.3))
        else:
            cau(d, 33.6, c)
        a = win(u, dai-.2, do, .4)
        d.line("FFFFFF", 9, (100, 1520), (980, 1520), a=a)
        for x in (100, 980):
            d.line("FFFFFF", 9, (x, 1492), (x, 1548), a=a)
        tai(d, u, dotai-.2, 0, 7, 3, 966)
        k = pop(u, may-.3)
        if k > 0:
            with d.group(540, 1300, 0, k):
                d.oval("0C1626", 0, 0, 118)
                d.oval("F6F2E8", 0, 0, 104)
                for i in range(11):
                    q = pi*.8+pi*1.4*i/10
                    d.line("33424E", 6, (86*cos(q), 86*sin(q)), (68*cos(q), 68*sin(q)))
                q = pi*.8+.05+.05*exp(-max(0, u-may)*1.4)*sin(u*17)
                d.line("E8453A", 10, (0, 0), (78*cos(q), 78*sin(q)))
                d.oval("33424E", 0, 0, 13)
    lab(img, "2,3 m", 540, 1590, 72, "FFFFFF", win(u, dai-.1, do, .3), black=True)
    lab(img, "≈ 30 phút in", 540, 1700, 62, CAM, win(u, nua-.2, do, .3), black=True)
    lab(img, "cầu ≈ 410 kg", 290, 1590, 58, "FFFFFF", ease(u, nang, nang+.4), black=True)
    lab(img, "tải > 900 kg", 790, 1590, 58, CAM, ease(u, dotai+.4, dotai+.8), black=True)
