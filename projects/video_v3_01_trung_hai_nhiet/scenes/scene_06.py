from ..kitchen import *


def khung6(img, add, u, D):
    go=T(6,"lặp lại")
    lead=ease(u,go-1.11,go+.7)
    f=.125*ease(u,1.28,go+.03)+.87498*ease(u,go+.03,D-.24)
    x=lerp(508.,508.,lead)
    y=lerp(690.,509.,lead)
    R=lerp(298.,187.,lead)
    layer(img,6,u,(x,y,R,0.),temps(f) if u>1.3 else (.182,.57,.373,1.))
    with vector_layer(img) as d:
        hot=(f*8.)%1.<.5 and u>1.3
        ring(d,x,y,R+18.,R*1.194+18.,HEAT if hot else ICE,.88,(8*f)%1.)
        lum(d,x-.678*R,y-.566*R,9.,HEAT,lead)
        lum(d,x,y+.11*R,9.,ICE,lead)
        if lead>.83 and f>.02:
            with d.group(152.,863.,s=1.,sy=.05+.95*ease(lead,.83,.9999)):
                chart(d,0.,0.,724.,223.,f,u)
    if lead>.83:
        graph_labels(img,152.,863.,724.,223.,ease(u,go+.56,go+1.06),ease(u,go+2.28,go+2.82))
    tag(img,("100 °C" if hot else "30 °C"),x+R+94.,y+2.,42,HEAT if hot else ICE,1.-ease(u,D-1.4,D-.31))
    tag(img,str(min(8,int(8*f)+1))+" / 8",x-R-86.,y,44,MILK,ease(u,go+.58,go+1.10))
