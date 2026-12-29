from .vat_dung import (sin,cos,pi,atan2,sqrt,ease,frame,arrow,arc,bead,shade,socket,lamp,therm,mix,bounce,INK,ICE,GOLD,TEAL,RED,AZURE,CHROME,BRONZE,EGG,W)

def cloud(d,x,y,r):
    d.oval(ICE,x,y,r,r*.35,k=3,a=.42)
    for dx,dy,sz in [(-.37,.04,.28),(.04,-.11,.40),(.4,.049,.19)]:
        d.oval(ICE,x+r*dx,y+r*dy,r*sz,r*sz,k=3,a=.41)

def balloon(d,x,y,s,ghost=0,heat=0,cut=False):
    with d.group(x,y,s=s):
        alpha=1-.81*ghost
        for off in (-1,1):d.line('E9CD97',5,(off*58,216),(off*43,338),a=alpha)
        d.shape('D8BE88/A36839/814327',(-65,321),(65,321),(53,395),(-53,395),a=alpha)
        for j in range(6):d.rect('683827',-56+j*18,330,8,57,a=.47*alpha)
        d.rect(BRONZE,-73,313,146,17,a=alpha)
        d.rect('563620',-55,359,111,4,a=alpha)
        d.rect(CHROME,-37,261,74,20,a=alpha)
        if heat>.01:
            d.shape('FFCC54/FF9549/6EE6FF',(-15,261),(-61,219,6,201,1,148),(21,194,55,243,15,261),a=heat)
            d.oval('FFC755',0,222,110,107,a=.7*heat,k=3)
        for i,col in enumerate(('C3344C/EB7A36/9C2633','FFF9DA/FFD983/D59949','EB5347/F56947/B52D37','FFFCBA/FFC956/944728','B72745/D63A47/83204C')):
            z=1-i*.206
            d.shape(col,(-57*z,221),(-70*z,139,-228*z,68,-228*z,-35),(-232*z,-270,232*z,-270,228*z,-35),(228*z,68,70*z,139,57*z,221),a=alpha)
        d.oval(EGG,-70,-103,142,108,k=3,a=.42*alpha)
        if cut:
            d.shape('66324D/8A4234/382336',(-46,210),(-64,96,-202,45,-201,-44),(-211,-241,211,-241,201,-44),(202,45,64,96,46,210))
        d.oval(INK,0,216,59,19,a=alpha)
        arc(d,EGG,0,216,59,19,5,a=alpha)

def suitcase(d,x,y):
    with d.group(x,y):
        arc(d,BRONZE,0,-26,15,13,5)
        d.rect('BC74E2/694983/51316C',-47,-24,94,59)
        for i in (-1,1):d.rect(BRONZE,24*i,-24,8,59)

def scene(d,r,tag,k,u,D):
    for j in range(4 if k not in (4,5,7) else 0):cloud(d,113+209*j+32*sin(.33*u+j),677+84*sin(j*4),149)
    if k in (1,2,3,6,8):
        d.shape('4D9A89/174A57',(0,1022),(256,935,349,1053,453,1027),(619,994,860,955,1080,995),(1080,1273),(0,1273))
        d.shape('AACF82/487954/163D4A',(0,1094),(299,1019,647,1083,1080,1027),(1080,1255),(0,1255))
        d.rect('041122',0,1240,1080,64,a=.35)
        if k==2 and u<D*.48:
            t=r('Xì một cái',.14,1.45)
            with d.group(520,842,r=-t*1.1,s=1-.62*t):
                d.oval('FFAB65/E9403B/B62D39',0,-36,176,200)
                d.oval(EGG,-63,-128,79,71,k=3,a=.45)
                d.shape(RED,(-34,132),(34,132),(29,208),(-29,208))
                for j in range(5):arrow(d,0,197,j*79-158,242+51*t,GOLD,6,t)
            return
        t=r('để lại cái va li',.59,1.55) if k==8 else 0
        lift=r('Nhẹ đi',.75,2.1)*78 if k==8 else 0
        shade(d,520,1138,199+lift,40)
        hide=1-r('Đặt cái túi',.78,1.3) if k==6 else 0
        hot=r('làm nóng',.12,.87)*(.87+.1*sin(22*u)) if k==3 else .25
        balloon(d,524,787-lift,.88,hide,hot,k in (2,3))
        if k in (1,8):suitcase(d,545+232*t,1088+13*t-65*sin(t*pi))
        if k in (2,3):
            for j in range(48):
                th=j*2.39996
                rad=135*sqrt(j/48)
                x=524+rad*cos(th)+8*sin(6*u+j)
                y=766+rad*sin(th)+8*cos(6*u+j)
                if j<11 and k==3:
                    e=r('đi ra ngoài',.62,1.87,.06*j)
                    x=mix(x,524+29*sin(j),min(1,e*3))+123*(1 if j%2 else -1)*max(0,(e-.75)*4)
                    y=mix(y,1068,e)-65*max(0,(e-.83)*5)
                d.oval(GOLD,x,y,7)
        if k==1:
            q=r('ngước lên',.54)
            arc(d,GOLD,524,978,75,28,6,a=q)
            if q>.01:
                d.line(ICE,3,(585,980),(729,896),(798,890),a=q)
                d.oval('FFC673/C94537/7B213F',821,855,103,a=q)
                d.oval('34172A',821,855,72,a=q)
                arc(d,EGG,821,855,72,w=5,a=q)
        if k==6:
            h=r('nhỉnh hơn',.4)
            for x in (281,765):
                arrow(d,x,1087,x,934-101*h,TEAL,13)
                arrow(d,x,583,x,716,RED,10)
            tag('F',204,895,43,TEAL,h)
        return
    if k in (4,5):
        for i,x in enumerate((310,746)):
            c=AZURE if i==0 else GOLD
            d.rect('10364D',x-157,689,314,323)
            d.line(c,6,(x-157,689),(x+157,689),(x+157,1012),(x-157,1012),(x-157,689))
            d.line(ICE,4,(x-157,689),(x-110,639),(x+201,639),(x+201,953),(x+157,1012))
            d.line(ICE,4,(x+157,689),(x+201,639))
            for n in range(6-i):
                xx=x-96+(n%3)*96;yy=784+(n//3)*136
                for h in range(5):
                    a=u*.74+h*1.256+n
                    bead(d,xx+26*cos(a),yy+26*sin(a),13,c)
            tag(('360 K' if i else '300 K'),x,582,46,c)
            if k==5:tag('1 kg' if i else '1,2 kg',x,1088,49,c,r('một ký',.59))
        if k==5:tag('200 g',535,1151,44,GOLD,r('hai trăm gam',.87))
        return
    balloon(d,349,807,.78)
    q=r('trừ cái giỏ',.53,2.1)
    d.rect(CHROME,681,608,198,498)
    d.rect('218C9B/11505F',696,624,168,465)
    d.rect(BRONZE,696,1089-291*q,168,291*q)
    tag('400 kg',780,567,46,GOLD)
    tag('2.000 m³',349,592,48,ICE)
    tag('250 kg',779,966,38,EGG,q)
    tag('150 kg',779,711,38,EGG,q)

def draw(img,k,u,D):
    frame(img,k,u,D,scene,3)
