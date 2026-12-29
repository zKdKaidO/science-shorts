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

def magnet(d,x,y,s=1):
    with d.group(x,y,s=s):
        d.oval('1f4986',0,76,47,11)
        d.rect('193d7c/6bcaed/254377',-47,0,94,76,k=1)
        d.rect('822235/ff7865/8e2836',-47,-75,94,75,k=1)
        d.oval('f0ae8f/f14642',0,-75,47,12)
        d.rect('ffffff',-21,-70,7,142,a=.31)
        d.rect('d9e9e7',-47,-4,94,8,a=.84)
def cup(d,x,y):
    shadow(d,x,y+51,145)
    d.oval('46251b',x,y,128,26)
    d.oval('241516',x,y,108,16)
def front(d,x,y):
    d.shape('ca8551/744329/3d2018',(x-128,y),(x-119,y+58),(x+119,y+58),(x+128,y),(x+100,y+33,x-100,y+33,x-128,y))
    ring(d,x,y,128,26,'fbc371',6,st=0,end=pi)
def pipe(d,x,metal,slit=False):
    col='763220/ffc583/843821' if metal else '6b8b9a/fffedc/82a9b5'
    d.oval(col,x,990,98,22,k=1)
    d.rect(col,x-98,600,196,390,k=1)
    d.rect(ivory,x-49,600,11,382,a=.44)
    d.rect('140d15',x-94,604,8,390,a=.26)
    if slit:
        d.rect('132a36',x+14,600,23,393)
        d.rect(gold,x+9,602,5,393)
    d.oval('f6bb80' if metal else 'e3ffff',x,600,98,20)
    d.oval(ink,x,600,78,15)
def race(d,u,k,t):
    start=t-0.43
    for j,x in enumerate((281,764)):
        dt=.43 if not j else (4.83 if k==1 else .83)
        h=max(0,min(1,(u-start)/dt))
        y=619+463*(h*h if not j else h)
        cup(d,x,1098)
        if y<690:magnet(d,x,y,.82)
        pipe(d,x,j,k==8 and j==1)
        if 0<h<.92:
            d.oval('fff4aa',x-119,y,10)
            d.line('f6dd8d',3,(x-118,y),(x-104,y))
        if y>989:magnet(d,x,y,.82)
        if 989<y<1079:d.rect('a45332' if j else 'd9e7e7',x-43,y-69,86,max(2.,1077-y))
        front(d,x,1098)
        q=u-start-dt
        if 0<q<.65:
            for a in (3.65,4.11,5.30,5.74):
                rr=115+65*q
                d.line(gold,8,(x+rr*cos(a),1090+rr*sin(a)),(x+(rr+26)*cos(a),1090+(rr+26)*sin(a)),a=1-q/.65)
def sleeve(d,x,y,u,back,j,start=0.,end=0.):
    y0=y*1.
    if back:
        d.oval('be6240',x,y0,163,66)
        d.oval('142b37',x,y0,142,52)
        return
    d.shape('85412e/f1a66b/8b3825',(x-163,y0),(x-163,y0+39),(x-157,y0+124,x+157,y0+124,x+163,y0+39),(x+163,y0),(x+154,y0+84,x-154,y0+84,x-163,y0),k=1)
    ring(d,x,y0,163,65,'ffce84',5,st=0,end=pi)
    if abs(j)>.01:
        ring(d,x,y0+17,166,67,aqua,7,abs(j),st=0,end=pi)
        a=(u*.71)%1
        b=.78*pi*a+.11*pi if j>0 else pi-(.78*pi*a+.11*pi)
        X=x+166*cos(b);Y=y0+17+67*sin(b)
        with d.group(X,Y,r=atan2(67*cos(b)*j,-166*sin(b)*j)):
            d.shape(ivory,(16,0),(-13,15),(-13,-15),a=abs(j))
        ring(d,x,y0,145,54,blue if j>0 else red,9,.93*abs(j),st=0,end=pi)
        if j<0:ring(d,x,y0+39,163,65,blue,11,.95*abs(j),st=0,end=pi)
def draw(img,k,u,D):
    bench(img,u)
    e=Beat(k,u,D)
    with vector_layer(img) as d:
        if k==1:
            race(d,u,k,e.at('Một tiếng rồi',.39)+.17)
        elif k==2:
            q=e('nó tuột xuống',.21,1)
            if u<e.at('từ trên xuống',.62):
                pipe(d,620,True);cup(d,406,1098)
                magnet(d,475-61*q,729+341*q*q)
                front(d,406,1098)
                arrow(d,280,701,280,902,gold,11,q)
            else:
                shadow(d,520,1056,286)
                d.oval(copper,520,849,246,k=1)
                d.oval(ink,520,849,212)
                ring(d,520,849,171,c=ivory,w=6,a=.64+.24*sin(4*u))
                d.oval('ff9168/a72735',520,849,119,k=2)
                arrow(d,799,722,692,821,gold,8)
        elif k in (3,4,5,6):
            x=522
            y=861
            if k==3:Y=658+48*e('đầu xanh',.33,2.7)
            if k==4:Y=706+47*ease(u,0,.65*D)
            if k==5:Y=753+280*e('Tua chậm',.39,6.6)
            if k==6:Y=1000-153*e('lắp cả ống',.63)
            rows=[y]
            if k==6 and u>e.at('lắp cả ống',.63):
                rows=[687,762,934,1009]
            def current(r):
                f=min(1,abs(r-Y)/70)*(1 if r>=Y else -1.)
                return f*(e('dòng điện',.72) if k==3 else 1.)
            for r in rows:sleeve(d,x,r,u,True,0)
            magnet(d,x,Y,1.24)
            for r in rows:sleeve(d,x,r,u,False,current(r))
            if k==4:arrow(d,767,936,767,653,gold,13,e('đẩy nhau',.7))
            if k==5:
                arrow(d,763,Y+66,763,Y-95,gold,12,abs(current(y)))
            if k==6:
                arrow(d,762,Y+125,762,Y-46,gold,11,e('kéo lên',.4))
                arrow(d,289,Y+43,289,Y-157,gold,11,e('vòng bên dưới',.7))
        elif k==7:
            with d.group(352,838):
                ring(d,0,0,172,c='091923',w=53)
                ring(d,0,0,154,c=steel,w=16)
                for i in range(8):
                    a=i*pi/4+1.7*min(u,6.)
                    d.line('c7cfd3',5,(0,0),(145*cos(a),145*sin(a)))
                pole(d,0,0,19)
                panel(d,-47,-205,94,74,'ef6a50/86373a',16)
            a=e('điện trở',.65)
            for yy in [732,830,928]:
                sleeve(d,762,yy,u,True,0)
                sleeve(d,762,yy,u,False,1.)
                d.oval('fe914c',762,yy+36,241,90,k=3,a=.28*a)
            arrow(d,554,857,621,857,gold,8,a)
        else:
            if u<e.at('Nào',.75):
                pipe(d,515,True,True)
                for j,y in enumerate([704,920]):
                    ring(d,515,y,105,56,aqua,7,st=1.53,end=tau+1.18)
                    arrow(d,426+54*j,y-31-27*j,480-54*j,y-58+27*j,gold,6)
                a=e('lối khác',.54)
                for x in [523,556]:d.line(aqua,6,(x,755),(x,974),a=a)
                arrow(d,739,819,575,819,gold,9)
            else:race(d,u,k,min(e.at('Nào',.75)+2.15,D-1.25))
