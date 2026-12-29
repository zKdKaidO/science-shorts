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

def pot(d,x,y,s,which,heat=0.,a=1,cut=False):
    if a<.002:return
    c='f9b45b/e26e26/a03518' if which else '7fd0f8/2584cb/255378'
    with d.group(x,y,s=s):
        if not cut:
            shadow(d,0,6,252,a=.48*a)
        for j in (-1,1):
            d.line('183243',39,(213*j,-139),(310*j,-173),(315*j,-93),(211*j,-81),a=a)
            d.line(c,27,(213*j,-139),(310*j,-173),(315*j,-93),(211*j,-81),a=a)
        d.shape('516474/ebfbfd/4a6c7e',(-246,-222),(-245,-29),(-237,7,-194,12,0,16),(190,13,239,6,244,-29),(246,-222),k=1,a=a)
        d.rect(ivory,-163,-203,18,178,a=.21*a)
        d.rect('041723',196,-190,25,168,a=.18*a)
        if not cut:
            d.oval('dce3df',0,-225,251,45,a=a)
            d.oval('1c3a4b',0,-225,237,38,a=a)
            d.oval('66cbe8/358dbb',0,-216,214,25,a=a)
            for j in range(5):
                if heat>.001:
                    d.line('eceeff',7,(-120+57*j,-219),(-106+58*j,-243,-144+57*j,-289,-111+57*j,-316),a=.5*a*heat)
        else:
            d.rect('164866',-225,-225,450,214,a=a)
            d.rect('71deff/277bb6/244777',-225,-175,450,164,a=a)
            d.rect('ffd378/ffbd5d/ed6759',-225,-112,450,104,a=.65*heat)
            d.rect('c9fffa',-224,-175,448,6,a=a*.87)
        if which:
            panel(d,-221,-4,442,27,'585f69/acb3b2/313e4c',9,a)
            panel(d,-221,-4,442,27,'ffe768/ff8c33/df2924',9,a*heat)
def hob(d,x,y,heat=0.):
    with d.group(x,y):
        shadow(d,0,101,383,48)
        panel(d,-370,-59,740,165,'9baab6/344b5d/142c3b',31)
        panel(d,-373,-75,746,136,'193345/090e18',27)
        d.oval('ff7a4a',0,0,245,65,a=.66*heat,k=3)
        ring(d,0,-8,270,49,c='bdcfd7',w=3,a=.75)
        d.rect('6a8590',-299,69,600,3)
        pole(d,308,30,12)
def spiral(d,x,y,u,signal):
    pts=[]
    for i in range(251):
        a=tau*8*i/250
        r=44+221*i/250
        pts.append((x+r*cos(a),y+.28*r*sin(a)))
    d.line('361515',14,*pts)
    d.line(copper,10,*pts)
    if signal:
        k=sin(4*u)
        for i in (32,100,174,214):
            X,Y=pts[i]
            d.oval(aqua,X,Y,9,a=abs(k))
def draw(img,k,u,D):
    bench(img,u)
    e=Beat(k,u,D)
    with vector_layer(img) as d:
        if k==1:
            b=e('đặt lại',.4)
            q=e('Đổi sang',.54,.95)
            h=e('nước bắt đầu',.86,1.18)
            hob(d,517,992,h)
            pot(d,517-720*q,962-97*sin(pi*b)-111*q,1.,False,a=1-q)
            pot(d,517+720*(1-q),962-111*(1-q),1.,True,h,a=q)
            if q<.85:
                ring(d,523,1042,77,14,red,6,.6+.4*sin(10*u))
                d.line(red,6,(469,1017),(585,1066))
        if k==2:
            r=e('lật hai cái đáy',.49)
            for j,x in enumerate((301,744)):
                pot(d,x,843-int(r*135),.52,j,a=1-r)
                tilt=e('nghiêng nồi',.81,1.47) if j else 0.
                if r>.01:
                    d.oval(steel,x,770,167,149-48*tilt,a=r,k=1)
                    for w in [10,63,116]:
                        ring(d,x,770,166-w,(148-w)*(1-.31*tilt),steel if j==0 else '2f4652',5,r*.75)
                    if j:d.oval('456173/b1bfc2/263949',x,770,132,119-37*tilt,a=r,k=1)
                s=e('nam châm',.26)
                t=e('đều tuột',.38)
                b=e('Một bên',.63)
                z=761+310*(t-r+b*(1-j))
                if s>.003:
                    with d.group(x+19*tilt,z+31*tilt,r=-.22+.73*tilt,s=s):
                        panel(d,-80,-26,160,52,'2247b1/57cfee',12)
                        panel(d,-80,-26,84,52,'ec332b/f77457',10)
                shadow(d,x,1102,161)
        if k in (3,4,5,6,8):
            rise=e('nhấc nồi ra',.16,1.4) if k==8 else 0
            h=e('nóng lên',.72) if k==5 else 1. if k==8 else 0
            if k==8:
                hob(d,520,1012,1.)
                pot(d,520-126*rise,975-155*rise,.9,True,1)
                d.oval('ffd566',516,990,222,49,a=.76*rise,k=3)
                ring(d,517,1005,208,37,'ffa84c',4,rise)
                if u>e.at('truyền nhiệt',.64):
                    arrow(d,683,828,683,969,'ff8344')
                    arrow(d,585,766,585,630,'ffb745')
            else:
                spiral(d,520,1039,u,k!=3 or e('đổi chiều',.67)>.25)
                panel(d,191,899,660,36,'abcadb/415668/23364b',9)
                d.rect('b8eff7',209,906,621,6)
                pot(d,520,828,1.08,True,h,1,True)
                field=e('Mỗi lần',.59) if k==3 else 1
                m=sin(3.14*u)
                if k in (3,4,6):
                    for xx in (382,512,642):
                        arrow(d,xx,910+122*m,xx,910-122*m,aqua,10,field)
                    for xx in (225,815):
                        arrow(d,xx,930-96*m,xx,930+96*m,blue,7,.75*field)
                if k in (4,5,6):
                    p=e('một vòng tròn',.5) if k==4 else 1
                    d.oval('a9502d',520,822,222,53,a=.64*p)
                    loop(d,520,822,192,47,gold,u,cos(u*3.14)<0,p*abs(cos(u*3.14)))
                    if k==5:
                        for x in (380,520,660):arrow(d,x,792,x,693,'ffc55b',9,h)
                    if k==6:
                        for x in (442,584):
                            arrow(d,x,925-112*cos(u*3.14),x,925+112*cos(u*3.14),gold,7,e('ngược về',.54))
        if k==7:
            a=e('Đặt nồi',.57)
            hob(d,516,744)
            pot(d,516,713,.57,True,0,a)
            panel(d,150,865,730,276,'0b2032/102738',18)
            for y in (938,1053):d.line('b9dfea',2,(167,y),(859,y),a=.42)
            for j in range(2):
                col=(aqua,gold)[j];y=938+j*115
                X=364+j*(146-89*a)
                d.line(col,7,*[(174+n*7,y-43*sin((174+n*7-X)*tau/619)) for n in range(98)])
                d.line(col,4,(X,873),(X,1114));d.oval(col,X,y,10)
            arrow(d,366,995,510-89*a,995,ivory,6)
    if k==7:
        txt(img,'U',109,941,40,aqua)
        txt(img,'I',109,1056,40,gold)
