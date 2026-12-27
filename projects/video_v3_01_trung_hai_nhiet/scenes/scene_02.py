from ..kitchen import *


def khung2(img, add, u, D):
    light=T(2,"lòng trắng")
    yolk=T(2,"lòng đỏ")
    close=T(2,"hai phần ấy")
    z=.939+.076*ease(u,.46,light)+.078*ease(u,yolk,yolk+1.46)-.135*ease(u,close,close+1.88)
    spread=158.+56.*ease(u,.1,light)
    twist=.035*sin(.51*u)
    layer(img,2,u,(z,spread,0.,0.))
    with vector_layer(img) as d:
        with d.group(517.,790.,s=z,r=twist):
            a=ease(u,light-.28,light+.84)*(1.-ease(u,yolk-1.,yolk-.21))
            b=ease(u,yolk-.42,yolk+.53)*(1.-ease(u,close-.21,close+1.))
            ring(d,-spread-23.,-184.,72.,44.,ICE,a,ease(u,light-.17,light+.89))
            ring(d,spread+11.,82.,118.,118.,SUN,b,ease(u,yolk-.22,yolk+1.11))
            both=ease(u,close+.8,close+1.84)
            lum(d,-spread-45.,-177.,13.,ICE,both)
            lum(d,spread+12.,74.,13.,SUN,both)
            d.line("fff4cf",3.,(-spread-45.,-177.),(-154.,-385.,265.,-336.,spread+12.,74.),a=.66*both)
            # The tiny garnish leaves are behind the focal highlights.
            for j in range(6):
                a0=-1.563+j*.089
                xx=cos(a0)*349
                yy=sin(a0)*349
                with d.group(xx,yy,r=1.39+j*.95):
                    d.oval("103228",2.,5.,15.,33.,a=.58)
                    d.shape("aad74b/378047",(0,-28),(19,-7,19,12,0,28),(-19,12,-19,-7,0,-28))
                    d.line("cce981",1.3,(0,-21),(0,22))
