from .studio import *
from .contact import strips

def khung5(img, add, u, D):
    with vector_layer(img) as d:
        lab(d,u)
        # Stop at one patch, expanding the time plot out from under the marker.
        x=517
        y=943-165*ease(u,2.8,4.1)
        interval=.725
        t0=6.96
        rate=(u-t0)/interval
        with d.group(x,y):
            for j in (-1,0,1):
                yy=91*j
                alpha=1 if j==0 else 1-.81*ease(u,2.8,4.1)
                d.rect("B9FEE7/63F4DA/1BADB4",-401,yy-31,802,62,alpha)
                for k in range(4):
                    xx=246*((rate-j*.098+k+2.)%4-2)
                    a=alpha*ease(398-abs(xx),0,30)
                    if a>.02:
                        d.rect(INK,xx-18,yy-31,36,62,a)
            gate=ease(u,2.8,3.96)
            lit=exp(-108*(rate-round(rate))**2)
            glow(d,0,0,109,100,FIRE,lit*gate)
            if gate:
                d.oval("FF9747",0,-62,13,a=gate)
                d.line("FFE481",5,(0,-46),(0,-33),a=gate)
                d.line("FFF4C8",4,(-24,-24),(-24,24),(24,24),(24,-24),(-24,-24),a=gate)
        a=ease(u,6.7,7.28)
        b=ease(u,12.2,13.62)
        d.line(ICE,3,(138,1015),(906,1015),a=.46*a)
        if u>t0-.45:
            for i in range(12):
                v=t0+i*interval
                z=ease(u,v-.035,v+.15)
                xx=168+i*64
                if z>0:
                    d.line("5BCABE",2,(xx,970),(xx,1051+189*b),a=.53*z)
                    d.rect(AQUA,xx-6,1015-34*z,12,68*z)
                    glow(d,xx,1015,60,140,AQUA,.7*(1-z))
                    if u<v+.34:
                        d.line(FIRE,4,(x,y+43),(x+z*(xx-x),811+z*181),a=.71*(1-ease(u,v+.12,v+.33)))
            if b>0:
                pts=np.linspace(0,11,201)
                points=np.column_stack((168+64*pts,1194-61*b*np.cos(pts*tau*4800/4830)))
                d.line(FIRE,4,*points,a=b)
                glow(d,168+704*ease(u,14,16.61),1104,77,252,"FFB371",.32*b)
