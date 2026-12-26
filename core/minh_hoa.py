"""Dụng cụ dựng sơ đồ chuyển động và đồng bộ các cụm lời của Science Shorts."""
from functools import lru_cache
from pathlib import Path
from math import *
from PIL import Image
import re
from . import chu_dong as cd
from .engine import Layer, RECT, sphere, cloud, circle, line, blit, text, pill, size_of, F_B, F_SB, planet, seg

W='F4F7F3'
C='70E8E3'
A='FFD16A'
R='FF816C'
B='77B6FF'
G='A8ED95'
M='B9B9DB'
D='102137'

@lru_cache(None)
def rgb(s):
    return tuple(bytes.fromhex(s))

@lru_cache(None)
def col(s):
    return tuple(v/255. for v in rgb(s))

def sm(t,a=0,b=1):
    f=seg(t,a,b)
    return f*f*(3-2*f)

def mix(a,b,t):
    return a+(b-a)*t

def along(points,f):
    a=min(len(points)-1-1e-6,max(0.,f*(len(points)-1)))
    return tuple(mix(x,y,a-int(a)) for x,y in zip(points[int(a)],points[int(a)+1]))

@lru_cache(16)
def picture(file):
    with Image.open(file) as src:
        im=src.convert('RGBA')
    im.info["scale"]=1
    return im


class Diagram:
    def __init__(self,img,add,k,t,d,mark,duration,root,theme):
        self.img,self.add,self.k,self.t,self.d,self.at,self.root=img,add,k,t,d,mark,root
        self.end=duration
        self.u=min(1,t/duration)
        self.q=sm(t,mark-.07,mark+.48)
        self.ac,self.base=theme
        self.rect(540,960,1120,2000,self.base)
        self.glow(480,840,960,1200,self.ac,.035)
        self.glow(1090,1280,520,710,self.ac,.018)

    def rect(self,x,y,w,h,c,a=1,ang=0):
        self.img.put(RECT,x,y,w/2,h/2,col(c),a,ang)

    def box(self,x,y,w,h,c,a=1,r=18):
        r=max(.01,min(w/2,h/2,r))
        for i in [-1,1]:
            self.l(x-w/2+r,y+i*(h/2-r),x+w/2-r,y+i*(h/2-r),c,2*r,a)
        self.rect(x,y,w,h-2*r,c,a)

    def l(self,x,y,X,Y,c=W,w=5,a=1):
        line(self.img,(x,y),(X,Y),col(c),w,a)

    def dot(self,x,y,r,c=W,a=1,w=0):
        circle(self.img,(x,y),r,col(c),w,a)

    def ball(self,x,y,r,c=W,a=1):
        sphere(self.img,x,y,r,col(c),a)

    def glow(self,x,y,w,h,c,a=.5):
        cloud(self.img,x,y,w,h,col(c),a)

    def poly(self,points,c,a=1):
        for j in range(1,len(points)-1):
            self.img.quad(points[0],points[j],points[j+1],points[j+1],col(c),a)

    def path(self,points,c=W,w=4,a=1):
        for p,q in zip(points,points[1:]):
            self.l(*p,*q,c,w,a)

    def arrow(self,x,y,X,Y,c=A,w=8,a=1,f=1):
        if f<=0 or a<=0:return
        X,Y=mix(x,X,f),mix(y,Y,f)
        b=atan2(Y-y,X-x)
        d=min(3*w+5,hypot(Y-y,X-x)*.38)
        self.l(x,y,X,Y,c,w,a)
        for h in (-.58,.58):
            self.l(X,Y,X-d*cos(b+h),Y-d*sin(b+h),c,w,a)

    def tag(self,s,x,y,z=34,c=W,a=1,limit=870,bg=''):
        if not s or a<=.01:return
        im=pill(s,rgb(bg),z,rgb(c)) if bg else text(s,F_B,z,rgb(c))
        blit(self.img,im,x,y,a,min(1,limit/size_of(im)[0]))

    def photo(self,key,credit,x=540,y=873,w=1080,h=604,a=1,zoom=.04):
        im=picture(self.root/'assets'/(key+'.jpg'))
        scale=min(w/im.width,h/im.height)*(1+zoom*sm(self.u))
        blit(self.img,im,x,y,a,scale)
        self.tag(credit,x,min(y+h/2-21,y+im.height*scale/2-21),23,W,a,w-26,'12202E')

    def orbit(self,x,y,rx,ry,c=M,a=.5,w=3):
        self.path([(x+rx*cos(i*pi/40),y+ry*sin(i*pi/40)) for i in range(81)],c,w,a)

    def stars(self):
        for j in range(114):
            self.dot((j*271.987)%1070,(j*j*11.421)%1900,1+j%3,W,.21+.14*sin(j+self.t))

    def axis(self,x0=145,x1=906,y0=1080,y1=685):
        for j in range(5):
            y=mix(y0,y1,j/4)
            self.l(x0,y,x1,y,M,2,.23)
        self.path([(x0,y1),(x0,y0),(x1,y0)],W,4,.68)

    def flow(self,points,c=A,n=6,r=8,speed=.23,a=1):
        self.path(points,c,r*.8,a*.45)
        for i in range(n):
            self.dot(*along(points,(i/n+self.t*speed)%1),r,c,a)

def short(k,root,data,theme,scene):
    dur,tail,mark,label,hint,anchor,cards=data
    d=ceil((dur+tail)*60-1e-9)/60
    v=tuple(cd.Card(s,t,end,pos,m,color,tuple(lines),tuple((t,) for _ in lines)) for s,t,end,pos,m,color,lines in cards)
    def show(img,add,t,_):
        p=Diagram(img,add,k,t,d,mark,dur,root,theme)
        scene(p)
        y=1340 if anchor=='t' else 425
        if label:
            p.tag(label,514,y-(44 if hint else 0),51,W,sm(t,.0,.28),839)
        if hint:
            lines=hint.split('|')
            for j,line in enumerate(lines):
                p.tag(line,514,y+50+56*(j-(len(lines)-1)/2),47,theme[0],p.q,855)
        cd.draw(img,v,t)
    show.hold_after=tail
    return k,label or str(k),show,d,False,False
