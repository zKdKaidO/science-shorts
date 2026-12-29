from .vat_dung import (sin,cos,pi,atan2,sqrt,ease,frame,arrow,arc,bead,shade,socket,lamp,therm,mix,bounce,INK,ICE,GOLD,TEAL,RED,AZURE,CHROME,BRONZE,EGG,W)

from .vat_dung import piston,dial

def scene(d,r,tag,k,u,D):
    if k==3:
        q=(u%2.6)/2.6
        t=r('pít tông lao vào',.56)
        y=870
        x=345+119*min(q*2,1)-119*max(0,q*2-1)
        d.rect('1D4761',146,659,778,422,a=t)
        for off in (659,1081):d.rect(CHROME,146,off,778,12,a=t)
        with d.group(x,y,r=-.05*(1-t)):
            d.line('703525',38,(0,55),(0,251),a=1-t)
            d.line('D8854B',25,(0,70),(0,246),a=1-t)
            d.oval('FE9260/BC3F39/541D29',0,0,58,157,a=1-t)
            d.rect(CHROME,-186,-22,198,44,a=t)
            d.rect('688998/C2D3D5/567183',-26,-198,53,396,a=t)
        ball=464+86-30*t+((.5-q)*500 if q<=.5 else (q-.5)*748)
        sign=1 if q<.5 else -1
        d.line(GOLD,10,(ball,y),(ball+sign*(86 if sign>0 else 143),y),a=.53)
        bead(d,ball,y,30,GOLD)
        lamp(d,522-30*t,y,24,GOLD,max(0,1-abs(q-.5)*25))
        for j in range(12):
            d.oval(ICE,x+60+(846-x)*bounce(.71*j+u),710+310*bounce(.19*j+1.5*u),8,a=t)
        return
    if k==5 and u<D*.78:
        for x,w,n in [(121,389,18),(601,194.5,36)]:
            y=699
            d.rect('153B53/275D75/153B53',x,y,w,283)
            for z in (y,y+279):d.rect(CHROME,x-6,z,w+12,9)
            for z in (x,x+w):d.rect(CHROME,z-4,y,8,283)
            for j in range(18):
                h=bounce(j*.73+u*220/(w-20))
                d.oval(GOLD,x+10+(w-20)*h,y+16+249*bounce(.62*j+.59*u),7)
                if h>.95:lamp(d,x+w,y+16+249*bounce(.62*j+.59*u),9,TEAL)
            tag('40 mL' if n==18 else '20 mL',x+w/2,1040,45)
            tag('100 kPa' if n==18 else '200 kPa',x+w/2,623,43,GOLD,r('gấp đôi số hạt',.4))
        return
    if k==7:
        q=r('bốn mililít',.39)
        t=r('hai mươi tư',.62)
        for j,count in enumerate((44,24,22)):
            y=674+157*j
            a=[q,t,r('hai mươi hai',.74)][j]
            for m in range(count):
                d.rect('D78E36/FFDD78/CC7131' if m<4 else ('EF6D5A' if j==1 and m>=22 else '90E2E5/52BCC5/277A89'),123+18*m,y,16,55,a=a)
            tag(str(count)+' mL',123+9*count,y+90,38,EGG,a)
        d.line(BRONZE,31,(194,653),(194,607),(133,607),(133,645))
        d.rect(CHROME,177,637,760,16)
        d.rect("204A60",203,555,729,80)
        d.rect(CHROME,203,553,729,14)
        for m in range(41): d.rect(ICE,202+18*m,568,3,15 if m%5==0 else 26)
        d.rect(CHROME,206+720-360*t,557,15,82)
        for m in range(17): d.oval(TEAL,223+(686-360*t)*bounce(m*.75+.34*u),600+25*bounce(m*.73+.59*u),5)
        tag('0',219,611,35)
        if q<1:
            d.oval(GOLD,162,637,99,k=3,a=1-q)
            arrow(d,420,844,182,678,GOLD,9,1-q)
        return
    ext=float(k>=6)
    t=0;hot=0;pin=20;press=100;val=40;on=0
    if k==1:
        q=r('đẩy một cái',.91,.48,.29);val=40-20*q;press=100+154*q;hot=q
    if k==2:
        val=20;hot=1-.28*r('kim lại tự lùi',.48,4);press=200+54*hot
    if k==4:
        val=20;hot=.72*(1-r('nguội dần',.28,6));press=200+54*hot;on=r('Sáng rồi',.92,.2)
    if k==5:val=20;press=200;on=1
    if k==6:
        ext=r('nối thêm',.23)
        val=20+20*r('kéo về',.13)-20*r('đẩy từ từ',.53,2.6)
        press=200-100*r('mở ống',.025,.56) if not ext else 100*44/(val+4)
    if k==8:
        pin=20-2*r('Dời chốt',.45,.7);val=20-2*r('Đẩy chậm',.54,1.1)
        press=100*44/(val+4);on=r('đèn sáng',.67,.2)
    x=255;dx=13;y=994
    if ext>.02:d.line(INK,46,(x,y),(x-66*ext,y),(x-66*ext,793),(x+19,782))
    else:d.rect(CHROME,x-28,765,23,231)
    if ext>.02:
        d.line('67D4DE',26,(x,y),(x-66*ext,y),(x-66*ext,793),(x+19,782))
        for j in range(6):d.oval(GOLD,x-66*ext,810+180*bounce(j*.78+u),5)
    piston(d,x,y,dx,val,u,rate=1+.14*hot,hot=hot)
    for j in (0,10,20,30,40):tag(str(j),x+dx*j,y+174,31)
    tag('mL',874,1168,31)
    loc=x+dx*pin
    off=-94*(1-r('chốt đỏ',.15)) if k==1 else (49*sin((20-pin)*pi/2) * -1)
    d.shape('FFAE84/E33839/921628',(loc-22,843+off),(loc+22,843+off),(loc+22,882+off),(loc,909+off),(loc-22,882+off))
    d.rect('FFD1AE',loc-16,851+off,8,27,a=.65)
    dial(d,297,687,118,press,'D12F38')
    tag(f'{round(press)} kPa',357,839,41,ICE)
    therm(d,775,689,.21+.74*hot)
    d.oval(CHROME,609,667,66);d.oval('143F3B',609,667,55)
    lamp(d,609,667,52,'67FFC7',on)
    tag('200',609,763,44,TEAL)
    if k==8: tag('18',loc+21,793,38,GOLD,r('Mười tám',.35))

def draw(img,k,u,D):
    frame(img,k,u,D,scene,0)
