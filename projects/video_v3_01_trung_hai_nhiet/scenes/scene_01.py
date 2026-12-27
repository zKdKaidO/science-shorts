from ..kitchen import *


def khung1(img, add, u, D):
    start=T(1,"Muốn luộc")
    lift=T(1,"vớt quả")
    cross=T(1,"chuyển sang")
    travel=ease(u,lift+.14,cross+.6)
    x=lerp(521.,285.,ease(u,start-1.,start+2.21))
    x=lerp(x,763.,travel)
    dip=ease(u,start+1.43,start+3.8)-ease(u,lift-.83,lift+.16)+ease(u,cross+.25,cross+1.13)
    y=817.+282*dip-31.*sin(travel*pi)+7.*cos(u*2.)
    layer(img,1,u)
    with vector_layer(img) as d:
        vessel_back(d,285.,1043.,u,True,1.)
        vessel_back(d,763.,1043.,u,False,0.)
        spoon(d,x,y,u,shift=sin(travel*pi))
        vessel_front(d,285.,1043.,True)
        vessel_front(d,763.,1043.,False)
        # Pulse the selected bath, never the type.
        ring(d,285.,1049.,188.,66.,MILK,.48*sin(ease(u,.7,3.35)*pi))
        ring(d,763.,1049.,188.,66.,MILK,.54*sin(ease(u,2.71,5.17)*pi))
    tag(img,"100 °C",285.,1185.,49,MILK,ease(u,1.46,2.19))
    tag(img,"30 °C",763.,1185.,49,MILK,ease(u,3.45,4.21))
