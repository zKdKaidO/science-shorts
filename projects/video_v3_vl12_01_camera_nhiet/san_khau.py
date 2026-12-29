"""Hai lon và khối Leslie. Vệt dán chỉ đổi góc, không đổi nhiệt độ."""
from math import sin,cos,pi,atan2
from pathlib import Path
from core.visual import Surface,surface,ease,vector_layer
from core.engine import text,blit,F_B
mat=Surface((Path(__file__).parent/'bench.frag').read_text(encoding='utf8'))
sun='ffdb66'; pale='fefbe2'; mint='85ffec'; metal='96c0cc/ffffff/60737e'
def tag(img,s,x,y,r,c=pale,a=1.):
    if a<=0:return
    blit(img,text(s,F_B,r,(5,17,29)),x+2,y+4,a=a)
    blit(img,text(s,F_B,r,tuple(bytes.fromhex(c))),x,y,a=a)
def cross(d,x,y,a=1.,r=55):
    if a<=0:return
    for i in range(4):
        with d.group(x,y,r=i*pi*.5):
            for c,w in [('10263b',10),(pale,5)]:d.line(c,w,(r,r*.39),(r,r),(r*.39,r),a=a)
    d.oval('051c31',x,y,10,a=a);d.oval(pale,x,y,6,a=a)
def glow(d,x,y,r,c=sun,a=1.):
    d.oval(c,x,y,r*3,k=3,a=a*.48)
    d.oval(c,x,y,r,a=a)
    d.oval(pale,x,y,r*.49,a=a)
def ring(d,x,y,rx,ry,q):
    if q<=.02:return
    pts=[(x+rx*cos(j*pi*.04*q-.7),y+ry*sin(j*pi*.04*q-.7)) for j in range(51)]
    d.line(sun,6,*pts)
def hand(d,x,y,f,s,thermal=True):
    # Four fingers, taper of palm and thumb. Curl the index about its knuckle.
    skin='16bdcb/78df8d/159bcc' if thermal else 'f6b483/e18854/ab4b36'
    edge='156ba8' if thermal else 'a54d32'
    with d.group(x,y,s=s):
        d.shape(skin,(-39,173),(-37,101),(-58,62,-79,43,-81,0),(-82,-43),(66,-44),(75,-8,76,20,63,54),(43,95),(46,173))
        for i,(xx,yy,L) in enumerate([(-62,-30,81),(-22,-39,107),(17,-44,129),(56,-32,111)]):
            h=L*(1.-.92*f*(i==3))
            with d.group(xx,yy,r=(i-1.5)*.092):
                d.line(edge,37,(0,15),(0,-h))
                d.line(skin,34,(0,18),(0,-h))
                d.oval(skin,0,-h,17)
                d.oval(pale,-3,-h+6,10,15,a=.25)
        d.shape(skin,(14,67),(60,31,75,-9,102,-17),(120,-23,130,-1,120,11),(90,53,72,89,42,106))
        d.oval(skin,1,15,68,67,k=3,a=.75)
        if f>.05:d.oval(edge,52,-15,16,24,k=3,a=f*.65)
def roll(d,x,y,r):
    with d.group(x,y,r=r):
        d.oval('13232c',9,10,82)
        d.oval('666a69/21262e/0e1923',0,0,82)
        d.oval('dab880',0,0,50)
        d.oval('fff2cb',0,0,44)
        d.oval('132637',0,0,34)
        d.oval('4e3b31',6,7,27)
        d.shape('404a53/20252e/10121e',(-10,-82),(139,-82),(115,-49),(85,-38),(44,-71))
        d.line('baced1',3,(3,-81),(135,-81),a=.59)
def box(d,x,y,s,ir=0.,white=0.,water=0.,face=0.,curl=0.,probes=0.):
    with d.group(x,y,s=s):
        d.oval('080e14',12,242,447,62,k=3,a=.93)
        d.oval('201923/805037/2e201d',0,202,388,51)
        d.oval('c38a54/9c613a/563524',0,194,390,41)
        # Edges of the cube, shared near edge at x=-60.
        d.shape('cde6e8/667680/36404e',(-343,-203),(-21,-266),(343,-213),(-60,-152))
        d.oval('485664',2,-215,105,26)
        d.rect(metal,-105,-245,210,31)
        d.oval('cdf1f5',0,-245,105,23)
        d.oval('131b2b',0,-245,92,17)
        if water>0.:
            d.line('78dcff',34,(-112,-400),(-32,-397,0,-345,0,-246),a=water)
            d.line('e2ffff',5,(-112,-409),(-28,-401,6,-345,5,-246),a=water)
            d.oval(mint,0,-245,83,14,a=water*.76)
        l=[(-343,-203),(-60,-152),(-60,213),(-343,166)]
        r=[(-60,-152),(343,-213),(343,158),(-60,213)]
        d.shape('28323b/17191d/0e1015',*l)
        d.shape('fffefa/dcebf6/adc3ce',*l,a=white)
        d.shape('f8f3ca/ffd633/ff7425',*l,a=ir)
        d.shape('8ba7b6/f2ffff/556575',*r)
        for x0,w,c,h in [(-22,49,'20364a',.5),(33,19,'e3ffff',.34),(112,43,'ffffff',.35),(258,61,'384956',.5),(289,10,'ffffff',.74)]:
            d.shape(c,(x0,-152-(x0+60)*.151),(x0+w,-152-(x0+w+60)*.151),(x0+w,211-(x0+w+60)*.138),(x0,211-(x0+60)*.138),a=h)
        d.shape('1936a2/184be8/111f8c',*r,a=ir)
        for side in (l,r):
            d.line('213847',9,*side,side[0])
            d.line('b7e3eb',3,*side,side[0])
        if face>.015:
            with d.group(153,7,s=face):
                hand(d,0,0,curl,.915)
        if probes>.01:
            for j in (-1,1):
                px=-203 if j<0 else 245
                d.line('102433',16,(px,105),(px+124*j,112,423*j,144,395*j,43),a=probes)
                d.line('f18b55',8,(px,105),(px+124*j,112,423*j,144,395*j,43),a=probes)
                d.oval(metal,px,105,22,a=probes)
                d.oval('642832',px,105,9,a=probes)
                d.line('cadde3',29,(j*395,57),(j*395,-142),a=probes)
                d.line('5c1a22',14,(j*395,57),(j*395,-133),a=probes)
                d.line('fd8044',14,(j*395,57),(j*395,59-156*probes),a=probes)
                d.oval('ff7c3d',j*395,57,18,a=probes)
def ray(d,start,end,c,u,t0,t1,a=1.):
    q=ease(u,t0,t1)
    if q<.001 or a<=0:return
    x,y=start; xx,yy=end
    d.line(c,5,(x,y),(x+(xx-x)*q,y+(yy-y)*q),a=.77*a)
    with d.group(x+(xx-x)*q,y+(yy-y)*q,r=atan2(yy-y,xx-x)):
        d.shape(c,(3,0),(-28,-13),(-23,0),(-28,13),a=a)
    for j in range(5):
        v=(.39*u+.2*j)%1
        if v<q:glow(d,x+v*(xx-x),y+v*(yy-y),7,c,a)
def optics(d,k,u):
    # Equal angles about a horizontal mirror. Camera at lower right.
    h=0 if k==7 else 1.-ease(u,13.5,14.32)
    wall=(208,1080); p=(514,638); eye=(820,1080)
    d.rect('758688/495f65/253340',75,1070,254,74)
    for j in range(2):
        for l in range(3):
            d.rect('e0ad78/ae785b/795044',78+l*83+j*9,1073+j*35,79,31)
    d.oval('ff9b2c',518,607,316,93,k=3,a=.55)
    d.rect('b46322/e59541/a24b1a',218,534,604,102)
    d.rect(metal,203,613,634,27)
    d.rect('ebfafd',207,631,624,5)
    if k==7:
        d.rect('1d2530',204,612,211,28)
        for j in range(6):
            ray(d,(232+j*28,643),(120+j*53,893),sun,u,4.55+.2*j,6.24+.2*j)
        ray(d,(603,645),(737,882),sun,u,2.9,3.92,.74)
    with d.group(820,1075,r=-.606):
        d.rect('18232e/364e5e/0f1f2a',-94,-22,188,132)
        d.rect(metal,-65,-69,130,59)
        d.rect('0a152a',-81,-73,162,21)
        d.rect('184b65',-66,6,130,80)
        d.oval(mint,73,0,8)
    if h>.01:
        hand(d,291+37*(1.-h),967,0.,.64*h,False)
    start=(299,948) if h>.55 else wall
    tt=8. if k==6 else 13.64
    if h>.55:ray(d,start,p,mint,u,tt,tt+1.91,h)
    if h<.55:ray(d,wall,p,mint,u,14.23 if k==6 else tt,15.1 if k==6 else tt+1.2,1-h)
    ray(d,p,(783,1027),mint,u,tt+1.91,tt+3.49)
    if k==6 and u<7.8:
        for x,y in [(333,856),(514,638),(238,1060)]:
            for i in range(2):
                q=(u*.7+i*.5)%1
                d.oval(sun,x,y,132*q,k=3,a=.9*(1.-q))
def draw(img,k,u,D):
    def e(x,w=.63):return ease(u,x,x+w)
    thermal,theta,z,dx=0.,0.,1.,0.
    if k==1:thermal=e(5.6)
    if k==2:thermal=e(3.64)+1.-e(.15);theta=pi*(e(.44)-e(3.02,.78)+e(5.25,1.95))
    if k==3:thermal=1.;theta=pi;z=1.33+.045*e(3,7);dx=-213.
    if k==8:thermal=e(12.4);theta=pi
    if k==9:thermal=1.;theta=pi*(1-e(2.42,1.55))
    two=k in (1,2,3,9) or (k==8 and u>=6.16)
    surface(img,mat,t=float(u),mode=int((2 if k==8 else k) if two else 0),a=tuple(map(float,(thermal,theta,z,dx))))
    with vector_layer(img) as d:
        if k==1:
            cross(d,299+426*e(9.3,.78),849,e(5.89)*(1-e(12.22)),71)
            q=e(11.89,1.27)
            if q>0:roll(d,1229-q*700,1090,-7.9*q)
        if k==2:
            if u<4.8:roll(d,515,1090,.14+u*.52)
            cross(d,725,843,e(7.04)*(1-e(9.07)),138)
            ring(d,731,748,84,50,e(10.26,.95))
        if k==3:
            x=512+140*e(5.56,1.12)
            cross(d,x,856,1.,38)
            if u>2.6:d.line(sun,4,(502,786),(414,710),(272,710))
            if u>7.3:d.line(mint,4,(655,935),(742,1014),(852,1014))
            ring(d,512,868,90,194,e(11.2,1.4))
        if k==4:
            box(d,516,921,.88+.14*e(.25,2.5),e(14.12),water=e(6.7,.3)-e(8.13,.29),probes=e(8.29,2.12))
        if k==5:
            box(d,518,878,1.05,1.,face=e(2.82,.72),curl=e(7.06,.55)-e(10.03,.55))
            hand(d,138,960,e(7.06,.55)-e(10.03,.55),.66*(.001+.999*e(2.82,.72)),False)
            ring(d,735,798,64,104,e(8.5,.63)*(1-e(11.1)))
        if k==6 and u<2.65:box(d,519,884,1.,1.,face=1.,curl=1.-e(.95,.41))
        if (k==6 and u>=2.65) or k==7:optics(d,k,u)
        if k==8 and u<6.16:box(d,513,912,.998,e(1.07),white=1.)
        if k==8 and u>=6.16:cross(d,299+426*e(14.3,1.28),849,e(11.45),75)
        if k==9:
            ring(d,725,1156,106,39,e(.09,.75))
            cross(d,725,846,1.-e(2.46),78)
    if k==3:
        tag(img,'72,8 °C',299,666,60,sun,e(2.58))
        tag(img,'23,5 °C',797,1062,57,mint,e(7.25))
        tag(img,'FLIR',523,1217,32,pale)
    if k==4:tag(img,'Leslie',514,1224,49,pale,e(2.38)*(1-e(6.32)))
