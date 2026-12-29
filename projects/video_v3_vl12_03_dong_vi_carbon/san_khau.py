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

def belt(d):
    d.oval('040714',0,191,510,56,k=3,a=.9)
    for x in (-337,300):
        d.rect(STEEL,x,42,49,138,k=1)
        d.rect(WOOD,x-12,165,73,27)
    for z,c in [(0,'122835'),(-11,STEEL),(-20,'203f4d')]:
        d.rect(c,-368,-64+z,736,132)
        for x in (-368,368):d.oval(c,x,2+z,66)
    for j in range(9):
        x=-368+j*92
        d.oval(IN,x,-18,42)
        d.oval(STEEL,x,-18,37)
        d.oval('304655',x,-18,28)
        screw(d,x,-18,10)
    d.rect(COPPER,-402,-106,804,24)
    for x in (-375,375):screw(d,x,-94,8)
def frame(d,mark):
    d.oval(IN,0,93,206,34,k=3,a=.88)
    d.rect('5c361f',-183,-74,366,178)
    d.rect(WOOD,-183,-88,366,175)
    d.rect('f5ce8b',-174,-83,348,160)
    d.rect('402623/68453a',-163,-73,326,141)
    d.rect(COPPER,-44,61,88,38)
    screw(d,-27,78,5);screw(d,27,78,5)
    n=[3,4,10,6][mark]
    d.shape(IN,*[(cos(j*tau/n-pi/2)*(14 if mark!=2 or j%2==0 else 6),78+sin(j*tau/n-pi/2)*(14 if mark!=2 or j%2==0 else 6)) for j in range(n)])
def glass(d):
    d.rect('246575/103448/031b29',-161,-71,322,138,a=.966)
    d.shape('bce9e8',(-159,56),(-24,-69),(73,-69),(-65,66),(-159,66),a=.13)
    d.rect('b1e7da',-107,1,214,3,a=.3)
def box(d,x,y,scale,m,closed=0,sorted_=1,mask=0,glow=0):
    with d.group(x,y,s=scale):
        stamp(d,frame,0,0,args=(m,))
        p,n=[(6,6),(6,7),(7,6),(6,8)][m]
        for j in range(n+p):
            red=j<p
            t=j if red else j-p
            u=interp(sorted_,(j//2-3)*41,(t-3.5)*39)
            v=interp(sorted_,-32+65*(j%2),-36 if red else 30)
            ball(d,u,v,18,'ffb568/ff5849/9d2548' if red else SIL,'+' if red else '')
        if mask>.01:
            d.rect('fff2bc/cf945d',-173,62-63*mask,346,67*mask)
            for q in (-148,148):screw(d,q,100-65*mask,5)
        if glow>.01:
            for j in range(2):
                d.rect(AM,-157,-67+61*j,315,4,a=glow)
        if closed>0:stamp(d,glass,0,0,a=closed)
def tile(d,x,y,a=1,c='207785/103751'):
    if a<=0:return
    d.rect(IN,x-68,y-58,138,138,a=a)
    d.rect(COPPER,x-69,y-70,138,138,a=a)
    d.rect(c,x-62,y-63,124,122,a=a)
    d.rect(ICE,x-55,y-60,111,3,a=a*.38)
def paint(d,tag,k,u,D,b):
    if k in (1,2):
        stamp(d,belt,519,1025)
        t=b('cái băng chuyền',.07,4) if k==1 else 1.
        for j in range(9):
            x=519-368+92*j
            with d.group(x,1007,r=t*13.5):
                d.rect('72c8d6',-3,-27,6,13)
        for j in range(3):
            group=b('chung một ngăn',.34) if k==2 else 0
            x=253+259*j-172*(1-t)+group*([-5,26,20][j])
            y=853-187*(1-t)+group*([0,-79,-79][j])
            box(d,x,y,.642,j,1)
            if k==1:
                fall=b('nhãn vừa bong',.59,.8,.12*j)
                with d.group(x-14+fall*(63*j-69),y+585*fall,r=(j-1)*.18+.81*fall):
                    d.rect('ffdf96/e2a360',-73,-26,146,52)
                    for n in range(3):d.rect('6a4031',-45,-15+n*12,93 if n<2 else 49,4)
            else:
                tag(['12','13','13'][j],x,y,51,AM,b(['mười hai','Hộp thứ hai','Hộp cuối'][j],[.06,.13,.21]))
        if k==2:
            a=b('chung một ngăn',.34)
            d.line(AM,8,(411,690),(411,653),(950,653),(950,690),a=a)
            for j,word in enumerate(['¹³C','¹³N']):
                t=b(['carbon','nitơ'][j],[.7,.86])
                x=539+259*j;y=951
                d.rect('ffe9ad/e1bb79',x-95,y-46,190,96,a=t)
                tag(word,x,y,58,IN,t)
    if k in (3,4):
        for j in range(2):
            x=309+j*421
            if k==3:
                y=858
                c=1-b('Mở hai hộp',.01)
                r=b('viên đỏ lên',.43,1.27)
                box(d,x,y,1,j+1,c,r)
                tag(['6 + 7','7 + 6'][j],x,1047,50,AM,b(['sáu đỏ','bảy đỏ'][j],[.58,.68]))
                t=b('mang điện dương',.21)*(1-r)
                tag(['p⁺','n'][j],x,667,51,['ff9474',ICE][j],t)
                if t>.01:ray(d,x,706,x+[-120,89][j],817,[R,ICE][j],5,t)
            else:
                t=b('Thử sửa',.45,1)
                q=b('một cái cửa sổ',.66)
                u1=b('Đẩy hai hộp',.85)
                for i in range(2):
                    X=x+(i-.5)*143
                    a=(1-t) if j+i in (0,2) else 1
                    X+=t*(.5-i)*143 if j+i==1 else 0
                    tile(d,X,694,a)
                    tag(['B','C','N','O'][j*2+i],X,712,52,G if j+i==1 else ICE,a)
                    tag(5+j*2+i,X-33,660,26,AM,a)
                box(d,x,980-u1*93,1,j+1,mask=q,glow=q)
                if u1>.01:ray(d,x,816,x,774,G,7,u1)
    if k==5:
        for j in range(2):
            x=300+438*j
            d.rect(WOOD,x-200,653,400,476)
            d.rect('321f21/5a3025',x-186,668,372,442)
            d.rect(COPPER,x-82,578,164,91)
            tag('CN'[j],x,618,54)
            box(d,x,802,.9,j+1,mask=1-b('Tách được',.085))
        a=b('Sáu viên đỏ',.31,2.3)
        x=730-430*a
        box(d,x,1004,.9,0,mask=1-b('Hai hộp',.56))
        t=b('đúng một neutron',.73)
        if t>.01:
            arc(d,388,829,26,AM,4,t)
            ray(d,392,966,392,861,AM,5,t)
    if k in (6,8):
        t=b('Mở thử',.9) if k==6 else b('Tám viên',.62)
        m=[2,3][k==8]
        x=488 if k==6 else 670-182*b('Cửa ngăn',.27,1)
        box(d,x,878,1.52,m,mask=1-t,glow=1-t)
        tile(d,508,624)
        tag('N' if k==6 else 'C',514,623,64)
        if k==6:
            tag('13',391,600,42,AM,b('mười ba phía',.4))
            tag('7',401,657,42,G,b('bảy phía',.55))
            tag('13 − 7 = 6',506,1102,54,ICE,b('Mười ba bớt',.8))
        else:
            tag('6',391,650,44,G,b('Sáu viên',.22))
            tag('14',391,593,44,AM,b('mười bốn',.75))
            tag('6 + 8 = 14',506,1102,54,ICE,b('Cộng lại',.68))
    if k==7:
        x,y=508,857
        a=b('nhấc một electron',.22,1.19)
        arc(d,x,y,238,'73b8cd',5,.7)
        for j in range(6):
            v=j*pi/3+.33*sin(u*.44)*(1 if j else 0)
            X=x+238*cos(v)+(147*a if j==0 else 0)
            Y=y+238*sin(v)-(141*a if j==0 else 0)
            ball(d,X,Y,21,BLUE,'-')
        box(d,x,y,.91,0,mask=b('Nhìn qua',.65))
        tag('C' if a<.65 else 'C⁺',x,y-153,55,G)
