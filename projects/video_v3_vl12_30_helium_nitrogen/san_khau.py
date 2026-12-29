from .vat_dung import (sin,cos,pi,atan2,sqrt,ease,frame,arrow,arc,bead,shade,socket,lamp,therm,mix,bounce,INK,ICE,GOLD,TEAL,RED,AZURE,CHROME,BRONZE,EGG,W)

from math import exp
from .vat_dung import jar

def cup(d,x,y,s):
    with d.group(x,y,s=s):
        shade(d,0,136,107)
        for a in (-1,1):
            arc(d,GOLD,a*66,-28,39,54,12)
        d.rect(BRONZE,-12,29,24,76)
        d.shape(BRONZE,(-85,-93),(85,-93),(80,82,-80,82,-85,-93))
        d.oval('AF7D3B',0,-93,85,15)
        arc(d,EGG,0,-93,85,15,5)
        d.oval(GOLD,0,104,58,15)
        d.rect(CHROME,-73,104,146,30)
        d.shape(EGG,*[((31 if j%2==0 else 13)*sin(j*pi/5),(31 if j%2==0 else 13)*-cos(j*pi/5)-31) for j in range(10)])

def particle(d,x,y,R,team,th=0):
    if not team:bead(d,x,y,R,GOLD);return
    with d.group(x,y,r=th):
        for a in (-1,1):bead(d,12*a*R/19,0,.83*R,AZURE)

def scene(d,r,tag,k,u,D):
    if k in (1,2,8):
        show=(r('bên cạnh',.69) if k==2 else r('bốc thăm',.62) if k==8 else 0)
        for team,x in enumerate((139,638)):
            jar(d,x,653,274,390)
            c=AZURE if team else GOLD
            tag('N₂' if team else 'He',x+137,586,49,c)
            for j in range(12):
                z=u*(1 if not team else .38)
                particle(d,x+37+198*bounce(j*.891+.82*z),696+303*bounce(j*.384+j*.013*z+.63*z),14,team,j+z*2)
            if k!=1:
                for a in range(2):
                    y=757+163*a
                    d.rect(INK,x+5,y-61,264,122,a=.9)
                    L=(164 if a==team else 47)
                    emph=show if a else 1-show
                    d.line(c,13,(x+44,y),(x+44+L,y))
                    particle(d,x+44+L,y,29,team,u)
                    arc(d,EGG,x+44+L,y,49,w=4,a=emph)
            if k==1:therm(d,x+314 if not team else x-57,752,.48)
        win=r('trao cúp',.29) if k==8 else 0
        cup(d,520-209*win,989+98*win,.77)
        return
    if k==3:
        for j in range(2):
            y=806+j*306;c=GOLD if not j else AZURE
            tag('N₂' if j else 'He',153,y-185,45,c)
            arrow(d,122,y,943,y,ICE,5)
            for m in range(26):
                x=147+29*m;v=(m+.5)/3.55/(1 if j else sqrt(7))
                q=r('hạt nào',.08,2.,m*.14)
                a=213*v*v*exp(1-v*v)*q/(1 if j else sqrt(7))
                if a>1:d.rect(c,x,y-a,23,a)
            pos=147+29*5+11.5
            look=r('cột màu xanh',.69)
            d.line(EGG,3,(pos,y-169),(pos,y+23),a=look)
            if j:
                arc(d,EGG,pos,y-54,24,59,4,a=look)
            else:
                arrow(d,pos-24,y-71,pos-115-6*cos(2*u),y-71,EGG,6,r('Bên trái',.85))
        tag('m/s',894,1153,39)
        return
    if k in (4,5):
        for i in (0,1):
            y=[754,1069][i]
            ratio=1+r('nhanh gấp mấy',.78,2) if k==5 else 1
            t=u if i else u+(max(0,u-D*.78) if k==5 else 0)
            x=273+450*bounce(t*.34)
            d.rect(CHROME,122,y+41,815,13)
            for z in range(9):
                d.rect(BRONZE,126+z*100,y+54,19,11)
            with d.group(x,y):
                d.rect(('D08D43' if i==0 else '2DA0DA'),-146,-87,292,92)
                d.rect(CHROME,-134,-76,268,15)
                tag("4m" if i else "m",x,y-36,39,INK)
                for j in range(3 if i else 0):
                    bead(d,-86+j*86,-119,32,CHROME.split('/')[1])
                for sign in (-1,1):
                    d.oval(INK,sign*96,12,31)
                    d.oval(CHROME,sign*96,12,19)
                    with d.group(sign*96,12,r=x/31):d.line(INK,4,(-17,0),(17,0))
            d.rect(GOLD if not i else AZURE,148,y+76,(4 if i else ratio**2)*159,13)
        return
    if k==6:
        q=r('nhanh gấp đôi',.24,2.2)
        size=196*(1+q)
        xx,yy=327,1072
        d.rect('FFD872/CA7B37',xx,yy-size,size,size)
        if q>.03:
            d.rect(INK,xx+193,yy-size,6,size)
            d.rect(INK,xx,yy-196, size,6)
        arrow(d,xx,yy+42,xx+size,yy+42,TEAL)
        arrow(d,xx-48,yy,xx-48,yy-size,TEAL)
        tag('2 × 2 = 4',519,597,57,GOLD,r('diện tích',.48))
        for sx in (.25,.75):
            for sy in (.25,.75):tag('v²',xx+size*sx,yy-size*sy,40,INK,r('công thức',.55))
        return
    q=r('hình vuông',.38,1.7)
    for i,x in enumerate((327,759)):
        c=GOLD if not i else AZURE
        if not i:
            for j in range(7):particle(d,x-150+50*j,649,22,0)
        else:particle(d,x,649,42,1,u*.28)
        size=138*(1 if i else mix(1,sqrt(7),q))
        d.rect(c,x-.5*size,1095-size,size,size)
        tag('7' if not i else '1',x,1095-.5*size,65,INK,r('gấp bảy',.74))
    tag('2,6 : 1',541,1159,47,GOLD,r('hai phẩy sáu',.92,.43,-.4))

def draw(img,k,u,D):
    frame(img,k,u,D,scene,2)
