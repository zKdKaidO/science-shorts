from .vat_dung import (sin,cos,pi,atan2,sqrt,ease,frame,arrow,arc,bead,shade,socket,lamp,therm,mix,bounce,INK,ICE,GOLD,TEAL,RED,AZURE,CHROME,BRONZE,EGG,W)

def bubble(d,x,y,R):
    with d.group(x,y,s=R/100):
        d.oval('DEEFFF/267CBF/91F3F2',0,0,100,a=.71)
        d.oval('3287A9/225EA0/13405C',0,1,86,k=2,a=.83)
        arc(d,'92E2FA',0,0,100,w=3)
        arc(d,W,0,0,82,w=9,start=3.73,span=.85,a=.78)
        arc(d,'9AF9FF',0,0,92,w=5,start=.68,span=1.21,a=.83)
        d.oval(W,-73,-24,8,12,a=.8)
        d.oval(W,59,51,18,14,k=3,a=.65)

def water(d,u):
    d.rect('165A79/123753/0A1F38',0,780,1080,458)
    for j in range(6):
        x=j*175+16*sin(u*.62+j)
        d.shape('80E5FA',(x,780),(x+94,780),(x-222,1218),(x-415,1218),a=.06)
    for j in range(26):
        d.oval(TEAL,41*j,792+353*((j*.68-.045*u)%1),3+2*sin(1+j),a=.23)
    d.line(TEAL,8,*[(x,781+6*sin(x*.03+u*1.7)) for x in range(0,1086,14)])

def scene(d,r,tag,k,u,D):
    if k in (1,2,3,7):
        water(d,u)
        a=r('hai vòng',.52,1) if k==1 else 1
        if k in (1,7):
            arc(d,GOLD,286,652,108,w=6,a=a)
            arc(d,EGG,735,652,68,w=6,a=a*(1-r("vòng nhỏ",.08)) if k==7 else a)
            tag('×2',286,653,44,GOLD,a)
            tag('×1,26',735,651,39,ICE,a*(1-r('vòng nhỏ',.08)) if k==7 else a)
        t=r('Cho bọt nổi lên',.59,4) if k==3 else float(k==7)
        x=471+6*sin(u)
        y=1109-244*t+3*cos(u*1.3)
        rr=54*(2/(2-t))**(1/3)
        if k==7:
            warm=r('ấm hơn',.43,1.4)
            bubble(d,x,y,rr*(1+10/290*warm)**(1/3))
            q=r('vòng nhỏ',.08)
            arc(d,EGG,mix(735,x,q),mix(652,y,q),68,w=5,a=q)
            tag('2,07 mL',490,1014,51,EGG,r('hai phẩy không bảy',.86,.37,-.23))
            therm(d,830,1035,.35+.33*warm)
            tag(f'{round(290+10*warm)} K',819,1171,34)
            return
        bubble(d,x,y,rr)
        if k in (2,3):
            q=1 if k==3 else r('cột nước',.54)
            for xx in (277,670):arrow(d,xx,y,x+(xx-470)*.46,y,AZURE,8,q)
            d.rect(GOLD,763,584,118,193,a=q)
            d.rect(AZURE,763,788,118,193*(1-t),a=q)
            tag('100',823,679,41,INK,q)
            if t<.65:tag(str(round(100*(1-t))),823,851,39,INK,q)
            tag('kPa',822,1050,43,ICE,q)
            tag('10 m',235,1031,43,EGG,1-t)
            for j in range(11):
                d.rect(ICE,132,778+33*j,34 if j%5==0 else 18,4,a=.6)
        return
    if k==4:
        for j,xx in enumerate((331,731)):
            grow=r('hai mililít',.74,1.3,-1.) if j else 0
            d.rect('94ADAC/3C5E7B/AFDCDF',xx-107,624,214,419,k=1)
            d.rect('032239',xx-97,627,194,407)
            height=180+180*grow
            d.rect('11567C/0E334B',xx-97,1034-height,194,height)
            d.rect(CHROME,xx-95,1009-height,190,25)
            d.rect(CHROME,xx-13,585,26,424-height)
            for h in range(22):
                nx=abs((.174*h+u*(.30+.06*(h%3)))%2-1)
                ny=abs((.752*h+u*(.37+.04*(h%5)))%2-1)
                d.oval(TEAL,xx-73+146*nx,1020-(height-27)*ny,6)
            d.line(GOLD,5,(xx-94,1033-height),(xx+94,1033-height))
            for m in range(11):d.rect(ICE,xx-94,1034-36*m,61 if m%5==0 else 29,4)
            tag(('2 mL' if grow>.93 else '1 mL'),xx,1111,48)
        arrow(d,461,825,598,825,GOLD,7,r('chiếm chỗ',.65))
        return
    if k in (5,6):
        q=r('Rộng gấp đôi',.22,1.54) if k==5 else 1-.74*r('mỗi chiều',.58,2)
        h=r('chiều cao',.51,1.54) if k==5 else q
        z=r('chiều sâu',.79,1.45) if k==5 else q
        dim=206
        # Oblique projection with the front face held square.
        point=lambda a,b,c:(271+dim*a+69*c,1134-dim*b-61*c)
        for depth in (1+z,0):
            pts=[point(0,0,depth),point(1+q,0,depth),point(1+q,1+h,depth),point(0,1+h,depth)]
            d.line(ICE,5,*pts,pts[0])
            if depth>0:
                cx,cy=point((1+q)/2,(1+h)/2,depth/2)
                bubble(d,cx,cy,dim*(1+min(q,h,z))/2)
        for a in [0,1+q]:
            for b in [0,1+h]:d.line(ICE,5,point(a,b,0),point(a,b,1+z))
        if k==5:
            d.line(GOLD,5,point(1,0,0),point(1,1+h,0),point(1,1+h,1+z),a=q)
            d.line(GOLD,5,point(0,1,0),point(1+q,1,0),point(1+q,1,1+z),a=h)
            d.line(GOLD,5,point(0,1+h,1),point(1+q,1+h,1),point(1+q,0,1),a=z)
            tag(('8' if z>.66 else '4' if h>.66 else '2' if q>.66 else '1')+'×',159,817,53,GOLD)
        else:
            tag('1,26 × 1,26 × 1,26 ≈ 2',515,605,47,GOLD,1. if q<.32 else 0)
        return
    delta=r('tăng khoảng',.16,1)
    bubble(d,516,846,230+2.6*delta)
    arc(d,EGG,516,846,230,230,5,a=1-delta*.33)
    fade=r('đo ngang',.64)
    for j in range(3):
        with d.group(516,846,r=(0,-pi/2,-.71)[j]):
            a=1 if not j else fade
            arrow(d,0,0,222 if j!=2 else 127,0,(EGG,GOLD,TEAL)[j],8,a)
            arrow(d,0,0,-222 if j!=2 else -127,0,(EGG,GOLD,TEAL)[j],8,a)
    tag('+27%',522,1150,54,GOLD,delta)

def draw(img,k,u,D):
    frame(img,k,u,D,scene,1)
