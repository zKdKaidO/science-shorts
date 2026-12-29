from .vat_dung import (sin,cos,pi,atan2,sqrt,ease,frame,arrow,arc,bead,shade,socket,lamp,therm,mix,bounce,INK,ICE,GOLD,TEAL,RED,AZURE,CHROME,BRONZE,EGG,W)

def room(d,height=3):
    p=lambda i,j,h:(550+86*i-86*j,877+31*(j+i)-109*h)
    d.shape('567E8B/2C4D62',p(0,0,height),p(0,5,height),p(0,5,0),p(0,0,0))
    d.shape('83A9A9/46647B',p(0,0,height),p(4,0,height),p(4,0,0),p(0,0,0))
    for j in range(5):
        for i in range(4):
            d.shape(('C08356/945B38','DE9F5D/9C5D38')[(i+j)%2],p(i,j,0),p(i+1,j,0),p(i+1,j+1,0),p(i,j+1,0))
    win=[p(0,.8,height-.43),p(0,2.5,height-.43),p(0,2.5,height-1.56),p(0,.8,height-1.56)]
    d.shape('7ACEDF/BBF2E3',*win)
    d.line(EGG,8,*win,win[0])
    d.line(EGG,6,p(0,1.65,height-.43),p(0,1.65,height-1.56))
    for j in (0,5):
        d.line(ICE,6,p(0,j,0),p(0,j,height))
    d.line(ICE,6,p(0,5,height),p(0,0,height),p(4,0,height),p(4,0,0))
    d.line('ECB066',9,p(0,5,0),p(4,5,0),p(4,0,0))
    return p

def cubes(d,p,count):
    for z in range(3):
        for j in range(5):
            for i in range(4):
                q=max(0.,min(1.,count-(20*z+4*j+i)))
                if not q:continue
                cap=[p(i,j,z+q),p(i+1,j,z+q),p(i+1,j+1,z+q),p(i,j+1,z+q)]
                d.shape(('21749C','287F94','57C9B6')[z],*cap,a=.55)
                d.line('BEF5EC',3.4,*cap,cap[0],a=.88)
                for ii,jj in ((i+1,j+1),(i+1,j),(i,j+1)):
                    d.line('9ADCCF',3,p(ii,jj,z),p(ii,jj,z+q),a=.85)
                if j==4 and i==3:
                    d.shape('3E88AA/236988',p(i+1,j+1,z),p(i+1,j+1,z+q),p(i,j+1,z+q),p(i,j+1,z),a=.56)
                if j==4 or i==3:
                    v=[p(i+1,j+1,z),p(i+1,j+1,z+q),p(i+1,j,z+q),p(i+1,j,z)] if i==3 else [p(i+1,j+1,z),p(i+1,j+1,z+q),p(i,j+1,z+q),p(i,j+1,z)]
                    d.shape('3E88AA/236988',*v,a=.56)

def stool(d,x,y):
    shade(d,x,y+48,136)
    with d.group(x,y):
        for s in (-1,1):
            d.line(BRONZE,14,(s*56,-62),(s*63,-171))
        d.rect(BRONZE,-74,-176,148,53)
        for s in (-1,1):
            d.line('8A4828/CC8641',18,(44*s,-60),(57*s,44))
        d.line('F4B66D',9,(-49,10),(49,10))
        d.oval('68411E',0,-51,81,29)
        d.oval(BRONZE,0,-63,80,28)

def scene(d,r,tag,k,u,D):
    if k in (1,2,3,7,8):
        if k==7 and u>D*.44:
            x=240+565*r('Bạn đi tới đâu',.55,6.7,-1)
            d.rect('D8B586/9B7154',123,625,797,486)
            for j in range(17):d.rect('624735',124+49*j,625,2,486,a=.27)
            for j in range(74):
                px=150+754*((j*.618-u*.045)%1);py=651+429*((j*.747)%1)
                delta=py-864
                py+=(-1 if delta<0 else 1)*max(0,136-abs(delta))*max(0,1-abs(px-x)/161)
                bead(d,px,py,8,TEAL)
            d.oval(INK,x+7,874,69,121,k=3)
            d.oval('3A83AF/24438A',x,864,48,110)
            d.oval('F0B078',x+10,864,53)
            d.oval('48382A/151D28',x-3,864,49)
            return
        cut=r('xóa đi',.42,1.1) if k==8 else 0
        p=room(d,3-cut)
        count={1:0,2:r('thùng là',.19,.85)+19*r('khung thôi',.44,6),3:20+40*r('ba lớp',.25,2.1),7:60,8:60-20*cut}[k]
        cubes(d,p,count)
        if k==1:
            off=r('ghế ra ngoài',.07,2)
            stool(d,534+379*off+257*r('Xong',.16,1.2),953+127*off)
            q=r('đứng trên',.26,.62)-r('bước hẳn',.54,.76)
            if q>.01:
                with d.group(474,884,s=q):
                    d.oval(INK,0,13,268,267,k=3)
                    d.rect(CHROME,-194,-213,388,430)
                    d.rect('355769',-180,-198,360,398)
                    d.rect(INK,-136,-180,272,83)
                    for sign in (-1,1):
                        xx=sign*79
                        d.oval('F0C096/BC7861',xx,53,52,110)
                        for j in range(5):
                            d.oval('FFD2A9',xx+sign*(j*20-39),-61+5*j,12-j,14-j)
                        d.rect('356A8C/172A41',xx-58,94,116,112)
                tag('65 kg',473,746,57,TEAL,q*r('Sáu mươi lăm',.39))
            if q<.5:
                t=r('không khí',.63)
                for j in range(44):
                    px,py=p(.3+3.4*bounce(.19*u+j*1.73),.3+4.4*bounce(.16*u+j*1.53),.33+2.24*bounce(.5*u+j*.634))
                    bead(d,px,py,9,TEAL,t)
        if k==2:
            tag('1 m³',250,608,50,GOLD,r('một mét',.32)*(1-r('Căn phòng',.60)))
            tag('4 m',260,1126,44,EGG,r('bốn mét',.64))
            tag('5 m',764,1110,44,EGG,r('năm mét',.69))
        if k==3:
            tag('60 m³',229,619,55,GOLD,r('Sáu mươi cái',.35))
            focus=r('mỗi ô',.4,.89)
            for idx in (0,1):
                pts=[p(3,4,2+idx),p(4,4,2+idx),p(4,5,2+idx),p(3,5,2+idx)]
                d.line(GOLD,7,*pts,pts[0],a=focus)
                if not idx:
                    for i,j in ((3,4),(4,4),(4,5),(3,5)):
                        d.line(GOLD,6,p(i,j,2),p(i,j,3),a=focus)
            lamp(d,*p(3.5,4.5,2.5),18,GOLD,focus*(.65+.33*cos(u*2)))
        if k==7:tag('≈ 70 kg',207,608,55,GOLD,r('bảy mươi ký',.08))
        if k==8:
            tag('≈ 46 kg',392,611,53,GOLD,r('bốn mươi sáu',.64))
            stool(d,1250-531*r('cái ghế',.81),1065)
        return
    if k==5 and u<D*.42:
        shade(d,523,1053,396)
        for j in range(3):
            for i in range(4):
                x=295+156*i;y=662+144*j
                d.oval(BRONZE,x,y+62,84,48)
                d.oval('FFFCDA/F3D1A5/967456',x,y,55,69)
                d.oval(EGG,x-16,y-35,22,26,k=3)
        tag('12',530,1135,52,GOLD)
        return
    many=r('càng nhốt',.52,3) if k==4 else 1
    d.rect('103E5C/316B82/103F5E',309,653,431,428)
    d.shape('459EAE/1D5C7D',(309,653),(387,598),(817,598),(740,653))
    d.shape('1B5878/104261',(740,653),(817,598),(817,1024),(740,1081))
    for j in range(round(20+many*20)):
        x=319+409*bounce(j*.816+u*.83);y=667+388*bounce(.321*j+u*.73)
        if k==6:
            t=r('Bốn mươi nhóm',.37,2.1)
            x=mix(x,351+(j%8)*49,t);y=mix(y,701+int(j//8)*69,t)
        bead(d,x,y,11,GOLD if j%4==0 else TEAL)
        if x>718 and k==4:lamp(d,738,y,11,TEAL)
    d.line(ICE,6,(309,653),(740,653),(740,1081),(309,1081),(309,653),(387,598),(817,598),(817,1024),(740,1081))
    d.line(ICE,5,(740,653),(817,598))
    if k==4:tag('1 m³',532,1139,53)
    if k==5:
        tag('100 kPa',200,762,39);tag('300 K',203,921,39);tag('1 m³',574,624,35,EGG);tag('40 mol',525,1137,47,GOLD,r('bốn mươi mol',.91,.42,-.36))
    if k==6:
        tag('29 g',207,763,45,GOLD)
        tag('40 × 29 g = 1,16 kg',538,1142,47,GOLD,r('một ký',.76,.48,-.87))

def draw(img,k,u,D):
    frame(img,k,u,D,scene,0)
