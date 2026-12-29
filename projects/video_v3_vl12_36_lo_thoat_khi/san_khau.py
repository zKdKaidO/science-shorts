from .vat_dung import (sin,cos,pi,atan2,sqrt,ease,frame,arrow,arc,bead,shade,socket,lamp,therm,mix,bounce,INK,ICE,GOLD,TEAL,RED,AZURE,CHROME,BRONZE,EGG,W)

LILAC='C697FF'

def box(d,x,col,open):
    shade(d,x,1070,204)
    d.rect('264960/10223E/345775',x-161,769,322,272,k=1)
    for dx in (-162,152):
        d.rect(CHROME,x+dx,769,10,272)
    for dx in (-1,1):
        d.rect(CHROME,x-161 if dx==-1 else x+13,756,148,19)
    d.rect(BRONZE,x-26+38*open,747,52,12)
    d.rect(CHROME,x-166,1035,332,19)
    d.rect(col,x-139,1024,278,8)
    for dx in (-126,126):socket(d,x+dx,761,8)

def flow(d,x,c,u,speed):
    for j in range(23):
        a=.42+sin(j)*.12
        t=u*speed*a+j*129.23
        xx=x-134+268*bounce(t)
        yy=791+218*bounce((t+j*.17)*.771)
        if abs(xx-x)<26 and yy<840:continue
        if j<9:
            d.line(c,4,(x-134+268*bounce(t-.035*speed),791+218*bounce((t-.035*speed+j*.17)*.771)),(xx,yy),a=.53)
        bead(d,xx,yy,11,c)

def finger(d,x,y,dir,col,a):
    if a<.03:return
    with d.group(x,y,s=dir*a,sy=a):
        d.rect(col,-111,-18,109,36)
        d.oval(col,0,0,18)
        d.oval(EGG,-8,-5,13,5,a=.6)
        d.rect(col,-109,0,64,70)
        for j in range(3):
            d.oval(col,-42-6*j,14+20*j,13)
            d.line(INK,2,(-70,4+21*j),(-42-6*j,4+21*j),a=.7)
        d.rect(CHROME,-130,-21,29,97)

def scene(d,r,tag,k,u,D):
    if k in (1,2,4,5,8):
        if k==1:open=r('thoát ra ngoài',.42,.42)-r('thoát ra ngoài',.42,.30,4.05)
        elif k==2:open=r('Mình mở',.17,.27)-r('Đóng lại',.31,.28)
        elif k==8:open=r('hai bình',.23,.31)-r('bên phải',.44,.31)
        else:open=1.
        t=(r('Mình mở',.17,2.2) if k==2 else r('hai bình',.23,2.6) if k==8 else r('thoát ra ngoài',.42,4.2))
        for n,(x,col) in enumerate([(290,GOLD),(771,LILAC)]):
            speed=(1.0 if n else 1+2.16*r('nhanh hơn',.84) if k==4 else 3.16)
            box(d,x,col,open)
            flow(d,x,col,u,speed)
            for j in range(3):
                time=(u*speed*1.11+1.07*j)%3
                if time>1:continue
                y=849-time*177
                bead(d,x,y,8.5,col,open)
                lamp(d,x,760,10,col,open*max(0,1-abs(760-y)/26))
            if k in (1,2,8):
                d.rect(CHROME,x-157,556,314,104)
                d.rect(INK,x-144,567,288,82)
                tag('Ar' if n else 'He',x-86,609,41,col)
                tag(round(t*((1 if n else 3) if k==1 else (100 if n else 316))),x+56,607,51,TEAL)
                d.rect('ABCDDE/355162',x-177,1055,354,105)
                d.rect(INK,x-156,1067,312,80)
                tag('Δm  ·  g' if t<.89 or k==1 else ('Δm  × 3,2' if n else 'Δm  × 1'),x,1105,42,ICE)
            elif k==4:
                tag('Ar' if n else 'He',x,1118,51,col)
                tag('p, T',x,604,47,EGG)
                a=r('hai bên hòa',.58)
                d.line(TEAL,5,(x-155,790),(x+155,790),(x+155,1021),(x-155,1021),(x-155,790),a=a)
                if not n:tag('=',531,599,55,TEAL,a)
            else:
                if not n:
                    for j in range(10):bead(d,x-110+55*(j%5),592+(j//5)*60,24,GOLD)
                    tag('≈',530,623,70,ICE)
                else:bead(d,x,624,59,LILAC)
                tag('Ar' if n else 'He',x,1115,44,col)
                if not n:tag('√10 ≈ 3,16',530,1117,42,TEAL,r('căn bậc hai',.81))
        if k in (2,8):
            a=r('bên trái',.46) if k==2 else r('Còn mình chỉ',.56)
            b=r('bên phải',.59) if k==2 else r('bên phải',.44)
            finger(d,470,592,-1,GOLD if k==2 else TEAL,a)
            finger(d,589,1094,1,TEAL if k==2 else GOLD,b)
        return
    if k==3:
        d.rect('286784/0B2F52',115,609,579,442)
        for y,h in [(590,196),(817,252)]:
            d.rect(CHROME,691,y,15,h)
            socket(d,698,y+h*.5,9)
        for yy in (787,816):d.line(TEAL,4,(691,yy),(724,yy))
        nodes=[(158,922),(262,688),(383,925),(510,681),(565,802),(889,802)]
        progress=5*r('bay một đoạn',.29,8.2,-.51)
        for j,(A,B) in enumerate(zip(nodes,nodes[1:])):
            q=max(0,min(1,progress-j))
            if j<4:
                bead(d,B[0]-6,B[1]+(21 if j%2 else -21),12,LILAC,.93)
            if not q:continue
            xx=mix(A[0],B[0],q);yy=mix(A[1],B[1],q)
            d.line(GOLD,5,A,(xx,yy))
            if q<1 or j==4:bead(d,xx,yy,10)
            if j<4:lamp(d,*B,12,TEAL,max(0,1-3*abs(progress-1-j)))
        a=r('chiều dài trung bình',.72)
        for x,end in ((335,221),(758,30)):
            d.line(ICE,6,(x-end/2,1123),(x+end/2,1123),a=a)
            for dx in (-end/2,end/2):d.rect(ICE,x+dx-3,1104,6,38,a=a)
        tag('>',557,1121,64,GOLD,a)
        return
    q=r('Một trăm viên tím',.27,2.14,-.38) if k==7 else 0
    tilt=r('Đặt lên cân',.45,1.55) if k==7 else 0
    tilt+=sin(6*u)*tilt*(1-tilt)*.20
    d.shape(CHROME,(428,1156),(531,972),(629,1156))
    d.rect(BRONZE,407,1131,246,42)
    d.line(BRONZE,28,(316,1010-68*tilt),(744,1010+68*tilt))
    socket(d,531,1010,22)
    for n,x in enumerate((316,744)):
        y=1010+68*tilt*(2*n-1)
        d.rect(CHROME,x-178,y-34,356,36)
        d.rect('523B41/132340',x-161,y-382,322,351)
        d.rect(BRONZE,x-161,y-37,322,8)
        reveal=1 if k==7 else r('lọt ra một trăm' if n else 'bên helium',.13 if n else .21,1.44)
        total=100 if n else 316
        if n and k==7:
            for j in range(100):
                t=ease(q,.008*j,.008*j+.2)
                if t<.5:
                    bead(d,x-136+30*(j%10),y-56-34*(j//10),13,LILAC)
                else:
                    for h in range(10):
                        xx=x-148+7.58*(j%10*4+h%4)
                        yy=y-51-33*(j//10)-10.6*(h//4)
                        d.oval(GOLD,xx,yy,3.35,a=.9+.1*sin(u+j*.12))
        else:
            jump=0 if not n else r('viên tím',.83,1)
            for j in range(round(reveal*total)):
                xx=x-136+30*(j%10) if n else x-142+15*(j%20)
                yy=y-56-34*(j//10) if n else y-52-21*(j//20)
                if j==99 and n:
                    bead(d,xx,yy-114*jump,13+19*jump+2.4*sin(u*4)*jump,LILAC)
                elif n:bead(d,xx,yy,13,LILAC)
                else:d.oval(GOLD,xx,yy,6.4)
        tag(str(round(total*reveal)) if not n or q<.01 else ('1 000' if q>.99 else '×10'),x,y-427,51,GOLD if not n or q>.99 else LILAC)
    if k==7:tag('Δm',533,1100,40,INK)

def draw(img,k,u,D):
    frame(img,k,u,D,scene,2)
