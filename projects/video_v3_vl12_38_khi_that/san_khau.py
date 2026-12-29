from .vat_dung import (sin,cos,pi,atan2,sqrt,ease,frame,arrow,arc,bead,shade,socket,lamp,therm,mix,bounce,INK,ICE,GOLD,TEAL,RED,AZURE,CHROME,BRONZE,EGG,W)

def face(d,tag,x,y,rad,red,black,mark=None,tol=0,glow=.0):
    s=rad/267.
    with d.group(x,y,s=s):
        d.oval(INK,3,10,272)
        d.oval('BFD0C5/E6F5F1/33485A',0,0,268)
        d.oval('AA8446/4C4642/FFE792',0,1,249)
        d.oval('FBF8DD/ECF2DA/BACCCD',0,0,239)
        for j in range(4):
            a=pi/4+.5*pi*j
            socket(d,257*cos(a),257*sin(a),6)
        if tol>.01:arc(d,'40B080',0,0,213,w=36,start=-pi*.5-.197*tol,span=.394*tol)
        for j in range(-10,11):
            length=35 if not j%5 else 23
            with d.group(r=-pi/2+.197*j):
                d.rect(INK,228-length,-2,length,4)
        if mark is not None:
            d.rect('C53D23',-5,-235,10,64,a=mark)
            tag('100',x,y-131*s,round(43*s),'A92313',mark)
            tag('90',x-148*s,y+93*s,round(35*s),INK)
            tag('110',x+148*s,y+93*s,round(35*s),INK)
        for v,col,h in [(red,'CE4025',14),(black,'101521',8)]:
            if v is None:continue
            with d.group(r=-pi/2+.197*(v-100)):
                d.shape(col,(-41,-h),(213,-3),(222,0),(213,3),(-41,h))
        d.oval(CHROME,0,0,31)
        socket(d,0,0,17)
        if glow>0:arc(d,W,0,0,246,w=7,start=-2.63+glow,span=.46,a=.42)

def box(d,x,y,u,q,real):
    H=430-140*q
    frame=CHROME if real else '57B3BF'
    d.rect('12304E/28718E',x-164,y-437,328,443,a=1 if real else .3)
    for dx in (-169,158):d.rect(frame,x+dx,y-456,11,470)
    d.rect(frame,x-178,y,356,19)
    d.rect(CHROME,x-25,y-522,50,522-H)
    d.rect(BRONZE if real else '8BC9CE',x-160,y-H,320,38)
    for j in range(18):
        xx=x-141+282*bounce(j*1.12+u*.52)
        yy=y-22-(H-96)*bounce(.62*u+j*.64)
        bead(d,xx,yy,14 if real else 6,GOLD if real else TEAL)

def scene(d,r,tag,k,u,D):
    if k in (1,2,8):
        shade(d,533,1179,248)
        d.rect('AD7535/FFE9B9/B17C30',480,1047,96,124,k=1)
        for j in range(5):d.rect(BRONZE,466,1080+16*j,125,10)
        d.rect(CHROME,312,1144,440,35)
        q=r('chín mươi bảy',.73,1.9,-1.33) if k==1 else 1.
        tol=2*r('hai phần trăm',.54) if k==2 else 2+3*r('năm phần trăm',.61,1.35,-.61) if k==8 else 0
        mark=r('vạch đỏ',.11) if k==1 else 1.
        p=r('thay cái đồng hồ',.07,1.84,-.35) if k==2 else 1.
        size=267-41*sin(pi*p)
        y=823-48*sin(pi*p)
        face(d,tag,530,y,size,None,(90+7*q),mark,tol,1+sin(u*.34))
        tag('97',530,y+108,54,INK,q)
        if tol>=1:
            tag('±'+str(round(tol))+'%',530,y+171,38,'084E40')
            a=min(1,tol-1)
            for j in (-1,1):
                theta=j*.197*tol
                tag(str(round(100+j*tol)),530+354*sin(theta),max(565,y-298*cos(theta)),38,TEAL,a)
        return
    if k==3:
        q=r('đẩy pít tông',.88,2.32,-.4)
        for j,x in enumerate((311,739)):
            shade(d,x,1152,223)
            box(d,x,1118,u,q,j)
            for h in (-1,1):socket(d,x+140*h,1127,8)
            arrow(d,x+68,596,x+68,684+75*q,GOLD,7,q)
        return
    if k==4:
        q=r('thu nhỏ',.14,.65*D)
        p=92+13*q
        a=r('kim màu đỏ',.37)
        show=r('chia cho',.74)
        face(d,tag,530,823,266,p if a>.07 else None,p,glow=.8+sin(u*.31))
        tag('1',530,942,62,INK,show)
        if show>.01:tag('p đo / p tính',530,1154,54,TEAL,show)
        return
    if k==5:
        start=r('hạt sắp đập',.09,.47*D)
        p=r('cú đập',.74,1.7,-.51)
        dx=235+225*start+78*min(p,.50)-97*max(0,p-.50)
        a=r('níu nó lại',.4)
        d.rect('15364B/19627B',108,607,433,488)
        d.rect(CHROME,538,595,34,513)
        for j in range(8):
            x=155+52*(j%4)+18*cos(j+u*.93)
            y=684+(j//4)*327+22*sin(u+j*3)
            bead(d,x,y,30,AZURE)
            d.line(TEAL,3,(dx,850),(x,y),a=a*.27)
        bead(d,dx,850,39,GOLD)
        arrow(d,dx-47,850,dx-192,850,TEAL,10,a)
        arrow(d,dx,777,dx+143-110*a,777,GOLD,7,1-p)
        lamp(d,538,850,17,RED,max(0,1-4*abs(p-.50)))
        v=r('tụt lại',.89,1.64,-.65)
        face(d,tag,776,843,170,98+4*v,98+1*v)
        tag('< 1',777,1084,51,TEAL,v)
        return
    if k==6:
        q=r('thu nhỏ',.09,.62*D)
        reveal=r('viên bi',.23)
        a=r('đẩy nhau',.65)
        x=218+67*q
        X=470-66*q
        d.rect('164662/234761',x-75,599,X-x+150,546)
        for side in (x-90,X+61):d.rect(CHROME,side,591,27,558)
        for j in range(4):
            y=681+j*121
            for xx in (x,X):
                bead(d,xx,y,58,AZURE if xx>x else GOLD,reveal)
                d.oval(ICE,xx,y,8)
                arc(d,EGG,xx,y,59,w=4,a=reveal)
        for y in [801,923]:
            arrow(d,x+54,y,x-32,y,RED,9,a)
            arrow(d,X-54,y,X+32,y,RED,9,a)
        t=r('vượt lên',.9,1.56,-1.02)
        face(d,tag,764,834,180,102+2*t,99+8*t)
        tag('> 1',770,1093,58,TEAL,t)
        return
    q=r('vừa khít nhau',.16,1.4,-.63)
    face(d,tag,530,781,222,104-q,107-4*q,glow=.7+.66*sin(.4*u))
    tag('Z = 1',530,894,40,INK,q)
    for j,x in enumerate((322,534,743)):bead(d,x,1098,58,AZURE if not j else GOLD)
    b=r('Một bên',.53)
    arrow(d,514,1098,394,1098,TEAL,9,b)
    arrow(d,552,1098,674,1098,RED,9,r('cao lên',.68))

def draw(img,k,u,D):
    frame(img,k,u,D,scene,2)
