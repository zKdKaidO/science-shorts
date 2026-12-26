"""Hubble on the limb. Orthographic sphere in equirectangular LROC coordinates."""
from math import *
from pathlib import Path
from functools import lru_cache
from PIL import Image
import cv2
import numpy as np
from core.minh_hoa import A,B,C,R,W,M,sm,mix,blit,planet

THEME=("7089ED","060D21")
INK="FFD68B"
ACCENTS={1:['cái hố'],4:['một vòng'],5:['đi nhanh hơn'],7:['cực bắc','cực nam']}
SFX=[dict(khung=1,t_hh=1.22,am='shimmer',muc=-32,ly_do='Vòng tìm hố xuất hiện'),dict(khung=4,t_hh=8.4,am='whoosh',muc=-35,ly_do='Đổi từ ghế sang hệ Trái Đất')]
cv2.setNumThreads(1)
@lru_cache(1)
def coords():
    n=898
    line=(np.arange(n,dtype='f')+.5)*2/n-1
    x,y=np.meshgrid(line,-line)
    rr=x*x+y*y
    z=np.maximum(0,1-rr)**.5
    src=cv2.cvtColor(cv2.imread(str(Path(__file__).parent/'assets/lroc_color_2k.jpg')),cv2.COLOR_BGR2RGB)
    shade=(.79+.31*z-.09*x+.04*y)[:,:,None]
    return src,x,y,z,shade,np.clip((1-rr)*240,0,1)
@lru_cache(14)
def frame(lon,lat):
    src,x,y,z,shade,alpha=coords()
    h,w=src.shape[:2]
    a,b=radians(lon*.25),radians(lat*.25)
    xx=(.5+(np.arctan2(x,z*cos(b)-y*sin(b))+a)/tau)*w
    yy=(.5-np.arcsin(np.clip(y*cos(b)+z*sin(b),-1,1))/pi)*h
    mapped=cv2.remap(src,xx.astype('f'),yy.astype('f'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
    out=np.empty((*z.shape,4),dtype=np.uint8)
    out[:,:,:3]=np.minimum(255,mapped*shade)
    out[:,:,3]=alpha*255
    im=Image.fromarray(out)
    im.info['scale']=1
    return im
def moon(d,x,y,r,lon=0,lat=0,m=0,alpha=1):
    if alpha<.001:return
    d.glow(x-16,y-15,1.5*r,1.5*r,'6D89EA',.37*alpha)
    im=frame(round(lon*4),round(lat*4))
    blit(d.img,im,x,y,alpha,2*r/im.width)
    if m:
        a,b,c=map(radians,[86.91-lon,22.29,lat])
        z=cos(a)*cos(b)*cos(c)+sin(b)*sin(c)
        xx=x+r*sin(a)*cos(b)
        yy=y-r*(sin(b)*cos(c)-cos(a)*cos(b)*sin(c))
        o=sm(z,-.005,.024)*m*alpha
        d.dot(xx,yy,10,'F5AC29',o)
        d.dot(xx,yy,28+3*sin(d.t*3),A,o,4)
        d.path([(xx+11,yy-26),(xx+43,yy-116),(xx-10,yy-116)],A,3,o)
        d.tag('Hubble',xx-83,yy-116,32,A,o,155,'182230')
    d.tag('NASA · LRO',516,1449,25,'BFC9DC',alpha)
def head(d,x,y,r,h,a=1):
    if a<.01:return
    d.glow(x,y,r*1.4,r*1.4,'719CD3',.15*a)
    d.ball(x,y,r,'FFE4AF',a)
    for sign in [-1,1]:
        if cos(h+sign*1.33)>0:
            ex=x+r*sin(h+sign*1.33)
            d.ball(ex,y+.03*r,.113*r,'FCAD7C',a)
            d.dot(ex,y+.03*r,.044*r,'C85F45',a)
        g=h+.38*sign
        if cos(g)>0:
            xx=x+sin(g)*r
            d.l(xx,y-.28*r,xx,y-.16*r,'382840',r*.09,a)
            d.dot(xx+3,y-.26*r,r*.017,W,a)
    if cos(h)>0:
        d.ball(x+r*.99*sin(h),y+.015*r,.15*r,'FD5145',a)
        d.path([(x+r*sin(h+f*.26)*.85,y+r*(.44-.09*f*f)) for f in [-1,-.6,0,.6,1]],'792D3C',r*.036,a)
def orbit(d,ang,lock,floor,exc=0,teach=0):
    x,y,rx=522,918,326
    e=exc
    b=rx*sqrt(1-e*e)
    E=ang
    for _ in range(6):E=ang+e*sin(E)
    earth=x+rx*e
    X,Y=x+rx*cos(E),y+b*sin(E)
    theta=atan2(Y-y,X-earth)
    face=(ang if lock else 0)+pi
    for j in range(64):
        q=j*tau/64
        d.l(x+rx*cos(q),y+b*sin(q),x+rx*cos(q+.045),y+b*sin(q+.045),'95B4EA',4,.65)
    if floor:
        d.box(earth,y+6,128,118,'354B79',1,22)
        d.box(earth,y,106,102,'5173A3',1,22)
        d.box(earth,y-48,131,29,'92B9E8')
        d.tag('Bạn',earth,y+13,34)
        d.box(45,918,35,210,'C28551')
        d.dot(56,972,7,A)
        d.tag('Cửa',112,1090,29,A)
    else:planet(d.img,earth,y,77,.08*d.t)
    d.l(earth+80*cos(theta),y+80*sin(theta),X,Y,C,4,.7)
    if teach:
        d.path([(X,Y),(X-143*cos(theta),Y-143*sin(theta))],C,4,.94)
        d.arrow(X,Y,X-146*cos(ang),Y-146*sin(ang),A,6)
    d.ball(X,Y,66,'FFDBA2')
    for j in [-1,1]:
        d.dot(X+59*cos(face+j*.5),Y+59*sin(face+j*.5),6,'2E2843')
    d.ball(X+65*cos(face),Y+65*sin(face),13,'F24E43')
    if floor:
        d.arrow(X+70*cos(face),Y+70*sin(face),X+115*cos(face),Y+115*sin(face),R,5)
        head(d,508,1410,79,face-(theta+pi))
        d.tag('Từ ghế',303,1405,29,C)
    elif teach:
        d.tag('Hướng về Trái Đất',330,1373,31,C)
        d.tag('Tự xoay',730,1373,31,A)
def draw(d):
    k,t,u=d.k,d.t,d.u
    d.stars()
    d.glow(86,1380,740,790,'3A82BB',.08)
    if k==1:
        lon=7-14*sm(t,4.6,8.1)+14*sm(t,9.9,12.7)
        moon(d,482,958,380+33*sm(t,0,7)-50*sm(t,11,15),lon,0,sm(t,.35,1.24))
        
    elif k==2:
        f=sm(t,2.6,4.4)
        moon(d,508,930,318,5,0,1,1-f)
        r=284-176*sm(t,7.7,10.2)
        x=512+310*sm(t,7.7,10.2)
        head(d,x,930,r,.35*sin(t),f)
        if t>7:
            q=sm(t,7.8,10.3)
            d.orbit(512,930,310,310,C,q*sm(t,11.5,15))
            d.box(512,930,134,139,'4B6282',q)
            d.box(512,878,159,36,'718CC1',q)
            d.tag('Bạn',512,947,33,W,q)
    elif k==3:
        orbit(d,pi*sm(u,.09,.94),False,True)
    elif k==4:
        if t<8.38:orbit(d,pi+tau*sm(t,.05,8.23),True,True)
        else:
            a=(t-8.38)*tau/(d.end-8.38)
            x,y=505+323*cos(a),973+323*sin(a)
            d.orbit(505,973,323,323,C,.67)
            planet(d.img,505,973,123,a*.4)
            moon(d,x,y,85)
            d.dot(x-78*cos(a),y-78*sin(a),11,A)
            d.l(505+130*cos(a),973+130*sin(a),x-85*cos(a),y-85*sin(a),A,4)

    elif k==5:
        orbit(d,(-1.35+u*2)*tau,True,False,.30*sm(t,.2,3),1)
    elif k==6:
        f=sm(t,14,15.4)
        h=-.48+.96*sm(t,6.1,12.2)
        head(d,510,928,310,h,1-f)

        moon(d,510,946,341,7*cos((t-14)*1.5),0,1,f)
    elif k==7:
        b=6.5*sin((t-4)*.55)
        moon(d,512,950,303,1,b)
        d.l(512,542,512,1358,W,3,.46)
        d.arrow(574,1300,450,596,A,6,sm(t,1.7,3.3))
        for s in (-1,1):
            f=sm(t,6 if s<0 else 9,7 if s<0 else 10)
            a=sm(-s*b,0,6)*.65+.35 if t<12 else 1
            d.path([(512+304*sin(q/30),950+s*304*cos(q/30)) for q in range(-18,19)],C,12,a*f)
            d.tag('Bắc' if s<0 else 'Nam',700,950+357*s,36,C,f)
    else:
        m=sm(t,5.8,8)
        x=514
        y=1009-45*m
        r=255+104*m
        moon(d,x,y,r,-7+14*sm(t,6.4,9.4),0,m)
        for j in range(100):
            q=tau*j/100-pi/2
            d.l(x+(r+29)*cos(q),y+(r+29)*sin(q),x+(r+44)*cos(q),y+(r+44)*sin(q),C if j<59*sm(t,1.3,3.5) else '526382',6,1-m)
        d.tag('59%',512,621,98,C,sm(t,2,3.4)*(1-m))
        d.tag('Cộng dồn qua nhiều lần nhìn',516,1362,32,W,sm(t,3.77,4.44)*(1-m))
