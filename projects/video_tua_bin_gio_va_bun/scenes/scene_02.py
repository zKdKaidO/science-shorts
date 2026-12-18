"""Chuyển từ cửa sông tới cận cảnh một hạt bùn."""
from math import sin
import numpy as np
from core.visual import vector_layer, ease, dots
from ..common import water, note, heading, window, grain, R, motes, shoal, arrows


def khung2(img,add,u,D):
    zoom=ease(u,2.32,3.51)
    run=ease(u,5.1,8.76)
    top=507-695*zoom
    bottom=1160+156*zoom
    water(img,u,top,bottom,top+290,.46,drift=82*u)
    x=135+345*ease(u,0,3.7)+207*run
    y=622+165*zoom+188*ease(u,3.92,5.15)+sin(3*u)*14
    with vector_layer(img) as d:
        if zoom<1:
            with d.group(-520*zoom,top):
                d.shape('7da865/49796d',(-75,-128),(88,-140,226,-70,341,-27),(482,0),(0,0))
                d.shape('78623b/3c3d2f',(-75,-62),(126,-53),(217,-24),(296,0),(-75,0))
                d.shape('cbad69/784526',(-80,90),(26,88),(174,240),(268,684),(-90,744))
        motes(d,u,top+71,bottom-90,118)
        shoal(d, u, 1120-147*u,964-384*zoom,.72,.34)
        k,i,j,m,n=R
        xx=(k*1460+139*u)%1460-215
        yy=top+141+(i-.5)*(115+xx*.41)+zoom*750
        wet=(xx>np.minimum(225,(yy-top-46)*.58)-520*zoom)&(yy>top+23)
        dots(d,'eaba7b',xx[wet],yy[wet],2+6*j[wet],.67)
        arrows(d,u,856+zoom*78,.94,.78*run)
        grain(d,x,y,17+61*zoom-38*run,u)
    heading(img,'[HẠT BÙN] TỪ SÔNG',window(u,0,2.62))
    note(img,'Hạt bùn phóng đại  /  Màu quy ước')
