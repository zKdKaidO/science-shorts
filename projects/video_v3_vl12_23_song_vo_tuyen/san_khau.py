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


def clap(d,x,y,a,s=1):
    with d.group(x,y,s=s):
        for j in (-1,1):
            with d.group(j*(39+80*(1-a)),0,r=j*.27*(1-a)):
                panel(d,-47,41,94,93,'d6e4eb/668698',21)
                panel(d,-48,69,96,31,'ffaf66/b94f2a',10)
                panel(d,-38,-77,76,131,'f9eee2/9eaebd',34)
                for i in range(4):
                    panel(d,j*(15*i-21)-13,-143+7*(i-1.4)**2,26,103,'fffbef/8193aa',12)
                panel(d,17*j-21,-43,42,94,'e7ebec/9baebe',18)
                d.oval('738b98',j*8,14,14)
        if a>.75:
            for i in (-1,0,1):
                d.line(gold,7,(i*34,-156),(i*64,-207),a=(a-.75)*4)

def cabin(d,x,y,s):
    with d.group(x,y,s=s):
        d.oval('9eb1bf/eff8f7/657186',0,0,231)
        d.oval('355164/152538',0,0,205)
        d.oval('123343/266984/124259',0,0,191)
        ring(d,0,0,189,c='70b1c9',w=3)
        for j in range(12):
            pole(d,217*cos(j*pi/6),217*sin(j*pi/6),7)
        d.oval('def7fd',-72,-148,43,12,a=.23)

def phones(d,x,y,s,sound,mute=0):
    with d.group(x,y,s=s):
        ring(d,0,0,154,174,c='c4e4df/364f61',w=36,st=pi*.94,end=2.06*pi)
        ring(d,0,0,145,158,c=ink,w=21,st=pi*1.11,end=1.89*pi)
        for j in (-1,1):
            with d.group(154*j,34,r=-j*.26):
                panel(d,-47,-90,94,180,brass,33)
                panel(d,-53*j-28,-99,56,198,'334958/142441/0a1423',19)
                panel(d,-77*j-8,-73,16,146,steel,7)
        for i in range(3):
            r=23+i*19
            for j in (-1,1):
                ring(d,-61*j,36,r,r*1.15,c=aqua,w=6,a=sound,st=-.73+(j<0)*pi,end=.73+(j<0)*pi)
        if mute>0:
            for a in (-1,1):d.line(red,14,(-53,44-53*a),(53,44+53*a),a=mute)

def mic(d,x,y,s,v):
    with d.group(x,y,s=s):
        panel(d,-15,58,30,133,steel)
        panel(d,-90,153,180,40,steel)
        panel(d,-74,-127,148,221,'9dabb0/455777/253558',66)
        panel(d,-74,-130,147,136,'293e53/182336',47)
        for i in range(9):
            panel(d,-61,-111+i*12,108,5,steel,2)
        d.oval(gold,-3,45,13)
        for j in range(2):panel(d,-78+j*10+v*6,-102,8,102,aqua,3)
def earth(d,x,y,s):
    with d.group(x,y,s=s):
        d.oval(blue,0,0,311,a=.63,k=3)
        d.oval('2ad5e4/1775aa/0d1e3b',0,0,201,k=2)
        d.shape('a1d79f/467d65',(-117,-137),(-18,-174),(23,-150),(7,-113),(83,-99),(93,-36),(142,-28),(118,28),(33,39),(-13,108),(-85,86),(-63,34),(-137,-27))
        d.shape('9acc7b/427f69',(101,55),(121,99),(72,148),(61,85))
        ring(d,0,0,189,c='b9fbff',w=8,st=2.18,end=4.04)

def rf(d,x,y,s,u):
    with d.group(x,y,s=s):
        d.line(steel,17,(0,117),(0,-126))
        d.oval(steel,0,-122,20)
        panel(d,-76,101,152,56,steel)
        for j in (-1,1):
            d.oval(red if j==1 else blue,0,-12+89*j*cos(5*u),14)
        for n in range(4):
            f=(n*.25+u*.55)%1
            r=45+175*f
            ring(d,0,0,r,c=gold,w=6,a=1-f,st=-.71,end=.71)
def trace(d,x,y,w,h,t,c,n,wave=False):
    d.line('6098a0',3,(x,y),(x+w,y))
    data=[]
    for i in range(220):
        phase=i/219.
        g=exp(-((phase-.45-.05*sin(t))**2)*62)
        z=.8*g*sin(phase*31)
        if wave:z=(.53+.53*z)*sin(phase*74-7*t)
        data.append((x+w*phase,y-h*z))
    d.line(c,6,*data)

def draw(img,k,u,D):
    e=Beat(k,u,D)
    bench(img,u,1.)
    with vector_layer(img) as d:
        if k==1:
            t=u-e.at('vỗ tay',.33)-1.17
            m=exp(-(t*3)**2)
            cabin(d,305,757,.92)
            clap(d,305,767,m,.77)
            earth(d,788,962,1.02)
            phones(d,780,965,.83,exp(-((t-.24)*4)**2))
        if k==2:
            t=max(0,u-e.at('chạm nhau',.08))
            b=e('Cái micro',.90,1.16,.57)
            with d.group(403,855,s=1.31):
                cabin(d,0,0,1)
                clap(d,-75,11,exp(-(t*2)**2),.55)
                for j in range(4):
                    a=(.4*t+.25*j)%1
                    ring(d,-79,0,49+170*a,c=gold,w=4,a=(1-a)*(.97-.75*b),st=-.52,end=.52)
            mic(d,547+80*b,866,.72+.67*b,sin(23*u))
        if k==3:
            mic(d,201,859,.80,sin(22*u))
            panel(d,315,643,439,416,'405669/233747',25)
            for j,c in enumerate([aqua,gold]):
                panel(d,342,664+j*195,382,156,ink)
                if not j or e('dao động điện',.35)>.12:
                    trace(d,356,744+j*195,350,68,u,c,j,j)
            b=e('bật tắt đèn',.49)-e('sóng vô tuyến',.90)
            if b>.03:
                on=(1+cos(7*u+sin(7*u)))**2/4
                d.oval('ffa942',873,790,120,a=on*b,k=3)
                panel(d,843,828,60,68,steel)
                d.oval('7e7471',873,792,59)
                d.oval(gold,873,792,59,a=on*b)
            if e('sóng vô tuyến',.91)>.18:rf(d,821,834,.74,u)
        if k==4:
            b=e('ánh sáng',.62)
            d.oval('ffbe58',188,690,180,a=b,k=3)
            d.oval('ffed96/ff9045',188,690,83,a=b)
            rf(d,175,935,1.10,u)
            earth(d,859,871,.75)
            for j in range(4):
                f=(u*.33+.25*j)%1
                ring(d,175,931,222+348*f,c=aqua,w=5,a=(1-f)*e('lan ra xa',.31),st=-.33,end=.33)
                d.line(gold,5,(285+j*6,671+21*j),(708+24*j,799+26*j),a=b*.87)
        if k in (5,6,7):
            W=398
            t=0 if k==5 else u*.24 if k==6 else min(u,e.at('Dừng hình',.78))*.17
            param=e.at('một cái đỉnh',.85)-.37 if k==6 else 0
            if k==6 and u>param:t=param*.24+(u-param)*.32
            A=1 if k==7 else e('Nối các đầu',.51) if k==6 else 0
            y=870 if k!=7 else 912
            h=182 if k!=7 else 122
            arrow(d,120,y,951,y,'b8ddde',5)
            if A>0:
                d.line(red,6,*[(120+4*j,y-h*cos(tau*((120+4*j-521)/W-t))) for j in range(207)],a=A)
            if k!=7:
                for j in range(-7,8):
                    if j!=0 and A<=.02:continue
                    x=521+j*W/8
                    z=cos(tau*(j/8-t))
                    a=.65*A if j else 1
                    b=e('mũi tên đỏ',.29) if k==5 else 1
                    arrow(d,x,y,x,y-h*z,red,11 if not j else 5,a*b)
                    if not j:
                        r=e('mũi tên xanh',.44) if k==5 else 1
                        d.oval(ivory,x,y,9)
                        if r>.02 and abs(z)>.04:spot(d,x,y,35*r*abs(z),z,blue)
                arrow(d,648,1109,903,1109,gold,9,e('sang phải',.78) if k==5 else 1)
                if k==6 and u>param:
                    p=521+W*(t-int(param*.24+.78))
                    if 126<p<941:
                        d.oval(ivory,p,y-h,13)
                        d.oval(gold,p,y-h,45,k=3)
            else:
                m=e('ba mét',.73)
                p=521+W*(t-int(t+1))
                if p<146:p+=W
                for x in (p,p+W):
                    d.line(ivory,3,(x,y-h),(x,1117),a=m)
                    d.oval(ivory,x,y-h,11,a=m)
                arrow(d,p,1091,p+W,1091,gold,6,m)
                arrow(d,p+W,1091,p,1091,gold,6,m)
        if k==8 and u>e.at('quãng im lặng',.94)-.56:
            cabin(d,235,732,.62)
            clap(d,235,721,.04,.48)
            earth(d,807,984,.9)
            phones(d,807,980,.56,0)
        elif k==8:
            mute=e('tắt tiếng tai nghe',.34,.25)-e('Bật lại',.51,.25)
            rf(d,169,847,.78,u)
            panel(d,355,716,304,259,steel,21)
            panel(d,373,753,268,128,ink)
            trace(d,382,812,252,59,u,aqua,1)
            switch(d,573,928,1-2*mute,red,.49)
            d.oval(aqua,427,924,14)
            phones(d,813,859,.80,(1-mute)*(.66+.34*sin(10*u)),mute)
    if k==7:
        txt(img,'300 000 000 m/s',523,585,39)
        txt(img,'100 000 000 Hz',523,662,39,a=e('một trăm triệu',.38))
        with vector_layer(img) as d:d.line(ivory,4,(291,621),(753,621),a=e('một trăm triệu',.38))
        txt(img,'≈ 3 m',p+W/2,1144,43,gold,m)
