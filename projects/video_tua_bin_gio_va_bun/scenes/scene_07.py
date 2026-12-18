"""Trở lại bản đồ. Cuối phim trả hạt về đúng vị trí tiếp đáy."""
from math import sin
from core.visual import vector_layer, ease
from ..common import water, note, heading, grain, motes, shoal, window
from ..chart import chart


def khung7(img,add,u,D):
    if u<9.76:
        chart(img,u,.36*ease(u,2.1,5.57),ease(u,.2,1.99),ease(u,3.6,5.3))
        heading(img,'MÔ PHỎNG [BIỂN BẮC]',window(u,-.1,9.72))
        return
    z=ease(u,9.76,14.31)
    x=594-74*z
    y=1068-80*z
    r=48+38*z
    bed=y-11*(sin(x*.008+.4)+.42*sin(x*.027))
    water(img,u,-86,bed)
    with vector_layer(img) as d:
        motes(d,u,74,bed-100,32)
        shoal(d, u, 208+(u-9.76)*167,540,.59,.36)
        d.oval('180e10',x,y,r*2.5,r*.46,.84,3)
        grain(d,x,y-.85*r,r,8.79,ring=False)
    note(img,'Minh họa theo Chen và cộng sự, 2026')
