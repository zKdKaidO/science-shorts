from .vat_dung import (sin,cos,pi,atan2,sqrt,ease,frame,arrow,arc,bead,shade,socket,lamp,therm,mix,bounce,INK,ICE,GOLD,TEAL,RED,AZURE,CHROME,BRONZE,EGG,W)

def tyre(d,x,y,t,hot=0,show=1):
    with d.group(x,y):
        shade(d,0,234,343,39)
        d.rect('53616C/2E3B49/202D3D',-413,219,826,31)
        d.oval('0E131D',0,0,240,219)
        arc(d,'273341',0,0,214,194,35)
        arc(d,'435569',0,0,226,205,4)
        d.oval('1D2933/485C72/1A2332',0,0,197,184)
        d.oval('EB6249',0,0,230,k=3,a=hot)
        d.oval(CHROME,0,0,150)
        d.oval(INK,0,0,127)
        for i in range(30):
            a=i*pi/15+t
            with d.group(229*cos(a),211*sin(a),r=a):
                d.rect('0A1420',-6,-10,14,19)
            if i%5==0:
                with d.group(r=a):
                    d.shape(CHROME,(0,-18),(124,-36),(150,2),(127,21),(0,13))
                    d.oval('C87642',93,4,58,38,k=3,a=hot)
        d.oval(CHROME,0,0,48)
        socket(d,0,0,23)
        fall=max(0,sin(t))**12
        arc(d,EGG,170*cos(t),(170-5*fall)*sin(t),19+13*fall,19-9*fall,6,a=show)
        if hot>.02:
            arc(d,'FC9254',0,0,186,166,12,a=hot*.84)
            for i in range(5):
                xx=i*67-132
                q=(t*.23+i*.1)%1
                d.line('FFC876',5,(xx,-200-q*50),(xx-18,-243-q*36,xx+22,-250-q*39,xx,-274-q*36),a=hot*(1-q))

def dash(d,tag,val,cover=0):
    shade(d,531,1130,455)
    d.shape('465A6F/223045/08121D',(125,1092),(126,655),(168,610),(896,610),(953,666),(949,1092))
    d.rect(INK,155,664,766,367)
    d.oval(CHROME,537,1071,13)
    d.rect('478895/30768B/174559',440,668,193,365)
    d.rect('92CED4/6396A4/2F505E',462,734,148,227)
    d.shape(INK,(460,777),(473,707),(599,707),(612,777))
    d.shape(INK,(461,917),(612,917),(598,986),(474,986))
    d.rect(CHROME,464,799,150,101)
    for side in (-1,1):
        for row in (-1,1):
            x,y=536+side*126,847+row*113
            d.rect('3B4A52/0F1A24/415163',x-23,y-51,46,102,k=1)
            arc(d,TEAL,x,y,27,58,3)
            tag(val,536+side*246,y-12,59,TEAL)
            tag('bar',536+side*246,y+41,35,ICE)

    d.rect(INK,487,843,101,12)

def scene(d,r,tag,k,u,D):
    if k==1 or (k==6 and u>.71*D) or (k==8 and u>.45*D):
        if k==1:
            if .41<u/D<.68:tyre(d,524,878,u*4,0,0);return
            v='2,0' if u/D<.68 else '2,?'
        elif k==6:v='2,3' if r('Hai phẩy ba',.91,.38)>.5 else '2,?'
        else:v='2,0' if r('Lại hai',.82,.4)>.5 else '2,3'
        dash(d,tag,v)
        if k==6:
            tag('2 bar  →  2,2 bar ?',541,1147,42,EGG,1-r('Hai phẩy ba',.91,.36))
        if k==1:
            alert=r('cả bốn số',.72)
            for side in (-1,1):
                for level in (-1,1):
                    x=536+315*side;y=847+113*level
                    arrow(d,x,y+28,x,y-37-7*sin(5*u),GOLD,5,alert)
            snap=r('Chụp thêm tấm',.63,.4)
            d.rect(ICE,155,664,766,367,a=.33*sin(pi*snap))
    elif k in (2,3):
        if k==3 and u<.56*D:
            q=(1-cos(u*2.8))*.5
            shade(d,531,1054,329)
            with d.group(529,998,s=1+.18*q,sy=1-.38*q):
                d.rect('F6B69E/D96B65/672F48',-242,-200,484,200)
                d.shape('FFD2A8',(-242,-200),(-188,-242),(284,-242),(242,-200))
                d.shape('BA6754',(242,-200),(284,-242),(284,-42),(242,0))
                d.rect('24416B/22648C/152C47',-99,-201,214,201)
                d.shape('4387A8',(-99,-200),(-49,-242),(164,-242),(115,-200))
                for j in range(3):d.rect(EGG,-78,-166+22*j,88,7)
                d.oval('FF6A34',0,-99,344,189,k=3,a=r('ấm lên',.44))
            for x in (415,637):arrow(d,x,565,x,731+92*q,GOLD,15)
        else:tyre(d,532,892,u*(1.09 if k==2 else 1.94),r('Lốp xe',.54) if k==3 else 0)
    elif k in (4,5):
        accel=r('nóng hơn',.67,2.) if k==4 else 1
        for j in range(1 if k==4 else 2):
            y=846 if k==4 else 699+j*309
            v=(1+accel if k==4 else j+1)*.74
            d.rect('163346/225563/183549',160,y-117,734,234)
            for yy in (y-123,y+109):d.rect(CHROME,150,yy,756,15)
            for x in (151,891):d.rect(CHROME,x-10,y-125,20,250,k=1)
            for i in range(21):
                xx=182+685*bounce(i*.818+u*(.38+.24*sin(.34*i))*v)
                yy=y-93+186*bounce(i*.329+u*(.71+.33*cos(.18*i))*v)
                d.oval(AZURE,xx,yy,6,a=.6)
            phase=u*v%2
            x=183+683*bounce(phase)
            sign=1 if phase<1 else -1
            line_end=max(178,min(876,x-104*v*sign))
            if abs(x-line_end)>1:d.line(GOLD,10,(line_end,y),(x,y),a=.52)
            bead(d,x,y,22)
            lamp(d,893,y,33,GOLD,max(0,1-abs(phase-1)*10))
            if k==5:tag(str(int((u*v+1)/2)),837,y-65,38)
        if k==4:therm(d,125,654,.28+.57*accel)
    elif k==7 and u<.48*D:
        q=r('về số không',.31)
        shade(d,534,1099,357)
        d.rect(CHROME,263,900,544,158)
        d.rect(INK,361,933,355,88)
        d.rect(CHROME,247,873,577,28)
        d.shape('FFF3DE/BAE4E8/568EA5',(312,699),(342,933,723,933,756,699))
        d.oval('91BEC7/E6F4F1',534,699,222,49)
        arc(d,EGG,534,699,221,49,7)
        tag(f'{round(450*(1-q))} g',534,976,59,TEAL)
    else:
        q=r('năm mươi bảy',.18,2.2) if k==6 else (r('mười phần trăm',.04,.78) if k==8 else 0)
        amt=3+.3*q
        sub=1 if k==6 else (r('Trừ lại',.18) if k==8 else 1-r('ba bar tuyệt đối',.86))
        therm(d,233,867,.29+.56*q)
        tag(str(round(300+30*q))+' K',224,1062,43)
        h=amt*123
        d.rect('17364C',427,610,241,460)
        d.rect('5AE8DC/216B9C',437,1060-h,221,h)
        d.rect('FCC569/B65C2D',437,937,221,123,a=sub)
        for j in range(4):d.rect(EGG,404,1058-123*j,265,4)
        arrow(d,693,1060-h,762,1060-h,GOLD)
        val=('2,2 ?' if q>.87 else '2,0' if q<.01 else '?') if k==6 else f'{amt-sub:.1f}'.replace('.',',') if sub<.01 or sub>.99 else '?'
        tag(val,846,1060-h,48,GOLD)
        tag('bar',842,1124-h,40)
        if k==8:
            eq='3 bar + 10% = 3,3 bar' if sub<.5 else '3,3 bar − 1 bar = 2,3 bar'
            tag(eq,523,1153,43,TEAL)
        if k==7:tag('2 bar + 1 bar = 3 bar',522,1153,44,TEAL,r('Đồng hồ báo hai',.74))
        if sub>.9:tag('1',549,994,50)

def draw(img,k,u,D):
    frame(img,k,u,D,scene,0)
