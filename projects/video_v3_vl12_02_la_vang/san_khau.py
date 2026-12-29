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

def dial(d):
    d.oval('020d1b',13,38,454,346,a=.93,k=3)
    for r,y,c in [(326,15,'40251a/271922/140d13'),(325,0,COPPER),(311,0,'3c2524'),(301,0,'11242d/093444/081023')]:
        d.oval(c,0,y,r)
    arc(d,0,0,282,'6f8c95',3,.6)
    arc(d,0,0,271,'92c0c3',2,.34)
    for i in range(72):
        with d.group(r=tau*i/72):
            d.rect('c2ddca',280,-2,17 if i%3==0 else 7,3,a=.77)
    for i in range(4):screw(d,316*cos(pi*.25+pi*.5*i),316*sin(pi*.25+pi*.5*i),8)
    d.rect(STEEL,-391,-36,127,72)
    for x in (-380,-365,-350,-335):d.rect('4c545e/242830/563322',x,-39,6,78)
    d.rect(COPPER,-264,-24,43,48)
    d.oval(IN,-221,0,10,23)
    d.oval(AM,-220,0,5,8)
    # Narrow wrinkled foil on a fork, viewed along its broad face at a shallow angle.
    for side in (-1,1):
        d.rect(STEEL,-11,side*114-28,22,56,k=1)
        d.rect(COPPER,-38,side*138-9,76,18)
        screw(d,0,side*138,7)
    d.shape('ffc74d/ffe385/b65f20',(-10,-121),(16,-100),(15,120),(-11,104),k=1)
    d.line('fff2a2',3,(-6,-115),(-4,-61),(4,-18),(-2,43),(3,110))
    d.line('b06520',2,(11,-100),(8,-65),(12,-22),(8,32),(12,119))
def catcher(d):
    d.rect(STEEL,-19,-34,52,68)
    screw(d,14,0,10)
    d.rect(COPPER,-32,-61,18,122)
    d.rect('176f60/acec8e/208469',-51,-56,22,112,k=1)
    for y in [-59,49]:d.rect(STEEL,-55,y,32,11)
def shell(d):
    d.oval('497ab2/1b4561/071831',0,0,265,k=2,a=.75)
    arc(d,0,0,265,'91e1ff',3,.58)
    arc(d,0,0,213,'97edee',3,.13)
    arc(d,0,0,134,'97edee',3,.15)
def nucleus(d):
    for j in range(10):
        r=24*sqrt(j/9)
        ball(d,r*cos(j*2.4),r*sin(j*2.4),11,SIL if j%3==1 else 'ffca6b/ff573b/952448')
    d.rect('fff6ab',-15,-3,30,6)
    d.rect('fff6ab',-3,-15,6,30)

def track(d,pts,c,t,alive=True,w=4):
    if t<=.001:return
    q=t*(len(pts)-1)
    j=int(q)
    cur=pts[j]+(pts[min(len(pts)-1,j+1)]-pts[j])*(q-j)
    if j>=1:d.line(c,w,*pts[:j+1],a=.81)
    if alive:hot(d,*cur,11,c)
def curve(b,q=.62):
    # Classical Rutherford trajectory. s = x + r, r is distance to central charge.
    s=np.geomspace(b*b/(2*370),q*b,78)
    y=b+17*s/b
    x=.5*(s-y*y/s)
    p=np.column_stack((x,-y))
    l=np.cumsum(np.r_[0.,np.sqrt((np.diff(p,axis=0)**2).sum(axis=1))])
    return np.column_stack([np.interp(np.linspace(0,l[-1],90),l,v) for v in (x,-y)])
def paint(d,tag,k,u,D,b):
    if k<=3 or (k==8 and u>=b.at('Bạn kéo màn',.56)):
        with d.group(510,863,s=.955):
            stamp(d,dial,0,0)
            theta=-.79*(1-b('kéo màn',.88,1.0)) if k==1 else -.33*b('Nhích màn',.37,1.1)-2.11*b('Kéo màn',.74,2.1) if k==2 else -2.44 if k==3 else -2.44*(1-b('Bạn kéo màn',.56,1.75))
            stamp(d,catcher,310*cos(theta),310*sin(theta),r=theta)
            r=np.arange(56)
            t=.032*np.sin(8.16*r)*(1+r/24)
            n=round(min(1,u*.18)*55) if k==2 else 55 if k!=1 else 0
            if n:
                dots(d,AM,(273+r[:n]%4*5)*np.cos(t[:n]),(273+r[:n]%4*5)*np.sin(t[:n]),3.9)
            if k==1 or (k==2 and theta>-.4) or (k==8 and theta>-.08):
                mult=1.3 if k!=2 else 3.1
                for j in range(3):
                    t=(u*mult+j/3)%1
                    x=-215+471*t
                    y=sin(j*5+u)*13
                    if x>0:y+=x*sin(theta)*(.8 if k==2 else .025)
                    d.line(AM,4,(max(-215,x-54),y),(x,y),a=.55)
                    hot(d,x,y,7,AM)
                    if t>.9 and theta>-.33:hot(d,252,y,15,G,(t-.9)*10)
            if k>=3:
                t=1 if k==8 else b('Kìa',.12,.36,-.3)
                x,y=259*cos(-2.44),259*sin(-2.44)
                if k==3:
                    d.line(ICE,3,(0,0),(186,0),a=.45)
                    d.line(ICE,3,(0,-181),(0,0),a=.4)
                    d.line(ICE,3,(0,-32),(32,-32),(32,0),a=.6)
                    d.line(AM,6,(-216,-9),(-40,-9),(-16,-17,-18,-36,-60,-66),(x,y),a=t)
                    hot(d,x,y,23,G,t*(.76+.24*cos(u*4)))
                    if t>.1:arc(d,0,0,124,AM,5,b('góc vuông',.29),start=-2.44,end=0)
                if t>.05:
                    hot(d,281*cos(-2.44),281*sin(-2.44),7,G,t)
                    arc(d,x-18,y-12,38,AM,4,t*(.74+.25*sin(3*u)))
                if k==8 and theta>-.02:ray(d,-287,-266,x-37,y-38,G,6)
        if k==3:tag('Geiger  ·  Marsden',511,1071,35,ICE,b('Geiger',.48))
        return
    if k==5 and u<b.at('Thử gom',.79):
        with d.group(509,856):
            for j in range(5):
                x=-330+j*165
                stamp(d,shell,x,0,.297)
                for z in range(4):
                    ball(d,x+47*cos(z*1.57+.67),48*sin(z*1.57+.67),11,sign='+')
            for j in range(3):
                x=np.linspace(-415,415,84)
                y=23*(j-1)+13*np.sin(x*.018+j)+x*.058*(j-1)
                track(d,np.column_stack((x,y)),[AM,ICE,G][j],limit((u-j*1.6)/4))
            ray(d,-246,-119,-103,-154,G,6,b('lệch lên',.37))
            ray(d,40,143,190,180,AM,6,b('lệch xuống',.43))
        return
    with d.group(524,855):
        stamp(d,shell,0,0,s=.89+.11*b('nguyên tử',.05) if k==4 else 1)
        a=b('Thử gom',.79,1.65) if k==5 else 0 if k==4 else 1
        if a<1:
            spread=(1-a)*(.24+.76*b('trải đều',.53,1.75) if k==4 else 1)
            for j in range(17):
                r=222*sqrt((j+1)/17)*spread
                x,y=cos(j*2.4)*r,sin(j*2.4)*r
                ball(d,x,y,18,sign='+',a=1-a)
        if a>0:stamp(d,nucleus,0,0,s=.59 if k in (7,8) else 1.,a=a)
        if k==4:
            t=b.walk('bay nhanh',.75,2.25,-.6)
            x=np.linspace(-410,405,84)
            track(d,np.column_stack((x,-41-.054*np.maximum(x+175,0))),AM,t)
            if t<.001:ball(d,-380,-41,22,'ffe389/f5a023/a95510','+')
        if k==6:
            start=b.at('lao thẳng',.23)
            stop=b.at('Dừng hình',.68)
            end=b.at('Thả ra',.88)
            t=limit((u-start)/max(stop-start,.4))
            q=limit((u-end)/max(.5,D-end-.33))
            x=-106-291*((1-t)**2+q*q)
            for j in range(10):
                if t*9>=j:d.oval(AM,-106-291*(1-j/9)**2,0,4.5)
            if x< -33:ray(d,x-20,0,x-38-99*t*t*(1-q),0,R,7,min(t*6,1))
            ball(d,x,0,17,'ffe389/f5a023/a95510','+')
            gap=b('Dừng hình',.67)*(1-b('Thả ra',.88))
            arc(d,-63,0,34,AM,4,gap)
        if k in (7,8):
            paths=[curve(12,18),curve(83,9),curve(150,5.35)]
            for j,pts in enumerate(paths):
                t=1. if k==8 else b.walk(['nâng đường ngắm','Nâng thêm','càng dễ'][j],[.04,.37,.67][j],2.5 if j!=2 else 2.)
                track(d,pts,[G,AM,'c0daf6'][j],t,t<1)
            if k==8:arc(d,0,0,55,AM,5,.73+sin(u*4)*.23)
    if k==8:tag('Rutherford',517,1053,43,AM,b('Rutherford',.14))
