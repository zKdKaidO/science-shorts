from ..kitchen import *


def khung4(img, add, u, D):
    show=T(4,"nhiệt cần")
    zoom=ease(u,show-1.,show+1.5)
    a=ease(u,T(4,"sát vỏ")-.42,T(4,"sát vỏ")+.71)
    b=ease(u,T(4,"Rồi lớp")-.84,D-.43)
    x,y=518.,779.
    R=260.+68.*zoom-18.*b
    layer(img,4,u,(x,y,R,1.),(.6+.38*a,.14+.56*b,.081+.144*b,zoom))
    with vector_layer(img) as d:
        bokeh(d,u,1.,1277.)
        glow=sin(pi*ease(u,show,10.5))
        ring(d,x-5,y-9,R*1.07,R*1.262,HEAT,glow,ease(u,show,show+1.8))
        flow(d,x,y,R,u,.854-.37*b,SUN,ease(u,show+1.,show+2.),-1)
