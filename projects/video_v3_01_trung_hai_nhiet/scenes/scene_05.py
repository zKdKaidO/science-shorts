from ..kitchen import *


def khung5(img, add, u, D):
    move=T(5,"sang nồi")
    cool=ease(u,move-.71,move+.74)
    onset=T(5,"nếu phần")
    after=ease(u,onset-1.,D-1.)
    x,y=515.+28.*sin(pi*cool),1061.-76.*sin(pi*cool)
    R=310.+16.*ease(u,8.6,13.8)
    layer(img,5,u,(x,y,R,1.-cool),(.99-.868*cool,.76-.24*after,.186+.21*after,1.))
    with vector_layer(img) as d:
        bokeh(d,u,1.-cool)
        flow(d,x,y,R,u,.86,HEAT,1.-cool,-1)
        flow(d,x,y,R,u,.964,ICE,cool,1.)
        flow(d,x,y,R,u,.458,SUN,ease(u,onset-.71,onset+.65),-1.,.43)
        ring(d,x,y+33.,44.,44.,SUN,ease(u,16.41,17.92),ease(u,16.72,18.11))
    tag(img,"100 °C",x,626.,40,HEAT,1.-cool)
    tag(img,"30 °C",x,626.,40,ICE,cool)
