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

def rose(d):
    d.oval('162430',0,11,171,175)
    d.oval('7a4127/ffce79/7c4830',0,0,172,k=1)
    d.oval('ffe4a1/f9af57/603928',0,-4,167,k=2)
    d.oval('394852',0,0,157)
    d.oval('fff9d6/efd6a5/d1ad77',0,0,149,k=2)
    for i in range(48):
        with d.group(r=i*pi/24):
            d.rect('3e4750',-2,-144,4,19 if i%4==0 else 10)
            if i%6==0:
                d.shape('c89b62',(0,-104),(18,-6),(-18,-6))
                d.shape('b68b5a',(0,-104),(18,-6),(0,-6))
    ring(d,0,0,117,c='81644b',w=2)
    d.line('2a4351',5,(-13,-95),(-13,-118),(13,-95),(13,-118))

def compass(d,x,y,r,ang,mark=1):
    with d.group(x,y,s=r/172):
        shadow(d,0,104,196,78)
        stamp(d,rose,0,0)
        d.line('724832',3,(0,-154),(0,-44),a=mark)
        with d.group(r=ang):
            d.shape('35393d',(5,-135),(24,1),(5,135),(-14,0),a=.37)
            d.shape('f74940/9c2329',(0,-136),(20,0),(-20,0))
            d.shape('ffa77c',(0,-136),(0,0),(-20,0))
            d.shape('183445/5796bb',(0,136),(20,0),(-20,0))
            d.shape('335879',(0,136),(0,0),(-20,0))
        pole(d,0,0,17)
        ring(d,0,0,160,c='fff8bd',a=.73,st=3.3,end=4.84)
        d.shape('ffffff',(-123,-64),(-82,-143,28,-153,95,-103),(-42,-91,-98,-32,-110,15),a=.1)

def grip(d,x,y,s):
    with d.group(x,y,s=s):
        skin='fddeb0/e9a875/b36148'
        d.shape(skin,(-54,189),(-66,88),(-93,64,-101,-26,-70,-81),(-33,-120,71,-95,85,-57),(103,40,64,97,67,186))
        panel(d,-80,120,173,79,'387ca0/18476b',17)
        for j in range(4):
            yy=52-42*j
            panel(d,-14-j*4,yy,124,42,skin,17)
            d.line('8c5740',2,(68,yy+11),(68,yy+30),a=.42)
        d.shape(skin,(-87,53),(-116,8,-84,-15,-86,-110),(-87,-193,-44,-196,-32,-141),(-24,-37),(27,-24),(58,3,31,46,15,72))
        d.oval('fce3c4',-61,-142,16,23)
        d.oval('f9c194',-48,36,41,42,a=.46)

def draw(img,k,u,D):
    bench(img,u)
    e=Beat(k,u,D)
    with vector_layer(img) as d:
        if k<=3:
            x=442
            q=e.spring('đầu đỏ bỏ vạch',.82) if k==1 else 1-e('ngắt nguồn điện',.19) if k==2 else e.spring('bấm nút',.29)-e('ngắt điện',.61)-e.spring('sang phải',.86)
            panel(d,158,582,571,554,'684638/292d3b',27)
            panel(d,166,575,556,551,'b88153/674c3b',27)
            for X in (204,683):
                for Y in (614,1087):pole(d,X,Y,11)
            compass(d,x,857,236,-q*.75)
            mark=e('kẻ một vạch',.49) if k==1 else 1
            if mark>.01:d.rect(aqua,x-9,579,18,67*mark)
            wire=.32+.68*e('vạch mực',.75) if k==2 else .42 if k==1 else 1
            lead(d,[(x,562),(x,1143)],copper,12,wire)
            if abs(q)>.03:arrow(d,x+37,858,x+37,858-q*208,aqua,10,min(1,abs(q)))
            lead(d,[(728,667),(833,656,858,694,851,800)],'ed6947',13)
            lead(d,[(726,1050),(844,1076,852,981,852,908)],'526e84',13)
            sq= q if k!=2 else q+e('Bạn bấm mạnh',.47)-e('Vẫn nghe',.57)
            switch(d,852,857,sq)
            if k==2:
                a=e('ngắt nguồn điện',.19)-e('Nối nguồn',.7)
                d.oval(aqua,850,690,16,a=1-a)
                d.oval('495159',850,690,15,a=a)
            if k==3:
                arrow(d,307,1092,307,980,aqua,7,e('dòng điện đi',.3)*(1-e('ngắt điện',.61)))
        elif k in (4,5):
            cx=521-108*int(k==5)
            cy=854
            q=e('đi từ dưới',.67,.45) if k==4 else 1
            s=.85 if k==5 else 1
            with d.group(cx,cy,s=s):
                d.oval('c49762/795338/402f28',0,15,322,290)
                d.oval('e4c397/ba8657/95643d',0,0,321,291)
                loop(d,0,0,201,194,aqua,u,True,q)
                for j in range(4):
                    a=j*pi/2
                    x,y=206*cos(a),198*sin(a)
                    ang=(a if j<3 else a-tau)*q
                    if j==2:ang=-pi*q
                    compass(d,x,y,76,ang)
                d.oval(copper,0,0,55,k=1)
                spot(d,0,0,36,q,ivory)
                if k==4:arrow(d,-86,62,-86,-87,gold,8,1-q)
            if k==5:
                grip(d,819,842,.82)
                arrow(d,700,819,700,639,aqua,9,e('Ngón cái',.39))
                loop(d,803,823,131,76,gold,u,True,e('bốn ngón',.64))
        elif k==6:
            q=e('phía Bắc',.34)
            t=e('tầng trên',.78)
            compass(d,405,1040,118,-.61*q)
            d.oval(copper,408,851,46,k=1)
            spot(d,408,851,33,-1,gold)
            arrow(d,587,911,278,911,aqua,7,e('ở dưới dây',.44))
            arrow(d,278,793,587,793,gold,7,e('ngay trên dây',.56))
            if t>.01:compass(d,408,582+72*t,109*t,0)
            grip(d,805,858,.83)
        else:
            for j,x in enumerate((321,727)):
                side=2*j-1
                q=1-e('nhả nút',.72) if k==8 else e('sang trái',.34,1.13)
                compass(d,x,761,139,side*.59*(1 if k==7 else q))
                p=e('ba bước',.23) if k==7 else 1.
                if k==7 and j==1:
                    d.oval('102534',x,763,149,a=.76*p)
                    continue
                ox=x-65*side
                arrow(d,ox,1150,ox,1150-210*p,blue,8)
                arrow(d,ox,940,ox+140*side*q,940,gold,8)
                arrow(d,ox,1150,ox+140*side*q,1150-210*p,aqua,8,e('đường chéo',.75) if k==7 else 1.)
                if p>.94:
                    for i in range(4):d.oval(ivory,ox,1150-i*70,6)
                if q>.94:
                    for i in range(1,3):d.oval(ivory,ox+70*side*i,940,6)
