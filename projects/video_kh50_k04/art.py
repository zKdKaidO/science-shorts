"""Racetrack Playa. Figures and data © Norris et al. 2014, CC BY 4.0."""
from core.minh_hoa import *
import csv
THEME=('C79061','15121C')
ACCENTS={1:['dấu chân'],4:['mảng rộng'],6:['vài milimét'],7:['vài mét']}
SFX=[dict(khung=4,t_hh=13.61,am='click',muc=-33,ly_do='Đường nứt tách tấm băng')]
ICE='ABEAFA'
MUD='985B42'
@lru_cache(12)
def panel(root,num,rect):
    with Image.open(root/f'assets/fig{num}.png') as im:
        out=im.crop(rect).convert('RGBA')
        out.info['scale']=1
        return out
def shot(d,n,rect,width=1080,x=540,y=951,a=1):
    im=panel(d.root,n,rect)
    blit(d.img,im,x,y,a,width/im.width)
def credit(d,y=1438):
    d.tag('Norris và cộng sự   ·   PLOS ONE   ·   CC BY 4.0',509,y,26,'E5DEC9',limit=834,bg='181923')
def rocks(d):
    t=d.t
    if d.k==1:
        z=sm(t,1.72,8.21)
        w=mix(2036,1080,z)
        x=mix(66,540,z)
        shot(d,2,(10,10,1394,946),w,x,mix(1135,967,z))
        d.rect(540,243,1110,554,'12121B')
        d.rect(540,1673,1110,509,'12121B')
        for j,(X,Y) in enumerate(((1164,290),(1154,322))):
            d.dot(x+w*(X/1384-.5),mix(1135,967,z)+w*(Y-468)/1384,15*w/1384,A,sm(t,.8+5*j,1.56+5*j)*(1-sm(t,9,10)),5)
        shot(d,2,(10,982,1394,1918),1080,540,967,sm(t,9.35,11.23))
        credit(d,1450)
    else:
        shot(d,2,(10,982,1394,1918),1080,540,960)
        shot(d,2,(10,10,1394,946),1080,540,960,sm(t,1.2,2.04))
        d.tag('Racetrack Playa    /    Hoa Kỳ',515,1378,42,W)
        credit(d,1449)
        q=sm(t,6.42,7.05)
        d.dot(249,794,104,D,.85*q)
        d.dot(249,794,89,W,q,4)
        for j in range(12):d.dot(249+76*sin(j*pi/6),794-76*cos(j*pi/6),4,W,q)
        for r,rate in ((62,2.4),(38,.2)):d.l(249,794,249+r*sin(t*rate),794-r*cos(t*rate),A,7,q)
def stone(d,x,y,r=75):
    def poly(c,*p):d.poly([(x+r*a,y+r*b) for a,b in p],c)
    d.glow(x+19,y+r*.6,1.21*r,.36*r,'231824',.72)
    poly('65514E',(-1,.28),(-.59,-.68),(.24,-.83),(.89,-.11),(.85,.45),(.21,.74),(-.6,.66))
    poly('DDAD79',(-1,.28),(-.59,-.68),(.24,-.83),(.22,-.46),(-.36,.04))
    poly('AD7653',(-1,.28),(-.36,.04),(.22,-.46),(.25,.27),(-.6,.66))
    poly('422E2C',(.25,.27),(.89,-.11),(.85,.45),(.21,.74),(-.6,.66))
    poly('876455',(.24,-.83),(.89,-.11),(.25,.27),(.22,-.46))
    for j in range(19):d.dot(x+sin(j*7)*r*.56,y+cos(j*2.44)*r*.43,1+j%3,'221D2B',.35)
def gps(d):
    t=d.t;z=sm(t,.75,2.43)
    stone(d,349,1011,232)
    y=710+202*z
    d.box(352,y,137,104,'1F2639');d.box(352,y-7,116,65,'52AAA0')
    d.tag('GPS',350,y-7,41,'181F30')
    for i in range(3):
        r=55+(t*56+i*43)%130
        d.path([(352+r*sin(j*pi/47),y-34-r*cos(j*pi/47)) for j in range(-12,13)],C,5,z*(190-r)/145)
    d.l(794,796,794,1233,M,18)
    d.box(794,1223,225,29,M)
    for j in range(3):
        a=j*tau/3+t*2.4
        x=794+119*cos(a);y=831+45*sin(a)
        d.l(794,831,x,y,W,9)
        d.ball(x,y,32,'7FA9CA')
    a=sm(t,6,7.5)
    d.box(790,1058,301,150,'271F34',a)
    d.path([(790+107*cos(pi+pi*j/40),1091+100*sin(pi+pi*j/40)) for j in range(41)],W,6,a)
    b=pi+.31*pi+.087*sin(t*2)
    d.l(790,1091,790+96*cos(b),1091+92*sin(b),R,9,a)
    d.tag('Gió',790,1205,41,W,a,bg='271F34')
    d.tag('Chỉ là gió nhẹ',502,1360,48,A,sm(t,13.2,15))
def section(d):
    t=d.t;k=d.k
    z=sm(t,1.1,3.24) if k==4 else 1
    night=sm(t,4.74,6.78)*(1-sm(t,9.24,10.52)) if k==4 else 0
    h=sm(t,6.74,8.8) if k==4 else 1
    f=sm(t,13.21,15) if k==4 else 0
    g=sm(t,9.35,11.96) if k==6 else 0
    x=546+g*245
    d.rect(540,935,1090,670,'503145')
    d.rect(540,935,1090,670,'081F42',night)
    if k==4:
        d.glow(811,784,178,178,A,.41*(1-night))
        d.dot(811,784,66,'FFE6B5')
        d.dot(788,769,53,'081F42',night)
    for i in range(-1,7):
        y=835-(i*75)%171
        d.poly([(i*223-222,1020),(i*223+5,y),(i*223+256,1020)],'613F45' if i%2 else '874D44')
    d.rect(540,1246,1100,283,MUD)
    d.rect(540,1105,1090,21,'E4A276')
    for i in range(66):
        d.l((i*135.9)%1060,1145+(i*i*6.8)%230,(i*135.9)%1060+21,1148+(i*i*6.8)%230,'58373B',5,.45)
    if g>0:d.l(498,1114,x,1114,'5D3429',43)
    stone(d,x,1015,161)
    y=1103-z*117
    d.rect(540,(y+1105)/2,1100,max(1,1105-y),'3C8EAF',.61*z)
    d.l(0,y,1080,y,'5CBBEC',6,z)
    for x1,x2 in [(0,214-23*f),(214+22*f,x-119),(x+126,904-34*f),(904+15*f,1082)]:
        if x2>x1:d.l(x1,y,x2,y,ICE,22,h)
    if k==6:
        d.tag('Đá chạm bùn',506,1316,49,'FFE7BD')
        d.arrow(x-105,1261,x-41,1129,W,7)
        d.arrow(154,927,396+g*190,927,C,11,sm(t,8,10))
        d.tag('Vài milimét',259,759,42,ICE,sm(t,5,6.35))
        d.arrow(255,818,262,963,ICE,6,sm(t,5,6.35)*(1-sm(t,8,9)))
    else:d.tag('Băng mỏng',321,767,43,ICE,h,bg='1F283E')

def tray(d):
    k,t=d.k,d.t
    a=sm(t,3.45,6.18) if k==5 else 1
    z=sm(t,12.14,15.3) if k in (5,6) else 1
    melt=sm(t,1.74,5.56) if k==8 else 0
    angle=z*.28 if k in (6,8) else 0
    cx,cy=537+z*108,957+z*54
    def pt(h,v):return cx+h*cos(angle)-v*sin(angle),cy+h*sin(angle)+v*cos(angle)
    d.box(530,978,950,807,'774D3E',1,41)
    d.box(530,978,909,768,'AD7C5E',1,38)
    for i in range(106):
        x=85+(i*152.75)%875;y=612+(i**2*3.892)%724
        d.l(x,y,x+14,y+4,'775446',4,.42)
    d.box(530,978,907,763,'488993',.31*(1-melt),38)
    for j in (-1,1):
        x,y=pt(58,j*171)
        if z:
            d.l(595,957+j*171,x,y,'663D34',38,z)
            d.l(595,948+j*171,x,y-9,'E8B180',7,z)
        stone(d,x,y,61)
    stone(d,858,710,61)
    stone(d,814,1233,72)
    off=146*(1-a)
    corners=[pt(h-off,v) for h,v in ((-327,-262),(0,-262),(0,253),(-297,298))]
    m=(1-melt)*(sm(t,.4,1.73) if k==5 else 1)
    d.poly(corners,ICE,.50*m)
    d.path(corners+[corners[0]],'DEF7FF',6,m)
    for j in range(3):
        d.l(*pt(-294+j*20-off,0),*pt(-157+j*20-off,-212),W,7,.28*m)
    d.l(corners[1][0],corners[1][1],*corners[2],A,9,m)
    if k==5:
        b=sm(t,8.5,9.7)
        for j in range(-1,2):d.arrow(128,952+j*69,cx-72,952+j*69,C,10,b,.75+.17*sin(t*4+j))
        d.tag('Gió',222,818,49,W,b,bg=D)
        d.tag('Mép tấm nhựa',494,1453,44,A)
    if k==6:d.tag('Ngoài mép băng',690,1451,40,W,sm(t,16.34,17.3))
@lru_cache(1)
def gps_data(root):
    with (root/'assets/GPS.csv').open() as f:
        q=list(csv.reader(f))[4:]
    lat,lon=map(float,q[0][2:4])
    raw=[((float(j[3])-lon)*111320*cos(radians(lat)),(float(j[2])-lat)*111120) for j in q if j[0]]
    return [(x,y) for x,y in raw[::5]]+[raw[-1]]
def track(d):
    t=d.t
    if t<10.61:
        v=int(min(3,t//2.62));xx=[571,1211,1834,2470][v]
        d.tag('9.1.2014   /   Racetrack Playa',518,621,40,W)
        shot(d,1,(xx,26,xx+599,652),727,521,1041)
        d.tag(['12:50:41','12:50:49','12:50:55','12:51:05'][v],516,1357,38,W,bg=D)
        credit(d)
    else:
        raw=gps_data(d.root);xm=min(x for x,y in raw);xM=max(x for x,y in raw)
        z=sm(t,10.63,15.39)
        pts=[(535+10*(x-(xm+xM)/2),1339-10*y) for x,y in raw]
        d.tag('GPS    /    A3     •     4.12.2013',503,602,41,W)
        d.box(516,1024,855,739,'302738')
        for j in range(7):d.l(140,1339-100*j,897,1339-100*j,'CCC2CE',3,.19)
        m=int((len(pts)-1)*z)
        d.path(pts[:m+1],A,7)
        d.dot(*pts[m],14,W)
        d.l(719,1245,819,1245,W,6)
        d.tag('10 m',769,1290,35,W)
        d.tag('Bắc',204,802,36,W)
        d.arrow(205,758,205,692,W,6)
        credit(d,1454)
def draw(d):
    k,t=d.k,d.t
    if k<3:rocks(d)
    elif k==3:gps(d)
    elif k==4 or k==6 and t<12.1:section(d)
    elif k in (5,6) or k==8 and t<6.46:tray(d)
    elif k==7:track(d)
    else:
        if t<10.24:
            shot(d,8,(964,655,1850,1317),1024,530,941)
            d.tag('Khi băng còn trôi',521,1359,39,ICE)
        else:
            shot(d,2,(10,10,1394,946),1080+60*sm(t,10.2,15.6),540,943)
            d.tag('Những rãnh còn lại',525,1380,40,A)
        credit(d,1461)
