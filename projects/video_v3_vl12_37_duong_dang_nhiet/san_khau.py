from .vat_dung import (sin,cos,pi,atan2,sqrt,ease,frame,arrow,arc,bead,shade,socket,lamp,therm,mix,bounce,INK,ICE,GOLD,TEAL,RED,AZURE,CHROME,BRONZE,EGG,W)

def film(d,tag,x,y,v,a=1):
    with d.group(x,y,s=a):
        d.rect('071A2B',-134,-208,268,416)
        d.rect('20516D/142135',-120,-174,240,348)
        for dy in (-201,182):
            for j in range(7):d.rect('AAB8BC',-112+34*j,dy,18,16)
        for f in (-1,1):
            d.rect(CHROME,-94+103*max(f,0),-132,7,202)
        d.rect('56BCE4/163656',-87,-127+59*(3-v),96,196-59*(3-v))
        d.rect(CHROME,-43,-167,13,45+59*(3-v))
        d.rect(BRONZE,-87,-129+59*(3-v),96,26)
        d.rect(CHROME,-97,67,119,16)
        therm(d,62,-39,.96 if v==2 else .56)
    if a>.42:tag('400 K' if v==2 else '300 K',x,y+127*a,int(43*a),GOLD if v==2 else ICE)

def point(V,p):
    return 209+158*V,1074-p*158

def sheet(d,tag):
    d.rect('0A2436/23414E',100,548,848,620)
    for j in range(12):
        for start,end in [((j*.25+.25,0),(j*.25+.25,3)),((0,j*.25+.25),(3,j*.25+.25))]:
            main=j%4==3
            d.line(ICE,3 if main else 1,point(*start),point(*end),a=.41 if main else .17)
    for j in [1,2,3]:
        tag(100*j,152,1074-158*j,35,ICE)
        tag(j,209+158*j,1115,35,ICE)
    tag(0,178,1115,35,ICE)
    arrow(d,*point(0,0),*point(0,3.25),ICE,4)
    arrow(d,*point(0,0),*point(3.34,0),ICE,4)
    tag('p (kPa)',288,574,32,ICE)
    tag('V (L)',786,1115,32,ICE)

def area(d,x,y,col):
    d.rect(col,209,1074-158*y,158*x,158*y,a=.35)
    d.line(col,5,point(0,y),point(x,y),point(x,0))

def pen(d,x,y):
    px,py=point(x,y)
    with d.group(px,py,r=.59):
        d.shape(BRONZE,(0,0),(-13,-28),(13,-28))
        d.rect('E24A33/FFA945/E15125',-13,-70,26,44,k=1)
        d.rect(CHROME,-13,-80,26,13)
    lamp(d,px,py,9,GOLD)

def tile(d,x,y,col=AZURE,h=1.,a=1):
    if h<.06:return
    px,py=point(x,y+h)
    d.rect(col+'/144467',px+4,py+4,150,h*158-8,a=a)
    d.rect(col,px+5,py+5,146,6,a=.8*a)
    d.rect(ICE,px+9,py+10,9,9,a=.66*a)

def scene(d,r,tag,k,u,D):
    if k==1:
        q=r('một khung hình',.83,.96,-.39)
        lean=sin(u*1.4)
        for n,x in [(1,252),(3,809)]:film(d,tag,x,831+(3 if n==1 else -3)*lean,n)
        for i in range(3):
            for j in range(2):
                with d.group(497+64*(i-1),780+108*j):
                    d.rect(INK,0,0,61,97)
                    d.rect('356080',5,18,52,62)
                    for ix in range(4):d.rect(ICE,4+ix*15,5,8,7)
        film(d,tag,530,904-q*55,2,.27+q*.73)
        return
    sheet(d,tag)
    if k==2:
        q=r('đi xuống',.71,max(1.7,.23*D),-.69)
        x=1+2*q;y=4-x
        d.rect(CHROME,758,752,159,168)
        d.rect('18455C',766,759,143,152)
        d.rect('71B6DB/1D6B8E',769,766,42*x,137)
        d.rect(BRONZE,768+42*x,760,12,150)
        d.rect(CHROME,772+42*x,825,161-42*x,21)
        d.line('96B3AE',6,(757,836),(738,836),(738,1074-158*y),point(x,y))
        if q>.005:d.line(GOLD,7,point(1,3),point(x,y))
        pen(d,x,y)
        arrow(d,249,1029,565,1029,TEAL,8,r('sang phải',.28)* (1-q))
        arrow(d,278,986,278,759,TEAL,8,r('lên cao',.53)*(1-q))
        return
    d.line(GOLD,6,point(1,3),point(3,1),a=1 if k in (5,8) else 0 if k==4 else .44)
    if k==3:
        q=r('Cuối phim',.71,1.55)
        x=1+2*q;y=3-2*q
        for j in range(3):
            tile(d,j*min(1,2*q),j*min(1,2*(1-q)),AZURE,a=r('hình chữ nhật',.36,1,.40*j))
        d.line(GOLD,4,point(x,y),point(x,mix(y,0,r('thẳng xuống',.25))))
        d.line(GOLD,4,point(x,y),point(mix(x,0,r('kẻ ngang',.30)),y))
        pen(d,x,y)
        tag('3',835,815,65,GOLD,r('ba ô xếp đứng',.62))
        return
    if k==4:
        arrow(d,*point(.03,.06),*point(3,.06),TEAL,11,r('Chiều ngang',.17))
        arrow(d,*point(.06,.07),*point(.06,.99),GOLD,11,r('Chiều cao',.24))
        for j in range(3):tile(d,j,0,AZURE,a=.8*r('diện tích',.38,.6,.3*j))
        pen(d,3,1)
        tag('p × V = nRT',459,704,51,EGG,r('diện tích',.38))
        tag('nR = 1 J/K',459,781,42,ICE,r('từng ấy khí',.46))
        therm(d,837,796,.56)
        tag('300 K',839,978,43,GOLD,r('ba trăm kelvin',.82))
        return
    if k==5:
        q=r('chính giữa',.12,1.19)
        back=r('nóng nhất',.93,1.6,-1.76)
        x=1+q+.48*sin(2*pi*back);y=4-x
        area(d,x,y,AZURE)
        pen(d,x,y)
        for j in range(4):
            tile(d,j%2,j//2,AZURE if j<3 else GOLD,a=r('hai ô trên' if j>=2 else 'Hai ô dưới',.47 if j>=2 else .4,.53,.29*(j%2))*(max(0,1-12*back)+max(0,12*back-11)))
        therm(d,837,800,.56+.4*(x*y-3))
        tag(str(round(100*x*y))+' K',837,980,45,GOLD,r('bốn trăm kelvin',.65))
        return
    if k==6:
        first=r('Lấy góc',.39,.68)-r('Chia đôi',.67,.53)
        halves=r('mỗi cột',.81,1.24,-.51)
        for j in (0,1):
            tile(d,j,0)
            tile(d,j,1,AZURE if j==0 else GOLD,h=1-.5*halves,a=1-j*first)
            if halves>.01:tile(d,j,2-.5*halves+halves*.65,GOLD,h=.5*halves,a=1-halves)
        pen(d,2,2-.5*halves)
        therm(d,837,793,.56)
        target=r('ba trăm kelvin',.18)
        tag('Cần 3 ô',836,592,40,GOLD,target*(1-halves))
        tag('300 K',838,980,43,TEAL,target)
        return
    trace=r('nhiều điểm',.48,2.14,-.71) if k==7 else 1.
    if trace>.01:
        vals=[1+j/65*2*trace for j in range(66)]
        d.line(TEAL,7,*[point(v,3/v) for v in vals])
    if k==7:
        q=r('một lít rưỡi',.26,1)
        p=r('đường cong',.64,4.5)
        x=2-.5*q+1.5*p
        area(d,x,3/x,TEAL)
        pen(d,x,3/x)
        lamp(d,*point(2,1.5),8,TEAL)
        lamp(d,*point(1.5,2),9,TEAL,q)
        tag('150',152,837,34,TEAL,1-p)
        tag('1,5',446,1116,31,TEAL,q*(1-p))
        therm(d,839,801,.56)
        tag('300 K',839,980,43,TEAL)
        return
    rise=r('Đường thẳng',.56)
    keep=r('đường cong',.69)
    x=2+sin(2*pi*r('đổi dáng',.8,.22*D,-.93))
    area(d,x,3/x,TEAL)
    lamp(d,*point(x,3/x),11,TEAL)
    lamp(d,*point(2,2),12,GOLD)
    tag('Ở 2 L',825,593,38,ICE,rise)
    for j,(x,col,a) in enumerate([(774,GOLD,rise),(876,TEAL,keep)]):
        therm(d,x,776,.56 if j else .96,col)
        d.rect(BRONZE,x-31,645,73,264,a=1-a)
        tag(['400 K','300 K'][j],837,955+66*j,43,col,a)

def draw(img,k,u,D):
    frame(img,k,u,D,scene,3)
