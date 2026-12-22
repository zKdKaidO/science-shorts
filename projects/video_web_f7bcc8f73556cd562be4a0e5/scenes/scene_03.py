from ..chung import *


def khung3(img, add, u, D):
    hai, lui, con, gio, yeu = at(3, "hai đốm đèn"), at(3, "Mình lùi"), at(3, "chỉ còn phân biệt"), at(3, "Giờ làm sao"), at(3, "phần ánh sáng yếu")
    z = ease(u, lui, con+.8)
    s = exp(-3.9*z)
    q = ease(u, gio-.1, gio+.7)
    with vector_layer(img) as d:
        nen(d, u, sao=False)
        y = mix(1200, 1060, z)
        w = 200*s
        if s > .06:
            a = min(1, (s-.06)*8)
            d.rect("4A1C1C", 0, y+260*s, 1080, 1000, a=.9*(1-z)**2)
            e, f = ease(u, hai-.2, hai+.1), ease(u, hai+.4, hai+.7)
            bong(d, 540-190*s, y, w, e, blend("6E5A58", VANG, e))
            bong(d, 540+260*s, y+130*s, w*.42, .45*f, blend("6E5A58", "FFB868", f))
        if z > .75:
            a = ease(z, .75, .95)
            glow(d, VANG, 540, y, 130, a)
            d.oval("FFFFFF", 540, y, 17, a=a)
        if q > 0:
            # cột tổng ánh sáng: phần nhỏ nằm trên cùng
            rrect(d, "12060A", 160, 1300, 760, 170, 26, a=q)
            L = 720*q
            d.rect("FFD06A", 180, 1320, L*.955, 130, a=q)
            e = ease(u, yeu-.2, yeu+.4)
            d.rect(blend("FFD06A", CAM, e), 180+L*.955, 1320, L*.045, 130, a=q)
            dash(d, KEM, 7, (540, y+40), (540, 1290), a=q)
            if e > 0:
                X = 180+L*.978
                arr(d, CAM, 16, (X, 1620), (X, 1486), e)
                ring(d, CAM, 10, X, 1385, 42+5*sin(u*6), 96, a=e)
