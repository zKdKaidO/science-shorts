"""Continuous, cue-timed cutaway of a single egg. y increases downward."""
from pathlib import Path
from functools import lru_cache
from math import cos, sin, pi, sqrt, atan2, exp, tau
from core.visual import Surface, surface, vector_layer, ease
from core.engine import text, blit, F_B
from tools.loi_doc import nhip_chu
from tools.visual_direction import phrase_start
import re

BASE = Path(__file__).parent
BG = Surface((BASE/"stilllife.frag").read_text(encoding="utf-8-sig"))
MILK = "fff7da"
ICE = "8bf1ff"
HEAT = "ffac6d"
SUN = "ffdb6d"

@lru_cache(None)
def voice():
    return nhip_chu(BASE/"voice")

@lru_cache(None)
def T(i, phrase):
    t = phrase_start(voice()[f"{i:02}"], phrase)
    if t is None:
        raise ValueError(f"Không tìm thấy cụm {phrase} trong khung {i}")
    return t

def layer(img,k,t,m=(0,0,0,0),n=(0,0,0,0)):
    surface(img,BG,t=float(t),mode=k,mov=tuple(float(v) for v in m),extra=tuple(float(v) for v in n))

def lerp(x,y,f):
    return x+(y-x)*f

def lum(d,x,y,r,col=SUN,a=1.):
    if a<=0: return
    d.oval(col,x,y,r*2.9,k=3,a=.36*a)
    d.oval('13303c',x,y,r+3.4,a=a)
    d.oval(col,x,y,r,a=a)
    d.oval(MILK,x-.1*r,y-.18*r,.47*r,a=a)

def arc(x,y,rx,ry,a,b,n=25):
    return [(x+rx*cos(a+(b-a)*i/n),y+ry*sin(a+(b-a)*i/n)) for i in range(n+1)]

def tag(img,s,x,y,size=39,col=MILK,a=1.):
    if a<=0: return
    ink=tuple(bytes.fromhex(col))
    blit(img,text(s,F_B,size,(9,31,38)),x+1,y+3,a=.92*a)
    blit(img,text(s,F_B,size,ink),x,y,a=a)

def ring(d,x,y,w,h,col,a,amount=1.,start=-pi*.45):
    if amount<=.01 or a<=0: return
    nodes=arc(x,y,w,h,start,start+tau*amount,60)
    d.line("092b38",12,*nodes,a=.79*a)
    d.line(col,5.4,*nodes,a=a)
    lum(d,*nodes[-1],8.2,col,a)

def steam(d,x,y,t,a):
    for j in range(4):
        pts=[]
        for i in range(17):
            q=i/16.
            dx=sin(5*q+t*1.75+j*.73)*18*(.3+q)
            pts.append((x-115+55*j+dx+q*24,y-20-226*q+11*sin(t*3+q+j)))
        d.line("fffae9",[20*sin(pi*i/16) for i in range(17)],*pts,a=a*(.085+.032*cos(t*2+j)))
    for j in range(7):
        q=(.19*t+j*.35)%1
        d.oval("ffe9cf",x-73+144*sin(8.9*j+q*.57),y-q*214,45+55*q,78+38*q,k=3,a=a*.146*sin(pi*q))

def spoon(d,x,y,t,shift=1.):
    with d.group(x,y,r=-.068*sin(3.24*t)):
        # Wooden grip, narrow metal neck and shadow
        with d.group(21.,41.,r=-.80,s=.818):
            d.rect("294252/a5b6bd/50666b",0,-9,367,27)
            d.rect("d1eaf2/839dac/40565b",0,-13,359,26)
            d.rect("ffffff",0,-10,320,3,a=.88)
            d.shape("965028/c37d4b/512c2e",(183,-15),(237,-17,324,-27,362,-24),
                (392,-24,392,24,362,24),(333,26,236,15,183,15))
            d.line("fcebaf",3,(202,-10),(324,-20,359,-16),a=.61)
            d.rect("f7f3e1/87949e/364556",181,-16,24,33)
            d.oval("203d48",349,0,11)
            d.oval("84a7a5",349,1,7.5)
        d.oval("344659",0,59,132,41)
        d.oval("f0ffff/a2bece/556878",0,52,132,40)
        d.oval("4c6571/b3c2c6/eaf4fa",0,47,120,32)
        d.oval("37211a",3,48,104,34,k=3,a=.8)
        # Ovate silhouette and pore marks follow the same coordinate frame.
        with d.group(0,-29,r=-.44+.071*sin(.73*t)):
            egg=((0,-118),(45,-118,89,-53,89,17),(89,76,48,111,0,111),(-48,111,-89,76,-89,17),(-89,-53,-45,-118,0,-118))
            d.shape("ffe5ae/d79558/814724",*egg)
            d.oval("fff6db",-29,-42,58,69,k=3,a=.9)
            d.line("eec395",3,*egg,a=.81)
            for j in range(45):
                a=j*2.40
                r=sqrt((j+.5)/45.)
                d.oval("874222",71*r*cos(a),101*r*sin(a),1.3+.66*sin(3.43*j),a=.42)
            d.line("934726",5,(-47,-19),(-37,-8),(-27,-23),a=.67)
        d.line("465d6c",13,*arc(0,48,128,38,.09,3.05,28))
        d.line("d9edf5",6,*arc(0,48,128,38,.09,3.05,28))
        for i in range(3):
            b=(t*1.44+i*.3)%1.
            d.oval("b5f6f9",i*43-36,93+b*b*176,4.,8.,a=shift*(1.-b))

def vessel_back(d,x,y,t,hot,st):
    d.oval("130f1b",x+25,y+285,309,107,k=3,a=.86)
    d.oval("381c1a",x,y+252,199,57)
    d.oval("b66c43/743828/462119",x,y+241,199,58)
    d.oval("462f26",x,y+238,193,51)
    for side in (-1,1):
        with d.group(x+side*177,y+61,s=side*.72,sy=.91):
            d.shape("66808a/384b52/202e3b",(0,-12),(37,-42,70,-44,77,-24),(94,8,52,39,5,42))
            d.shape("e5d3a8/c19d65/8f724a",(0,-4),(33,-27,61,-29,63,-16),(65,0,36,8,0,19))
            d.line("a3b7ba",5,(5,-12),(41,-36,60,-40,72,-29))
    d.oval("263d49",x,y,201,79)
    d.oval("d1d3c1/e2e9dd/718894",x,y-4,200,76)
    d.oval("3c5156/8ca5a0/c5ded5",x,y-2,186,65)
    d.oval("dcf8f8/7bbabc/4d9ca3" if hot else "b8ebf3/67bfcc/2192b0",x,y+10,184,55)
    d.oval("eefafa",x-9,y+6,147,44,a=.32,k=3)
    for j in range(20 if hot else 5):
        k=(t*1.45+j*.081)%1.
        dx=154*sin(j*45.439)
        dy=40*cos(j*24.)*sqrt(1.-(dx/165.)**2)
        if hot and j>4:
            d.oval("f8fff3",x+dx,y+dy+6,9*k+1,8*k+1,a=.86*sin(pi*k))
            d.oval("438997",x+dx,y+dy+7,7*k+.2,6*k+.2,a=.51*sin(pi*k))
        else:
            d.line("e8fffc",3.2,(x+dx-13,y+dy+9+3*sin(t*1.9+j)),(x+dx+10,y+dy+8+3*sin(t*1.9+j)),a=.64)
    if hot: steam(d,x,y,t,st)

def vessel_front(d,x,y,hot):
    with d.group(x,y):
        enamel="902431/f86649/912033" if hot else "125571/39b9c3/1a5672"
        pot=((-200,0),(-200,97,200,97,200,0),(187,195),(184,280,-184,280,-187,195))
        d.shape(enamel,*pot,k=1)
        d.shape("fff6ce",(-157,63),(-134,70),(-124,228),(-147,219),a=.21)
        d.line("fff3dc",7,(-168,52),(-158,186),(-156,205,-145,214),a=.45)
        d.shape("370b31",(-188,149),(-138,239,124,247,191,93),(187,201),(181,274,-180,271,-187,195),a=.125)
        d.line("ede0ac",4,(-191,151),(-170,243,170,243,191,151),a=.61)
        d.line("182f3b",17,*arc(0,1,198,74,0,pi,32))
        d.line("eafaf2",6,*arc(0,-5,198,74,.015,pi-.015,32))
        for j in (-1,1):
            d.oval("3a4856",j*174,83,7,9)
            d.oval("f9e7b1",j*174,81,5,6)
        d.oval("2d1420",0,142,128,57,k=3,a=.5)

def bokeh(d,t,a,baseY=1350):
    for i in range(35):
        q=(t*(.086+.016*(i%5))+i*.67)%1.
        x=540+534*sin(i*1.566+.02*sin(i+4*q))
        if abs(x-540)<300: continue
        y=baseY-823*q
        R=3+6*abs(cos(i*.417))
        d.oval("eefdfa",x,y,R,R,a=.34*a*sin(pi*q))
        d.oval("59a8b8",x+R*.08,y+.07*R,R*.72,R*.72,a=.5*a*sin(pi*q))

def arrow(d,x,y,ang,col,a,scale=1.):
    if a<.02:return
    with d.group(x,y,r=ang,s=scale):
        path=((-40,-6),(4,-6),(4,-18),(40,0),(4,18),(4,6),(-40,6))
        d.line("172934",6,*path,path[0],a=.92*a)
        d.shape(col,*path,a=a)

def flow(d,x,y,R,t,rr,col,opacity,direction,phase=0.,n=8):
    q=(.85*t+phase)%1.
    shift=(q-.5)*.242*direction
    for j in range(n):
        ang=(j+.5)*tau/n
        m,nm=cos(ang),sin(ang)
        r=(rr+shift)*R
        dx=r*m*(1+.13*nm)
        dy=r*nm*1.194
        arrow(d,x+dx,y+dy,atan2(dy,dx)+(pi if direction<0 else 0),
              col,opacity*(.76+.24*sin(q*pi)),R/322.)

def dots(d,x,y,R,t):
    for i in (-1.,1.):
        dx=i*.765
        dy=-.353
        lum(d,x+R*dx,y+R*dy,11+1.4*sin(3.*t),MILK)

def steam_reach(u,start,length=1.):
    return ease(u,start,start+length)

def chart(d,x,y,w,h,f,t,focus=0.,start=0.):
    # Qualitative curves, no absolute temperature or observed points.
    for j in range(8):
        xx=x+j*w/8.
        d.rect("ff935d",xx,y,w/16,h,a=.087)
        d.rect("79d4ee",xx+w/16,y,w/16,h,a=.076)
        d.line("7bafbd",1.8,(xx,y),(xx,y+h),a=.47)
    for i in range(5):
        d.line("a7dfde",1.55,(x,y+h*i*.25),(x+w,y+h*i*.25),a=.22)
    d.line("ceeff1",2.7,(x,y),(x,y+h),(x+w,y+h),a=.78)
    if f<=.01: return
    pts=[j/400 for j in range(int(f*400))]
    pts.append(f)
    def outer(r):
        z=(8*r)%1.
        return .855-.712*exp(-13*z) if z<.5 else .145+.708*exp(-13.*(z-.5))
    def center(r):
        return .473*(1.-exp(-7.6*r**1.27))+.014*sin(16*pi*r-.87)*ease(r,.11,.26)
    for fun,col in [(outer,HEAT),(center,ICE)]:
        curve=[(x+w*q,y+h*(.939-.986*fun(q))) for q in pts]
        a=.95 if col==ICE else 1.-.28*focus
        d.line("061824",12,*curve,a=.74*a)
        d.line(col,6.4,*curve,a=a)
        lum(d,x+w*(start or f),y+h*(.939-.986*fun(start or f)),9.2+1.42*sin(t*5.),col)
    cursor=x+w*(start or f)
    d.line(MILK,1.6,(cursor,y-4.),(cursor,y+h+5.),a=.76)

def temps(frac):
    z=(8.*frac)%1.
    rim=.944-.766*exp(-13*z) if z<.5 else .183+.76*exp(-13.*(z-.5))
    deep=.08+.457*(1.-exp(-7.6*frac**1.27))+.014*sin(16*pi*frac-.87)*ease(frac,.11,.26)
    return (rim,.31+.271*ease(frac,0,.263)+.117*sin(16*pi*frac-1.3),deep,1.)

def graph_labels(img,x,y,w,h,a,last=None):
    tag(img,"Sát vỏ",x+71,y-45,35,HEAT,a)
    tag(img,"Tâm",x+w-64,y-45,35,ICE,a)
    tag(img,"0",x,y+h+44,32,MILK,a)
    tag(img,"32 phút",x+w-48,y+h+44,32,MILK,a if last is None else last)

