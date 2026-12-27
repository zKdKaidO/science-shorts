from ..kitchen import *


def khung3(img, add, u, D):
    shift=T(3,"mình hạ")
    stage=ease(u,shift-.86,shift+1.27)
    x=lerp(524.,279.,stage)
    x2=lerp(1378.,777.,stage)
    r=lerp(262.,241.,stage)
    layer(img,3,u,(x,x2,r,0.))
    with vector_layer(img) as d:
        ring(d,x,971.,r*.39,r*.39,HEAT,sin(pi*ease(u,3.,6.12)),ease(u,3.,3.91))
        ring(d,x2,975.,99.,99.,SUN,sin(pi*ease(u,10.,12.9)),ease(u,10.,11.25))
        ring(d,x2-23.,830.,69.,38.,ICE,ease(u,12.3,13.4)*(1.-ease(u,D-1.,D)),ease(u,12.42,13.72))
    tag(img,"100 °C  ·  12 phút",x,656.,38,MILK,ease(u,.5,1.5))
    tag(img,"65 °C  ·  60 phút",x2,648.,38,ICE,ease(u,T(3,"sáu mươi"),T(3,"sáu mươi")+.66))
