from ..chung import *


def khung7(img, add, u, D):
    m1, m2, m3, m4_, den, toi, dieu, khi, tt, ca, thu, quay = at(7, "một, hai"), at(7, "hai, ba"), at(7, "ba, bốn"), at(7, "bốn"), at(7, "Cứ đến"), at(7, "tới hai"), at(7, "Điều đặc"), at(7, "Khi điều"), at(7, "thứ tự"), at(7, "Cả dãy"), at(7, "Thứ bạn"), at(7, "quay đầu")
    ng = u >= tt+.2
    T = [0, m1, m2, m3, m4_, m4_+.6, den+.4, toi, toi+.9, toi+1.8]
    F = [-.25, 0, 1, 2, 3, 3.9, 4, 5, 6, 7]
    if u < T[-1]:
        ph = np.interp(u, T, F)
    else:
        ph = 7+(u-T[-1])*2.0
    p = ph/4
    nh = ease(u, dieu-.2, dieu+.4)
    v = .30+.12*sin(u*.8)*0+.45*ease(u, khi, tt)
    with vector_layer(img) as d:
        nen(d, u, .85*ease(u, khi, tt+.4))
        for i in range(4):
            sang = int(ph+.001) % 4 == i and ph > 0
            c = (VANG, XANH, VANG, XANH)[i] if not ng else (XANH, VANG, XANH, VANG)[i]
            x = 195+230*i
            k = pop(u, .1+.08*i)
            with d.group(x, 830, 0, k*(1.1 if sang else 1)):
                rrect(d, "0C0A20", -98, -98, 196, 196, 40)
                rrect(d, c if sang else tone(c, -.58), -88, -88, 176, 176, 32)
        de(d)
        if u < ca-.2:
            a, b = gap(p, ng)
            z = 1
            cheo(d, 430, 1560, 1.15, a, b)
            kim_nhiet(d, 900, 1420, 330, v, nh, .55)
        else:
            q = ease(u, ca-.2, ca+.3)
            hang(d, u, nguoc=True, pha=p, al=1)
            x0 = 640
            x = troi(u, 0, 0, 0) if False else (mix(560, 760, ease(u, ca, quay-.1)) if u < quay-.1 else 760-90*(u-quay+.1)-14*sin((u-quay)*5))
            cham(d, x, 1190+10*sin(u*5), 42, q)
            if u > quay:
                arr(d, "FFFFFF", 16, (x-76, 1190), (x-190, 1190), a=ease(u, quay, quay+.3))
    for i in range(4):
        lab(img, str(i+1), 195+230*i, 830, 104, "14122E", ease(u, .3+.08*i, .6+.08*i), black=True)
