"""Anemometer. The top cup faces the wind from the left at zero rotation."""
from math import *
from core.minh_hoa import sm,mix,W,C,G,A,B,R
from core.visual import stamp,vector_layer
THEME=('63E9EE','10253A')
INK='FFD470'
ACCENTS={1:['vòng tròn'],2:['gần như hòa'],3:['mặt lõm'],4:['hình chữ thập'],5:['vẫn chiều cũ'],6:['mười giây'],7:['quãng đường'],8:['so lại']}
def cup(v,gold=False):
    body='FFE484/FEB832/B16A18' if gold else 'FCFFF9/A4D4E0/5D90AF'
    v.shape(body,(-65,-72),(64,-48),(95,-43,95,43,64,48),(-65,72))
    v.line('FFFFFF',6,(-48,-51),(59,-31),a=.57)
    v.line('FFF1B8' if gold else '7FB8D0',10,(34,-51),(45,-19,45,19,34,51))
    v.oval('FFF9C4' if gold else 'ECFEFF',-63,0,26,76)
    v.oval('6B360F/C88720' if gold else '0A2949/266381',-64,0,20,67)
    v.line('FFE585' if gold else 'ABDEF3',4,(-73,41),(-78,-9,-68,-48))
def fan(d,x,y,t,side=1,scale=1,a=1):
    with vector_layer(d.img) as v:
        with v.group(x,y,s=scale,sy=scale):
            v.line('4B7590',28,(0,0),(0,271),a=a)
            v.line('8EBDD7',34,(-73,272),(76,272),a=a)
            v.oval('739BBA/12283A',0,0,84,203,a=a)
            v.oval('123751',0,0,76,190,a=a)
            for j in range(4):
                b=t*5.8+j*pi/2
                v.line('66DCF3',38,(35*cos(b),126*sin(b)),(52*cos(b+.51),144*sin(b+.51)),a=a)
            for h in (31,63,96,130,166):
                for s in (-1,1):
                    r=sqrt(1-(h/205)**2)
                    v.line('BEECF6',3,(-78*r,h*s),(78*r,h*s),a=.6*a)
            for s in (-1,1):v.line('BADEF4',3,(0,-197),(69*s,-110,69*s,110,0,197),a=.7*a)
            v.oval('B9CFE3/365577',9*side,0,30,46,a=a)
def gust(d,side=1,a=1,y=1024,width=260,start=63,end=953):
    if a<.005:return
    for j in range(10):
        f=(d.t*.68+j*.623)%1
        x=mix(start,end-92,f);h=y+width*(j-4.5)/4.5
        if side<0:x=1080-x
        d.l(x,h,x+91*side,h,C,5,a*sin(f*pi)*.7)
        d.dot(x+91*side,h,5,C,a*sin(f*pi))
def post(d,X,Y,scale=1):
    with vector_layer(d.img) as v:
        with v.group(X,Y,s=scale):
            v.oval('406079/8EB2CE',0,56,101,44)
            v.oval('BAD4DF/405569',0,43,102,44)
            v.line('677A91',48,(0,43),(0,-11))
            v.line('CEE8F2',10,(-12,32),(-12,-19))
            v.oval('BEE7F4/8493A0',0,-4,35,25)
def rotor(d,X,Y,angle,scale=1,mark=0,assembly=1,paired=False,breeze=0,cross=1,length=1):
    radius=254*length
    with vector_layer(d.img) as v:
        with v.group(X,Y,s=scale):
            for j in range(2 if not paired else 1):
                b=angle+pi*j/2
                extent=(1 if not j else cross)
                with v.group(0,0,r=b):
                    v.line('975323',31,(0,-radius*extent),(0,radius*extent))
                    v.line('F4BB7C',23,(0,-radius*extent),(0,radius*extent))
                    v.line('FFE0A1',6,(-6,-radius*extent),(-6,radius*extent))
            for j in ([0,2] if paired else [0,2,1,3]):
                phi=angle+pi*j/2
                x=radius*sin(phi); y=-radius*cos(phi)
                a=assembly if paired or j%2==0 else cross*sm(assembly,.29,.99)
                if a<.001:continue
                r=0 if paired else phi
                if j==0 and mark>0:
                    stamp(v,cup,x,y,.97,r=r,args=(True,),a=a)
                else:stamp(v,cup,x,y,.97,r=r,args=(False,),a=a)
                v.oval('C2DBDE/4C798A',x+9*cos(r),y+9*sin(r),10,a=a)
            v.oval('EDFEFF/83ABC2/284462',0,0,44)
            v.oval('183247',0,0,25)
            v.oval('BADDDF/607F9A',0,0,17)
            v.line('234256',6,(-10,-5),(10,5))
    if breeze:
        side=1 if breeze>0 else -1
        for j in range(4):
            phi=angle+pi*j/2
            x=X+scale*radius*sin(phi);y=Y-scale*radius*cos(phi)
            a=sm(side*cos(phi),.72,1)*abs(breeze)
            d.arrow(x-197*side*scale,y,x-90*side*scale,y,A,9,a)
def gauge(d,x,y,a,mask=0):
    if a<.01:return
    d.box(x,y+78,233,331,'F4B939',a,41)
    d.box(x,y+64,207,283,'3B4452',a,26)
    d.box(x,y+32,161,92,'D8EBC3',a,10)
    d.dot(x,y-149,127,'F9C34C',a)
    d.dot(x,y-149,106,'142C41',a)
    for j in range(6):
        b=d.t*4+j*tau/6
        d.l(x+14*sin(b),y-149+14*cos(b),x+82*sin(b+.5),y-149+82*cos(b+.5),'76A4BA',34,a)
    d.ball(x,y-149,23,W,a)
    d.tag('m/s',x,y+32,38,'254639',a)
    d.box(x,y+32,183,113,'354F69',mask*a,14)
    d.tag('?',x,y+30,61,W,mask*a)
    d.dot(x,y+146,26,'182C40',a)
    d.dot(x,y+146,16,R,a)
def trace(d,X,Y,r,f):
    if f<.01:return
    pts=[(X+r*sin(j/80*tau*f),Y-r*cos(j/80*tau*f)) for j in range(81)]
    d.path(pts,A,6,.68)
def draw(d):
    k,t,u=d.k,d.t,d.u
    if k==1:
        d.box(540,1288,976,62,'905536',1,16)
        d.l(75,1262,1005,1262,'D4A06E',15)
        fan(d,193,911,t,1,1.18)
        gust(d,1,sm(u,.01,.10),987,206,259,970)
        p=sm(u,.14,.31);q=sm(u,.33,.47);z=sm(u,.69,.84)
        a=p if u<.335 else q
        x=414+804*a if u<.52 else 590
        if u<.52: 
            with vector_layer(d.img) as v:stamp(v,cup,x,1144-24*abs(sin(a*9.8)),1.54,r=a*4.9)
        else:
            r=1.51-.53*z
            trace(d,630,1001,230,sm(u,.75,.99))
            post(d,630,1001,.82*z+.01)
            with vector_layer(d.img) as v:stamp(v,cup,590+40*z,1131-359*z,r)
    if k==2:
        X,Y=595,1026
        fan(d,161,975,t,1,.81)
        gust(d,1,sm(u,.29,.4),Y,258,230,965)
        post(d,X,Y)
        rotor(d,X,Y,.029*sin(t*4)*sm(u,.3,.39),paired=True,assembly=sm(u,.12,.24))
        for j in (-1,1):
            y=Y+254*j
            d.arrow(358,y,485,y,C,11,sm(u,.29,.38))
            p=sm(u,.37 if j<0 else .53,.5 if j<0 else .64)
            pts=[(X+177*sin(h*.065),Y+j*177*cos(h*.065)) for h in range(17)]
            d.path(pts,A,7,p)
            d.arrow(*pts[-4],*pts[-1],A,8,p)
        d.tag('Hai lực gần bằng nhau',547,1445,43,W,sm(u,.68,.8))
    if k==3:
        p=sm(t,d.at-1.14,d.at+.8)
        gust(d,1,p,1090,190)
        d.box(536,673,910,38,'EFBB79')
        for j in (0,1):
            X=208+504*j;L=486
            h=(.54 if not j else .197)*p*(1+.16*sin(4*t)*exp(-max(0,t-d.at-.21)))
            x=X+L*sin(h);y=690+L*cos(h)
            for m in range(12):d.l(X,701+m*38,X,719+m*38,W,4,.34)
            d.l(X,679,x,y,'E7E2CD',7)
            d.ball(X,679,15,W)
            with vector_layer(d.img) as v:stamp(v,cup,x,y,1.23,r=(pi*sm(u,.22,.39) if j else 0))
            d.arrow(x-158 if j==0 else x-113,y-130,x+54 if j==0 else x-17,y-130,A,8,p)
            d.tag(['Mặt lõm','Mặt lồi'][j],x,1377,43,A if not j else C,sm(u,.57,.69))
    if k==4:
        X,Y=549,1019
        post(d,X,Y)
        z=sm(u,.41,.65)
        gust(d,1,sm(u,.64,.79),Y,270)
        trace(d,X,Y,255,z)
        rotor(d,X,Y,0,assembly=sm(u,.18,.34),cross=sm(u,.05,.2))
        for j in range(4):
            b=j*pi/2
            x=X+254*sin(b);y=Y-254*cos(b)
            d.dot(x-58*cos(b),y-58*sin(b),85,A,z*(1-sm(u,.63,.75)),5)
        p=sm(u,.64,.79)
        d.arrow(315,765,438,765,A,11,p)
        d.arrow(315,1273,409,1273,C,7,p)
        d.tag('Miệng',263,700,41,A,p)
        d.tag('Đáy',279,1339,41,C,p)
    if k==5:
        side=sm(t,d.at-2.32,d.at-.19); a=t*1.41
        X,Y=610-140*side,1004
        fan(d,169,966,t,1,.79,1-side)
        fan(d,914,966,t,-1,.79,side)
        gust(d,1,1-side,Y,239,249,966)
        gust(d,-1,side,Y,239,249,966)
        post(d,X,Y,.91)
        rotor(d,X,Y,a,.94,breeze=1-2*side)
        pts=[(X+203*sin(b*.073),Y-203*cos(b*.073)) for b in range(20)]
        d.path(pts,'F8FEF2',6,.76)
        d.arrow(*pts[-4],*pts[-1],W,7)
        d.tag('Vẫn cùng chiều',X,1421,45,A,sm(u,.55,.70))
    if k==6:
        X,Y=535,1061
        phase=max(0,t-3.2)*1.67+max(0,t-d.at-1.3)*1.23
        p=sm(u,.11,.20);z=sm(u,.19,.27)
        gust(d,1,.5,Y,232)
        post(d,X,Y)
        d.dot(X,Y,254,A,.24,5)
        rotor(d,X,Y,phase,mark=1 if p>.5 else 0)
        d.box(X,674,36,98,R,z,16)
        d.ball(X,630,23,W,z)
        through=sm(cos(phase),.978,1)*z
        d.glow(X,699,160,146,A,through*.95)
        d.tag('Mốc',X+103,646,41,R,z)
        d.tag('Đếm vòng trong 10 giây',X,1460,41,A,z)
    if k in (7,8):
        g=sm(u,.42,.57) if k==7 else 1-sm(u,.69,.8)
        x=mix(540,328,g); y=mix(1030,982,g)
        s=1-.34*g
        p=sm(u,.07,.27) if k==7 else 1
        phase=t*1.76
        if k==7: trace(d,x,y,s*254,p)
        if k==8:
            fan(d,163,989,t,1,.78,1-g)
            gust(d,1,1-g,y,237,225,963)
            x+=76*(1-g)
        post(d,x,y,s)
        rotor(d,x,y,phase,scale=s,mark=1)
        d.box(x,y-381*s,27,67,R,1,14)
        d.glow(x,y-358*s,93,105,A,sm(cos(phase),.955,1))
        read=sm(g,.80,1)
        gauge(d,782,968,read,1-sm(u,.25,.4) if k==8 else 0)
        if k==7:
            d.tag('Chu vi × số vòng',540,1439,42,A,1-sm(u,.18,.23))
            d.tag('Quãng đường cốc đi',540,1439,42,A,sm(u,.24,.31)*(1-g))
        if k==7 or u<.7:
            d.tag('Máy chuẩn',790,1290,38,C,read)
            d.tag('Vòng / 10 giây',320,1290,38,A,read)
            d.l(512,1290,603,1290,W,5,read)
        if k==7:d.tag('So ở nhiều mức gió',540,1452,42,W,sm(u,.72,.85))
        else:
            d.tag('Đổi cốc hoặc tay đòn → so lại',540,1444,38,W,sm(u,.4,.48)*(1-sm(u,.62,.69)))
            d.tag('Gió ngang • Vòng quay',569,1462,41,A,1-g)
