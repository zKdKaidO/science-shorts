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

def cluster(d,x,y,s=1,apart=0,close=0):
    with d.group(x,y,s=s):
        for j in range(4):
            a=(j//2)*2-1
            r=(j%2)*2-1
            x=interp(apart,37*a,a*(174+r*52))
            y=interp(apart,37*r,0)
            if j<2:ball(d,x,y,37,sign='+')
            else:ball(d,x,y,37,SIL)
            if close:arc(d,x,y,44,AM,4,close)
def face(d):
    d.oval(IN,9,196,357,42,k=3,a=.91)
    d.rect('102435/1b4762/0d2c4e',-217,-70,434,257)
    d.rect(COPPER,-248,144,496,36)
    d.rect('142233',-234,175,468,18)
    d.rect(STEEL,-38,-180,76,99,k=1)
    for j in [-185,185]:screw(d,j,159,9)
    for rad,c in [(165,IN),(158,COPPER),(145,IN),(140,'fff6d4/f4d8a4/c6966d')]:
        d.oval(c,0,-8,rad)
    for j in range(33):
        with d.group(0,-8,r=(-16+j)*.077):
            d.rect('3b1d21',-2,-129,4,21 if j%4==0 else 12)
    d.oval('42291f',0,58,11)
def scale(d,x,y,q,r,s=1,extra=False,open_=0):
    with d.group(x,y,s=s):
        stamp(d,face,0,0)
        if q>.05:
            with d.group(0,12,r=.34):
                d.rect('286e75',-5,-148,10,34,a=q)
        with d.group(0,12,r=interp(q,-1.14,.34)-.31*r):
            d.shape('d53827/8c231e',(0,-133),(11,15),(-10,15))
        screw(d,0,12,16)
        with d.group(0,-185+9*r,r=-open_*.08):
            d.shape(STEEL,(-280,-15),(280,-15),(260,21,187,32,0,30),(-187,32,-260,21,-280,-15))
            d.oval('0b2435',0,-15,280,23)
            d.oval('7b9fa9/accad0',0,-15,258,18)
def well(d):
    d.oval(IN,0,171,438,54,k=3)
    d.shape(WOOD,(-420,-143),(-315,-143),(-235,172,235,172,315,-143),(420,-143),(420,185),(-420,185))
    d.line('ffe0a8',12,(-420,-143),(-315,-143),(-235,172,235,172,315,-143),(420,-143))
    for j in range(4):
        y=10+j*15
        d.line('6c301e',4,(-417,-125+y),(-324,-125+y),(-225,174+y,225,174+y,324,-125+y),(414,-125+y),a=.46)
def paint(d,tag,k,u,D,b):
    if k in (1,2,6,7,8):
        if k==1:q,r,a=b('cộng hết',.36),b('kim cân',.86),1-b('ghép cả bốn',.56,1.6)
        else:q,r,a=1,1,0
        if k==2:a=b('Lần đầu',.58)-b('Lần sau',.74)
        main=468 if k in (1,2,8) else 340
        z=.98 if k in (1,2,8) else .81
        x,y=main,937
        scale(d,x,y,q,r,z,open_=sin(min(1,u/3)*pi) if k==2 else 0)
        cluster(d,x,y-z*(274-38*a)+9*r,z,a)
        if k==2:
            for j in range(2):
                cue=b(['hai viên đỏ','hai viên xám'][j],[.24,.33])
                tag(['2 p','2 n'][j],x-214+434*j,643,46,AM if j==0 else ICE,cue*(1-a))
            arc(d,x,676,108,AM,5,b('Lần sau',.75))
        elif k==1:
            dt=b.walk('cân riêng',.25,2.8)*4
            if 0<dt<4:
                col=int(dt)
                X=x+z*[-122,-226,122,226][col]
                arc(d,X,y-z*236,45,AM,6,sin(dt*pi)**2)
            t=b('ghi lên',.4,.78)
            with d.group(803,887+(1-t)*464,r=.08):
                d.rect('4f2d25',-132,-102,271,220)
                d.rect('fff9dc/e8cf9c',-139,-113,270,218)
                d.rect(STEEL,-50,-132,95,34)
            tag('4,031883 u',802,880,34,IN,t)
            tag('4,001506 u',799,1054,39,G,r)
        elif k==8:
            e=1.-b('Đổi về',.53,1.2)
            arc(d,x,681,261,BLUE.split('/')[1],4,e,h=115)
            for j in range(2):
                t=u*.64+pi*j
                ball(d,x+261*cos(t),681+115*sin(t),23,BLUE,'-',e)
            tag('He' if e>.4 else '⁴He²⁺',795,790,59,G)
            tag('4,00260 u' if e>.4 else '4,001506 u',798,902,35,AM)
            tag('28,3 MeV',797,1015,45,ICE,1-e)
        elif k==6:
            f=b('hệ thức',.32)
            tag('E₀ = mc²',766,689,57,G,f)
            d.rect('144855',603,799,110,236,a=f)
            d.rect('20697a',789,799,110,236,a=f)
            z=b('thấp hơn',.8,1.3,-.36)
            for j in range(2):
                h=228-94*z
                X=611+j*188
                d.rect(COPPER,X,1035-h,94,h,a=f)
                tag('m' if j==1 else 'E₀',X+47,1096,40,ICE,f)
            # Matched levels, two states compared on the dial.

        else:
            t=b('độ hụt khối',.2)
            tag('4,031883 u',768,635,44,G)
            tag('− 4,001506 u',741,717,43,ICE)
            d.rect('e2bc7e',601,784,315,4)
            tag('≈ 0,030377 u',744,852,42,AM,t)
            w=b('tám phẩy',.77)
            ray(d,755,907,755,986,AM,6,w)
            tag('28,3 MeV',755,1068,52,AM,w)
    elif k==3:
        p=b('Kéo hai viên',.34,1.9)
        h=25*sin((u*4.05))**2*p+27*p
        for j in (-1,1):
            x=513+(245+h)*j
            d.rect(STEEL,min(x,513+52*j),847,193+h,27)
            arc(d,x+52*j,860,60,COPPER.split('/')[0],17)
            ray(d,x,734,x+109*j,734,G,9,p)
        cluster(d,513,855,1.6)
        arc(d,513,855,178,'ffb563',7,p)
        t=b('món đồ chơi',.85)
        ball(d,520-300*(1-t),1141-105*sin(t*pi),33,BLUE,a=t)
    elif k==4:
        stamp(d,well,517,899)
        h=b('nâng nó',.35,1.71,-.51)
        v=max(0,u-b.at('thả cho bi',.44))
        m=0 if h<=0 else h*exp(-v*.21)*cos(2.46*v)
        dx=412.5-292.5*m*m
        dy=472.5*m
        x=517-m*(412.5-97.5*m*m)+42*dy/hypot(dx,dy)
        y=992.25-236.25*m*m-42*dx/hypot(dx,dy)
        ball(d,x,y,38,BLUE)
        if v>5:
            for j in range(3):
                X=490+28*j
                d.line('fbb45c',5,(X,912),(X+24,887,X-21,861,X,835),a=.55*min(1,v-5))
        if v<=.03:ray(d,514,925,244,644,AM,7,b('nâng nó',.33))
    elif k==5:
        t=b('năng lượng thấp',.48,1.6,-.9)
        y=693+306*t
        x=476
        for j in range(2):d.line('ffd989',5,(158,769+306*j),(896,769+306*j),a=.62)
        cluster(d,x,y,1,1-t)
        tag('E₀',860,686,55,G)
        for i in range(3):
            t1=b.walk('bức xạ',.66,2,i*.43)
            a=sin(t1*pi)
            X=x+120+310*t1;Y=y-72-328*t1
            if a>.01:
                d.line(AM,6,*[(X-q,Y+q+sin(q*.18)*12) for q in range(100)],a=a)
                hot(d,X,Y,10,AM,a)
