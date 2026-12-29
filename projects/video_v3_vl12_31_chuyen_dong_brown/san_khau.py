from .vat_dung import (sin,cos,pi,atan2,sqrt,ease,frame,arrow,arc,bead,shade,socket,lamp,therm,mix,bounce,INK,ICE,GOLD,TEAL,RED,AZURE,CHROME,BRONZE,EGG,W)

from random import Random
from functools import lru_cache

@lru_cache(64)
def path(j):
    gen=Random(5089+j)
    x,y=(0.,0.) if j==0 else (gen.uniform(-192,191),gen.uniform(-162,162))
    pts=[(x,y)]
    for m in range(992):
        x+=gen.gauss(0,2.8);y+=gen.gauss(0,2.8)
        pts.append((x,y))
    return pts

def pos(j,t,drift):
    f=t*43
    m=int(f)%990
    p=path(j);a,b=p[m];x,y=p[m+1]
    return mix(a,x,f%1)+drift*t,mix(b,y,f%1)

def scope(d):
    shade(d,540,1142,380)
    d.line('91B3BF/39627C/172E4B',101,(510,1080),(953,1042,850,695,580,670))
    d.line('B1CED1/557B90',50,(557,1063),(883,1014,795,711,590,684))
    d.rect(CHROME,212,1082,639,61)
    d.rect(INK,293,1031,408,54)
    d.rect('708D98/C4DDE0/304960',317,810,382,226,k=1)
    d.rect(INK,347,844,321,162)
    d.rect(CHROME,435,560,141,213,k=1)
    d.rect('162737',411,549,193,46)
    d.rect(BRONZE,424,715,167,42)
    d.rect('697E8B/FAFCFB/547185',466,757,81,68,k=1)
    d.oval(TEAL,506,826,37,13)
    d.oval(CHROME,803,841,67);socket(d,803,841,41)
    d.rect('753333/FEBA8E/934440',142,887,147,80)
    d.rect(CHROME,262,899,63,61)

def scene(d,r,tag,k,u,D):
    t=u/D
    if k==2:
        scope(d)
        q=r('chiếu sáng',.51)
        d.line(RED,9,(279,927),(655,927),a=q)
        lamp(d,504,927,13,RED,q)
        arrow(d,505,915,505,827,GOLD,5,r('hắt về',.71))
        for j in range(12):
            x,y=pos(j,u,.4)
            d.oval(RED,507+x*.55,934+y*.22,5,a=.84*q)
        return
    if k==5 and t<.42:
        for i in range(2):
            x=486+105*(1-i)*cos(u*.86)*max(0.,1-u/4)
            y=645+292*i
            d.rect('B3383A/ED735A' if i else '157588/26BAC3',x-290,y-89,580,181)
            d.shape(BRONZE,(x+285,y-88),(x+342,y-73),(x+375,y+89),(x+285,y+89))
            for z in range(4):
                d.rect('A9DCE0/23547C',x-273+138*z,y-73,122,86)
            for sign in (-1,1):
                d.oval(INK,x+sign*172,y+90,52);socket(d,x+sign*172,y+90,27)
            for j in range(5):
                d.rect(ICE,101+(148*j-343*u)%803,y+149,91,7,a=.65)
        return
    if k==7 or (k==6 and t>.45):
        x=520+13*sin(6*u)+7*cos(19*u)+(41*r('lệch sang phải',.46,1) if k==7 else 0)
        y=844+14*cos(7*u)-(34*r('bên dưới',.64,.95) if k==7 else 0)
        d.oval('465572/AC745C/212F43',x,y,106)
        for j in range(12):
            th=j*pi/6
            d.oval('DA7950/9E4A43/562D3A',x+89*cos(th),y+86*sin(th),29,31)
        lamp(d,x,y,48,RED)
        for j in range(52):
            th=j*2.399
            q=(u*1.35+j*.37)%1
            dist=128+abs(2*q-1)*134
            d.oval(ICE,x+cos(th)*dist,y+sin(th)*dist,6)
            if abs(q-.5)<.04:lamp(d,x+cos(th)*119,y+sin(th)*119,13,GOLD)
        if k==7:
            q=r('bên trái',.4,1.4)
            z=r('bên dưới',.64,.95)
            arrow(d,166,862,311+64*q,862,TEAL,11,1-z)
            arrow(d,878,862,748,862,TEAL,11,1-z)
            arrow(d,515,1164,515,1019,GOLD,11,z)
            arrow(d,515,558,515,661,GOLD,11,z)
        return
    if k==8:
        a=(179,950);b=(880,761)
        mid=[(241,802),(350,847),(466,671),(551,775),(603,907),(725,945),(773,737)]
        q=r('dừng thêm',.34,5)
        pts=[a]
        for j,(x,y) in enumerate(mid):
            h=ease(q,j/9.,(j+3)/9.)
            pts.append((x,mix(950-(x-179)*189/701,y,h)))
            d.oval(TEAL,x,pts[-1][1],13,a=h)
        d.line(ICE,3,a,b,a=.31)
        d.line(GOLD,6,*pts,b)
        for x,y in (a,b):bead(d,x,y,23,RED)
        return
    d.oval('233F5E/040F1C',519,857,421,302,k=2)
    arc(d,CHROME,519,857,428,308,10)
    for i in range(48):
        dx,dy=pos(i,u,13 if k in (3,4) else 0)
        x=423+dx if k in (3,4) else 519+dx
        if k==1:x-=116*(1-r('kéo khung hình',.05,3.3))
        y=857+dy
        if ((x-519)/389)**2+(dy/279)**2>.97:continue
        if k in (3,4) and i<(6 if k==4 and t>.52 else 1):
            n=min(80,int(u*10))
            trail=[(423+a,857+b) for a,b in (pos(i,u-j*.10,13) for j in range(n))]
            trail=[(a,b) for a,b in trail if ((a-519)/398)**2+((b-857)/281)**2<1]
            if len(trail)>1:d.line(GOLD if i==0 else AZURE,4,*trail,a=.87)
            for tx,ty in trail[::3]:d.oval(ICE,tx,ty,5)
        lamp(d,x,y,8 if i else 13,RED)
        if i==0:arc(d,GOLD,x,y,38,38,4)
    if k==6:
        for dist in (-43,43):
            yy=857+dist*(.25+2*r("lệch lên",.09,1.6))
            lamp(d,518+dist,yy,14,TEAL);arc(d,GOLD,518+dist,yy,25,w=3)
    if k==4:arrow(d,345,1060,720,1060,ICE,7,r('sang phải',.24))

def draw(img,k,u,D):
    frame(img,k,u,D,scene,3)
