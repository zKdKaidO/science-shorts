"""Bàn thí nghiệm. Tọa độ cảnh là 1080 × 1920, gốc ở góc trên trái."""
from math import pi, tau, cos, sin, sqrt, atan2, exp, hypot
from pathlib import Path
from functools import lru_cache
from core.visual import Surface, surface, vector_layer, ease, stamp
from core.engine import text, blit, F_B
from tools.loi_doc import nhip_chu
from tools.visual_direction import phrase_start
root = Path(__file__).parent
gold='ffdb71'
red='ff645b'
blue='53c9ff'
aqua='75ffe0'
ivory='fff3cb'
ink='081e2d'
steel='526778/d8f6fa/64819b'
brass='ffe482/f5a64a/875335'
copper='ffdc8e/ed8648/8f3929'
sky=Surface("""#version 330
#include kit
in vec2 uv;
out vec4 f;
uniform float u;
uniform float night;
float gauss(vec2 p,vec2 w){vec2 r=p/w;return exp(-dot(r,r));}
void main(){
 vec2 p=vec2(uv.x,1.-uv.y)*vec2(1080.,1920.);
 vec3 c=vec3(.023,.06,.11)+vec3(.054,.218,.203)*gauss(p-vec2(620.,850.),vec2(720.,565.));
 c+=vec3(.074,.093,.10)*gauss(vec2(p.x+.55*p.y-536.,p.y-552.),vec2(197.,526.));
 for(int j=0;j<6;j++){
 float i=float(j);
 c+=vec3(.17,.13,.07)*gauss(p-vec2(47.+mod(331.*i,1100.),605.+212.*cos(i*21.)+8.*sin(.3*u+i)),vec2(16.+mod(223.*i,32.)));
 }
 if(p.y>1110.){
 vec2 uv0=vec2((p.x-540.)*900./(p.y-338.),p.y);
 float n=noise(uv0*vec2(.003,.018));
 vec3 wood=vec3(.41,.209,.116)+vec3(.82,.7,.58)*(.09*n+.041*cos(uv0.y*.53+15.*n)+.144*noise(uv0*vec2(.002,.108)));
 wood*=.67+.5*gauss(p-vec2(411.,1123.),vec2(666.,233.));
 c=mix(c,wood,smoothstep(1110.,1140.,p.y));
 }
 if(night>0.){
 vec2 q=p/54.;
 vec2 n=floor(q);
 vec2 pt=fract(q)-vec2(hash(n),hash(n+22.));
 float star=smoothstep(.5,1.,hash(n-12.))*(.74+.23*sin(u*1.5+n.x))*exp(-dot(pt,pt)*950.);
 c=mix(c,vec3(.033,.052,.126)+vec3(.09,.11,.24)*gauss(p-vec2(645.,814.),vec2(602.,390.))+star,night);
 }
 c*=.34+.66*smoothstep(240.,658.,p.y)*(1.-smoothstep(1197.,1500.,p.y));
 f=vec4(c+.017*(hash(gl_FragCoord.xy)-.5),1.);
}
""")
def bench(img,u,night=0.):
    surface(img,sky,u=float(u),night=float(night))

@lru_cache(maxsize=1)
def speech():
    return nhip_chu(root/'voice')

@lru_cache(maxsize=180)
def anchor(k,words):
    return phrase_start(speech().get(f'{k:02d}',[]),words)

class Beat:
    def __init__(self,k,u,D):
        self.k,self.u,self.D=k,u,D
    def at(self,words,p):
        z=anchor(self.k,words)
        return p*self.D if z is None else z
    def __call__(self,words,p,w=.67,lead=.14):
        t=self.at(words,p)-lead
        return ease(self.u,t,t+w)
    def spring(self,words,p):
        t=max(0.,self.u-self.at(words,p))
        return 1-exp(-4*t)*cos(9*t)

def txt(img,s,x,y,r=41,c=ivory,a=1):
    if not s or a<=0:return
    blit(img,text(str(s),F_B,r,(6,16,23)),x+2,y+3,a=a)
    blit(img,text(str(s),F_B,r,tuple(bytes.fromhex(c))),x,y,a=a)

def shadow(d,x,y,w,h=31,a=.79):
    d.oval('030e1c',x+8,y+7,w*1.25,h*1.85,k=3,a=a)
    d.oval('030d17',x,y,w,h,k=3,a=a)
def panel(d,x,y,w,h,c=steel,r=14,a=1):
    if a<.003 or w<=0 or h<=0:return
    r=min(w*.48,h*.48,r)
    d.shape(c,(x+r,y),(x+w-r,y),(x+w,y,x+w,y+r),(x+w,y+h-r),(x+w,y+h,x+w-r,y+h),(x+r,y+h),(x,y+h,x,y+h-r),(x,y+r),(x,y,x+r,y),a=a)
def arrow(d,x,y,X,Y,c=gold,w=8,a=1):
    l=hypot(X-x,Y-y)
    if l<5 or a<.004:return
    t=min(3.6*w,l*.46)
    with d.group(x,y,r=atan2(Y-y,X-x)):
        d.rect(c,0,-w/2,l-t*.76,w,a=a)
        d.shape(c,(l,0),(l-t,t*.52),(l-t,-t*.52),a=a)
def ring(d,x,y,r,h=None,c=gold,w=5,a=1,st=0,end=tau):
    if a<.004 or abs(end-st)<.001:return
    if h is None:h=r
    d.line(c,w,*[(x+r*cos(st+(end-st)*m/64),y+h*sin(st+(end-st)*m/64)) for m in range(65)],a=a)
def loop(d,x,y,r,h,c,u=0,ccw=False,a=1):
    if a<.005:return
    ring(d,x,y,r,h,c,5,a*.84)
    s=-1 if ccw else 1
    for m in (0,pi):
        b=m+s*(u*1.8+.17)
        X,Y=x+r*cos(b),y+h*sin(b)
        ang=atan2(h*cos(b)*s,-r*sin(b)*s)
        with d.group(X,Y,r=ang):
            d.shape(c,(15,0),(-11,-12),(-11,12),a=a)
def pole(d,x,y,R=16):
    d.oval('131a2e',x,y+3,R*1.2)
    d.oval('80909e/f1fffa/546878',x,y,R,k=1)
    d.line('2b4655',3,(x-R*.53,y-R*.38),(x+R*.53,y+R*.38))
def lead(d,pts,c,w=14,a=1):
    if a<=.002:return
    d.line('091526',w+5,*pts,a=.85*a)
    d.line(c,w,*pts,a=a)
    d.line(ivory,w*.18,*pts,a=.41*a)
def switch(d,x,y,q,c=red,s=1):
    with d.group(x,y,s=s):
        panel(d,-48,-78,96,166,'0c283a',20)
        panel(d,-45,-79,90,158,steel,18)
        panel(d,-36,-70,72,140,'041827/142432',11)
        d.oval('132533',0,-q*39,32,28)
        d.oval(c,0,-q*39-4,30,26)
        d.oval(ivory,-7,-q*39-13,16,6,a=.68)
        if abs(q)>.65:d.oval(c,0,-q*39,65,65,a=.4,k=3)
def spot(d,x,y,r,sign,c=ivory):
    d.oval(ink,x,y,r)
    ring(d,x,y,r,c=c,w=5)
    if sign>.1:d.oval(c,x,y,r*.38)
    elif sign<-.1:
        for i in (-1,1):
            d.line(c,6,(x-r*.45,y+i*r*.45),(x+r*.45,y-i*r*.45))

def driver(d,x,y,s,z):
    with d.group(x,y,s=s):
        shadow(d,0,207,218,30)
        panel(d,-209,-240,418,483,'334b5b/121725/0d151d',26)
        for j in (-1,1):
            for f in (-1,1):pole(d,j*177,f*206,11)
        for i,c in [(201,'0a141b'),(189,'626d79/262b34'),(175,'091923/425464/16202b'),(151,'102131/687c8e')]:
            d.oval(c,0,0,i,k=2)
        d.oval('1c2634/313e53/5f7180',0,0,145+z*6,k=2)
        ring(d,0,0,141+z*6,c='92a5b7',a=.62)
        for j in range(19):
            with d.group(r=j*tau/19):
                d.line('7897af',2,(1,132),(0,58),a=.32)
        d.oval('142337',0,0,61+z*11)
        d.oval('b3cbd6/415666/182535',0,-3,54+z*10,k=2)
        ring(d,-2,-3,52+z*10,c=gold,w=4,st=3.2,end=4.8)
def mouth(d,x,y,m,s=1):
    with d.group(x,y,s=s):
        w=146-65*m;h=85-15*m
        d.oval('f7c29e/e3a576/b5634e',0,0,189,191,k=2)
        for xx in (-72,72):
            d.oval(ink,xx,-99,13,18)
            d.oval(ivory,xx-4,-104,4)
        d.shape('ca5c51/853435',(-w,0),(-w*.7,-h,0,-h*1.45,w*.75,-h*.6),(w,0),(w*.58,h*1.55,-w*.78,h*1.54,-w,0))
        d.oval('4a192a/22091a',0,5,.77*w,h*.83)
        d.oval('f08083/9b3745',0,h*.55,.49*w,h*.24)
        d.line('fff6d1',16,(-w*.53,-h*.41),(0,-h*.63,w*.53,-h*.41),a=1-m)
        d.oval('ffd3ad',-51,-133,43,17,a=.63)
        d.oval('9e5d52',-12,-81,9,5);d.oval('9e5d52',12,-81,9,5)
def section(d,x,y,shift,s=1,cone=1,insert=1,force=0):
    with d.group(x,y,s=s):
        # Nam châm, cực giữa, khung, hai tiết diện dây nối với cùng màng.
        shadow(d,0,260,214,26)
        panel(d,-183,-154,57,308,steel,9)
        panel(d,-155,-49,224,98,steel,9)
        for f in (-1,1):
            panel(d,-127,127*f-27,161,54,'c8dcec/728398/27394c',10)
            panel(d,-129,127*f-27,87,54,'96373c/d45c4c',8)
            panel(d,-41,115*f-17,80,34,steel,7)
            d.line(steel,19,(-1,f*128),(165,f*228),(219,f*230))
            X=shift+176*(1-insert)
            d.rect('f1c47b',-73+X,71*f-5,157,10)
            for r in range(10):d.oval(copper,X-63+r*11,71*f,6,13,k=1)
            if abs(force)>.1:arrow(d,-47,175*f,-47+force*118,175*f,aqua,10)
            if cone>.001:
                d.line('768492',11,(X+80,71*f),(174+X,198*f),a=cone)
                d.line('bacad4',4,(X+82,70*f),(182+X,194*f),a=cone)
                d.line('a7b2c5',12,(174+X,198*f),(197+X,213*f,167,232*f,212,230*f),a=cone)
            ring(d,-9,72*f,51,33,gold,4,(1-insert)*.8)
        if cone>.01:
            d.line('8ba7ba',11,(80+X,-71),(165+X,-54,165+X,54,80+X,71),a=cone)
def air(d,u,start):
    from core.visual import dots
    xx=[]
    yy=[]
    t=max(0,u-start)
    for j in range(14):
        x=457+j*29
        phase=t*3.9-j*.78
        for m in range(-4,5):
            marked=j==1 and m==0
            X=x+15*sin(phase+.17*m)
            Y=851+m*37+4*cos(j*2.1+m*.3)
            if marked:d.oval(gold,X,Y,12)
            else:
                xx.append(X)
                yy.append(Y)
    dots(d,'91eeed',xx,yy,6,a=.75)
    if t>.03:
        x=457+145*t
        if x<875:ring(d,x,851,26,181,gold,4,a=.64)
    panel(d,903,706,31,293,'385765/80c4cb/294859',11)
    d.line('f3c690',30,(944,929),(993,886,1007,771,940,785),(899,800,935,835,951,838))
def wave(d,x,y,u,q):
    d.rect('0d2536',x-212,y-75,424,151)
    d.line('b6e5ed',2,(x-205,y),(x+205,y),a=.5)
    pts=[]
    for i in range(101):
        a=(i/100)*tau+u
        h=sin(a)+(.4*sin(3*a+.3)+.24*sin(5*a))*(1-q)+(.61*sin(2*a+.6)+.18*sin(4*a))*q
        pts.append((x+i*4-200,y+39*h))
    d.line(gold if not q else aqua,7,*pts)
def draw(img,k,u,D):
    bench(img,u)
    e=Beat(k,u,D)
    z=sin(u*7.5)
    with vector_layer(img) as d:
        if k==1:
            a=e('Ô.',.2,.33,-.17)
            mouth(d,291,859,a-e('Giờ mình phát',.4,.57)+e('phân biệt',.64,.41,1.41),.95)
            driver(d,735,865,.98,z*e('phát lại',.52))
        if k==2:
            q=e('cái màng',.24)
            if q<.5:driver(d,526,861,1.03,z*.05)
            else:
                section(d,436,856,0.,1.03,0,e('luồn cuộn dây',.85,.84))
                with d.group(802,857,s=.84):
                    d.line('a7baca',16,(83,-205),(-60,-55),(-60,55),(83,205))
                    d.line(steel,11,(-60,-55),(25,0,-60,55))
        if k in (3,4):
            r=e('Cho dòng',.13)*.95-1.87*e('đổi chiều',.46) if k==3 else .55*z
            if k==3 and u>e.at('tín hiệu điện',.7):r=.8*z
            section(d,480,849,30*r,1.12,e('gắn đầu nhỏ',.44) if k==4 else 0,1,r if k==3 else 0)
            if k==3:
                for j in (-1,1):arrow(d,458,853+j*41,458,853+j*124,blue,7,e('từ trường',.09))
        if k in (5,6):
            section(d,239,854,18*sin(u*3.9),.75)
            air(d,u,e.at('bị dồn lại',.34) if k==5 else 0)
            if k==6:
                ring(d,489,851,42,29,gold,4,1-e('bốn trăm',.64))
                d.line(gold,6,*[(433+i*4,1092+53*sin(i*tau/50)) for i in range(101)])
        if k==7:
            mouth(d,255,688,0,.65);mouth(d,255,1018,1,.65)
            wave(d,654,688,.3*sin(u*.75),0);wave(d,654,1018,.3*sin(u*.75),1)
            for X in (454,854):d.line(ivory,3,(X,584),(X,1111),a=.44)
            px=454+400*((u*.19)%1)
            d.line(ivory,4,(px,600),(px,1097))
        if k==8:
            q=e('Nghe lại',.48)
            if q<.5:
                amp=e('đi xa',.28)
                section(d,508,852,max(-52,min(52,z*(19+85*amp))),1.05)
            else:
                mouth(d,291,859,e('Nghe lại',.45,.34,-1.84),.95)
                driver(d,735,865,.98,sin(u*6)+.35*sin(12*u))
    if k==6:txt(img,'440 Hz',272,1091,40,ivory,e('bốn trăm',.62))
