"""Camera obscura. Vertical intercepts use the same signed magnification as the screen."""
from math import sin, cos, pi
from core.minh_hoa import sm,mix,W,C,A
from core.visual import vector_layer
THEME=('FED584','10162A')
INK='FFE4A3'
ACCENTS={1:['một cái lá'],2:['tối thui'],3:['điểm xanh'],4:['một chấm'],5:['cắt nhau'],6:['tối đi'],8:['lộn ngược']}
WOOD='FACA84/B06C43/614056'
GLASS='B3E3F7/E9F6D2'
LIME='85F679'
RUBY='FF6861'
X,Y,H=206,1002,543
def room(d):
    with vector_layer(d.img) as v:
        v.rect('080F24/223554/10243B',0,0,1080,1920)
        v.rect('96654D/483144/101730',0,1377,1080,560)
        for j in range(7):
            v.line('FED298',3,(138*j-24,1377),(138*j+267,1618),a=.10)
    d.glow(103,1043,494,651,'6DBCDA',.28)
    for i in range(32):
        d.dot(20+(i*423+12*d.t)%1050,612+(i*67.7+4*d.t)%602,1+i%3,'FFE49C',.28)
def hand(v,x,y,theta,scale):
    with v.group(x,y,theta,s=scale):
        for j,h in enumerate((63,92,107,90)):
            x0=23*j-36
            v.line('F8BC87',21,(x0,-9),(x0+5*(j-1),-h))
        v.line('D68B67',28,(-31,22),(-79,-19))
        v.oval('FFCE94/E69C70',0,12,51,60)
        v.rect('E8B676',-29,48,58,77)
        v.rect('48557A/282D55',-39,83,78,66)
        v.rect('6F90BA',-39,83,78,12)
def plant(v,raise_by=0,wave=0,t=0):
    # Both the window and the projected window use this geometry.
    v.rect(GLASS,-133,-236,266,443)
    v.oval('B4EFC6/69AE9B',-69,61,52,120,a=.67)
    v.oval('9ECBBA/6AA3A8',68,87,47,90,a=.84)
    v.rect('FFFAE0',-131,-108,262,13)
    v.rect('FFF8D9',-92,-236,13,423)
    v.rect('FFF8D9',92,-236,13,423)
    v.rect('FFF9EA/DFB680',-143,179,286,36)
    v.line('276354',10,(0,99),(-21,44,8,-118,0,-150-raise_by))
    for i in range(4):
        h=(-1)**(i+1)
        y=56-i*41
        v.line('2D795A',5,(-3,y),(h*52,y-24))
        with v.group(h*42,y-17,-h*.33):
            v.shape('84BF5E/217254',(0,0),(31*h,-34,59*h,-35,73*h,0),(38*h,38,20*h,25,0,0))
            v.line('A5E984',2,(0,0),(63*h,0))
    with v.group(0,-109-raise_by,.03*sin(t)):
        v.shape('87DD6B/0A824D',(0,18),(-67,-33,-24,-67,0,-95),(31,-63,56,-14,0,18))
        v.line('C6EE8D',4,(0,12),(0,-74))
    v.shape('FD7B49/D63037/961C3B',(-76,83),(76,83),(57,176),(-55,176),k=1)
    v.oval('A72331',0,88,83,13)
    v.oval('4B3030',0,80,66,9)
    v.rect('FF985F/C33739',-80,88,160,20)
    v.line('FFBD7F',6,(-53,114),(-41,164),a=.6)
    if wave>.003:hand(v,76,-15,-.23+.33*sin(t*5),.59*wave)
def pane(d,x,y,s,raise_by=0,wave=0,reverse=False):
    with vector_layer(d.img) as v:
        with v.group(x,y,pi if reverse else 0,s=s):
            v.rect('FFE3B7/AB774A',-148,-250,296,480)
            plant(v,raise_by,wave,d.t)
def paper(d,x,y,w,h,shade=0):
    with vector_layer(d.img) as v:
        with v.group(x,y):
            v.rect('F7F3D4/E7DBBD',-w/2,-h/2,w,h)
            v.rect('182541',-w/2,-h/2,w,h,a=shade)
            v.shape('F7E1AB',(.5*w,-.5*h),(.5*w-35,-.5*h),(.5*w,-.5*h+35))
def rails(d,screen,nest=0,op=0,cut=0):
    t=d.t
    with vector_layer(d.img) as v:
        v.rect('301E2D/0A1724',H,Y-311,screen-H,622)
        v.rect('FCBB68/9B513A',H,Y-311,screen-H,622,a=1-cut)
        for h in (-1,1):
            yo=Y+h*314
            if h==-1:yo-=122*op
            v.rect(WOOD,H-18,yo-16,screen-H+35,32)
            v.rect('FBCB89',H-18,yo-16,screen-H+35,5)
            for i in range(12):v.line('72402D',2,(H-4+13*i,yo-9),(H+13*i,yo+12),a=.45)
            if nest:
                v.rect('FFE0A2/B97741',screen-179,yo-24,193,48,a=nest)
                v.rect('FCEAC3',screen-172,yo-24,9,48,a=nest)
        if not cut:
            for h in (-1,1):
                v.rect('FFF0C0',H+33,Y+h*263,screen-H-88,23,a=.47)
            v.line('BE8756',3,(H+9,Y-217),(screen-30,Y-217))
def inlet(d,wid,foil=0,cut=1):
    t=d.t
    with vector_layer(d.img) as v:
        for h in (-1,1):
            v.rect(WOOD,H-27,Y+(wid if h>0 else -312),54,312-wid)
        if foil:
            for h in (-1,1):
                v.rect('F4FCFF/96B6C6/DAE4EB',H-31,Y+(wid if h>0 else -142),62,142-wid,a=foil,k=1)
                for i in range(3):
                    v.line('8AA2B1',2,(H-31,Y+h*(111+i*12)),(H+31,Y+h*(104+i*12)),a=foil)
    if 0<wid<17:
        d.dot(H,Y,17,'EAF6F0',1,4)
def ray(d,screen,start,wid,color,f=1,weight=1):
    # Project source through both edges and centre. No refraction on either side.
    m=(screen-H)/(H-X)
    target=Y-m*start
    rad=(1+m)*wid
    v=sm(f,0,.56)
    u=sm(f,.52,1)
    if f<=0:return
    pts=[(X,Y+start),(mix(X,H,v),mix(Y+start,Y-wid,v)),(mix(X,H,v),mix(Y+start,Y+wid,v))]
    if wid>10:d.poly(pts,color,.14*weight)
    if u>0 and wid>10:
        d.poly([(H,Y-wid),(mix(H,screen,u),mix(Y-wid,target-rad,u)),(mix(H,screen,u),mix(Y+wid,target+rad,u)),(H,Y+wid)],color,.24*weight)
    for j in (-1,0,1):
        ys=Y+j*wid
        ye=target+j*rad
        d.l(X,Y+start,mix(X,H,v),mix(Y+start,ys,v),color,5 if j==0 else 3,weight)
        if u>0:d.l(H,ys,mix(H,screen,u),mix(ys,ye,u),color,5 if j==0 else 3,weight)
    d.dot(X,Y+start,15,color,weight)
    d.dot(X,Y+start,21,'163748',weight,4)
    if f>.96:d.dot(screen,target,16,color,weight)
    for j in range(3):
        z=(d.t*.55+j/3)%1
        if z<(H-X)/(screen-X)*v+u*(screen-H)/(screen-X):
            d.dot(mix(X,screen,z),mix(Y+start,target,z),8,W,weight)
def card(d,xx,yy,s=1,off=0):
    with vector_layer(d.img) as v:
        with v.group(xx,yy,s=s):
            v.rect('E5F3F7/718B9F/BAD4DA',-91,-123,182,246,k=1)
            for i in range(7):v.line('E9F6FF',3,(-90,-87+i*32),(87,-114+i*32),a=.42)
            v.oval('061521',0,-4,13+off,13+off)
            v.oval('18293E',0,-4,9+off,9+off)
            v.rect('F5DA94',-95,-117,190,22)
            v.rect('F5DA94',-95,95,190,22)

def scene(d,screen,width,sharp=0,cloth=0,nest=0,lit=1,cut=1,foil=0,lift=0,wave=0,lid=0,rg=0,rr=0,dark=.16,sheet=1,green_size=0):
    t=d.t
    m=(screen-H)/(H-X)
    pane(d,X,Y,1,lift,wave)
    if cloth>.001:
        with vector_layer(d.img) as v:
            v.shape('182341/070914/121832',(643,1465),(654,823,556,560,759,560),(977,553,1067,565,1080,839),(1080,1508),a=cloth)
            for i in range(3):v.line('48607D',6,(719+i*83,563),(929+i*62,595,1011+i*23,809),a=cloth*.64)
    rails(d,screen,nest,lid,cut)
    if sheet<.998:
        paper(d,screen+50*(1-sheet),Y+410*(1-sheet),231,527,sm(sheet,.81,.995)*.93)
    else:
        with vector_layer(d.img) as v:
            v.rect('D9A261/976645',screen-138,Y-293,276,581)
            v.rect('4C3540/8C5629',screen-131,Y-285,262,566)
        paper(d,screen,Y,247,553,.13+.81*(1-lit))
        if lit>.001:
            # Two projected spots are wide when the opening subtends a large angle.
            if sharp<.99:
                for yy,col in ((-150,LIME),(145,'F55641')):
                    y=Y-yy*m
                    d.glow(screen,y,115,165,col,(1-sharp)*lit)
                    for j in range(9):
                        d.dot(screen+28*cos(1.62*j),y+59*sin(j*1.8),86,col,(1-sharp)*lit*.1)
            if sharp>.002:
                pane(d,screen,Y,m,lift,wave,True)
                d.rect(screen,Y,244,551,'162338',dark+(.89-dark)*(1-sharp))
            if cloth<1:d.rect(screen,Y,245,551,'FFF4D4',.13*(1-cloth))
    if rg>0:ray(d,screen,-152-lift,width,LIME,rg,.87)
    if rr>0:ray(d,screen,145,width,RUBY,rr,.91)
    if green_size>0:
        d.dot(screen,Y+(152+lift)*m,green_size,LIME,.66)
    inlet(d,width,foil)
    if 0<width<13:
        d.dot(H,Y,8,'FFF1AE')
    for i in (-1,1):
        d.l(X-109,Y+246,X+114,Y+246,'9E6845',8)
        d.l(X+107*i,Y+245,X+111*i,Y+372,'B48A6B',11)

def draw(d):
    k,t,u=d.k,d.t,d.u
    room(d)
    if k==1:
        q=sm(t,10.61,12.43)
        a=sm(t,.31,5.62)
        pane(d,298-92*q,993,1.34-.34*q)
        x=856-175*sm(t,5.54,7.51)+85*q
        y=1250-232*a
        if q>.001:
            with vector_layer(d.img) as v:
                v.rect(WOOD,453,773,435,484,a=q)
                v.shape('F7D38C/AC764E',(453,773),(889,773),(956,702),(520,702),a=q)
        paper(d,x,y,267,461,.19*(1-sm(t,6.24,7.76)))
        with vector_layer(d.img) as v:
            with v.group(x+106,y+194,.17):
                v.rect('E9A869',-29,-21,64,115)
                v.oval('FFCA8F/D0885C',0,0,46,52)
                v.line('FFCA8A',37,(-12,0),(-45,-90))
                v.rect('255272/1D354B',-43,51,99,142)
        if q:card(d,498,1054,.79*q)
    elif k==2:
        q=sm(t,10.64,12.12)
        scene(d,762,102*q,lit=sm(q,.23,1),sheet=sm(t,.82,3.06),cut=sm(t,5.26,7.33))
        if 3.11<t<7.24:
            for side in (-1,1):d.rect(619,Y+side*302,129*sm(t,3.21,4.67),37,'FBE4AB',.9)
        d.tag('Màn giấy',764,1404,40,W,sm(t,1.73,3.15)*(1-sm(t,10.04,11.03)),bg='17253C')
        d.tag('Cửa rộng',522,1409,40,A,q,bg='17253C')
    elif k==3:
        g=sm(t,.63,7.34)
        r=sm(t,8.95,11.81)
        scene(d,762,102,rg=g,rr=r)
        d.dot(X,Y-152,20,LIME,sm(t,.1,.48),4)
        overlap=sm(t,12.12,13.61)
        if overlap:
            d.dot(762,Y,58+5*sin(t*4),'FFE891',.71*overlap,6)
            d.l(728,Y,796,Y,W,3,.64*overlap)
        d.tag('Hai vùng chồng lên nhau',590,1414,39,W,sm(t,12.21,13.71),bg='17253C')
    elif k==4:
        q=sm(t,2.06,4.16)
        sharp=sm(t,11.44,15.11)
        spot=96*(1-sm(t,9.28,12.35))*(1-sharp)
        scene(d,762,mix(102,6,q),sharp,foil=q,rg=sm(t,5,9.1)*(1-sm(t,13.56,14.81)),green_size=spot*sm(t,7.11,8.99))
        if t<4.36:
            card(d,532,1302-296*q,.92*(1-sm(t,3.32,4.33)))
        if 4.25<t<10.54:
            card(d,539,1343,.72*sm(t,4.25,4.79)*(1-sm(t,9.42,10.54)))
            d.l(543,1033,539,1243,'94D7E1',3)
    elif k==5:
        g=sm(t,3.52,11.51)
        r=sm(t,12.22,15.88)
        scene(d,762,6,1,foil=1,rg=g,rr=r)
        d.dot(X,Y-152,24,LIME,sm(t,2.43,3.22),5)
        d.dot(X,Y+145,21,RUBY,sm(t,11.97,12.54),5)
        if t<4.47:
            d.arrow(365,668,224,827,A,7,sm(t,2.34,3.23)*(1-sm(t,3.54,4.45)))
        d.dot(H,Y,51+7*sin(t*5),W,sm(t,15.4,16.5),5)
    elif k==6:
        f=sm(t,4.27,10.63)
        x=mix(762,850,f)
        scene(d,x,6,1,foil=1,nest=sm(t,2,3.9),rg=1,rr=1,dark=.14+.37*f)
        d.l(H,1381,x,1381,'FBE1AD',5)
        for xx in (H,x):d.l(xx,1361,xx,1401,'FBE1AD',5)
        d.tag('Ảnh lớn hơn' if t<12 else 'Ảnh tối hơn',681,1453,41,W,sm(t,6.3,7.61),bg='17253C')
    elif k==7:
        q=sm(t,.45,1.74)*(1-sm(t,4.88,6.45))
        c=sm(t,6.5,9.63)
        l=sm(t,12.45,14.64)
        scene(d,850,6+93*q,1-q,cloth=c,foil=1-q,nest=1,dark=.39-.27*c,lift=l*26)
        if t<6.72:
            card(d,539,1353,.68*(1-sm(t,5.86,6.72)),q*39)
        d.arrow(317,864,317,751,LIME,9,sm(t,11.78,13.42))
    else:
        lo=26+10*sin(t*3)
        w=sm(t,2.12,2.79)*(1-sm(t,7.3,8.82))
        a=sm(t,9.05,10.75)*(1-sm(t,13.33,14.98))
        scene(d,850,6,1,cloth=1-a,foil=1,nest=1,dark=.1+.58*a,lift=lo,wave=w,lid=a,rg=sm(t,9.33,10.77)*(1-sm(t,13.61,15.06)),rr=sm(t,9.33,10.77)*(1-sm(t,13.61,15.06)))
        q=1-sm(t,2.22,3.42)
        d.arrow(317,864,317,751,LIME,9,q)
        d.arrow(761,1071,761,1178,LIME,9,q)
        d.tag('Chỉ có một lỗ nhỏ',529,1433,39,W,sm(t,12.53,14.22),bg='17253C')
