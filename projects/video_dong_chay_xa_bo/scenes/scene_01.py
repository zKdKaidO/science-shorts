"""Mô hình định tính. Trên không, phía dưới là bờ. Trong lát cắt, bờ ở bên phải."""
from core.minh_hoa import *
from core.visual import Surface, surface, vector_layer, stamp, dots
import numpy as np

SEA=Surface("""#version 330
#include kit
in vec2 uv;
uniform float tm, zoom, reveal, patch;
out vec4 f;
float fb(vec2 z){
 float a=0., e=.54;
 for(int j=0;j<5;j++){a+=noise(z)*e;z=mat2(1.46,-1.69,1.69,1.46)*z+3.7;e*=.51;}
 return a;
}
float sq(float x){return x*x;}
void main(){
 vec2 p=(vec2(uv.x,1.-uv.y)*vec2(1.,1.77778)-vec2(.5,.84))/zoom+vec2(0.,.84);
 float x=p.x,y=p.y;
 float slow=fb(p*5.+vec2(0.,-tm*.11));
 float dist=abs(x+.021*sin(y*11.+tm*.31))+.084*(slow-.52);
 float river=mix(smoothstep(.068,.179,dist),1.,patch);
 float bank=1.092+.019*sin(12.*x)+.014*sin(6.*x+tm*1.9)+.038*slow;
 float sand=exp(-sq((y-.793+.04*slow)*8.5))*river;
 vec2 r=p*vec2(14.,27.)-vec2(0.,tm*.59);
 float n=fb(r);
 float z=fb(r*3.1+n*.83);
 float g=fb(p*vec2(43.,127.)-vec2(0.,tm*1.4));
 float h=fb(p*vec2(142.,198.)+2.3*z+tm*.31);
 float depth=sat((y-.262)*.75+.235*sand+.19*slow-.25*(1.-river));
 vec3 c=ramp(vec3(.012,.082,.16),vec3(.02,.39,.42),vec3(.14,.76,.68),depth);
 c=mix(c,vec3(.89,.77,.47),sand*reveal*.79);
 c*=1.-.72*patch*smoothstep(.1,.6,y)*exp(-sq((x+.11*sin(y*7.))*5.2)-sq((y-.81)*5.)+.29*(z-.4));
 c+=vec3(.38,.64,.71)*((n-.43)*.16+(z-.48)*.28+.1*slow+smoothstep(.625,.97,g)*.66);
 float ph=(y-tm*.084+.052*slow+.023*n+.009*sin(x*27.+tm)+.009*z+.012*h)*5.;
 float wave=fract(ph);
 float surf=smoothstep(.43,.84,y)*river;
 c*=.94+.086*cos(ph*6.283+2.);
 float curl=abs(wave-.07);
 float lace=.56*n+.6*z+.28*g+.34*h;
 float froth=(1.-smoothstep(.04,.75,wave))*smoothstep(.52,.96,lace-wave*.45);
 float edge=1.-smoothstep(.02,.141,curl);
 float foam=surf*max(froth,edge*.97);
 c*=1.-.26*smoothstep(.68,.96,wave)*surf;
 float beach=y-bank-(n-.45)*.044;
 float grain=hash(floor(p*1440.));
 vec3 shore=mix(vec3(.58,.387,.244),vec3(.94,.782,.54),smoothstep(-.012,.101,beach+.012*z));
 shore+=.13*vec3(z-.54)+.15*(grain-.5);
 c=mix(c,shore,smoothstep(-.013,.011,beach));
 foam*=1.-smoothstep(-.03,.01,beach);
 foam=max(foam,(1.-smoothstep(.003,.059,abs(beach)))*smoothstep(.23,.8,n+g*.54));
 c=mix(c,vec3(.91,1.,1.),foam);
 c+=.4*smoothstep(.785,.954,.59*g+.41*h+.25*edge)*(1.-smoothstep(.025,.05,beach));
 float wet=smoothstep(.0,.135,beach);
 c*=1.-.68*smoothstep(1.064,1.242,y);
 c+=wet*vec3(.096,.075,.05)*(fb(p*vec2(88.,371.))-.45);
 c+=vec3(.07,.067,.055)*wet*sin(p.y*85.+5.*slow+z)*.16;
 c+=wet*vec3(.125,.103,.079)*smoothstep(.76,.96,h);
 c*=1.-.59*smoothstep(1.37,1.81,y);
 c*=.59+.41*smoothstep(.31,.67,y);
 c*=1.-.14*sq(x*2.);
 f=vec4(c,1.);
}""")

def flow_arrow(p,x,y,X,Y,ink,f,a=1):
    p.arrow(x+2,y+3,X+2,Y+3,'032740',18,.71*a,f)
    p.arrow(x,y,X,Y,ink,10,a,f)

def foam(p,x,y,t,a=1):
    # A small group of bubbles drifts together. The eddies never reset the point of interest.
    j=np.arange(67)
    phase=2.4*j+sin(t*.75)*.49
    rad=(7.4+.85*j)*(1+.15*np.sin(t*2+j))
    xs=x+np.cos(phase)*rad
    ys=y+np.sin(phase)*rad*.63+np.sin(t*1.5+j*1.3)*6
    rs=3.2+3.7*np.sin(j*17+t)**2
    with vector_layer(p.img) as d:
        d.oval("f3fffd",x,y,74,45,.64*a,3)
        dots(d,'052b3a',xs+1,ys+3,rs+1,.32*a)
        dots(d,'f4fffe',xs,ys,rs,.96*a)
    for i in range(2):
        q=i*pi+.45*t
        p.path([(x+77*cos(q+j*.056),y+62*sin(q+j*.056)) for j in range(24)],A,5,.95*a)

def aerial(p):
    t,k=p.t,p.k
    surface(p.img,SEA,tm=float(t),zoom=1.+(.107 if k in (1,2,5,8) else .036)*sin(pi*p.u),
            reveal=sm(t,.95,2.85) if k==5 else 0.,patch=float(k==10))
    if k in (1,2,5,7,8,9):
        p.tag('BỜ BIỂN',540,1171,26,W,1,285,'092632')
    if k in (1,2,8):
        if k==1:
            f=.58*sm(t,.8,3.6)+.42*sm(t,4.,10.36)
        elif k==2:
            f=sm(t,4.1,16.12)
        else:
            f=sm(t,7.55,11.36)
        x=533+21*sin(f*6.4)+6*sin(t*2.6)
        y=1041-345*f+7*sin(t*2.1)
        if k==2:
            a=sm(t,6.2,9.4)
            flow_arrow(p,269,673,269,1045,C,sm(t,7.5,10.4),a)
            flow_arrow(p,655,1033,655,684,A,sm(t,9.3,11.6),a)
            sy=674+363*sm(t,11.72,14.8)
            p.dot(270,sy,28,'072b3a',sm(t,11.68,11.93))
            p.dot(270,sy,17,C,sm(t,11.68,11.93))
            p.tag('Sóng',316,644,31,C,a,173,D)
            p.tag('Nước',744,651,31,A,a,175,D)
        if k!=8 or t>=6.45:foam(p,x,y,t,sm(t,6.45,6.95) if k==8 else 1.)
    if k==5:
        for i in (-1,1):
            p.tag('Cồn cát',540+i*320,844,37,W,sm(t,1.35,2.05),259,D)
            p.l(540+i*429,908,540+i*(429-266*sm(t,1.3,3.2)),908,A,7,sm(t,1.4,1.8))
            p.dot(540+i*163,908,10,A,sm(t,3.,3.3))
        p.tag('Rãnh sâu',540,751,34,A,sm(t,4.1,4.63),245,D)
    if k in (7,8) and (k==7 or t<4.4):
        for i in (-1,1):
            f=sm(t,6.3,10.38) if k==7 else 1.
            flow_arrow(p,540+i*390,1025,540+i*28,1025,A,f)
            if f>.95:
                for j in range(4):
                    p.dot(540+i*(68+305*((1-t*.35+j/4)%1)),1025,7,W)
        if k==8:
            flow_arrow(p,540,1015,540,664,A,sm(t,.46,2.86))
            for j in range(7):
                h=(t*.42+j/7)%1
                if h<sm(t,.46,2.86):p.dot(540,1006-312*h,8,W)
    if k==10:p.tag('Ví dụ · Đáy sẫm màu',540,1080,32,W,1,660,D)

def tray(p):
    t=p.t
    with vector_layer(p.img) as d:
        d.rect('06192b/135f74/061421',0,0,1080,1920)
        d.oval('051423',548,1120,581,136,.82,3)
        d.shape('577786/244857',(135,738),(216,679),(913,679),(956,738),(920,1074),(135,1074))
        d.line('bedee5',6,(135,738),(216,679),(913,679),(956,738))
        for i in range(6):d.line('93cad9',3,(154,1092+i*3),(935,1092+i*3),a=.12)
        z=sm(t,.55,2.88)
        x=np.linspace(144,937,65)
        level=969-116*z
        tilt=sm(t,.54,2.11)*(1-sm(t,2.65,4.4))
        y=level-65*tilt*np.cos(pi*(x-145)/792)+6*tilt*np.sin(x*.066-t*6.)
        pts=list(zip(x,y))
        d.shape('80e7e0/097ca9/053761',*pts,(937,1069),(144,1069))
        d.shape('9ffef5',*pts,*zip(x[::-1],y[::-1]-19),a=.47)
        d.line('edfffc',6,*pts)
        alpha=sm(t,.45,.82)*(1-sm(t,2.19,2.74))
        if alpha>0:
            d.shape('aff5ff/28acbd/92fafa',(-8,521),(221,532,281,651,287,789),(288,y[12]+5),(241,y[12]+19),(247,685,229,618,-8,597),a=alpha,k=1)
            j=np.arange(36)
            dots(d,'dcffff',264+np.sin(j*4+t)*48,y[12]+(j*17-t*96)%94,2+3*np.sin(j)**2,alpha*.78)
        d.line('e7feff',13,(134,726),(134,1081),(948,1081),(948,726))
        d.line('c3ddee',6,(134,737),(949,737),a=.6)
        d.rect('baf6ff',165,753,22,300,.25)
        d.rect('eaffff',201,753,6,300,.25)
        for j in range(8):d.rect('c5ebf1',865,778+j*34,42 if j%2==0 else 28,3,.64)
    flow_arrow(p,272,982,807,982,A,sm(t,2.69,4.25),1-sm(t,4.24,4.86))

def skyline(d):
    d.rect('06213d/127596/ffd79d',0,0,1080,850)
    d.oval('ffcc7c',784,668,322,322,.82,3)
    d.oval('fff5c9',784,668,76,76,.96)
    for j in range(3):
        x=np.arange(-15,1100,12)
        y=745+j*40+np.sin(x*.015+4*j)*23+np.sin(x*.034+j)*12-92*np.exp(-((x-(1044-j*43))/104)**2)
        d.shape(['688e9b','346980','14485f'][j],*zip(x,y),(1098,890),(-15,890))
    for i in range(8):
        d.oval('ffebc4',736+13*i,737+5*i,101-6*i,2.2,.64)

def sky(d,t):
    stamp(d,skyline,0,0)
    for j in range(5):
        x=120+51*j+3*t
        d.oval('e0f6fc',x,680-13*sin(j),129-6*j,6+5*sin(j),.26)
    for j in range(3):
        x=335+29*j+14*t;y=626-25*sin(j*5.)
        flap=7*sin(t*4+j)-4
        d.line('123451',3,(x-13,y+flap),(x-8,y-4,x,y),(x+6,y-5,x+13,y+flap))

def bed(d):
    x=np.linspace(-6,1086,92)
    z=1172-247*np.exp(-((x-642)/133)**2)-407*np.clip((x-786)/295,0,1)
    d.shape('f4cd85/894925/101e2a',*zip(x,z),(1086,1921),(-6,1921))
    for j in range(1,11):
        d.line('ab6337' if j%2 else 'ffe49c',3,*zip(x,z+j*10+4*np.sin(x*.051+j)),a=.16)
    rng=np.random.default_rng(31)
    xs=rng.uniform(0,1080,1320)
    dots(d,'79421e',xs,np.interp(xs,x,z)+rng.uniform(0,210,len(xs)),rng.uniform(.4,3,len(xs)),.48)
    d.line('ffe8a8',6,*zip(x,z))
    d.rect('162333/061a28/071826',0,1172,1080,760,.64)

def gauge(d,x,level,ink,mean,alpha):
    with d.group(x,0):
        d.oval('001623',0,1088,220,48,.9*alpha,3)
        d.rect('26405a/031a2d/123047',-118,645,236,438,alpha,1)
        d.oval('d5fafa',0,639,126,17,alpha)
        d.oval('082337',0,640,114,12,alpha)
        d.rect('34aebe/087fa9/04355d',-109,level,218,1084-level,alpha)
        d.oval('6ae1e4/affff2',0,level,109,11,alpha)
        d.rect('5597bb/caedfa/134d66',-121,645,17,434,.87*alpha,1)
        d.rect('5597bb/caedfa/134d66',104,645,17,434,.87*alpha,1)
        d.rect('dff8ff',-54,660,32,404,.1*alpha)
        d.rect('dff8ff',78,660,9,404,.24*alpha)
        d.rect('5c8599/e8ffff/285370',-125,635,250,15,alpha,1)
        d.rect('648598/e8ffff/28536a',-125,1074,250,26,alpha,1)
        for j in range(17):
            d.rect('fff9dd',-100,666+j*24,58 if j%4==0 else 28,4,alpha)
        if mean:
            d.rect('08192d',-136,mean-7,272,16,alpha)
            d.rect(ink,-136,mean-5,272,10,alpha)
            d.shape(ink,(152,mean-15),(152,mean+15),(130,mean),a=alpha)

def section(p):
    t,k=p.t,p.k
    side=k==3
    wave_t=t-10.53 if side else t+1
    x=np.linspace(-10,1090,115)
    focus=644+wave_t*131
    with vector_layer(p.img) as d:
        sky(d,t)
        phase=(x-focus)*.018
        peak=np.exp(-((x-633)/154)**2)
        y=833-(15+46*peak)*np.cos(phase+peak*.36*np.sin(phase))
        d.shape('28bfc4/0c7e96/022035',*zip(x,y),(1090,1290),(-10,1290))
        for j in range(12):
            z=44+j*99+10*sin(j+.78*t)
            d.shape('78edff',(z,866),(z+41,866),(z-100,1181),(z-191,1181),a=.067)
        d.line('8eeeed',11,*zip(x,y))
        d.line('f7fff8',4,*zip(x,y-3))
        # Spray originates at breaking crests only.
        frac=((wave_t+.36)%2.665)-.36
        a=sm(frac,-.36,.12)*(1-sm(frac,1.22,2.29))
        if side:a*=sm(t,10.19,10.71)
        front=644+frac*131
        if a>0:
            with d.group(front,819,s=.98):
                d.shape('befbff/33c9cb/087a90',(-88,8),(-35,-56,24,-102,69,-22),(37,-50,28,13,74,24),(-87,41),a=a)
                d.line('f7fffa',8,(-48,-23),(-17,-55,24,-95,68,-22),a=a)
            j=np.arange(88);w=(j*.267+t*1.64)%1.
            dots(d,'efffff',front-6+116*w+20*np.cos(3.3*j),785+46*w+28*w*w-46*np.sin(pi*w)*np.sin(j)**2+12*np.cos(j*3.31),2.3+6*np.sin(j)**2,.92*a)
        stamp(d,bed,0,0)
        if side:
            d.oval('ffdf77',637,965,178,86,.46*sm(t,3.3,4.6),3)
            return
        first=sm(t,2.72,3.56) if k==4 else 1.
        second=sm(t,.38,1.39) if k==6 else 0.
        baseline=829-67*(sm(t,9.62,10.82) if k==4 else 1.)
        gauge(d,277,baseline+37*sin(t*3.19),A,baseline if k==6 or t>7.89 else 0,first)
        if second:gauge(d,786,829+18*sin(t*2.56+.65),C,829,second)
    if k==4:
        p.tag('Sóng vỡ',277,1148,33,W,first,294,D)
        p.tag('Trung bình',692,baseline,35,A,sm(t,7.9,8.36),365,D)
        p.l(413,baseline,538,baseline,A,5,sm(t,7.89,8.27))
        p.tag('Độ chênh phóng đại',754,1040,26,W,first,425,D)
    else:
        p.tag('Sóng vỡ',277,1148,33,W,1,281,D)
        p.tag('Trong rãnh',786,1148,33,W,second,326,D)
        a=sm(t,4.85,5.83)
        for x in range(418,641,22):
            p.l(x,762,x+13,762,A,5,a)
            p.l(x,829,x+13,829,C,5,a)
        p.arrow(532,762,532,830,W,6,sm(t,7.35,8.01))
        p.tag('Phóng đại',531,977,27,W,a,205,D)
        if t>9.86:flow_arrow(p,407,1040,647,1040,A,sm(t,9.86,11.59))

def profile(p):
    section(p)
    if p.k==3:
        p.tag('Vùng sâu',184,1018,34,W,sm(p.t,1.18,2.12),260,D)
        p.tag('Cồn cát',644,1017,38,'34231C',sm(p.t,3.31,4.08))
        p.tag('Bờ',969,1006,33,D,1.)
        flow_arrow(p,117,748,543,748,C,sm(p.t,6.35,9.06),1-sm(p.t,10.,10.36))
