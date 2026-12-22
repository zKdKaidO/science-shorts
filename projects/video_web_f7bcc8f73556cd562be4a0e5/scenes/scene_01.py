from ..chung import *


def khung1(img, add, u, D):
    da = at(1, "Đá ở đó")
    if u < da-.1:
        anh(img, "t2.jpg", u, -1, da+1, TRANH, focus=(.5, .76), zoom=(1., 1.1))
        return
    with vector_layer(img) as d:
        mat_lava(d, u, ease(u, da+.3, D))
