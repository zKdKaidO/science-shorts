from ..chung import *


def khung1(img, add, u, D):
    dai, noi = at(1, "mũi khoan"), at(1, "Nơi mình")-.1
    if u >= noi:
        with vector_layer(img) as d:
            d.rect("000000", 0, 0, 1080, 1920)
        z = mix(1.5, 1.0, ease(u, noi, noi+1.6))
        the(img, "eu1.jpg", u, noi-1, D+2, JON, y=1110, w=1080, crop=(.14, .03, 1., .955), zoom=(1.0*z, 1.0*z), nen=False)
        with vector_layer(img) as d:
            k = ease(u, noi+1.3, noi+2)
            ring(d, AM, 9, 640, 1030, 46*k+8*sin(u*3)*k, a=k)
            d.oval(AM, 640, 1030, 9*k, a=k)
        return
    with vector_layer(img) as d:
        sao(d, u)
        moc(d, 820, 800, 150)
        z = mix(1, .72, ease(u, dai+.4, noi))
        with d.group(540, 1120, 0, z, anchor=(540, 1120)):
            P = [(-300, 1130), (-60, 1118), (140, 1136), (330, 1124), (520, 1140), (760, 1120), (980, 1134), (1400, 1122)]
            d.shape("F4FCFF/9CD3EE/2B6E9C", *P, (1400, 2500), (-300, 2500))
            d.line("FFFFFF", 9, *P)
            for i in range(9):
                x = 130*i+30*rnd(i)-80
                d.line("FFFFFF", 5, *[(x+18*sin(j*1.3+i*2), 1130+j*170) for j in range(9)], a=.22)
                d.line("4F97BE", 4, *[(x+60+14*sin(j*1.9+i), 1130+j*170) for j in range(9)], a=.25)
            L = np.interp(u, [0, .8, dai, noi], [60, 150, 420, 1500])
            d.rect("0E3650", 512, 1128, 56, L+10, a=.75)
            for i in range(int(L/34)+1):
                y = 1128+i*34+(u*160) % 34-34
                if 1120 < y < 1120+L-20:
                    d.line("FFE2C0", 9, (516, y+22), (564, y))
            d.line("C7D3DE", 16, (540, 900), (540, 1118+L))
            d.shape("FFB070/E0652E", (508, 1112+L), (572, 1112+L), (540, 1184+L))
            # giàn
            for s in (-1, 1):
                d.line("20344A", 20, (540+s*150, 1132), (540+s*34, 800))
                d.line("E8743C", 11, (540+s*150, 1132), (540+s*34, 800))
                d.line("E8743C", 8, (540+s*122, 1050), (540-s*62, 880), a=.9)
            rrect(d, "20344A", 480, 770, 120, 60, 12)
            rrect(d, "FFC58A/E8743C", 486, 776, 108, 48, 10)
            rrect(d, "20344A", 662, 1040, 130, 92, 14)
            rrect(d, "DDE8F0/8FA6BA", 670, 1048, 114, 76, 10)
            d.oval(AM, 700, 1080, 12, a=.6+.4*sin(u*8))
