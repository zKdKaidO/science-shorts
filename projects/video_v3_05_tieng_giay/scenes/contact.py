"""Glass, contact ridges and skin. Each opening is local and recloses after the front."""
from .studio import *

def finger(d):
    # Side view, the finger pad reaches y=0 and occupies the centre of the view.
    d.shape("A44535/F79C61/B75337",(-584,-525),(-397,-403,-259,-250,-163,-204),(-62,-158,48,-156,96,-92),(132,-45,94,-8,47,-2),(0,5,-56,0,-125,-14),(-211,-33,-242,-102,-306,-139),(-440,-202,-535,-241,-673,-316))
    d.shape("FFB674/FFE1AC/FB9556",(-579,-513),(-327,-311,-257,-209,-118,-174),(54,-140,94,-109,99,-68),(54,-102,-85,-75,-146,-99),(-235,-132,-277,-195,-364,-240),(-641,-387),a=.68)
    d.shape("EF9174/FFDDCB/B0564B",(-94,-164),(-37,-158,69,-146,95,-96),(105,-69,54,-73,29,-75),(-78,-86,-125,-142,-94,-164))
    d.shape("FFD8B5/FFF9E7/FFA990",(-84,-158),(-36,-161,63,-140,87,-102),(91,-82,69,-82,35,-81),(-55,-92,-102,-128,-84,-158))
    d.line("FFF3CE",6,(-80,-158),(-37,-164,63,-137,91,-98),a=.8)
    d.line("D78455",6,(-148,-192),(-176,-183,-182,-151),a=.58)
    d.line("CF7849",4,(-173,-203),(-192,-190,-196,-173),a=.7)
    d.line("FAAC69",5,(-243,-132),(-274,-137,-298,-139))
    d.line("943D32",5,(-263,-112),(-242,-103,-205,-96),a=.63)
    d.line("8D382D",4,(-247,-92),(-223,-84,-209,-83),a=.66)
    d.line("B15B3C",3,(-315,-317),(-336,-312,-359,-274),a=.52)
    d.line("FED088",4,(-308,-313),(-322,-306,-343,-264),a=.42)
    for j in range(22):
        t=j/22
        x=-109+j*8
        d.line("9A4234",2.2,(x,-13-17*(t-.54)**2),(x+5,-30,x+1,-47),a=.33)
    glow(d,9,-42,127,45,'FFB77A',.52)
    d.line("FCBC84",4,(-371,-353),(-249,-225,-202,-202,-119,-179),a=.9)

def hand(d):
    # Looking upwards through the plate. Only the pads make contact.
    d.shape("D77751/FFAF71/A75545",(-140,1369),(-94,305,-219,255,-207,66),(-210,-21),(-221,-229,-235,-280,-192,-281),(-144,-287,-156,-197,-123,-96),(-118,-366),(-112,-412,-48,-418,-45,-358),(-39,-141),(-14,-406),(-10,-462,60,-456,58,-400),(44,-141),(98,-361),(118,-415,178,-394,168,-340),(127,-112),(139,31),(254,-104),(288,-143,338,-104,301,-56),(223,74,268,151,124,258),(60,320,87,477,138,1369))
    for x,y,r in [(-183,-234,-.1),(-81,-350,-.012),(20,-386,.045),(137,-334,.21),(255,-51,.55)]:
        with d.group(x,y,r=r):
            d.oval("FFD7A2/EF8B62",0,0,30,42,k=2)
            for yy in [63,75,133]:
                d.line('9C443A',3,(-22,yy),(0,yy+6,20,yy-3),a=.8)
    d.line("B65941",6,(-165,23),(-123,40,35,-57,88,18),a=.6)
    d.line("9C443A",5,(119,56),(-13,83,0,180,-1,205),a=.5)
    d.line("AF553E",4,(-176,96),(-25,58,-2,114,94,91),a=.6)
    for x,y,rx,ry in [(-123,80,72,99),(100,135,78,108),(0,-16,112,55)]:
        glow(d,x,y,rx,ry,"FFE0AC",.58)

def touch(d,u,t,hold=0):
    pane(d,521,1080)
    x=300+328*ease(u,t-.20,t+.42)+49*ease(u,t+.48,t+2)
    lift=(1-ease(u,t-.92,t-.16))*95
    y=1080-lift
    dark(d,x,1073,252,37)
    stamp(d,finger,x,y,s=1.58,sy=1.56-.16*ease(u,t-.4,t+.15)+.06*sin(u*1.8))
    glow(d,x-6,1074,190,19,"98FFF4",.85)
    ripple(d,x,1081,u-t,AQUA,1.17)

def rubber(d,hot=False):
    edge="9FEEEF" if not hot else "FFD492"
    base="0D8799/30CDBE/157185" if not hot else "EA5228/FF9B38/DE4227"
    body="178989/0E4A68" if not hot else "BD3D26/80252B"
    d.shape(edge,(-164,-135),(-98,-180),(165,-180),(98,-135))
    d.shape(base,(-164,-135),(98,-135),(98,-4),(-164,-4))
    d.shape(body,(98,-135),(165,-180),(165,-47),(98,-3))
    d.line('FFF2CB',3,(-156,-132),(95,-132),(160,-176),a=.7)
    d.line(edge,2,(94,-127),(94,-18),a=.52)
    d.rect("062840",-162,-14,259,13,.50)
    d.line("172335",4,(99,-5),(164,-48))
    for i in range(4):
        d.line(edge,2,(108,-32-i*6),(148,-61-i*6),a=.42)
    for i in range(3):
        d.rect("FFFFFF",-138+i*11,-112,5,25,.3)
    # Grip texture
    for i in range(6):
        dots(d,edge,np.arange(-110,75,10),-83+i*8,1.6,a=.28)

def tests(d,u):
    lab(d,u)
    for i,(base,t) in enumerate(((950,8.07),(1363,10.05))):
        g=1 if i else -1
        x=520+g*(95-245*ease(u,t-.18,t+.50))+g*164*ease(u,10.66,12.43)
        pane(d,520,base,.92)
        dark(d,x,base,211,32,.9)
        stamp(d,rubber,x,base+4,s=1.26,sy=-.53,a=.13,args=(bool(i),))
        stamp(d,rubber,x,base,s=1.26,args=(bool(i),))
        ripple(d,x,base,u-t,FIRE if i else AQUA)
        if u>t:
            level=ease(u,t,t+.26)
            signal(d,214,base+116,615,34*level,u*.45,bool(i))

def footprint(d):
    d.shape("082E45/114458/122637",(-381,-56),(-354,-130,-191,-133,-63,-86),(62,-42,122,-142,259,-128),(332,-122,425,-57,399,29),(366,158,226,139,51,106),(-59,82,-113,85,-200,97),(-319,119,-410,34,-381,-56))
    # Raised rubber strips are filled separately to reveal their contact.
    for i in range(-11,12):
        x=i*32
        h=67+33*(1-exp(-(x+65)**2/19000))-max(0,abs(x)-300)*.74
        y=-7+15*sin(x*.012)
        for four in [-1,1]:
            d.line("247577",21,(x-9,y+four*10),(x+8,y+four*h))
            d.line("81F7E9",14,(x-11,y+four*11),(x+6,y+four*h))
            d.line("D9FEFA",4,(x-15,y+four*11),(x+1,y+four*h),a=.72)

def strips(d,u,span=812,rows=5,hot=False):
    # Each track represents an independent ridge in the contact view.
    c=("FFE7A9/FFAD55/D26B30" if hot else "A5FFF0/55E4CF/1FA9BE")
    for j in range(rows):
        y=74*(j-(rows-1)/2)
        d.rect(c,-span/2,y-23,span,46)
        d.rect("F7FCE9",-span/2,y-21,span,4,a=.85)
        for t in range(3):
            x=span*((u*.56-j*.035+t/3)%1-.5)
            a=min(1,max(0,(span/2-abs(x))/30))
            with d.group(x,y,r=.2):
                d.rect("07243B",-21,-26,42,53,a)
                d.line("A3E5F7",2,(-21,-26),(-21,26),a=a*.8)
                glow(d,17,0,26,48,"FFD083" if hot else "6FFAF5",.53*a)

def freeform(d,u,w=776,h=222):
    d.rect("B3F8E0/54D7CC/2199B2",-w/2,-h/2,w,h)
    for j in range(13):
        v=.5+j**.5*.24
        x=(w-140)*.5*sin(u*v*1.33+j*1.7)
        y=(h-107)*.5*cos(u*v*3.3+j*1.1)
        with d.group(x,y,r=sin(j*8)*1.19+u*.38):
            q=cos(2*j+u*v*2)
            d.oval("135172",0,0,32+17*q,8+4*q,a=.8)
            d.line("E5FADA",3,(-21,7),(15,7),a=.53)

def fold(d,u,cloth=False):
    # A transient gap propagates along the base, the top flexes by less.
    x=np.linspace(-416.,416.,87)
    at=262*sin((u-2.12)*1.92) if cloth else -292+591*ease(u,4.8,9.8)
    height=135 if cloth else 88
    width=82 if cloth else 57
    lift=height*np.exp(-((x-at)/width)**2)
    y=1101-lift
    if cloth:
        d.rect("231C28/061329",0,1064,1080,866)
        for k in range(10):
            d.rect("655045/302B39",0,1099+k*83,1080,81,1-k*.087)
        for r in [1.,.7,.4,.10]:
            y1=y-183*r
            p0=np.column_stack((x+486+113*r,y1))
            p1=np.column_stack((x+486+113*(r-.32),y-183*(r-.32)))
            v=np.stack((p0[:-1],p1[:-1],p0[1:],p0[1:],p1[:-1],p1[1:]),axis=1)
            d.paint(v.reshape(-1,2),"FCC15D/E96E33/BB4027")
            d.line("FFE5AE",4,*p0,a=.82)
        for xx in range(20,832,36):
            gg=xx-416
            hh=height*exp(-((gg-at)/width)**2)
            d.line('7F3041',3,(48+xx,1124-hh),(184+xx,920-hh),a=.59)
        y=y+40
        for x0 in (27,877):
            for i in range(14):
                xx=x0+9*i
                d.line("FFD28C",4,(xx+(-3 if x0==27 else 23),1134-14*i),(xx+(22 if x0==27 else -3),1130-14*i))
        off=461
    else:
        pane(d,524,1101)
        off=520
    top=np.column_stack((off+x,(y-19 if cloth else 852-.11*lift)))
    low=np.column_stack((off+x,y))
    mesh=np.stack((top[:-1],low[:-1],top[1:],top[1:],low[:-1],low[1:]),axis=1)
    d.paint(mesh.reshape(-1,2),"FFBB68/F57637/A43725")
    d.line("FFCF80",6,*top)
    d.line("FFC46C",5,*low)
    if not cloth:
        for q in [.12,.30,.48,.68,.85]:
            d.line("FFE5A3",3,*((1-q)*top+q*low),a=.32)
        d.line("7A3327",4,*((1-.91)*top+.91*low),a=.49)
        d.line(AQUA,5,(104,1101),(936,1101))
        d.line(INK,8,(off+at-width,1101),(off+at+width,1101))
    glow(d,off+at,1103,143,29,"52F9ED",.65)
