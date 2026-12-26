"""A hinged solar box. Keep the hinge, window, tray and control aligned."""
from math import *
from core.minh_hoa import sm,mix,A,C,G,R,W,B
from core.visual import vector_layer,stamp
THEME=('FFD366','112C43')
INK='FFD771'
ACCENTS={1:['nắng'],2:['một đen một trắng'],3:['hấp thụ'],4:['tấm trong'],5:['túi khí'],6:['phản chiếu'],7:['cùng thời điểm'],8:['nhiệt kế']}
def dish(v):
    v.oval('5D768C',0,5,103,24)
    v.oval('F8FFFA/859BAF/F0F7FC',0,-5,112,27)
    v.oval('5D7B91/CCDEE5',0,-9,91,18)
def sample(v):
    stamp(v,dish,0,0)
    v.rect('FFFBCF/EEC764',-50,-69,100,62)
    v.oval('F7D482',0,-7,50,12)
    v.oval('FFF9CC',0,-68,50,12)
    v.line('FFFFFF',7,(-35,-53),(-35,-17),a=.65)
def sun(d,a=1):
    d.glow(152,690,223,182,A,.65*a)
    d.ball(152,690,61,'FBC64A',a)
    for j in range(11):
        b=j*tau/11+d.t*.3
        d.l(152+79*cos(b),690+79*sin(b),152+101*cos(b),690+101*sin(b),A,8,a)
def casing(v):
    v.rect('815337/583528/986447',148,978,473,291)
    v.shape('E7AA68/C08455',(148,978),(199,1012),(199,1229),(148,1269))
    v.shape('895431/A3673D',(621,978),(573,1012),(573,1229),(621,1269))
    v.shape('D59558/E6A769',(148,1269),(195,1197),(573,1197),(621,1269))
    v.line('FFDA94',14,(144,977),(144,1271),(622,1271),(622,977))
    v.line('F0AB6C',21,(136,979),(196,979))
    v.line('F0AB6C',21,(576,979),(630,979))
def probe(d,x,y,a):
    d.l(x-34,y+54,x,y-99,W,11,a)
    d.box(x,y-113,65,127,'405F76',a,15)
    d.box(x,y-120,45,89,'B6DFDE',a,7)
    for j in range(4):d.l(x-14,y-93-j*16,x-2,y-93-j*16,'254861',4,a)
    d.dot(x,y-65,8,A,a)
def paper(v):
    v.shape('FFF6E1/97816D',(0,-28),(29,-16),(20,19),(-6,30),(-28,6),(-17,-26))
    v.line('89745F',4,(-21,1),(-7,8),(-8,-13),(13,-8),(10,10))
def insulation(d,a,b):
    d.path([(82,1002),(82,1337),(683,1337),(683,1002)],'C18F5E',22,a)
    d.path([(88,1003),(88,1330),(677,1330),(677,1003)],'E6BD8F',6,a)
    with vector_layer(d.img) as v:
        for j in range(10):
            for x in (112,654):stamp(v,paper,x,1028+j*31,.73,r=sin(j*5),a=sm(b,0,.4+.055*j))
        for j in range(17):stamp(v,paper,119+j*33,1304,.81,r=j*.79,a=sm(b,0,.45+.03*j))
def oven(d,openf=1,dark=1,glass=1,coat=1,pad=1,foil=1,tilt=82.3,shade=0,inside=1,outer=0,meter=0,stay=1,solar=73,wind=0,leak=0):
    sun(d,1-.84*shade)
    d.box(542,1298+76*coat,977,37,'765135')
    d.l(65,1279+76*coat,1014,1279+76*coat,'DEA265',13)
    with vector_layer(d.img) as v:
        stamp(v,casing,0,0)
        v.shape('313A46/141C26',(159,1260),(201,1198),(570,1198),(607,1260),a=dark)
        stamp(v,dish,386,1221)
        stamp(v,sample,386,1221,a=inside)
        v.rect('1D1926',156,988,460,267,a=(1-openf)*.45)
        stamp(v,sample,860,1249+76*coat,a=outer)
    insulation(d,coat,pad)
    incoming=radians(solar)
    for x in [305,381,480]:
        y=mix(974,1191,openf)
        dst=x+(y-1191)/tan(incoming)
        x0=dst-(y-745)/tan(incoming)
        d.arrow(x0,745,dst,y,'FFE481',7,.84*(1-shade))
        f=(d.t*.48+x*.012)%1
        d.dot(mix(x0,dst,f),mix(745,y,f),8,'FFF8D5',(1-shade)*sin(pi*f))
    # The actual lid has a cut hinged flap and a fixed border.
    b=radians(mix(180,tilt,openf))
    q,h=592,970
    x=q+393*cos(b);y=h-393*sin(b)
    d.l(q,h,x,y,'8C5433',36)
    d.l(q,h-5,x,y-5,'EFB56C',21)
    d.l(q-12*sin(b),h-12*cos(b),x-12*sin(b),y-12*cos(b),'CCEFFA',13,foil)
    d.dot(q,h,21,'835034')
    d.dot(q,h,12,'EAC387')
    d.l(680,998,q+321*cos(b)+9,h-321*sin(b)+15,'FFE8A4',11,stay)
    if glass>.005:
        yy=970-156*(1-glass)
        d.box(382,yy,443,29,'67D9F1',glass*.68,9)
        d.l(162,yy-7,601,yy-7,'E4FFFC',5,glass)
        for xx in [238,259,472,493]:d.l(xx,yy+9,xx+26,yy-10,W,5,glass)
    if foil>.01 and (d.k!=6 or d.u>.451):
        # Reflect the incident direction around the plane of the foil.
        angle=2*pi-2*b-incoming
        for off in (-19,19):
            xm=q+(188+off)*cos(b)-11*sin(b);ym=h-(188+off)*sin(b)-11*cos(b)
            xd=xm+(1186-ym)/tan(angle)
            p=foil*(1-shade)
            d.arrow(xm-(ym-574)/tan(incoming),574,xm,ym,'FFEC8B',6,p)
            d.arrow(xm,ym,xd,1186,'FFF7A8',6,p)
            f=(d.t*.53+off*.008)%1
            d.dot(mix(xm,xd,f),mix(ym,1186,f),8,W,p*sin(pi*f))
            d.glow(xd,1183,94,43,'FFEC8B',.74*p)
    if outer>0:
        d.arrow(732,796,732+(385+76*coat)/tan(incoming),1181+76*coat,A,7,outer*(1-shade))
    if meter>0:
        probe(d,486,1172,meter)
        probe(d,952,1271,meter*outer)
    if wind>.01:
        for j in range(5):
            p=(d.t*.59+j*.194)%1
            xx=109+p*411
            yy=892-35*(j%2)+73*(1-glass)*sin(p*pi)
            d.arrow(xx,yy,xx+84,yy,C,5,wind*sin(pi*p))
        for j in range(3):
            y0=1171
            y1=795+243*glass
            x0=262+j*112
            d.path([(x0+15*sin(h*.58+d.t*3),mix(y0,y1,h/20)) for h in range(21)],R,6,wind)
            d.arrow(x0+15*sin(11+d.t*3),y1+30,x0+15*sin(11.6+d.t*3),y1,R,6,wind)
    if leak>.001:
        d.arrow(568,1114,746,1114,R,8,leak)
        for x0 in [223,386,542]:d.arrow(x0,1259,x0,1345,R,8,leak)
def cards(d,compare=False):
    u=d.u
    sun(d)
    for j,x in enumerate([316,764]):
        d.box(x,1064,363,77,'A68E70',1,15)
        d.box(x,1048,366,69,'13171D' if not j else 'F4F2E5',1,12)
        d.l(x,1090,x,1224,'6B8A91',13)
        d.dot(x,1090,16,'E2B998')
        d.box(x,1245,164,93,'486879')
        d.box(x,1245,137,70,'D9ECD9')
        d.tag('°C',x,1243,38,'174755')
        d.tag('Đen' if not j else 'Trắng',x,1398,45,A if not j else W)
        for s in (-1,0,1):
            x0=x+110*s
            d.arrow(x0-75,765,x0,1003,A,8)
            if compare:d.arrow(x0,998,x0+56,801,W,7,.19 if not j else .86)
        if compare and not j:d.glow(x,1055,261,92,R,.77)
def draw(d):
    k,t,u=d.k,d.t,d.u
    if k==1:
        close=sm(u,.11,.31)
        oven(d,1-close,0,0,0,0,0,inside=sm(u,0,.11),outer=sm(u,.55,.69),stay=0)
        d.tag('?',397,1105,87,A,sm(u,.48,.66))
        a=sm(u,.28,.39)*(1-sm(u,.69,.77))
        d.tag('Nắp kín',580,757,43,W,a)
        d.arrow(580,799,559,933,A,6,a)
        d.tag('Trong hộp',381,1412,41,A,sm(u,.54,.71))
        d.tag('Ngoài trời',836,1412,41,C,sm(u,.54,.71))
    if k==2:
        if t<d.at-.17:
            oven(d,sm(u,.015,.28),0,0,0,0,0,inside=0,stay=0)
            d.tag('Giữ một cạnh',789,1204,40,W,sm(u,.14,.34))
            d.arrow(752,1163,617,984,A,7,sm(u,.14,.34))
        else:cards(d)
    if k==3:
        if u<.29:cards(d,True)
        else:
            flow=sm(u,.59,.75)
            oven(d,1,sm(u,.29,.405),0,0,0,0,inside=sm(t,d.at-.55,d.at+.88),stay=0,wind=flow)
            d.tag('Đáy đen',389,1425,45,A,1-sm(flow,.02,.42))
            d.tag('Gió cuốn khí ấm đi',520,1436,43,C,sm(flow,.46,.98))
    if k==4:
        z=sm(u,.07,.24)
        oven(d,1,1,z,0,0,0,stay=0,wind=1,leak=sm(u,.74,.91))
        d.tag('Tấm trong',825,1057,39,C,z)
        d.arrow(754,1037,581,968,C,6,z)
    if k==5:
        p=sm(u,.25,.46)
        z=sm(t,d.at-1.99,d.at+.61)
        oven(d,1,1,1,p,z,0,stay=0,leak=1-.81*z)
        d.tag('Giấy vò',838,1200,42,W,z)
        d.arrow(807,1164,671,1088,W,6,sm(z,.62,1))
    if k==6:
        p=sm(u,.04,.19)
        tilt=sm(u,.25,.55)
        if .188<u<.451:
            # Overhead view locating the moving reflection relative to the window.
            d.box(540,1052,935,590,'805738')
            d.box(694,1039,481,488,'BF8E5F')
            d.box(688,1038,412,412,'669AA9')
            d.box(689,1038,389,389,'2A3741')
            d.l(907,816,907,1264,'E9F5F9',23)
            x=mix(182,686,sm(u,.19,.455))
            d.glow(x,1090,200,181,'FFF7A4',.8)
            d.box(x,1081,154,126,'FFEE9A',.79,24)
            d.tag('Vệt sáng',540,1435,40,A)
        else:
            oven(d,foil=p,tilt=mix(86,82.3,tilt),stay=sm(u,.76,.88))
            d.tag('Giấy nhôm',838,826,40,W,p)
            d.arrow(804,777,650,715,C,6,p)
            d.tag('Thanh chống',856,1141,38,W,sm(u,.77,.9))
            d.arrow(819,1080,680,949,W,7,sm(u,.77,.9))
    if k in (7,8):
        cloud=sm(u,.52,.62)*(1-sm(u,.67,.76)) if k==7 else 0
        meter=sm(u,.31,.44) if k==7 else 1
        z=sm(u,.75,.94) if k==7 else 0
        outside=1 if k==7 else 1-sm(u,.33,.49)
        oven(d,outer=outside,shade=cloud,meter=meter,solar=73+6*z,tilt=82.3-3*z)
        if k==7:
            for j in range(5):d.dot(57+61*j,641-45*sin(j*pi/4),66,'CDD8E4',cloud)
            d.dot(867,736,88,'BFD8DE',meter,8)
            d.l(867,736,867+62*sin(t*.89),736-62*cos(t*.89),C,9,meter)
            d.l(867,736,838,706,W,7,meter)
            d.tag('Cùng lúc',867,879,38,W,meter)
            d.tag('Trong hộp',389,1452,42,A)
            d.tag('Ngoài trời',850,1452,42,C)
        else:
            phi=sm(u,.35,.55)
            d.tag('Đọc nhiệt kế',521,1459,43,A,1-phi)
            for j,(name,x,y,X,Y) in enumerate([('Ô cửa',444,654,365,950),('Hắt nắng',848,737,652,710),('Giữ khí ấm',835,1131,571,979)]):
                f=sm(u,.42+.16*j,.54+.16*j)
                c=[W,A,C][j]
                d.tag(name,x,y,39,c,f)
                d.arrow(x-24 if j else x,y+37 if j==0 else y-41,X,Y,c,7,f)
