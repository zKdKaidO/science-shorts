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

def collector(d):
    d.rect(IN,-69,-71,150,144)
    d.rect(WOOD,-68,-76,146,138)
    d.rect(COPPER,-72,-70,136,126)
    d.rect('07172a/193949',-57,-55,111,95)
    d.rect(STEEL,-79,-75,16,140,k=1)
    d.rect('051729',-77,-43,11,79)
    for x in (-57,53):
        for y in (-62,47):screw(d,x,y,6)
def plate(d,up):
    d.rect('05172a',-216,-35,432,79)
    d.rect(STEEL,-215,-41,430,76)
    d.rect('176aa9/123351' if up else 'e05942/af2b39',-205,-33,410,59)
    for i in range(7):
        x=(i-3)*59
        d.rect(ICE,x-15,-7,30,7)
        if not up:d.rect(ICE,x-4,-19,7,30)
def spot(d,x,y,s):
    with d.group(x,y,s=s):
        for j in range(4):
            X=(j//2)*60-30;Y=j%2*60-30
            if j in (0,3):ball(d,X,Y,30,sign='+')
            else:ball(d,X,Y,30,SIL)
def raypath(d,s,t,c):
    # Uniform field within the plates, straight tangent beyond their trailing edge.
    if t<.002:return
    x=np.linspace(198,198+601*t,52)
    m=np.clip(x-281,0,402)
    Y=859+s*(m*m+2*m*np.maximum(0,x-683))*(184./(402*402+2*402*116))
    d.line(c,8,*zip(x,Y),a=.63)
    hot(d,x[-1],Y[-1],15,c)
    if t>=.999:arc(d,798,Y[-1],26,c,4,.89)
def dotsource(d):
    d.rect('0e2330',-38,-85,83,177)
    d.rect(STEEL,-37,-84,80,171,k=1)
    d.rect(COPPER,26,-45,40,90)
    d.oval(IN,63,0,12,38)
    screw(d,0,-63,11);screw(d,0,62,11)
def paint(d,tag,k,u,D,b):
    col=['ff7851',AM,'76e8ff']
    if k in (1,2,3,5,7,8) and (k!=3 or u<b.at('Mở hộp',.28)) and (k!=5 or u<b.at('Tua ngược',.66)) and (k!=7 or u>b.at('đi thẳng',.59)):
        stamp(d,dotsource,135,859)
        if k!=1:
            for j in (-1,1):
                f=b('đảo dấu',.05,.73) if k==8 else 0
                p=b('Kẹp một',0,1.45) if k==2 else 1
                stamp(d,plate,482,859+j*(232+360*(1-p)),a=p,args=((j<0)^(f>.5),))
                wire=G if ((j<0)^(f>.5)) else R
                d.line(wire,8,(258,859+j*232),(192,859+j*232,135,859+j*200,135,859+j*80),a=p)
        for j in range(3):
            move=b('xếp chồng',.13,1.5) if k==1 else 1
            offset=cos(move*pi*.5)*(j-2)*219
            y=859+184*(j-1)*sin(pi*.5*move)
            stamp(d,collector,874+offset,y)
            s=j-1
            t=1
            if k==1:
                t=b.walk('Cả ba',.67,1.22,-.32+j*.78)
                s=0
            elif k==2:
                t=b.walk(['cong lên','đi thẳng','cong xuống'][j],[.53,.71,.61],1.2,-.62)
            elif k==8:
                s=(1-j)
                t=b.walk('Lượt tiếp',.23,1.53,-.43+.42*j)
            elif k==3:t=1 if j==0 else 0
            elif k==5:t=1 if j!=1 else 0
            raypath(d,s,t,col[j])
            if k>=3:
                place=859+184*s
                ready=1 if k!=8 else t
                if t>.99:tag(['α','γ','β⁻'][j],873,place-7,54,col[j],ready)
            if k in (2,3,5,7,8) and t>.99:
                raypath(d,s,(u*.57+.2*j)%1,col[j])
        if k==8:
            t=b.walk('một neutron',.57,2.19)
            if t>0:
                ball(d,187+612*t,858,25,SIL)
                tag('n',187+612*t,802,41,ICE)
        return
    if k==3:
        p=b('Mở hộp',.28,.7,-.22)
        t=b('một cụm',.47,1.95)
        for j in range(4):
            X=interp(t,223+187*j,475+83*(j//2))
            Y=interp(t,834,797+83*(j%2))
            if j in (0,3):ball(d,X,Y,42,sign='+',a=p)
            else:ball(d,X,Y,42,SIL,a=b('hai neutron',.41))
        tag('α',517,615,77,col[0],t)
        tag('⁴He²⁺',517,1070,53,AM,b('heli bốn',.63))
    elif k==4:
        a=b('Mất cả cụm',.3,2.13)
        for j in range(28):
            t=j*2.39996
            r=31*sqrt(j)
            x=383+r*cos(t);y=840+r*sin(t)
            if j%2:ball(d,x,y,31,SIL)
            else:ball(d,x,y,31,sign='+')
        spot(d,509+300*a,811-105*a,1.)
        tag('Ra' if a<.4 else 'Rn',369,1105,68,ICE)
        tag('226' if a<.4 else '222',258,1067,43,G)
        z=b('Mất hai',.54)
        arc(d,269,1135,50,AM,5,sin(z*pi))
        tag('88' if a<.4 else '86',269,1135,43,AM)
        tag('α',809,841,65,R,a)
        t=b('Lùi hai',.73)
        if t>.01:
            for j in range(3):
                X=609+119*j
                d.rect(COPPER,X-57,964,111,100,a=t)
                tag(['Rn','Fr','Ra'][j],X,1014,41,IN,t)
            ray(d,847,924,847-236*t,924,AM,7,t)
    elif k==5:
        t=b.walk('Tua ngược',.66,3.12)
        arc(d,460,846,246,'abc8d8',4,.76,h=188)
        for j in range(3):
            v=j*tau/3+.43
            ball(d,460+246*cos(v),846+188*sin(v),20,BLUE,'-')
        for j in range(7):
            ball(d,460+31*sqrt(j)*cos(j*2.4),846+31*sqrt(j)*sin(j*2.4),31,'ff9b54/f05a40/963830' if j%2 else SIL,'+' if j%2 else '')
        x=889-357*t
        if t<1:d.line(G,5,(535,836),(x,836))
        ball(d,x,836,24,BLUE,'-')
        tag('β⁻',x,736,47,G)
    elif k==6:
        t=b('biến đổi',.12,1.)
        for j in range(3):
            x=313+j*184
            if j==1 or (j==2 and t>.51):ball(d,x,888,58,sign='+')
            else:ball(d,x,888,58,SIL)
        if t>.2:
            X=681+190*t
            ball(d,X,884-217*t,33,BLUE,'-')
            tag('e⁻',X,814-217*t,45,G,t)
            hot(d,681-252*t,884-217*t,14,ICE,t)
            nx=681-252*t;ny=814-217*t
            tag('ν',nx,ny,48,ICE,t)
            d.line(ICE,4,(nx-15,ny-23),(nx+15,ny-23),a=t)
            tag('e',nx+25,ny+15,26,ICE,t)
        mark=b.walk('đếm lại',.38,2.35,-.48)*3
        if 0<mark<3:arc(d,313+184*int(mark),888,72,AM,7,sin(pi*mark)**2)
        lit=b('Viên xám',.45,1.3)-b('Tổng số',.58,1.3)
        arc(d,681,888,72,G,6,lit)
        a=b('số proton',.69,.79)
        for x in [497,681]:arc(d,x,888,69,AM,5,a)
        ray(d,679,962,713,1018,AM,6,a)
        tag('A = 3',321,1071,56,ICE)
        tag('Z = 2' if t>.51 else 'Z = 1',732,1071,56,AM)
    elif k==7:
        t=b('mức thấp hơn',.27,1.25)
        for j in range(2):d.rect('9bb2c9',282,741+271*j,405,8)
        for j in range(7):
            X=498+17*sqrt(j)*cos(j*2.4)
            Y=681+271*t+17*sqrt(j)*sin(j*2.4)
            ball(d,X,Y,19,('ff8a66/e5502e/911d31' if j in (0,2,4) else SIL),'+' if j in (0,2,4) else '')
        X=519+398*t
        if t>.05:
            d.line(AM,6,*[(X-j,787+sin(j*.12)*15) for j in range(99)])
            hot(d,X,787,14)
            tag('γ',X,722,59,AM,t)
