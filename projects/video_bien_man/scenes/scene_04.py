from .art import *

def cycle_sea(d,t):
    sky(d,t)
    light(d,804,795,'FFAB54',465,455,.94)
    d.oval('FFFCCC/FFB335',804,793,100)
    for i in range(13):
        with d.group(804,793,r=i*tau/13+.06*t):
            d.line('FFDC72',7,(129,0),(161,0))
    d.shape('407E84/173F54',(-60,754),(93,896),(167,846),(449,1200),(-60,1330))
    d.shape('91C558/0D624D',(-60,893),(125,992),(418,1183),(-60,1250))
    d.line('69EBFF',19,(-30,920),(240,1085,-54,1051,316,1180))
    for j in range(3):
        pts=[(i,1138+j*38+(18-j*3)*sin(i/81+t*(1+j*.4)+j)) for i in range(-40,1150,24)]
        d.shape(('53D7D8/053568','23B5C4/062043','087FB3/064074/06142C')[j],*pts,(1160,1960),(-40,1960))
        d.line('8CF8FA',4,*pts,a=.8)
    i=np.arange(53)
    beads(d,(i*313+15*np.cos(t+i))%1100,1274+(i*89)%389+20*np.sin(i+t),7+i%8)
    evap(d,t,679,1120,240,390,ease(t,.25,1.44))
    x=625-ease(t,6.85,9)*420
    cloud=ease(t,5.9,7.9)
    for j in range(5):
        d.oval('F5FEFF/89C6DA',x+74*(j-2),760-76*sin(j*pi/4),82,66+31*sin(j*pi/4),cloud)
    dots(d,'85F3FF',36+(i*237)%302,819+(i*41+t*392)%181,3,ease(t,8.6,9.3),14)

def khung4(img,add,u,D):
    with vector_layer(img) as d:
        if u<11.61:cycle_sea(d,u)
        else:glass(d,u,1-ease(u,12.7,16)*.53,0,ease(u,13,14))
