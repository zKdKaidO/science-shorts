from ..chung import *


def khung6(img, add, u, D):
    td, so, neu, dem, phai, luc = at(6, "có tốc độ"), at(6, "ba mươi"), at(6, "Nếu đợi"), at(6, "chỉ đếm"), at(6, "Phải ghi"), at(6, "lúc từng")
    n = 8
    # hàng trên nghe mưa: nhanh hơn 35%; thời điểm nhú mầm trải trên cùng một trục
    T1 = [.18+.55*(i/(n-1))**.9 for i in range(n)]
    T2 = [t*1.35 for t in T1]
    thu = lambda i: (i*5+2) % n
    p = np.interp(u, [0, td-1, neu, dem+.5, D], [0, .02, .78, 1.12, 1.15])
    with vector_layer(img) as d:
        nen_mua(d, u)
        for r, (y, T) in enumerate(((900, T1), (1270, T2))):
            rrect(d, "06121C", 50, y-190, 980, 300, 34, a=.55)
            song = .8 if r == 0 else 0.
            d.rect("3E86A2/1F536E", 66, y-20, 948, 112, a=.75)
            d.line("E8FBFF", 5, *[(66+948*i/50, y-20+song*6*sin(i*.7-u*9)) for i in range(51)])
            if r == 0:
                for k in range(3):
                    f = (u*.8+k/3) % 1
                    d.line(SONG, 6, *arc(60, y+30, 80+900*f, -.24, .24), a=(1-f)*.6)
            for i in range(n):
                m = min(1, max(0, (p-T[thu(i)])*5))
                x = 118+121*i
                hat(d, x-10+song*2.4*sin(u*33+i), y+48, -.1+.2*rnd(i+r*9), .62, m)
                h = ease(u, phai, phai+.6)
                if h > 0 and p > T[thu(i)]:
                    # mốc rơi xuống trục thời gian
                    j = T[thu(i)]
                    f = ease(u, phai+.08*i, phai+.08*i+.9)
                    xa, ya = 90+860*j/1.05, 1530+(0 if r == 0 else 74)
                    X, Yy = mix(x+38, xa, f), mix(y-60, ya, f)
                    d.oval(MAM if r == 0 else "FFFFFF", X, Yy, 15, a=h)
        h = ease(u, phai, phai+.8)
        if h > 0:
            arr(d, "8FB6C4", 9, (70, 1567), (1010, 1567), f=h, a=.9)
    k = ease(u, so, so+.4)
    lab(img, "nhanh hơn 30–40%", 540, 1480, 60, MAM, k*(1-ease(u, neu-.2, neu+.3)), black=True)
