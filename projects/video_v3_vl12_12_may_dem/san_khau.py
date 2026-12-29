"""Đồ họa theo thời gian cục bộ của bản giọng. Không thay đổi trạng thái khi tua."""
from pathlib import Path
from math import cos,sin,tau,pi,atan2,sqrt,hypot,exp,floor
from functools import lru_cache
import numpy as np
from core.engine import blit,text,F_B
from core.visual import vector_layer,stamp,ease,Surface,surface,dots
from tools.loi_doc import nhip_chu
from tools.visual_direction import phrase_start

GO=Path(__file__).parent
W=nhip_chu(GO/'voice')
@lru_cache(None)
def anchor(k,phrase):
    return phrase_start(W.get('%02d'%k,()),phrase)
def limit(x):return max(0.,min(1.,x))
def interp(x,a,b):return a+(b-a)*x
class Beat:
    def __init__(self,k,u,D):
        self.k,self.u,self.D=k,u,D
    def at(self,s,r):
        a=anchor(self.k,s)
        return float(a) if a is not None else r*self.D
    def __call__(self,s,r,w=.7,offset=0):
        a=self.at(s,r)+offset
        return ease(self.u,a,a+w)
    def walk(self,s,r,w=1,offset=0):
        return limit((self.u-self.at(s,r)-offset)/w)
AM='ffd669'
G='7ff6df'
ICE='e8faff'
IN='09182a'
R='ff674b'
STEEL='335166/e8f7fa/51778c'
COPPER='ffe2a1/c9803e/713b29'
WOOD='e2ae6a/a15d34/512827'
@lru_cache(None)
def material():
    return Surface("""#version 330
#include kit
in vec2 uv;
out vec4 f;
uniform float t;
float halo(vec2 p,vec2 c,vec2 s){vec2 h=(p-c)/s;return exp(-dot(h,h));}
void main(){
 vec2 p=vec2(uv.x,1.-uv.y)*vec2(1080.,1920.);
 vec3 c=mix(vec3(.018,.049,.096),vec3(.09,.302,.34),halo(p,vec2(564,793),vec2(703,566)));
 c+=vec3(.08,.09,.097)*halo(vec2(p.x+.69*p.y,p.y),vec2(725,712),vec2(207,529));
 for(int j=0;j<7;j++){
  float i=float(j);
  c+=vec3(.13,.12,.077)*halo(p,vec2(107.+910.*mod(i*.65,1.),900.+181.*cos(i*2.21)+8.*sin(t*.64+i)),vec2(10.+5.*i));
 }
 if(p.y>1097.){
  vec2 q=vec2((p.x-510.)*800./(p.y-384.),p.y);
  float n=noise(q*vec2(.002,.043));float a=.095*noise(q*vec2(.003,.155))+.065*sin(.62*q.y+16.*n)+n*.075;
  vec3 b=(vec3(.405,.217,.141)+vec3(1.,.85,.58)*a)*(.74+.4*halo(p,vec2(271,1120),vec2(490,301)));
  b*=1.-.36*exp(-pow(abs(mod(q.y,144.)-5.)/2.,2.));
  c=mix(c,b,smoothstep(1097.,1110.,p.y));
 }
 c*=1.-.77*smoothstep(1160.,1530.,p.y);c*=.57+.43*smoothstep(365.,665.,p.y);
 c+=.017*(hash(gl_FragCoord.xy)-.5); f=vec4(c,1.);
}""")
def arc(d,x,y,r,c=AM,w=4,a=1,h=None,start=0,end=tau):
    if a<=0 or abs(end-start)<.008:return
    if h is None:h=r
    j=np.linspace(start,end,48)
    d.line(c,w,*zip(x+r*np.cos(j),y+h*np.sin(j)),a=a)
def ray(d,x,y,X,Y,c=AM,w=6,a=1):
    L=hypot(Y-y,X-x)
    if L<2 or a<=0:return
    with d.group(x,y,r=atan2(Y-y,X-x)):
        t=min(w*3.2,L*.49)
        d.rect(c,0,-w*.5,L-t*.75,w,a=a)
        d.shape(c,(L-t,-t*.51),(L,0),(L-t,t*.51),a=a)
def hot(d,x,y,r,c=AM,a=1):
    if a<=0:return
    d.oval(c,x,y,4*r,k=3,a=.59*a)
    d.oval(c,x,y,r,a=a)
    d.oval('fffdd7',x-r*.11,y-r*.16,r*.55,a=a)
def _sphere(d,c,sign):
    d.oval(IN,2,4,33,a=.87)
    d.oval(c,0,0,32)
    d.oval('ffffff',-10,-14,20,14,k=3,a=.64)
    if sign:
        d.rect('fff2d1',-15,-3,30,6)
        if sign=='+':d.rect('fff2d1',-3,-15,6,30)
def ball(d,x,y,r,c='ffb568/ff5849/9d2548',sign='',a=1):
    stamp(d,_sphere,x,y,s=r/32,a=a,args=(c,sign))
SIL='f3feff/8db6c7/344861'
BLUE='a5fffc/2ab4c8/145898'
def screw(d,x,y,r=10):
    d.oval(IN,x,y+2,r)
    d.oval(STEEL,x,y,r)
    d.line('33505c',max(2,r*.25),(x-r*.53,y+r*.4),(x+r*.53,y-r*.4))
def draw(img,k,u,D):
    surface(img,material(),t=float(u))
    notes=[]
    def tag(s,x,y,size=43,c=ICE,a=1):
        if a>.02: notes.append((str(s),x,y,size,c,a))
    with vector_layer(img) as d:
        paint(d,tag,k,u,D,Beat(k,u,D))
    for s,x,y,size,c,a in notes:
        blit(img,text(s,F_B,size,(6,18,27)),x+2,y+3,a=a)
        blit(img,text(s,F_B,size,tuple(bytes.fromhex(c))),x,y,a=a)

def gauge(d):
    d.rect(IN,-99,-94,202,211)
    d.rect(STEEL,-111,-101,216,197,k=1)
    d.rect('355f75/18364d',-104,-90,202,172)
    for x in (-91,86):
        for y in (-76,70):screw(d,x,y,6)
    d.rect('011d27',-80,-55,157,84)
    d.rect('253238',-126,-49,24,110)
    d.rect(COPPER,-145,-67,22,146)
    d.rect('103d42',-149,-55,9,127)
    for n in range(6):d.rect('060e17',-68+n*24,47,14,11)
def rail(d):
    d.oval(IN,0,55,429,64,k=3)
    for j in (-1,1):d.rect(WOOD,322*j-53,10,106,56)
    d.rect(STEEL,-410,-32,820,69)
    for i in range(25):d.rect(IN,-342+i*28,-32,4,17 if i%5 else 43)
    for i in range(3):d.rect(AM,-347+i*280,-32,10,47)
def counter(d,tag,x,u,n,on):
    stamp(d,gauge,x,875)
    tag(n,x-2,860,52,G)
    # Nonzero background is independent of the active source.
    hot(d,x-144,870,10,G,.41+.57*max(0,sin(6*u))**6)
    if on:
        hot(d,178,872,21,AM,on)
        for j in range(5):
            t=(u*1.54+j*.2)%1
            hot(d,178+(x-325)*t,874+32*t*sin(7*j+3*u),5,AM,on)
    for j in range(4):
        t=(u*.74+j/4)%1
        xx=x-148+sin(11*j)*105*(1-t)
        yy=877-187*(1-t)
        hot(d,xx,yy,5,'c0d0d9',.6)
def rack(d,tag,x,y,p,q):
    # Linear height scale. A block of 20 pulses has the same height at both stops.
    h=350*p
    d.rect('17504c/1a353e',x-81,y-420,162,434)
    d.rect('f5d27c/e8a133',x-71,y-h-18,142,h)
    d.rect('bfd2dd/8b9db4',x-71+233*q,y-18,142,18)
    tag('20',x+233*q,y+40,39,ICE)
    tag(str(round(400*p)),x,y-h-61,52,AM)
def field(d,tag,u,k,b):
    # Section of the same solid angle on parallel screens at r and 2r.
    t=1 if k==6 else b('Nối dài',.43,2.39,-.56)
    j=1 if k==6 else b('bốn ô',.86,1.29,-.84)
    x,y=159,845
    hot(d,x,y,20)
    for side in [-1,1]:
        for v in [-1,1]:
            X=308+side*49;Y=v*102-side*18
            d.line('dcc080',4,(x,y),(x+X*(1+t),y+Y*(1+t)))
            f=(u*.62+side*.35+v*.21)%1
            hot(d,x+X*(1+t)*f,y+Y*(1+t)*f,7,G)
    for step in (2,1):
        a=j if step==2 else 1.
        xx=x+step*308
        for i in range(step):
            for v in range(step):
                xp=xx+(i-(step-1)*.5)*98
                yp=y+(v-(step-1)*.5)*204-(i-(step-1)*.5)*36
                border=[(xp+49*I,yp+J*102-I*18) for I,J in [(-1,-1),(1,-1),(1,1),(-1,1)]]
                d.shape('025866/37b3a8',*border,a=.58*a)
                d.line(G,5,*border,border[0],a=a)
        tag('r' if step==1 else '2r',xx,1141,45,ICE,a)
    if k==6:
        a=b('một ô',.35,1)
        m=467+357*a
        p=[(m+i*49,845-120*a+j*102-i*18) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
        d.shape('8e551e/ffa948',*p,a=.88)
        d.line('ffe7a3',6,*p,p[0])
        tag('400 ÷ 4 = 100',493,606,51,AM,b('Bốn trăm chia',.78))
def paint(d,tag,k,u,D,b):
    if k in (5,6):
        field(d,tag,u,k,b);return
    if k==4 and u>=b.at('Bạn nhìn từ',.77):
        field(d,tag,u,5,lambda *args:0.)
        return
    if k in (4,7):
        q=b('Bóc đoạn',.23,1.57) if k==4 else 1-b('Lắp lại',.52,1.25)
        x=388
        rack(d,tag,x,1085,1. if k==4 else .25,q)
        if k==4:tag('420 − 20',715,756,49,ICE,q)
        else:
            a=b('Lắp lại',.52)
            tag('100 + 20',700,708,48,ICE,a)
            tag('120',708,787,54,G,a)
            f=b('một phút',.76)
            stamp(d,gauge,766,979,.85,a=f)
            tag('117',766,966,43,G,f)
        return
    a=b('vạch hai',.2,1.42) if k==1 else 1-b('Kéo về',.32,1.2) if k==3 else 1
    x=602+280*a
    on=1 if k==1 else 1-b('biến mất',.79) if k==2 else b('xuất hiện lại',.92) if k==3 else 1-b('tắt cái chấm',.51)
    stamp(d,rail,520,1036)
    if k==1:
        tag('420',454,629,52,G,b('bốn trăm',.56))
        tag('210 ?',763,649,48,ICE,b('Một nửa',.83))
        n='?' if a>.5 else '420'
    elif k==2:
        f=b('đồng hồ',.25,4.08)
        n=['?','114','127','119','120'][min(4,int(f*4.1))]
        tag('105 ?',385,634,52,ICE,1-f)
        if on<.5:n='20'
    else:n='20' if on<.7 else '420' if k==3 else '120'
    counter(d,tag,x,u-.54 if k==8 else u,n,on)
    for i in range(2):tag(i+1,458+i*280,1110,40,AM)
    if k==3:
        a=b('màu xám',.72)
        d.rect('c0d1dd/8798a9',370,639,178,33,a=a)
        tag('20',600,655,41,ICE,a)
    if k==8:
        t=1-b('bài tính',.31)
        d.rect(STEEL,416,616,208,82,a=t)
        ray(d,355,837,506,721,G,6,t)
        ray(d,506,721,568,808,G,6,t)
        arc(d,738,875,52,G,6,1-on)
