from .vat_dung import (sin,cos,pi,atan2,sqrt,ease,frame,arrow,arc,bead,shade,socket,lamp,therm,mix,bounce,INK,ICE,GOLD,TEAL,RED,AZURE,CHROME,BRONZE,EGG,W)

def speaker(d,x,y,t):
    with d.group(x,y):
        shade(d,25,96,109)
        d.rect('5E7883/2C4C5C/112233',-46,-84,106,167)
        d.oval('1D2B3D/3B5966',0,-27,43)
        d.oval(CHROME,0,-27,19)
        d.oval('112233/192F42',0,41,28)
        for sign in (-1,1):socket(d,sign*35+6,65,5)
        if t>.01:
            lamp(d,0,-27,16,TEAL,t)
            for j in (0,1):
                arc(d,GOLD,42,-27,52+j*20,58+j*21,6,-.7,1.4,t)

def scene(d,r,tag,k,u,D):
    y=793
    if k==5:
        q=(u*.44)%1
        x=254+453*bounce(2*q)
        shade(d,705,1092,187)
        ang=.21+.08*sin(pi*q)
        with d.group(776+34*max(0,1-abs(q-.5)*7),y,r=ang):
            d.line('FFA979/CE784E/993E2D',108,(42,297),(0,76))
            d.oval('FDB783/D56F4C/AE4C30',0,11,67,117)
            for j in range(4):
                d.line('F3BD8B/D36C45',24,(-40+25*j,-44),(-65+30*j,-174-16*sin(j*.84)))
                d.oval('F3BD8B',-65+30*j,-174-16*sin(j*.84),12)
            d.line('FFC895/D36C45',32,(-17,66),(-79,-8))
        bead(d,x,y,69,GOLD)
        leng=158*(1-min(1,abs(q-.5)*7))+.1
        arrow(d,x-100,y+122,x-100+leng*(1 if q<.5 else -1),y+122,GOLD,10)
        return
    count=(1+round(41*(1-r('bớt dần',.68,2.3)))) if k==1 else (1+round(41*r('tất cả các hạt',.08,1.4))) if k==8 else 1
    d.rect('174459/1A576B/123854',148,611,599,312)
    d.rect(CHROME,130,590,635,27)
    d.rect(CHROME,130,914,635,27)
    for x in (138,747):d.rect(CHROME,x-12,590,23,346,k=1)
    d.line('7E9EB6',15,(748,716),(810,716),(809,757),(845,757))
    dt=.5 if k==4 else 1
    if k==2:
        # Hai xung bám đúng hai tiếng ở 0,04 và 5,38 giây trên WAV.
        start=.08;last=5.41
        p=max(0,min(1,(u-start)/max(.35,last-start)))
        frac=1-p*2
    elif k in (3,4):frac=1+(min(10,max(0,u-1.5)))*2/dt
    else:frac=1+u*(1.29 if k in (7,8) else .95)
    hit=0
    for j in range(count):
        z=frac if not j else j*.68+u*(1.72+.88*sin(j*8.))
        q=bounce(z)
        xx=176+539*q
        yy=767 if not j else 644+235*bounce(.579*j+.87*u)
        if k==7: yy=638+251*bounce(1.47*u)
        if k==7:
            d.line('FCF2DC',4,(xx,yy),(xx,1053),a=.61)
            d.rect(BRONZE,168,1040,552,21)
            bead(d,xx,1051,18)
            arrow(d,446,1120,446+(100 if z%2<1 else -100),1120,AZURE)
        bead(d,xx,yy,19 if not j else 8,GOLD if not j else AZURE)
        if q>.9:
            pulse=(q-.9)*10
            if k==2 and p>=1:pulse*=max(0,1-(u-last)/.21)
            if k in (3,4):pulse*=ease(u,1.5,1.67)*(1-ease(u,11.5,11.74))
            hit=max(hit,pulse)
            lamp(d,742,yy,16,TEAL,pulse)
    speaker(d,857,767,hit)
    if k==7:return
    if k in (3,4):
        d.line(ICE,4,(177,968),(718,968))
        for j in range(11):d.rect(EGG,175+54*j,962,4,21 if j%10==0 else 12)
        tag('1 m',451,993,35)
        tag('4 m/s' if k==4 else '2 m/s',847,957,36,GOLD)
    rows=2 if k in (4,6) else 1
    for jj in range(rows):
        n=(10 if not jj else 20) if k in (3,4,6) else (2 if k==2 else count*2)
        y0=1156-jj*100 if k==6 else 1160-jj*73
        d.rect('5E9FA8',166,y0,564,4)
        if k==2:
            q=r('cắt giúp mình',.52,.64)
            d.rect(TEAL,339,y0-132,217,123,a=.22*q)
        m=n
        if k in (3,4) and jj==rows-1:m=min(n,max(0,int((u-1.5)/dt+.001)))
        if k==2:m=1+int(p>=1)
        for j in range(m):
            x=177+(j+.5)*545/n
            width=max(3,min(14,448/n))
            h=(48 if not jj else 92) if k==6 else 94 if k==2 else (45+17*sin(j)) if k in (1,8) else 51
            d.rect(GOLD if not jj else TEAL,x-width*.5,y0-h,width,h)
        if k in (3,4,6):tag(str(m),792,y0-28,39,TEAL if jj else GOLD)
    if k==6:tag('2 × 2 = 4',518,566,50,GOLD,r('gấp bốn',.62))

def draw(img,k,u,D):
    frame(img,k,u,D,scene,0)
