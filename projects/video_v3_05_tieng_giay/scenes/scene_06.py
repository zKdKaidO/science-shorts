from .studio import *
from .sneaker import sneaker

def khung6(img, add, u, D):
    with vector_layer(img) as d:
        lab(d,u)
        if u<10.45:
            for i in range(2):
                y=830+307*i
                col=[AQUA,FIRE][i]
                show=1 if not i else ease(u,5.8,6.7)
                if show:
                    d.line(col,3,(139,y),(923,y),a=.28*show)
                    for j in range(11):
                        x=156+j*75
                        d.line(col,1.5,(x,y-54),(x,y+61),a=.3*show)
                        if not i:
                            d.rect(AQUA,x-6,y-44,12,88)
                    if i:
                        t=np.linspace(0,10,240)
                        d.line(col,5,*np.column_stack((156+75*t,y-57*np.cos(t*tau*4800/4830))),a=show)
                    glow(d,156+(u*.43%1)*750,y,90,103,col,.32*show)
        else:
            xx=507+32*sin(u*2)
            off=78*ease(u,15.7,18)
            pane_y=1012-off
            dark(d,521,pane_y,471,30)
            stamp(d,sneaker,xx,pane_y,s=.89)
            d.line(AQUA,4,(138,pane_y),(922,pane_y))
            speed=ease(u,16,18.4)
            t=np.linspace(0,1,312)
            yy=np.sin(t*tau*(5.5+7*speed)-5*u)*np.sin(t*pi)
            d.line(FIRE,6,*np.column_stack((124+772*t,1165+119*yy)))
            ripple(d,634,pane_y,u-15.91)
    if u<10.45:
        label(img,"4 830 ± 20 Hz",520,953,AQUA,48,ease(u,4.46,4.85))
        label(img,"4 800 ± 50 Hz",520,1264,"FFBE6E",48,ease(u,8.50,8.93))
