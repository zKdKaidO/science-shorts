from .studio import *
from .contact import strips,fold

def khung4(img, add, u, D):
    with vector_layer(img) as d:
        lab(d,u)
        if u<4.52:
            z=1+.35*ease(u,2.3,4.4)
            with d.group(535,982,r=-.20+.2*ease(u,0,3.5),s=z):
                strips(d,u,758,7)
                if u>1.42:
                    d.line("FFE58D",5,(-273,-30),(-294,-30),(-294,30),(-273,30),a=.88)
                    d.line("FFE58D",5,(273,-30),(294,-30),(294,30),(273,30),a=.88)
        else:
            fold(d,u,u>10.38)
        for t in (4.52,10.38):
            glow(d,522,1000,950,808,"FFB77A",.50*exp(-84*(u-t)**2))
