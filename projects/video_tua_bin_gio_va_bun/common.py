"""Các đối tượng vẽ trong hệ 1080 × 1920, gốc trái trên."""
from pathlib import Path
from functools import lru_cache
from math import sin, cos, tau, exp
import numpy as np
from PIL import Image
from core.engine import blit, size_of, circle, line
from core.the_chu import ghi_nguon, phu_de
from core.visual import Surface, surface, stamp, vector_layer, dots, ease

ROOT = Path(__file__).resolve().parent
SEA = Surface((ROOT / 'ocean.frag').read_text(encoding='utf8'))
rng = np.random.default_rng(2847)
R = rng.random((5, 164))


def window(t, a, b, d=.26):
    return ease(t, a, a+d) * (1-ease(t, b-d, b))


def water(img, t, top=-140, bed=1160, split=-1, mix=0, drift=0, a=1):
    surface(img, SEA, t=float(t), top=float(top), bed=float(bed), divide=float(split),
            mixing=float(mix), offset=float(drift), opacity=float(a))


def note(img, text, a=1):
    if a > 0:
        im = ghi_nguon(text, 26)
        blit(img, im, 89+size_of(im)[0]/2, 1505, a)


def heading(img, text, a=1, y=310, size=64):
    if a > 0:
        im = phu_de(text, size=size, width=812)
        blit(img, im, 521, y, a, min(1., 875/size_of(im)[0]))


def label(img, text, x, y, a=1, size=34, dark='062136'):
    if a <= 0:
        return
    im = ghi_nguon(text, size)
    w,h = size_of(im)
    with vector_layer(img) as d:
        d.rect(dark,x-w/2-19,y-h/2-12,w+38,h+24,.81*a)
        d.rect('ffce5a',x-w/2-19,y-h/2-12,5,h+24,a)
    blit(img,im,x,y,a)


def motes(d, t, top, bottom, flow=80, a=1):
    k,i,j,m,n = R
    x = (k*1190 + (m+.34)*flow*t)%1190-55
    y = top+(bottom-top)*i+sin(t*.83)*6+11*np.sin(j*11+t*1.4)
    dots(d,'b9ffff',x,y,1+n*2,.28*a)
    dots(d,'f8b466',x[:45],y[:45],2+j[:45]*3,.69*a)


def pebble(d):
    d.oval('ffc144',0,0,2.9,2.9,.28,3)
    d.oval('6b321e',0,.06,1.02,.94)
    d.oval('fff2a0/f8a527/b65b1b',0,-.05,1,.94,k=2)
    d.oval('ffe091',-.18,-.21,.69,.57,.68,3)
    for k,i,j,m,n in R.T[:36]:
        r=.83*k**.5
        d.oval('ffe289' if j<.5 else '9b511c',cos(i*tau)*r,sin(i*tau)*r-.04,.024+m*.081,.018+n*.067,.6)
    d.oval('fffbd4',-.37,-.49,.18,.086,.94)


def grain(d,x,y,r,t,a=1,ring=True):
    stamp(d,pebble,x,y,s=r,r=.34*sin(t*1.5),a=a)
    if ring:
        for j in range(4):
            ang=np.linspace(.39,1.17,14)+j*tau/4+.14*sin(t)
            rr=r*1.39+11+3*sin(3*t)
            d.line('fff3aa',3.6,*zip(x+rr*np.cos(ang),y+rr*np.sin(ang)),a=a*.9)


def blade(d):
    d.shape('87a7b8/fcffff/ebf0ed',(-7,0),(-8,-40),(-21,-63,-13,-117,1,-230),
            (4,-249,7,-251,7,-229),(10,-151,10,-52,8,0),k=1)
    d.shape('ed7046',(-3,-201),(7,-203),(7,-221),(0,-220))
    d.line('ffffff',2,(-8,-38),(-16,-89,2,-229),a=.8)


def tower(d):
    d.shape('95b7c3/fcfcf5/829ba9',(-12,0),(12,0),(20,300),(-20,300),k=1)
    d.rect('a8560c/ffce40/c67714',-21,273,42,58,k=1)
    d.rect('2e5059',-32,272,64,6)
    for i in range(-30,31,15):
        d.rect('b97720',i,260,2,13)
    d.rect('fdb138',-32,259,64,3)
    d.rect('a7c3cf/f2f7f5/849cac',-16,-13,56,27)
    d.rect('c5432f',24,-12,11,7)


def turbine(d,x,y,s,t,a=1,aspect=1):
    with d.group(x,y,s=s):
        stamp(d,tower,0,-330,a=a)
        with d.group(-8,-330,s=aspect,sy=1):
            for i in range(3):
                stamp(d,blade,0,0,r=.72*t+tau*i/3+.35,a=a)
        d.oval('ffffff/c3d5df/6f8493',-8,-330,17,17,a,2)
        d.oval('e3ffff',0,1,62,5,.54*a,3)


def pipe(d,x,top,bed,r):
    d.oval('011824',x,bed,3*r,.4*r,.88,3)
    d.rect('1a333c/4d7477/122b3d',x-r,top,2*r,bed-top,k=1)
    d.rect('7b471b/e7a424/795123',x-r,top,2*r,(bed-top)*.19,k=1)
    for i in range(1,7):
        yy=top+(bed-top)*i/7
        d.rect('001320',x-r,yy,2*r,3,.58)
        d.rect('9dd9cf',x-r,yy+4,2*r,2,.23)
    d.oval('2c5256',x,bed,r,.13*r)
    for k,i,j,m,n in R.T[:36]:
        xx=x+r*(k-.5)*2.65
        d.oval('91836b/4f4940/2c3437',xx,bed+(i-.4)*r*.45,r*(.09+.17*j),r*(.06+.08*m))


def arrows(d,t,y,speed=1.,a=1.,bend=18,span=1080,left=0,shade='b6fbff'):
    # Các đầu mũi tên bám theo tiếp tuyến của chính đường dòng.
    for j in range(3):
        f=(t*(.22+j*.023)*speed+j*.34)%1
        x=left+span*f
        phase=(x-left)*.008+j*2
        yy=y+(j-1)*66+bend*sin(phase)
        alpha=a*window(f,0,1,.13)
        if alpha<=0: continue
        xs=np.linspace(x-148,x,15)
        d.line(shade,np.linspace(1,6,15),*zip(xs,y+(j-1)*66+bend*np.sin((xs-left)*.008+j*2)),a=.8*alpha)
        with d.group(x,yy,r=np.arctan(.008*bend*cos(phase))):
            d.shape(shade,(-13,-13),(15,0),(-13,13),(-7,0),a=alpha)


def shoal(d,t,x,y,s=1,a=.5):
    for j in range(6):
        with d.group(x-(j%3)*123,y+(j//3)*76+21*sin(j*8+t),s=s*(.72+.21*cos(j))):
            d.oval('072338',0,0,45,13,a)
            d.shape('072338',(-29,0),(-63,-18+6*sin(t*7+j)),(-59,19),a=a)
            d.shape('072338',(-18,-8),(-31,-24),(12,-10),a=a)
            d.oval('a8eee0',29,-4,2,a=a)


@lru_cache(None)
def photo():
    with Image.open(ROOT/'assets/goc/Kentish_Flats_Offshore_Wind_Farm.jpg') as im:
        return im.crop((2050,310,3540,2850)).convert('RGBA')
