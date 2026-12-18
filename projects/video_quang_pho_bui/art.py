"""Lớp hình của riêng bài Mercury Y. Tất cả vật thể định vị trong khung dọc."""
from functools import lru_cache
from pathlib import Path
from math import pi, sin, cos, atan2, hypot, exp, sqrt
import numpy as np
import cv2
from PIL import Image
from core.engine import blit, text_line, size_of, F_B, F_SB, IMAGE
from core.visual import vector_layer as pen, ease as E, stamp, dots
from core.the_chu import phu_de, ghi_nguon
A = Path(__file__).parent/'assets'
ICE='7eeafa'
GOLD='ffda69'
WHITE='effaff'
ORANGE='ff9857'
LEAF='a1fb94'

def win(t,a,b,f=.24):
    return E(t,a,a+f)*(1-E(t,b-f,b))
def word(img,txt,x,y,sz=38,c=WHITE,a=1,maxw=850,bold=True):
    if a<.002:return
    im=text_line(txt,F_B if bold else F_SB,sz,tuple(bytes.fromhex(c)))
    blit(img,im,x,y,a,min(1,maxw/size_of(im)[0]))
def title(img,s,a=1,y=314,sz=68,x=520):
    if a<.002:return
    im=phu_de(s,size=sz,width=855,stroke=6)
    blit(img,im,x,y+15*(1-a),a,min(1,852/size_of(im)[0]))
def credit(img,s,a=1,y=1175):
    if a<.01:return
    im=ghi_nguon(s,size=27)
    blit(img,im,95+size_of(im)[0]/2,y,a)
def ring(d,x,y,r,c,w=3,a=1,start=0,end=2*pi):
    if a<.001 or r<1 or abs(end-start)<.002:return
    d.line(c,w,*[(x+r*cos(t),y+r*sin(t)) for t in np.linspace(start,end,85)],a=a)
def glow(d,x,y,rx,ry,c,a):
    d.oval(c,x,y,rx,ry,a=a,k=3)
def arrow(d,p,q,c,w=5,a=1):
    if a<.01:return
    x,y=q
    angle=atan2(y-p[1],x-p[0])
    d.line(c,w,p,(x-7*cos(angle),y-7*sin(angle)),a=a)
    with d.group(x,y,r=angle):
        d.shape(c,(3,0),(-22,-12),(-18,0),(-22,12),a=a)
def art(rgb):
    return Image.fromarray(np.clip(rgb,0,255).astype('uint8')).convert('RGBA')
@lru_cache(None)
def field(space):
    rng=np.random.default_rng(544)
    y,x=np.mgrid[:1920,:1080].astype('f')
    r=((x-455)/760)**2+((y-740)/770)**2
    b=np.exp(-r)[:,:,None]
    noise=rng.normal(0,1.5,(1920,1080,1)).astype('f')
    canvas=[4,8,19]+b*([11,17,28] if space else [15,37,47])+noise
    if space:
        for i in range(1350):
            x1,y1=rng.integers(0,[1080,1920])
            k=rng.uniform(.18,.97)
            cv2.circle(canvas,(int(x1),int(y1)),int(1+2*k**12),(170*k,213*k,245*k),-1)
    else:
        for t in range(0,1920,80):
            canvas[t:t+1]+=5
            canvas[:,t:t+1]+=5
    return art(canvas)
def bg(img,u,space=False):
    blit(img,field(space),540,960)
    with pen(img) as d:
        for i in range(28):
            x=(i*619+37+sin(i)*u*4)%1080
            y=(i*493+103-u*(5+i%7))%1920
            glow(d,x,y,4+i%6,4+i%6,ICE,.18+.13*sin(i+u))
def veil(img,a,c='061120'):
    if a>.001:
        with pen(img) as d:d.rect(c,0,0,1080,1920,a=a)
def bench(d,y=1000):
    d.rect('203f50/0d2135/060c1a',0,y,1080,1920-y)
    d.rect('70c7c9',0,y,1080,1,a=.5)
    glow(d,510,y+53,620,73,ICE,.18)

@lru_cache(None)
def globe():
    # Chiếu trực giao bản đồ equirectangular. Không thêm mây hay khí quyển.
    tex=np.asarray(Image.open(A/'PIA17386.jpg').convert('RGB'))
    y,x=(np.mgrid[:1600,:1600].astype('f')-799.5)/798
    r=x*x+y*y
    z=np.sqrt(np.maximum(0,1-r))
    lon=np.arctan2(x,z)
    uv=(lon/(2*pi)+.41)*tex.shape[1]
    lat=(.5+np.arcsin(y.clip(-1,1))/pi)*tex.shape[0]
    pix=cv2.remap(tex,uv,lat,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    light=.048+1.12*np.maximum(0,.55*z-.745*x-.41*y)**.67
    return art(np.dstack((pix*light[:,:,None],255*np.clip((1-r)*380,0,1))))
def mercury(img,t,rad,y=771,x=535,last=False):
    bg(img,t,True)
    with pen(img) as d:
        glow(d,x-rad*.64,y-rad*.62,rad*1.4,rad*1.2,'daa371',.19)
        glow(d,x,y,rad*1.8,rad*1.6,'4678bc',.12)
    blit(img,globe(),x,y,1,rad/798)
    if last:
        # orbite schématique, face éclairée
        with pen(img) as d:
            with d.group(x,y,r=-.35):
                a=2.95-.51*t
                d.line('b4e3ed',2,*[((rad+113)*cos(b),rad*.69*sin(b)) for b in np.linspace(0,pi,96)],a=.48)
                with d.group((rad+113)*cos(a),rad*.69*sin(a),r=.35-.18*t,s=.85):
                    for sign in [-1,1]:
                        with d.group(r=pi if sign<0 else 0):
                            d.rect('8998aa',0,-4,88,8)
                            d.rect('3862aa/172c69',40,-31,103,62)
                            for i in range(6):d.rect('b2c6da',40+i*20,-31,1,62)
                            d.rect('b2c6da',40,0,103,1)
                    d.rect('feeeac/c98338/744221',-29,-40,58,80,k=1)
                    d.oval('fff3d1/767774',0,-40,31,13)
                    d.line(WHITE,3,(0,-42),(0,-68))
                    glow(d,0,-70,18,18,WHITE,.95)
    title(img,'[SAO THỦY]',1,295,76)
    word(img,'BepiColombo' if last else 'Bản đồ từ tàu MESSENGER',520,387,34)
    credit(img,'Màu tăng cường • NASA/JHUAPL/CIW',1,1162)
    if last:credit(img,'Quỹ đạo và tàu minh họa, không theo tỉ lệ',1,1206)
def rock(d,x,y,s=1,a=1):
    stamp(d,_grain,x,y,s=s,a=a)

def _grain(d,x=0,y=0,s=1,a=1):
    with d.group(x,y,s=s):
        d.shape('ffebc4/d19568/754836',(-105,0),(-92,-49),(-43,-81),(27,-96),(82,-57),(102,-13),(87,0),a=a)
        d.shape('ffeacf',(-92,-49),(-43,-81),(27,-96),(-4,-57),a=a*.82)
        d.shape('945037',(27,-96),(82,-57),(102,-13),(41,-33),a=a*.66)
        d.shape('b26a45',(-105,0),(-4,-57),(41,-33),(87,0),a=a*.6)
        for j,c in enumerate(('ffdfb9','723d27')):
            i=np.arange(j,36,2)
            dots(d,c,-74+(97*i*i+13*i)%148,-9-(17*i+11*i*i)%39,1+i%3,a=a*.6)
def dish(d,x,y,s=1):
    stamp(d,_plate,x,y,s=s)

def _plate(d,x=0,y=0,s=1):
    with d.group(x,y,s=s):
        glow(d,0,47,275,47,'00040d',.86)
        d.oval('7495ac/bacee3',0,0,228,41)
        d.oval('2d4152',0,0,215,34)
        d.oval('675349',0,3,178,22)
        for i in range(83):
            loc=(i*89)%302-151
            h=(1-abs(loc)/180)*((i*47)%62)
            rock(d,loc,-h+16,.14+(i%5)*.035)
        d.shape('7695b5/eaf7ff/375978',(-228,0),(-185,49,185,49,228,0),(207,51),(118,94,-118,94,-207,51))
        d.line(WHITE,4,(-228,0),(-185,49,185,49,228,0),a=.72)
