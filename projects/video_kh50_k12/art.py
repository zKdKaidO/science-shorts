"""Tea-leaf paradox. Inspect the same radius from above and through the glass."""
from math import *
from core.visual import stamp,vector_layer
from core.minh_hoa import sm,mix,A,C,R,G,B,W
THEME=('FFBA5B','102535')
ACCENTS={1:['không được chạm đáy'],2:['nhỏ dần'],3:['áp suất'],4:['lực tổng'],5:['đổi hướng'],6:['ma sát'],7:['đi lên'],8:['hướng vào giữa']}
X,Y=534,1006
def cup(v):
    v.oval('D8F7F7/64829B/B6E5F0',0,0,447)
    v.oval('265974/A6D9DB',0,0,433)
    v.oval('986435/FDD47A/E5982B',0,0,413)
    v.oval('E9932F/FFCB58/EEAD4A',0,0,377)
    v.oval('FDDA88',0,0,330,.6)
    for b in (0,pi):
        v.line('FFF5C8',10,*[(422*cos(b+j*.032),422*sin(b+j*.032)) for j in range(36)],a=.7)
def leaf(v,one):
    v.shape('DF5C34/862323' if one else '66400E/272919',(-25,0),(-14,-18,10,-13,25,-2),(12,11,-17,13,-25,0))
    v.line('E2A859',2,(-20,0),(14,1))
def spoon(v):
    v.line('526875',44,(0,0),(322,-318))
    v.line('EAF7F8',37,(0,0),(316,-318))
    v.line('9AA2AB',10,(0,0),(311,-318))
    v.oval('EDFFFF/6A8997/DFE9EB',0,0,81,57)
    v.oval('527681/F1FFFF',0,0,70,47)
def top(d,f=1):
    with vector_layer(d.img) as v:stamp(v,cup,X,Y,a=f)
def path(d,u,angle,pull,carry,clear=1,show=True):
    top(d,clear)
    d.dot(X,Y,91,'FFFAD7',clear,11)
    d.dot(X,Y,102,'98491C',clear,4)
    for j in range(3):
        for r in (191,338):
            a=angle+j*tau/3
            d.path([(X+r*cos(a+i*.04),Y+r*sin(a+i*.04)) for i in range(16)],'FFFEDE',5,clear*.53)
    if show:
        b=(1-pull)*2.7*(1 if d.t<d.at else -1)
        points=[]
        for j in range(50):
            h=j/49
            r=338-298*pull+64*h*(1-pull)
            points.append((X+r*cos(angle-b*h),Y+r*sin(angle-b*h)))
        d.path(points,'9E4C2F',4,clear*.8)
    with vector_layer(d.img) as v:
        for j in range(23):
            a=angle+j*2.3999
            r=mix(338 if not j else 94+(j*121)%270,36 if not j else 11+(j*49)%55,pull)
            stamp(v,leaf,X+r*cos(a),Y+r*sin(a),1.36 if not j else .98,r=a+sin(j*4)+pi/2,a=clear,args=(not j,))
        if carry>.01:
            a=angle+pi/3
            x=X+264*cos(a);y=Y+264*sin(a)
            stamp(v,spoon,x+115*(1-carry),y-150*(1-carry),.91,r=a+pi/4+pi+.76,a=carry*clear)
def water(d,h=1,a=1):
    with vector_layer(d.img) as v:
        v.shape('638DA6/335169/4C8DA8',(-1+X-420,643),(X+421,643),(934,1293),(933,1343,885,1343),(176,1343),(133,1343,128,1293),a=.37*a)
        y=813-80*h
        v.shape('FEC25D/DF8D39/BE6628',(132,y),(534,y+314*h,936,y),(916,1284),(916,1321,878,1321),(178,1321),(149,1321,149,1284),a=.89*a)
        v.line('FFF3AB',7,(132,y),(534,y+314*h,936,y),a=a)
        v.line('99CFDD',10,(112,643),(128,1293),(133,1343,176,1343),(885,1343),(933,1343,934,1293),(955,643),a=a)
        v.line('FCFFFF',12,(146,675),(155,1118),a=.64*a)
    d.l(106,1358,954,1358,'5989A8',22,a)
def current(d,a):
    for s in (-1,1):
        d.arrow(X+317*s,1226,X+70*s,1226,'185960',17,a)
        d.arrow(X+317*s,1226,X+70*s,1226,C,10,a)
def draw(d):
    u,t,k=d.u,d.t,d.k
    if k==1:
        angle=2.7+13*sm(u,.39,.91)
        path(d,u,angle,0,1-sm(u,.69,.81),show=False)
    if k==2:
        rev=sm(t,d.at-.72,d.at+.32)
        pull=sm(u,.08,.375)*(1-rev)+sm(u,.52,.84)
        a=3+1.08*t-2.16*max(t-d.at,0)
        path(d,u,a,pull,0)
        sign=-1 if t>d.at else 1
        d.arrow(540-91*sign,692,540+91*sign,692,'682914',12)
    if k==3:
        h=sm(u,.1,.31)
        water(d,h)
        z=sm(u,.31,.48)
        d.l(145,1177,915,1177,'823F1B',5,z)
        for x,y in [(534,891),(854,791)]:
            p=z if x==534 else sm(u,.43,.56)
            d.l(x,1177,x,y,C,24,p)
            d.dot(x,1177,22,'542529',p)
            d.dot(x,1177,12,W,p)
            d.l(x-35,y,x+35,y,W,6,p)
        d.tag('Tâm',534,1265,36,'472417',z)
        d.tag('Gần thành',809,1265,36,'472417',z)
        d.tag('Cột cao hơn',788,592,39,A,sm(u,.61,.77))
    if k in (4,5):
        top(d)
        d.dot(X,Y,282,'813D22',.78,5)
        d.dot(X,Y,15,'753923')
        progress=sm(u,.73,.95) if k==4 else sm(u,.03,.26)+2*sm(u,.28,.61)+6*sm(u,.61,.94)
        theta=pi/2*(progress-1)
        c=cos(theta);s=sin(theta)
        x=X+c*282;y=Y+s*282
        p=sm(u,.03,.13) if k==4 else 1
        if k==4:
            q=sm(u,.34,.47)
            d.arrow(x,y,x+c*82,y+s*82,'0B5C68',10,p*(1-q))
            d.arrow(x,y,x-c*(182-56*q),y-s*(182-56*q),'0B5C68',12,p)
        else:
            f=sm(u,.5,.76);z=1-sm(u,.88,1)
            d.arrow(x,y,x-c*(108+101*f),y-s*(108+101*f),'0B5C68',12,z)
        d.arrow(x,y,x-158*s,y+158*c,'A32F31',12,sm(u,.49,.68) if k==4 else 1)
        d.dot(x,y,32,'8B4E28')
        d.ball(x,y,26,'FFF288')
        d.tag('Hướng đi',325,1492,38,'FFABA2',sm(u,.49,.68) if k==4 else 1)
        d.tag('Lực vào tâm',741,1492,38,C,sm(u,.34,.47) if k==4 else p)
    if k==6:
        water(d)
        step=sm(u,.28,.44);p=sm(t,d.at-.15,d.at+1.7)
        d.l(184,1086,889,1086,'FFF6C2',3,.44)
        for j in range(2):
            y=985+189*j
            dx=53
            d.ball(207+dx,y,22,'FFF8CB')
            d.arrow(207+dx,y,207+dx+(182 if not j else 68),y,'842B28',10)
            d.dot(207+dx+(t%1)*(147 if not j else 54),y,7,W)
            d.tag('Chậm hơn' if j else 'Nhanh hơn',747,y,39,'3E2414',1)
        current(d,p)
        d.tag('Đáy đứng yên',540,1436,40,W)
    if k==7:
        water(d)
        current(d,1)
        up=sm(u,.08,.24);out=sm(u,.21,.38)
        d.arrow(X,1218,X,957,'185960',17,up)
        d.arrow(X,1218,X,957,C,10,up)
        for s in [-1,1]:
            d.arrow(X+s*26,960,X+s*313,923,'185960',16,out)
            d.arrow(X+s*26,960,X+s*313,923,C,9,out)
            d.arrow(X+s*314,940,X+s*314,1217,'185960',16,out)
            d.arrow(X+s*314,940,X+s*314,1217,C,9,out)
            for j in range(7):
                p=t*1.67+j*tau/7
                x=X+s*(166+161*cos(p));y=1091+147*sin(p)
                d.dot(x,y,13,'0F5668',out)
                d.dot(x,y,8,'BAFFFF',out)
        with vector_layer(d.img) as v:
            for j in range(27):
                f=sm(u,.43+.12*sin(j),.83)
                x=(j/26*2-1)
                stamp(v,leaf,X+mix(355,79,f)*x,1305-f*(1-x*x)*(36+16*cos(j*7)),.81,r=sin(j*1.7)*.3,args=(False,))
        d.tag('Tuần hoàn phụ',540,605,45,C,out)
    if k==8:
        side=sm(u,.18,.25)*(1-sm(u,.45,.56))
        if side<1:path(d,u,2.6-t*.85,sm(u,.51,.9),1-sm(u,.58,.71),1-side,False)
        if side>.01:
            water(d,1,side)
            current(d,side)
