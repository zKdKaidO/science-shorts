"""Mô hình hai ống, nhìn xuyên thành ống. Bản vẽ hướng trục ở phép so diện tích."""
from core.minh_hoa import *

THEME = ('74C2FB','0E1D31')
INK='FFDB70'
F='FF9159'
Y='FFDA69'
WATER='188CCA'
EDGE='AEDDFA'
NAVY='102136'

def car(d,x,y,h,coins,travel):
    # y is the top surface of the platform.
    y-=h
    x+=travel
    d.l(x-114,y,x+115,y,'090F19',8,.34)
    d.poly([(x-122,y-25),(x-122,y-77),(x+102,y-77),(x+125,y-50),(x+126,y-25)],'D6433B')
    d.poly([(x-122,y-75),(x+4,y-74),(x+4,y-33),(x-122,y-43)],'FF8A5F')
    d.poly([(x+4,y-75),(x+11,y-135),(x+68,y-135),(x+102,y-75)],'F96444')
    d.poly([(x+19,y-84),(x+23,y-121),(x+61,y-121),(x+82,y-84)],'4E839D')
    d.poly([(x+30,y-119),(x+56,y-119),(x+40,y-87),(x+20,y-87)],'8ADADD')
    d.path([(x-122,y-75),(x+5,y-75),(x+12,y-135),(x+67,y-135),(x+103,y-75)],'FFD69B',4)
    d.l(x+17,y-66,x+32,y-66,W,5)
    d.box(x+114,y-53,18,14,Y,1,3)
    d.l(x+94,y-22,x+129,y-22,EDGE,8)
    d.l(x-113,y-61,x-17,y-61,'FFD29A',4)
    for i in range(4):
        q=sm(coins,i,i+.85)
        if q==0:continue
        a=x-60+3*cos(i)
        b=y-86-i*15-(1-q)*105
        d.box(a,b,96,16,'B26923',q,6)
        d.box(a,b-3,96,11,Y,q,4)
        d.l(a-39,b-7,a+29,b-7,'FFF3C1',3,q)
        for j in range(4):d.l(a+21+j*6,b-4,a+21+j*6,b+2,'C28126',2,q)
    for a in (x-70,x+73):
        b=y-28
        d.dot(a,b,28,'0A1729')
        d.dot(a,b,18,'C1DDE1')
        d.dot(a,b,11,'4C6679')
        d.l(a-8*cos(travel/28),b-8*sin(travel/28),a+8*cos(travel/28),b+8*sin(travel/28),W,3)

def tube(d,x,r,y,stem,a,fill,water,dye,air):
    # y is the fluid-facing piston surface. Internal bore, radius r.
    bottom=1225
    d.box(x,1234,46,60,'7DA4BB',a,6)
    d.box(x,1234,24,65,water,a,4)
    d.rect(x,1056,2*r+12,355,'396278',.42*a)
    d.rect(x,(y+bottom)*.5,2*r,bottom-y,'38516D',a)
    if fill>0:
        h=(bottom-y)*fill
        d.rect(x,bottom-h/2,2*r,h,water,a)
        d.l(x-r+3,bottom-h+4,x+r-3,bottom-h+4,'93F2FF',6,a)
    if dye>0:
        d.rect(x,y+dye/2,2*r,dye,Y,a)
        d.l(x-r,y+dye,x+r,y+dye,'FFF1BC',4,a)
    if air:
        for j in range(23):
            xx=x+(r-15)*sin(j*54.71+d.t*.46)
            yy=mix(y+10,bottom-11,(j*.61403+.07*sin(d.t*1.7+j))%1)
            d.dot(xx,yy,4+j%4,'D3CFF7',a*.79)
    # Plunger, dark sealing lips and measurement lines.
    d.box(x,(y-28+stem)*.5,36,y-28-stem,'8FADC4',a,5)
    d.l(x-8,stem+2,x-8,y-31,'EAF2F6',7,a)
    d.box(x,y-22,2*r-1,44,'102030',a,7)
    d.l(x-r+4,y-39,x+r-4,y-39,'7C9AAD',6,a)
    d.l(x-r+4,y-8,x+r-4,y-8,'668494',5,a)
    for j in [-1,1]:
        z=x+j*(r+5)
        d.l(z,875,z,1228,EDGE,10,a)
        d.l(z-8,893,z-8,1219,W,4,.32*a)
    d.l(x-r-5,1228,x-22,1228,EDGE,10,a)
    d.l(x+22,1228,x+r+5,1228,EDGE,10,a)
    d.l(x-r-23,875,x+r+23,875,EDGE,14,a)
    for j in range(11):
        yy=918+27*j
        d.l(x-r+5,yy,x-r+(26 if j%2==0 else 15),yy,W,4,a*.82)

def faces(d,g):
    x,y=689,996
    r=186
    a=g('Đặt bốn miếng',.7)
    d.glow(x,y,340,340,C,.15)
    d.dot(x,y,r+14,'DBEFEF')
    d.dot(x,y,r+6,NAVY)
    colors=('FFC56D','FB9470','CE99FF','5CD8DD')
    for i,c in enumerate(colors):
        q=sm(a*4,i,i+.97)
        b=(2,3,1,0)[i]*pi/2
        d.poly([(x,y)]+[(x+r*cos(b+pi*j/40),y+r*sin(b+pi*j/40)) for j in range(21)],c,.83)
        d.l(x,y,x+r*cos(b),y+r*sin(b),NAVY,7)
        xx=277+(i%2-.5)*208
        yy=996+((i//2)-.5)*208
        d.dot(xx,yy,93,c,q)
        d.dot(xx,yy,86,W,.6*q,3)
        d.tag(str(i+1),xx,yy,54,NAVY,q)
        d.tag(str(i+1),x+104*cos(b+pi/4),y+104*sin(b+pi/4),54,NAVY,q)
    d.tag("Diện tích gấp 4",502,655,62,Y)
    d.tag("4 mặt nhỏ",277,1297,42,W,a)
    d.tag("1 mặt lớn",689,1297,42,W)

def draw(d):
    k,t,u=d.k,d.t,d.u
    def g(word,w=1,delay=0,h=.5):
        v=d.when(word)
        v=d.end*h if v is None else v
        return sm(t,v+delay,v+delay+w)
    if k==4 and g('Mình nói diện',.24)>.44:
        faces(d,g)
        return
    x,X=237,585
    start=944
    ref=1112
    deck=797
    width=1 if k>=5 else 0
    fall=travel=release=0
    coins=0 if k<5 else 4
    water=1 if k>=4 else 0
    a=b=c=1
    left=right=0
    press=0
    if k==1:
        fall=164*(1-sm(t,0,1.25))
        a=g('hai ống nhựa',1.1)
        b=g('đoạn ống mềm',1.3,-.66)
        c=g('Đặt một bên',.8)
        left=53*g('thử ấn',1)
        right=left*.23
        d.tag('Nâng từ xa',490,1440,47,EDGE,1-a)
    elif k==2:
        q=g("Buông tay",.53)
        press=g('Khi mình ấn',1.33)
        left=(53+147*sm(t,0,1.4))*(1-q)+205*press
        right=(12+43*sm(t,.55,2.1))*(1-q)+59*press
        v=d.when("Buông tay") or 4
        if t>v:
            bounce=sin(10*(t-v))*exp(-2.2*(t-v))
            left+=49*bounce
            right+=33*bounce
    elif k==3:
        water=sm(t,.0,1.6)
        release=g('rồi mới nối',.65,-.36)
        left=right=131*g('đẩy vào',1.8)
    elif k==4:
        coins=4*g('chất thêm',2.1)
        width=g('đổi ống',1.04)
        left=19*(g('Ấn bắt đầu',.7)-g('Mình giữ',.72))
        right=left
    elif k==5:
        press=g('tay bạn',1.05)
        left=13*press
        right=left/4
    elif k==6:
        left=205*g('Thử ấn',1.44,.3)
        right=left/4
    elif k==7:
        left=216*g('Đẩy cả đoạn',3.2)
        right=left/4
    elif k==8:
        left=216*(1-g('đưa cả hai',1.7)+g('Bạn ấn chậm',2.56))
        right=left/4
        travel=162*g("Bánh xe",1.96,.5)
    # Transparent connections through the hose and two filling ports.
    watercol='2585C4' if water>.5 else '526487'
    pipe=[(x,1250),(x,1269)]
    for i in range(13):
        z=pi-pi*i/24
        pipe.append((x+69+69*cos(z),1269+69*sin(z)))
    pipe+=[(X-69,1338)]
    for i in range(13):
        z=pi/2-pi*i/24
        pipe.append((X-69+69*cos(z),1269+69*sin(z)))
    pipe+=[(X,1250)]
    for color,w in [(EDGE,42),('365878',35),(watercol,29)]:d.path(pipe,color,w,b)
    if k==5:
        p=g('Độ tăng ấy',1.65)
        d.l(x,start+14,x,1253,C,15,press*.8)
        if p>0:
            d.path(pipe[:max(2,round(len(pipe)*p))],C,14,.9)
            d.l(X,1252,X,ref-right+16,C,14,sm(p,.86,1))
    if k in (3,6,7,8):
        for j in range(8):
            q=(left/284+j/8)%1
            xx=x+(X-x)*q
            if x+65<xx<X-65:d.dot(xx,1338,8,'B9EDFF',.89)
    # Press faces shift by lengths related by their areas.
    dye=g("tô màu",1.55) if k==7 else 0
    tube(d,x,64,start+left,641+left,a,water,watercol,(216-left)*dye,k<=2)
    tube(d,X,64*(1+width),ref-right,deck-right+19,c if k==1 else 1,water,watercol,right*dye,k<=2)
    if k==3 and release<1:
        exhaust=[(X+48,1143),(X+101,1143),(X+148,1143),(X+187,1143),
                 (X+206,1123),(X+206,1053),(X+206,983),(X+206,908)]
        d.path(exhaust,EDGE,29,1-release)
        d.path(exhaust,'2E5572',20,1-release)
        yd=g('bọt cuối',1.55,-.29)
        px,py=along(exhaust,yd)
        d.dot(px,py,11,'ABEDFF',1-release)
        d.dot(px-3,py-2,6,W,1-release)
    d.l(x-73,641+left,x+73,641+left,'FF995D',23,a)
    d.l(x-63,635+left,x+63,635+left,'FFE1A4',6,a)
    if k==1 and c<1:d.l(X,deck+30,X,1120,M,19,1-c)
    d.box(X,deck-right+20,337,40,'9A523D',1,8)
    d.box(X,deck-right+11,337,24,'FFC982',1,5)
    for j in (6,8):
        if k!=j:continue
        goal=122 if k==6 else 122-68*g('đặt bậc',1.5)
        yy=deck-goal
        d.box(851,yy+133,189,266,'604346',1,9)
        d.box(851,yy+12,189,25,Y,1,4)
        d.l(770,yy+44,917,yy+44,'AE7556',6)
        if k==6:
            d.arrow(728,deck-right-2,728,yy+3,F,7,g('Khoan ăn',.46))
        if k==8:
            d.l(769,yy,911,yy, G,6,g('Bánh xe',.69))
    car(d,X,deck-right,fall,coins,travel)
    if k>=2 and k!=4:
        for xx,yy,dy in [(x-106,start,left),(X+104+58*width,ref,-right)]:
            d.l(xx-13,yy,xx+13,yy,EDGE,6)
            if abs(dy)>1:
                d.l(xx,yy,xx,yy+dy,Y,7)
                d.l(xx-16,yy+dy,xx+16,yy+dy,Y,8)
    if k in (1,2,3,4):
        d.arrow(x,545+left,x,612+left,F,11,(g("Bạn thử",.5) if k==1 else (release if k==3 else 1)))
    if k==2:
        d.tag("Không khí bị nén",493,1451,48,'C0C8FF',g("không khí",.62))
    if k==3:
        d.tag("Hai bên đi bằng nhau",494,1451,46,'A5EBFE',g("gần như",.63))
    if k in (5,6):
        show=press if k==5 else g('một phần lực',.57)
        d.arrow(x,540+left,x,612+left,F,12,show)
        d.tag("1 phần lực",245,1451,42,F,show)
        for j in range(4):
            xx=X-93+j*62
            q=g("Trên mỗi",3.7) if k==5 else g('bốn phần',1.3)
            d.arrow(xx,ref-right+96,xx,ref-right+12,Y,12,sm(4*q,j,j+.87))
        d.tag("4 phần lực nâng",673,1451,42,Y,q)
    if k in (7,8):
        shown=dye if k==7 else 1
        d.l(133,start,133,start+216,'89ADC4',3,shown)
        for j in range(5):d.l(120,start+j*54,145,start+j*54,Y,5,shown)
        d.tag("4 cm",125,1271,41,Y,shown)
        d.tag("1 cm",X+239,ref-27,41,Y,sm(right,15,48))
        d.tag("Vào 4 cm    ·    Ra 1 cm",509,1450,46,Y,sm(right,38,53))
