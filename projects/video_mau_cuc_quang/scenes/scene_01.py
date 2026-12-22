from core.khung_doc import *
import cv2,atexit
R='ff788b'
G='74ffc4'
T='ffd581'
B='6fc1ff'
N='0c0d26'
@lru_cache(1)
def footage(path):
    v=cv2.VideoCapture(str(path))
    if not v.isOpened():raise ValueError(path)
    atexit.register(v.release)
    return v
@lru_cache(3)
def frame(path,n):
    v=footage(path)
    if round(v.get(cv2.CAP_PROP_POS_FRAMES))!=n:v.set(cv2.CAP_PROP_POS_FRAMES,n)
    ok,b=v.read()
    if not ok:raise ValueError(n)
    return Image.fromarray(cv2.cvtColor(b,cv2.COLOR_BGR2RGBA))
def iss(p,s,scale=1944):
    plate(p,frame(p.root/'assets/iss.mp4',min(1259,int(30*s))),'ISS  ·  NASA Johnson / SVS   •   Tua nhanh',scale,(.49,.476),.06,dark='050619')
def stars(d):
    i=np.arange(800)
    dots(d,'a39be3',(i*337.577)%1080,(i*i*49.463)%1920,1.9,.61)
    dots(d,'dddeff',(i[:104]*755.536)%1080,(i[:104]*i[:104]*21.45)%1920,3.1,.9)
def gas(p,x,y,r,act=0):
    p.glow(x,y,4*r,4*r,T,act*.56)
    p.ball(x,y,r,'5ba9ce')
    p.dot(x,y,r+5,T,act,4)
    p.tag('O',x,y,r,W,1,1.6*r)
def photon(p,x,y,c,u):
    z=x+273*u
    p.glow(z,y,234,199,c,.8)
    X=np.arange(0,145,2)
    p.path(list(zip(z-X,y+19*np.sin(X*(.125 if c==G else .099))*np.sin(pi*X/146))),c,6,sm(u,0,.18))
    p.dot(z,y,13,W)
def step(p):
    k,t=p.k,p.t
    if k==4 and t<8.6:
        a=sm(t,2.2,3.99)
        gas(p,581,871,92,a**8)
        p.glow(147+347*a,863,140,140,B,1-a**12)
        p.dot(147+347*a,863,17,W,1-a**12)
        p.tag('Trạng thái kích thích',539,1082,49,T,sm(t,6.26,6.96))
        p.tag('Oxygen',565,684,52,B)
        model(p)
        return
    model(p,'Mức năng lượng · Sơ đồ',287)
    if k==4:
        f=sm(t,10.04,12.36)
        for x,y in ((314,1057),(724,812)):
            p.rect(x,y,356,11,'88c1e9');p.glow(x,y+4,430,82,B,.26)
        p.ball(316+390*f,991-245*f-88*sin(f*pi),63,T)
        arrow(p,481,922,638,761,G,f)
        return
    for y in (677,873,1047):p.l(174,y,866,y,'7e8daf',4)
    a=sm(t,.27,2.1)
    gas(p,285,677+196*a,37,1-a)
    arrow(p,348,688,348,850,G,a)
    if a>=.99 and t<6.28:photon(p,356,834,G,sm(t,2,5.01))
    if t>6:
        f=sm(t,6,7.51)
        arrow(p,659,883,659,1022,R,f)
        gas(p,598,873+174*f,36,1-f)
        photon(p,668,1005,R,sm(t,7.49,9.86))
        p.tag('558 nm',333,973,40,G,f)
        p.tag('630 nm',717,760,40,R,f)
    if t>11.25:p.tag('Oxygen  ·  Hai chuyển mức',518,1148,38,W)
AIR=Surface("""#version 330
#include kit
in vec2 uv;out vec4 f;uniform float t,red;
void main(){
 vec2 z=vec2(uv.x,1.-uv.y)*vec2(1080.,1920.);
 vec2 u=z/vec2(1080.,1920.);
 float x=u.x;
 float y=z.y-150.*(x-.46)*(x-.46);
 float h=sin(x*8.+t*.75)+.35*sin(x*23.-t*.37);
 float l=noise(vec2(x*44.+h,t*.44))+.25*noise(vec2(121.*x,t*.91));
 float a=(y-905.-15.*h)*.011;
 float b=(y-731.+28.*h)*.009;
 vec3 col=vec3(.022,.031,.096)+(.32+.66*l)*vec3(.045,.92,.6)*exp(-a*a)*(.5+smoothstep(.0,.94,l));
 col+=red*vec3(1.,.096,.26)*(.25+.65*l)*exp(-b*b);
 col+=vec3(.17,.38,.89)*exp(-abs(y-1074.)*.032);
 col=mix(col,vec3(.02,.033,.076)+vec3(.02,.07,.14)*noise(z*.016),smoothstep(1074.,1081.,y));
 col+=smoothstep(.994,1.,hash(floor(z*.45)))*.42;
 f=vec4(col,1.);
}""")
def chamber(p):
    k,t=p.k,p.t
    narrow=k==8
    f=sm(t,p.at-.58,p.at+.22)
    x=489
    with vector_layer(p.img) as d:
        for j in range(103 if narrow else 14):
            a=(j*245.64)%840+96+35*sin(t+j)
            b=(j*j*79.34)%468+642+35*cos(t+j*3.2)
            if (a-x)**2+(b-880)**2<104**2:continue
            d.oval('8dcff8/37335b',a,b,17,17,.62)
    gas(p,x,880,63,1-f)
    elapsed=min(p.t-(5.3 if narrow else .1),4.2 if narrow else 4.8)
    with vector_layer(p.img) as d:
        d.oval('090f26',228,851,81,81)
    p.dot(228,851,69,'7891b3',1,4)
    a=max(0,elapsed)*1.06
    p.l(228,851,228+53*sin(a),851-53*cos(a),W,5)
    p.dot(228,851,9,T)
    if narrow:
        z=820-237*sm(t,7.2,9.51)+245*sm(t,9.53,11.43)
        p.glow(z,872,174,197,T,f)
        p.ball(z,872,29,T if t>9.55 else B)
        p.tag('Năng lượng truyền đi',536,1093,43,T,sm(t,9.76,10.54),635,N)
    elif f>.1:photon(p,562,877,R,sm(t,4.9,7.35))
    p.tag('Khí dày' if narrow else 'Khí thưa',507,681,52,W,1,465,N)
    model(p,'Mô phỏng',175)
def dial(p,x,y,v,c):
    p.dot(x,y,111,'465582',1,5)
    u=np.linspace(0,2*pi*max(.001,v),86)
    p.path(list(zip(x+111*np.sin(u),y-111*np.cos(u))),c,10)
    p.l(x,y,x+85*sin(u[-1]),y-85*cos(u[-1]),c,7)
    p.dot(x,y,12,c)
