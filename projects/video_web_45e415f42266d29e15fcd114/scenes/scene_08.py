from ..chung import *


def khung8(img, add, u, D):
    nhac_, thuong, dap, lo, nghi, doi, chi_ = at(8, "nhấc viên"), at(8, "Thường nhắc"), at(8, "bị đập"), at(8, "đưa vào lò"), at(8, "để cái lò"), at(8, "Vật liệu đổi"), at(8, "chỉ bằng")
    ra = win(u, thuong-.1, doi-.2, .5)
    s, h = 54, 46
    HG, N = 5, 4
    with vector_layer(img) as d:
        san(d, u, 860)
        with d.group(-1150*ra, 0):
            C, R = (540, 1660), 430
            n = 0
            vs = []
            for j in range(HG):
                for i in range(N):
                    n += 1
                    x0, y0 = 170+i*4*s+(2*s if j % 2 else 0), 1300-j*h
                    q = pi*mix(1.06, 1.94, (i+.25+(.5 if j % 2 else 0))/N)
                    x1, y1 = C[0]+R*cos(q), C[1]-60+R*.52*sin(q)-j*h
                    cam = (i, j) == (1, HG-1)
                    t0 = doi-.1+.11*((HG-1-j)*N+i)
                    f = ease(u, t0, t0+.9)
                    if cam and u < doi:
                        y0 -= 90*ease(u, nhac_-.1, nhac_+.6)
                    x, y = mix(x0, x1, f), mix(y0, y1, f)-230*sin(pi*f)*(1-.5*j/HG)
                    vs.append((j if f in (0, 1) else 9, y1 if f == 1 else y0, x, y, (q+pi/2-tau)*f if f else 0, cam))
            for j, yy, x, y, r, cam in sorted(vs, key=lambda v: (v[0], v[1])):
                r = atan2(sin(r), cos(r))
                gach(d, x, y, r, s, h, CAM if cam else KINH, 1, 4, sang=.9 if cam and u > chi_ else 0)
        if ra > 0:
            with d.group(1150*(1-ra), 0):
                lua = ease(u, lo-.5, lo+.2)*(1-ease(u, nghi-.1, nghi+1.0))
                x, y = 760, 1540
                d.shape("2A1A14", (x-250, y), (x-250, y-330), (x-250, y-560, x+250, y-560, x+250, y-330), (x+250, y))
                d.shape("A85A42/7A3C2E", (x-240, y-8), (x-240, y-330), (x-240, y-548, x+240, y-548, x+240, y-330), (x+240, y-8))
                for j in range(6):
                    d.line("5E2A20", 5, (x-238, y-70*j-60), (x+238, y-70*j-60), a=.7)
                d.shape("1A0E0C", (x-140, y-8), (x-140, y-200), (x-140, y-350, x+140, y-350, x+140, y-200), (x+140, y-8))
                if lua > 0:
                    glow(d, "FF8A3A", x, y-150, 330, .7*lua)
                    for i in range(7):
                        X = x-108+36*i
                        H = (120+90*rnd(i)+30*sin(u*9+i*2))*lua
                        for c, k in (("F0502A", 1), ("FFB03A", .68), ("FFF0B0", .38)):
                            d.shape(c, (X-34*k, y-12), (X-40*k, y-12-H*k*.5, X-6*k, y-12-H*k*.6, X+8*sin(u*7+i), y-12-H*k), (X+20*k, y-12-H*k*.5, X+40*k, y-12-H*k*.4, X+34*k, y-12), a=lua)
                # chai rơi vỡ
                t = u-dap
                if t < 0:
                    with d.group(250, 1230+20*sin(u*2), .12*sin(u*2)):
                        d.shape("1A3A30", (-62, 170), (-62, -30), (-62, -80, -24, -90, -24, -130), (-24, -200), (24, -200), (24, -130), (24, -90, 62, -80, 62, -30), (62, 170))
                        d.shape("9AF0D0/4FB898", (-54, 162), (-54, -30), (-54, -74, -17, -86, -17, -130), (-17, -192), (17, -192), (17, -130), (17, -86, 54, -74, 54, -30), (54, 162), a=.92)
                        d.line("FFFFFF", 10, (-32, -20), (-32, 130), a=.7)
                else:
                    k = ease(u, lo-.2, lo+1.0)
                    for i in range(16):
                        q = i*2.4
                        v = 150+190*rnd(i)
                        tt = min(t, .5)
                        X, Y = 250+v*cos(q)*tt*1.3, min(1510, 1230+v*sin(q)*tt+1300*tt*tt+20*rnd(i, 2))
                        X, Y = mix(X, 760+100*(rnd(i, 3)-.5), k), mix(Y, 1470, k)-180*sin(pi*k)
                        with d.group(X, Y, q+3*tt+4*k):
                            d.shape("5FC8A8", (-26, 14), (0, -28), (24, 18), a=.95*(1-ease(k, .85, 1)))
                            d.line("FFFFFF", 4, (-26, 14), (0, -28), a=.8*(1-ease(k, .85, 1)))
