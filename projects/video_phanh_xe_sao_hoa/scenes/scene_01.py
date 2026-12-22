from core.khung_doc import *
import cv2

@lru_cache(1)
def camera(path):
    return cv2.VideoCapture(str(path))

@lru_cache(4)
def frame(path,k):
    cap=camera(path)
    if int(cap.get(1))!=k:cap.set(1,k)
    ok,arr=cap.read()
    if not ok:raise RuntimeError((path,k))
    im=Image.fromarray(cv2.cvtColor(arr,cv2.COLOR_BGR2RGBA))
    im.info['scale']=1
    return im

def film(p,a,b,phase):
    return frame(p.root/'assets'/'sequence.mp4',round(mix(a,b,min(1,max(phase,0)))))

def terrain(d):
    d.rect('190f27/af5038/fcd491',0,0,1080,1130)
    d.oval('fff0bb',825,646,240,240,.6,3)
    d.oval('fff5da',825,646,46,46)
    for j in range(4):
        x=np.arange(-30,1140,17)
        y=748+j*73-74*np.sin(x*.008+5*j)-11*np.sin(x*.035+j)-7*np.sin(x*.12)
        d.shape(['ce7951/e18b52','ab5035/e49466','79332d/c05d3a','78332e/f49450'][j],*zip(x,y),(1135,1360),(-35,1360))
    d.rect('c97348/421c23/120f21',0,1032,1080,894)
    gen=np.random.default_rng(32)
    for j in range(112):
        x,y=gen.uniform(0,1080),gen.uniform(1026,1405)
        r=gen.uniform(1,14)
        d.oval('331924',x-r*.8,y,r*1.8,r*.3,.66)
        d.oval('ea925a/6b3430',x,y-r*.26,r,r*.61)

def stone(d):
    d.oval('301626',-27,0,196,31,.79,3)
    d.shape('ad583c/511e20',(-116,0),(-82,-87),(7,-143),(80,-111),(134,-10),(55,10))
    d.shape('ffd38e/dc6c40',(-82,-87),(7,-143),(80,-111),(34,-73))
    d.shape('f59c5e/973c2a',(34,-73),(80,-111),(134,-10),(61,-29))
    d.shape('6b2824/963a26',(-116,0),(-10,-57),(34,-73),(13,-8))
    for j in range(16):d.line('d67c57',1,(-81+j*4,-36+j*2),(-16+j*6,-58+j*3),a=.54)

def wheel(d):
    for r,c in [(48,'120e1a'),(40,'524237/131220'),(32,'f6c490/6b5852'),(24,'262332'),(11,'afa394')]:d.oval(c,0,0,r,r)
    for j in range(24):
        with d.group(r=j*pi/12):
            d.line('967563',3,(39,-4),(47,3))
            if j%4==0:d.line('b59c89',5,(8,0),(31,0))

def chassis(d):
    for x in (-153,0,147):
        d.line('443333',17,(x,0),(x*.61,-48),(0,-65))
        d.line('d9c3ab',7,(x,0),(x*.61,-48),(0,-65))
    d.rect('292836/827976',-158,-136,304,71)
    d.rect('fff9d9/dc9c66/a25129',-149,-117,283,46)
    for i in range(20):d.rect('815134',-134+i*13,-112,4,33,.7)
    d.rect('dee4df/67605b',-178,-150,335,21)
    for x in (-127,-48,22):d.rect('f6edda/c3936b',x,-180,60,29)
    for i in range(7):d.rect('222334',-233,-164+i*9,67,5)
    d.line('66544d',23,(92,-148),(92,-276))
    d.line('f7f2dc',10,(96,-148),(96,-276))
    d.rect('f3eddb/8d877d',41,-323,119,60)
    for x in (65,132):
        for r,c in [(20,'33323a'),(14,'0e1a29'),(9,'275884'),(4,'a2e3ff')]:d.oval(c,x,-294,r,r)
    d.line('ece7d9',7,(-58,-157),(-91,-222))
    d.shape('f6e8ca/ab8755',(-133,-193),(-110,-256,-52,-236),(-39,-203))

def road(p):
    t=p.t;f=sm(t,1.6,10.35);x=239+337*f
    with vector_layer(p.img) as d:
        stamp(d,terrain,0,0)
        stamp(d,stone,899,1040,1.07)
        d.oval('331624',x-28,1061,326,41,.95,3)
        stamp(d,chassis,x,1007+2*sin(t*7)*sin(pi*f))
        for w in (-153,0,147):stamp(d,wheel,x+w,1007,r=f*7.02)
    p.tag('Giả định',213,613,30,W,1,251,D)
    p.tag('PHANH',718,650,42,W,1,257,'d04e2a' if 8.6<t<9.6 else D)
    p.tag('Còn 10 giây',780,815,43,A,sm(t,4.1,4.46)*(1-sm(t,6.32,6.8)),324,D)
    arrow(p,x+185,941,786,941,A,.94,1-sm(t,8,10))

MARS=Surface("""#version 330
#include kit
in vec2 uv;
uniform float xx, tm;
out vec4 f;
void main(){
 vec2 q=(vec2(uv.x*1080.,(1.-uv.y)*1920.)-vec2(xx,864.))/129.;
 float h=length(q);
 if(h>1.)discard;
 vec3 n=vec3(q,sqrt(max(0.,1.-dot(q,q))));
 vec2 z=vec2(atan(n.x,n.z)+tm*.047,asin(n.y))*3.;
 float a=.51*noise(z)+.25*noise(z*2.7)+.16*noise(z*7.)+.08*noise(z*28.);
 vec3 c=mix(vec3(.37,.124,.08),vec3(1.,.56,.32),smoothstep(.31,.63,a));
 c=mix(c,vec3(.95,.82,.69),smoothstep(.94,1.04,abs(q.y)+a*.064));
 float l=dot(n,normalize(vec3(.85,-.55,.46)));
 f=vec4(c*(.23+.85*max(l,0.))+vec3(.85,.55,.37)*pow(1.-n.z,3.),1.);
}""")

def relay(p):
    k,u,t=p.k,p.u,p.t
    bed(p,'030916/192845/060a18',('254381',704,748,772,878,.46,3));p.stars()
    gap=309 if k!=7 else 262+67*sin(t*.71)
    x,X=528-gap,528+gap
    p.glow(x,864,335,335,'cd5b41',.32)
    p.glow(X,864,352,352,'346ac8',.41)
    surface(p.img,MARS,xx=float(x),tm=t)
    planet(p.img,X,864,126,t*.13)
    p.tag('Sao Hỏa',x,675,39,'ffa770')
    p.tag('Trái Đất',X,675,39,'8bdeff')
    if k==7:
        p.l(x+132,868,X-131,868,C,4,1-sm(t,6.5,7.2))
        if t>6.51:
            a=sm(t,6.51,7.6)
            for u in [-1,1]:
                p.rect(515+u*72,705,75,38,'407eca',a)
                for j in range(4):p.l(515+u*(44+18*j),686,515+u*(44+18*j),724,B,2,a)
            p.box(515,705,64,61,A,a)
            p.flow([(x+81,779),(515,741),(X-86,782)],A,7,7,.31,a)
            p.tag('Vệ tinh chuyển tiếp',515,1082,39,W,a)
        return
    m=sm(t,7.12,10.09) if k==3 else sm(t,7.37,10.19) if k==4 else sm(t,3.02,8.48)
    a,b=(x+127,X-127) if k!=5 else (X-127,x+127)
    p.l(a,865,b,865,'447793',4)
    pos=mix(a,b,m)
    arrow(p,a,865,b,865,C,m)
    p.glow(pos,865,76,76,C,.7)
    p.dot(pos,865,15,W)
    p.tag('10 phút' if k==3 else ('Ảnh · 10:00' if k==4 else 'Lệnh · 10:10'),525,784,35,A,sm(t,6.4,7.4) if k!=5 else 1,340)
    if k in (4,5):
        for j,col1 in ((x,'ffb672'),(X,'97ecff')):
            p.tag('10:%02d'%(10*(k-4)+int(10*m+.0001)),j,1056,56,col1)
        p.tag('10:10 − 10:00 = 10 phút' if k==4 else '10 phút + 10 phút = 20 phút',530,1156,45,W,sm(t,11.68,12.31) if k==4 else sm(t,13.52,14.55),837)
    else:p.tag("Ví dụ · Một chiều",524,1095,35,W)
