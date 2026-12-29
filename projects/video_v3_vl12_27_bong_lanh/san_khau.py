from .vat_dung import (sin,cos,pi,atan2,sqrt,ease,frame,arrow,arc,bead,shade,socket,lamp,therm,mix,bounce,INK,ICE,GOLD,TEAL,RED,AZURE,CHROME,BRONZE,EGG,W)

from .vat_dung import piston

def balloon(d,x,y,s):
    with d.group(x,y,s=s):
        d.line('F4DAB1',4,(0,135),(-23,145,22,154,4,166))
        d.shape('CF3045/FC706E/962646',(-8,121),(-20,147),(22,146),(9,120))
        d.shape('FF9E77/EE4659/8C1944',(0,132),(-31,94,-128,70,-129,-25),(-131,-179,127,-173,129,-25),(131,63,52,87,0,132))
        d.oval('FFAB71',-43,-48,102,103,k=3,a=.56)
        d.line('FFDED2',14,(-96,-34),(-94,-80,-58,-96),a=.81)
        d.oval('FFEBE1',-35,-106,10,5,a=.86)
        d.line('701537',8,(-12,129),(12,128))
        d.shape(GOLD,*[(4+(22 if j%2==0 else 9)*sin(j*pi/5),132-(22 if j%2==0 else 9)*cos(j*pi/5)) for j in range(10)])

def scene(d,r,tag,k,u,D):
    if k in (1,2,3) or (k==8 and u>D*.47):
        x,y=538,837
        cold=r('ngăn mát',.06,1.5)*(1-r('thả lại',.32,.6,-1.)) if k==2 else 0
        if k==1: drop=r('thả quả bóng',.12,.62)
        elif k==2:drop=r('thả lại',.32,.9)
        elif k==3:drop=r('thêm lần nữa',.08,.63)
        else:drop=r('bỏ tủ lạnh',.87,.88,-.5)
        sz=1-.104*r('ngăn mát',.06,1.45) if k==2 else 1.
        width=121+(41*r('rộng hơn',.78)) if k==8 else 121
        cy=689+(274 if k in (2,8) else 122)*drop**2
        cy+=4*sin(u*2.9)*(1-drop)
        shade(d,540,1130,295)
        d.rect(CHROME,237,1106,594,24)
        for off in (-1,1):
            xx=x+off*250
            d.rect(CHROME,xx-10,793,20,313,k=1)
            d.rect(BRONZE,min(x+off*width,xx),y-7,250-width,14)
            socket(d,xx,y)
        arc(d,BRONZE,x,y,width,30,12,start=pi,span=pi)
        if cy>y+94:arc(d,BRONZE,x,y,width,30,12,start=0,span=pi)
        with d.group(x,cy,r=.028*sin(2.27*u)*(1-.4*drop)):
            balloon(d,0,0,sz)
        if k==1:
            focus=r('Đừng tháo nút',.55)-r('Có cách nào',.65)
            arc(d,EGG,x+4,cy+132,37+5*sin(u*5),w=4,a=focus)
            for j in (-1,1):
                lamp(d,x+j*116,y,12,GOLD,(1-focus)*drop*(.65+.26*sin(u*3)))
        if k==2:
            focus=r('nằm nguyên trên bàn',.8)
            arc(d,GOLD,x+4,cy+118,36+4*sin(u*4),w=4,a=focus)
        if k==3:
            focus=r('vỏ cao su',.58)
            for j in (-1,1):
                arrow(d,x+j*201,cy-36,x+j*(142+8*cos(3*u)),cy-36,GOLD,7,focus)
            therm(d,192,921,.57+.07*sin(.54*u))
        if cy<=y+94:arc(d,BRONZE,x,y,width,30,12,start=0,span=pi)
        if cold>.02:
            d.rect('20497F/2A668E/1B4068',342,528,394,356,a=.78*cold)
            for j in range(13):
                with d.group(370+345*bounce(.748*j),552+278*bounce(j*.62+u*.14),r=u*.5):
                    for z in range(3):
                        with d.group(r=z*pi/3):
                            d.line(ICE,3,(-12,0),(12,0),a=.8*cold)
            arc(d,ICE,x,695,130,140,w=3,a=cold*.7)
        return
    if k==7 or k==8:
        shift=0 if k==7 else r('ba trăm mười ba',.18)
        zero=r('Số không độ C',.14) if k==7 else 1
        temp=20-20*zero*(k==7)+20*shift
        for j,(yy,x0,col) in enumerate([(720,204,TEAL),(982,204,GOLD)]):
            d.rect('8D5332/E7B171/86472B',x0-35,yy-30,718,73)
            d.rect(col,x0,yy-23,2*(273.15+temp),50)
            for m in range(33 if j==0 else 12):d.rect(INK,x0+(20 if j==0 else 58.63)*m,yy+13,3,25 if m%5==0 else 14)
            tag('0 K' if j==0 else '0 ô',x0,yy+87,34)
            tag((str(round(273.15+temp))+' K') if j==0 else (f'{(273.15+temp)/29.315:.2f}'.replace('.',',')+' ô'),x0+2*(273.15+temp),yy+87,38,col)
        d.line(ICE,4,(750,620),(750,750))
        tag('0 °C',750,583,38)
        tag('10 ô / 293 K',426,610,43,GOLD,r('kelvin',.87) if k==7 else 1)
        return
    cool=r('làm lạnh',.08,1.8) if k==5 else 0
    move=r('đẩy pít tông vào',.52,1.4) if k==5 else 0
    warm=r('làm ấm',.26,3.) if k==6 else 0
    x=169;dx=14.75
    pos=20-2*move+1.364*warm
    piston(d,x,900,dx,pos,u,rate=1-.34*cool+.1*warm,hot=warm*.54)
    for j in (0,5,10,15,20):tag(j,x+2*dx*j,1079,34)
    d.rect(RED,x+dx*20-4,775,8,212,a=r('đánh dấu',.80) if k==4 else 1.)
    if k==6:
        b=r('sợi dây thứ hai',.54)
        d.rect(AZURE,x+dx*40-4,775,8,212,a=b)
        tag('10,68 ô',577,1146,48,GOLD,r('chưa đi hết',.86))
        tag(f'{round(20+20*warm)} °C',492,623,60,GOLD)
    else:
        xx=x+dx*pos
        arrow(d,xx-164+51*(cool-move),729,xx-13,729,TEAL,12)
        arrow(d,xx+187,729,xx+44,729,RED,12)
        d.line(ICE,5,(xx+13,666),(xx+13,796))
        therm(d,221,665,.64-.45*cool)
    if k==5:tag('Lạnh đi',561,1148,44,TEAL,cool)

def draw(img,k,u,D):
    frame(img,k,u,D,scene,0)
