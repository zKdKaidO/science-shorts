from math import sin,cos,pi,tau,sqrt
import numpy as np
from core.visual import vector_layer,stamp,dots
from core.engine import blit
from core.the_chu import ghi_nguon

def ease(t,a,b):
    z=min(1.,max(0.,(t-a)/(b-a)))
    return z*z*(3-2*z)

def label(img,s,x=525,y=1480):
    blit(img,ghi_nguon(s,size=32),x,y)

def light(d,x,y,c,w,h=None,a=.5):
    d.oval(c,x,y,w,h,a=a,k=3)

def sky(d,t,c='061329/092C4D/030F26'):
    d.rect(c,0,0,1080,1920)
    light(d,530,1080,'197C9B',900,800,.36)
    i=np.arange(88)
    dots(d,'B7F7FF',(i*277.13+12*np.sin(t+i))%1080,(i*413-14*t)%1920,1.2+i%4*.55,.27)

def beads(d,x,y,r,col='FFBB42'):
    dots(d,'502414',x,y,r*1.15,.42)
    dots(d,col,x,y,r)
    dots(d,'FFFAD1',x-r*.26,y-r*.32,r*.46,.94)


def ridge(d):
    for j,(y,c) in enumerate([(735,'487F94/144569'),(848,'2D7376/0F3340')]):
        for i in range(-1,6):
            x=i*300+j*70
            h=130+65*cos(i*5+j)
            d.shape(c,(x-320,y+180),(x-60,y-h+60),(x,y-h),(x+82,y-h+85),(x+340,y+180))
            d.shape('122947',(x,y-h),(x+82,y-h+85),(x+340,y+180),(x+38,y+44),a=.55)
            if j==0:d.shape('DBF2F1/86C6CF',(x-100,y-h+100),(x,y-h),(x+100,y-h+102),(x+41,y-h+81),(x+8,y-h+110),(x-19,y-h+63))
    d.rect('57965E/1C6154/143E45',-400,880,1880,465)
    for i in range(94):
        x=(i*151.3)%1140-30;y=880+(i*89)%410
        h=(y-690)*(.17+.067*sin(i))
        d.oval('083E41',x+12,y,h*.7,h*.13,.45)
        for j in range(3):
            w=h*(.34-.065*j);z=y-h*j*.24
            d.shape('83C873/10574B/093D3D',(x-w,z),(x,z-h*.61),(x+w,z))
    for j in [0,1]:
        c='F3CF89' if not j else '63EEDD/23BFD0/0E93B6'
        path=((475,875),(1240,929,-346,1050,515,1155),(740,1183,773,1254,758,1370),(95,1380),(109,1227,282,1236,411,1186),(-298,1015,1060,935,427,875))
        with d.group(480,870,s=1.08 if not j else 1,sy=1,anchor=(480,870)): d.shape(c,*path)
    d.shape('1BC0CC/0C7FB1/061D42',(-300,1290),(75,1310),(265,1260),(582,1289),(828,1260),(1470,1322),(1470,2250),(-300,2250))
    for i in range(55):
        d.oval('ABFBF4',i*391%1325-70,1320+i*127%489,10+i%6*9,1+i%3,.29)

def river(d,t,salt=1,flow=1):
    sky(d,t)
    light(d,687,715,'FFAF59',555,418,.93)
    d.oval('FFFAC3/FFB049',692,721,108)
    with d.group(540,1140,s=1.03+.026*sin(t*.56),anchor=(540,1140)):
        stamp(d,ridge,0,0)
        light(d,442,1330,'55FFF5',270+flow*245,85+120*flow,.73)
        i=np.arange(33)
        q=(t*.26+i*.618)%1
        x=np.interp(890+400*q,np.arange(890,1300,20),[580,643,630,578,509,435,364,304,258,232,228,250,300,385,476,528,518,490,469,455,447])
        y=890+q*400
        x+=np.sin(i*2.4)*q*25
        dots(d,'D8FFF6',x,y,7+q*15,.72,2+q*2)
        if salt>0:beads(d,x[::2],y[::2],(6+q[::2]*4)*salt)
        i=np.arange(42)
        z=(t*.23+i*.618)%1
        x=452+(i%9-4)*(13+103*z)
        y=1215+z*462
        if salt>0:beads(d,x,y,(6+8*z)*salt)
        dots(d,'B2F6FF',x+12,y+23,13+25*z,.45,2+z)

def glass(d,t,f,jet=0,steam=0):
    sky(d,t)
    light(d,542,1140,'0089AB',672,610,.7)
    d.oval('03152B',546,1448,427,84,.8)
    d.oval('3F939C/0B3956',540,1441,315,54)
    d.shape('CAFAFF/336084/C4F9FF',(228,796),(852,796),(792,1405),(777,1486,302,1486,288,1405),a=.32,k=1)
    d.oval('032845/69BDD5',540,795,312,54)
    y=1170-295*f;w=298-(y-796)*.097
    d.shape('3EE6E9/108ABB/074481',(540-w,y),(540+w,y),(779,1384),(773,1455,303,1455,301,1384))
    d.oval('B7FFFC/24CEE0',540,y,w,43)
    if jet>0:
        d.shape('B0FFFA/11BDEA/C4FFFD',(155,645),(541,608,566,y),(512,y),(466,677,159,681),a=jet,k=1)
        d.shape('E4FCFF/6CA7C9',(-20,538),(184,640),(162,697),(-20,778),a=jet)
        d.line('FFFFFF',6,(-20,538),(184,640),(162,697),a=jet)
        for i in range(3):
            q=(t*1.7+i/3)%1
            d.oval('ECFFFF',538,y,144*q,31*q,(1-q)*jet)
            d.oval('34C2D9',538,y,132*q,27*q,(1-q)*jet)
    i=np.arange(30)
    beads(d,351+i%6*75+16*np.sin(2*t+i),y+53+((i//6+.3)/5)*(1320-y)+13*np.sin(t*3+i),np.full(30,11.))
    d.line('DBFFFF',9,(228,798),(287,1401),(292,1487,786,1487,793,1401),(852,798),a=.88)
    d.line('F1FFFF',9,(228,800),(242,727,826,727,852,800),(850,868,227,868,228,800))
    d.line('E0FFFF',24,(272,856),(321,1343),a=.5)
    d.line('E0FFFF',9,(805,898),(771,1280),a=.8)
    if steam:evap(d,t,539,y,217,380,steam)

def evap(d,t,x,y,w,h,a=1):
    i=np.arange(38)
    q=(t*.41+i*.618)%1
    dots(d,'8DFCFF',x+w*np.sin(i*8)+21*np.cos(q*8+i),y-h*q,(4+i%6)*np.sin(q*pi),a,17*np.sin(q*pi))
