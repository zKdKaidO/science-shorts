from ..kitchen import *


def khung7(img, add, u, D):
    when=T(7,"sáu mươi bảy")
    out=ease(u,13.,D-.81)
    x=lerp(514.,334.,out)
    y=855.
    R=203.+12.*cos(u*.52)
    f=.50+.498*(u/D)
    layer(img,7,u,(x,y,R,0.),temps(f))
    with vector_layer(img) as d:
        ring(d,x,y+R*.111,R*.43,R*.43,ICE,.76,ease(u,1.5,4.))
        chart(d,143.,1216.,740.,199.,1.,u,1.,f)
        if out>.17:
            with d.group(738.,839.,s=.475*ease(out,.17,.98)):
                vessel_back(d,0,0,u,False,0.)
                vessel_front(d,0,0,False)
        lum(d,x-.712*R,y-.467*R,9.+2.*sin(5*u),HEAT,ease(u,7.,8.34))
    graph_labels(img,143.,1216.,740.,199.,ease(u,.05,.66))
    tag(img,"≈ 67 °C",x,y+R*.111,38,ICE,ease(u,when-.4,when+.48))
    tag(img,"?",738.,902.,42,MILK,ease(out,.51,.97))
