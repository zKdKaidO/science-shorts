from .studio import *
from .sneaker import player,sneaker
from .contact import touch,finger,pane

def khung1(img, add, u, D):
    with vector_layer(img) as d:
        if u<7.13:
            player(d,u,1.77)
            # The court shadow anchors the narration.
            dark(d,521,1367,963,287,.84)
        elif u<13.59:
            lab(d,u)
            touch(d,u,10.49)
        else:
            lab(d,u)
            slide=ease(u,13.59,14.21)
            pane(d,516,1076)
            stamp(d,sneaker,232-420*(1-slide),1076,s=.75)
            stamp(d,finger,902+260*(1-slide)-102*ease(u,14.38,15.83),1076,s=-1.16,sy=1.12)
            for x in (411,807):
                glow(d,x,1073,153,33,AQUA,.5+.41*sin(7*u))
        for t in [7.13,13.59]:
            glow(d,540,946,1130,1860,"3EC7DA",.36*exp(-110*(u-t)**2))
