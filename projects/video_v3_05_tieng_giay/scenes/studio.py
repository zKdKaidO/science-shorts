"""Shared stage for parallel shooting and contact microscopy. All coordinates are in px."""
from math import pi, tau, sin, cos, exp, floor
from core.visual import vector_layer, dots, stamp, ease
from core.engine import text, blit, F_SB
import numpy as np

AQUA="65F8E4"
FIRE="FFA449"
MILK="FFF8DC"
SUN="FFE084"
ICE="ACEAFF"
INK="07152E"

def glow(d,x,y,w,h,c,a=1):
    d.oval(c,x,y,w,h,a=a,k=3)

def dark(d,x,y,w,h,a=.75):
    glow(d,x,y,w,h,'01091C',a)

def ambient(d):
    d.rect("08122B/122D49/03102A",0,0,1080,1920)
    glow(d,770,1070,980,830,"007997",.56)
    glow(d,95,430,480,1170,"27387B",.32)
    for i in range(7):
        d.line("81C8FF",1.4,(-640+395*i,-40),(-1320+395*i,1940),a=.055)
    for j in range(7):
        for i in range(4):
            d.rect("BBD5E5",39,36+280*j+14*i,17 if not i else 8,2,.22)
    for i in range(4):
        d.line("4B8CAD",2,(-65,1470+i*130),(1120,1335+i*130),a=.15)
    rng=np.random.default_rng(932)
    dots(d,"B5ECFD",rng.uniform(10,1070,70),rng.uniform(20,1890,70),rng.uniform(.5,2.4,70),.23)

def lab(d,u):
    stamp(d,ambient,0,0)
    glow(d,135+86*cos(u*.47),1235+67*sin(u*.83),480,450,"1A698B",.22)
    glow(d,952-153*cos(.34*u),985,390,368,"296999",.29)

def pane(d,x,y,sz=1):
    stamp(d,pane_static,x,y,s=sz)

def pane_static(d):
    d.shape("236282/143653/071D35",(-575,-65),(460,-65),(575,0),(-473,0))
    d.shape("4BA1C3/083655/285579",(-473,0),(575,0),(575,61),(-473,61))
    d.shape("5596BD/102A47",(-473,0),(-575,-65),(-575,-4),(-473,61))
    d.line("91EFF8",3,(-575,-65),(-473,0),(575,0),a=.83)
    d.line("4297B6",2,(-575,-4),(-473,61),(575,61),a=.84)
    for t,w in [(-422,56),(-357,15),(59,13),(207,109),(329,27),(377,6)]:
        d.shape("CDFBFE",(t,0),(t+36,0),(t+36-w,61),(t-w,61),a=.09)
    d.line("D5FFFF",1.7,(-468,8),(570,8),a=.24)
    glow(d,252,0,273,19,"4EF3ED",.56)

def ripple(d,x,y,t,c=FIRE,s=1):
    # An outward wavefront emitted once, only at the point of contact.
    for j in range(3):
        q=(t-.125*j)/.70
        if 0<q<1:
            a=sin(pi*q)
            r=(36+226*q)*s
            d.line(c,6*s,(x-r,y),(x-r,y-68*q,x+r,y-68*q,x+r,y),(x+r,y+68*q,x-r,y+68*q,x-r,y),a=a*.64)
            glow(d,x,y,130*s,28*s,c,a*.53)

def signal(d,x,y,w,h,t,regular=True,phase=0):
    # The samples illustrate shape. Their display speed is not a sample rate.
    tt=np.arange(123)/122
    angle=tau*(tt*6-1.8*t+phase)
    v=np.sin(angle)
    if not regular:
        v=(v+.7*np.cos(angle*4.6)+.6*np.sin(angle*6.9))*np.sin(angle*.52)*.55
    pts=np.column_stack((x+w*tt,y+v*h))
    d.line(FIRE if regular else AQUA,5,*pts)
    d.line("F7FFFF",2,*pts,a=.3)

def bar(d,x,y,w,h,c):
    d.rect(c,x,y,w,h)
    d.rect("FFFFFF",x,y,w,1.5,a=.46)

def lens(d,x,y,s=1):
    stamp(d,camera,x,y,s=s)

def camera(d):
    # Box camera looking up at the underside of the glass.
    d.shape("91A7CA/324765/172A48",(-158,137),(-133,111),(134,111),(159,137),(159,256),(151,265),(-145,265),(-158,249))
    d.rect("1A3450",-156,146,313,105)
    d.rect("09203B",-107,156,177,88)
    d.rect("122C48",-102,162,167,76)
    for x in [-143,-130,89,101,113,125,137]:
        d.rect("081829",x,169,6,48)
    for z in [-144,145]:
        for h in [136,242]:
            d.oval("D7E0F3/345674",z,h,5)
    d.oval(FIRE,126,136,6)
    d.rect("09182E/577894/102039",-77,50,154,74,k=1)
    for v in [62,71,85,98]:
        d.rect("09192C/789FB6/07172A",-90,v,180,7,k=1)
    d.oval("A6E7FC/253C5A",0,34,98,15)
    d.rect("162B4A/8EABCF/122039",-98,21,196,32,k=1)
    for v in np.arange(-90,91,9):
        d.rect("051630",v,26,2.5,25,a=.6)
    d.oval("D5F8FF/1F5672",0,20,98,16)
    d.oval("0B3557",0,20,87,12)
    d.oval("AAFFFE/5799ED/101C36",0,20,66,9,k=2)
    d.rect("101C35/4E6485/0A1932",-40,264,80,45,k=1)
    d.rect("446B8A/0E1C36",-106,306,212,15)

def label(img,word,x,y,c=MILK,size=47,a=1):
    blit(img,text(word,F_SB,size,tuple(bytes.fromhex(c))),x,y,a)
