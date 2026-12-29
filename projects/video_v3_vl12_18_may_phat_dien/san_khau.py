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

def frame(d,x,y,a,card=1.,s=1.,gear=True):
    with d.group(x,y,s=s):
        w=241*cos(a)
        col='ffd384/f68e42/a74032' if w>0 else '94efeb/32add6/256297'
        if gear:
            shadow(d,0,218,201,23)
            panel(d,-150,204,300,30,steel,8)
            d.rect(steel,-14,-218,28,434,k=1)
            for yy in (172,192):
                panel(d,-42,yy,84,15,copper,4)
            d.line(steel,12,(0,-217),(77*sin(a),-217+22*cos(a)))
            d.oval('d52d37/f6764b',77*sin(a),-217+22*cos(a),16,13)
        if abs(w)>3:
            d.rect(col,-abs(w),-136,2*abs(w),272,a=card)
            d.rect('ffefbf',-abs(w)+2,-133,abs(w)*.27,266,a=.08*card)
        for sign in (-1,1):
            d.rect(copper,-abs(w)-10,sign*137-9,2*abs(w)+20,18)
            d.rect(copper,sign*w-10,-144,20,288,k=1)
        if gear:
            d.oval(ink,w,0,19)
            d.oval('ff8658',w,0,12)
            d.oval(ink,-w,0,19)
            d.oval('4ad2ee',-w,0,12)
def graph(d,x,y,phase,freq=1.,h=58,voltage=False,dual=False):
    d.rect('07192a',x-290,y-h*1.23,580,h*2.46,a=.68)
    d.line('efebcc',3,(x-274,y),(x+274,y),a=.47)
    fn=sin if voltage else cos
    col=aqua if voltage else gold
    for i in range(5):
        q=x-252+i*126
        d.line('bacecf',2,(q,y-h),(q,y+h),a=.35)
    def trace(r,amp):
        return [(x-252+504*t/96,y-amp*fn(r*tau*t/96)) for t in range(97)]
    if dual:d.line(gold,6,*trace(1,h*.5))
    d.line(col,7,*trace(freq,h))
    m=(phase/freq/tau)%1
    X=x-252+504*m;Y=y-h*fn(phase)
    d.oval(col,X,Y,25,a=.58,k=3)
    d.oval(ivory,X,Y,10)
def draw(img,k,u,D):
    bench(img,u)
    e=Beat(k,u,D)
    cam=1.
    button=0.;show='';score=''
    with vector_layer(img) as d:
        if k==1:
            t=e.at('mở rộng nhất',.86)+1.25
            a=(min(u,t)-t)*1.46
            button=ease(u,t-.1,t+.03)
            frame(d,460,813,a,.23)
            for j in (-1,1):
                x=460+j*298
                for y in (688,781,874):spot(d,x,y,17,1,blue)
            panel(d,763,917,173,151,'7695a9/3b4d62',20)
            d.oval('6a2231',850,990,55)
            d.oval('ff9c78/f33638/b82132',850,976+13*button,54)
            d.oval(ivory,838,953+13*button,24,12,a=.7)
            d.rect(ivory,127,561,823,571,a=.36*exp(-14*abs(u-t)))
        if k==2:
            frame(d,517,835,0.,e('tấm thẻ',.59))
            panel(d,363,1094,324,80,'24495f/192939',17)
            show='0 V'
        if k==3:
            a=e('một góc nhỏ',.19)
            b=e('cạnh thẻ',.53)
            c=e('lùi lại',.68)
            frame(d,517,706,pi*a/12,1.,.8,False)
            frame(d,517,1008,pi*(b/2-c/12),1.,.8,False)
            for yy,w,a0 in ((706,193,a),(1008,51,c)):
                d.line(ivory,4,(-193+517 if yy==706 else 517,yy+123),(517+w,yy+123),a=a0)
                for j in (-1,1):d.rect(gold,517+j*w-1.5,yy+113,3,23,a=a0)
        if k in (4,5):
            a=pi*.5+(u-e.at('một vạch mỏng',.26))*.81 if k==4 else u*.78
            frame(d,517,801,a,1-e('tháo tấm thẻ',.3)*.72 if k==5 else 1,.85)
            if k==4:
                d.line('d8edef',4,(171,1101),(863,1101),a=.63)
                d.rect('07405f',177,1073,680,56,a=.52)
                d.rect('fb9d4f' if cos(a)>0 else blue,min(517,517+335*cos(a)),1080,abs(335*cos(a)),42)
                d.rect(ivory,513,1064,8,73)
                d.oval(ivory,517+335*cos(a),1101,13)
            else:graph(d,517,1102,a)
        if k in (6,7,8):
            if k==6:
                t=e.at('Bấm',.85)
                a=pi*.5+min(u-t,0)*pi*.5/max(1.,t-e.at('nhìn khung',.60))
                h=ease(u,t-.15,t+.1)
                if h>.4:score='+ U₀'
            elif k==7:
                a=pi*.5+pi*e('nửa vòng',.13,2.)
                if a>4.68:score='− U₀'
            else:
                t=e.at('nhanh gấp đôi',.19)
                a=2.34*(u-D)+pi*.5
                if u<t:a=2.34*(t-D)+pi*.5+1.17*(u-t)
            frame(d,515,731,a,.59,.64)
            q=2 if k==8 and u>=t else 1
            graph(d,515,945,a,q,43,False)
            graph(d,515,1091,a,q,37*q,True,q>1)
            if score:
                panel(d,706,671,168,95,'375664/152939')
                if k==6:d.rect(ivory,158,562,717,624,a=.39*exp(-9*abs(u-t)))
    if show:txt(img,show,524,1134,49,aqua)
    if k in (4,5,6,7,8):
        if k==4:txt(img,'0',517,1158,32)
        elif k==5:txt(img,'Φ',180,1102,41,gold)
        else:
            txt(img,'Φ',180,945,41,gold)
            txt(img,'U',180,1091,41,aqua)
    if score:txt(img,score,792,717,46,aqua)
