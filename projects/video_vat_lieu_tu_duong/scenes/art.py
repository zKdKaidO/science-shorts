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

def paper(d,t):
    sky(d,t,'021925/093937/031820')
    light(d,385,1082,'208878',791,669,.51)
    d.rect('135354/042431/030B1B',0,1310,1080,730)
    d.line('77CCAB',2,(0,1310),(1080,1310),a=.43)

def shard(d):
    d.shape('FFFFFF/9CD9EA',(-31,-7),(-5,-28),(27,-13),(30,11),(0,26),(-30,15))
    d.shape('FFFFFF/BBEBED',(-31,-7),(-5,-28),(27,-13),(-3,5))
    d.shape('80AEC9',(-3,5),(27,-13),(30,11),(0,26))

def jar(d):
    d.oval('031B23',0,14,214,36,.79)
    d.oval('58BDAB/102D3D',0,3,172,26)
    d.oval('69F1F1',0,-7,141,17)
    wall=((-112,-501),(-112,-447),(-166,-423,-166,-367),(-166,-45),(-166,7,-121,9),(121,9),(166,7,166,-45),(166,-367),(166,-423,112,-447),(112,-501))
    d.shape('B2FFFF/31576B/C5FFF8',*wall,a=.49,k=1)
    d.line('D9FFFF',6,*wall)
    d.shape('F2FAFF/BFECFA/80ABB6',(-152,-232),(-50,-285,152,-229),(150,-29),(101,10,-152,-22))
    for j in range(117):
        x=j*137.508%264-132
        y=-50-(j*51.72)%207+abs(x)*.21
        stamp(d,shard,x,y,.4+.39*(j%5)/5,r=j*2.1)
    d.line('F3FFFF',20,(-92,-424),(-137,-408,-137,-361),(-137,-84),a=.65)
    d.line('F4FDFF',8,(136,-367),(136,-130),a=.83)
    d.rect('1E2734/101621',-130,-518,260,63)
    d.rect('427281/172D3C/0A1825',-132,-565,264,92,k=1)
    for x in range(-125,127,14):d.rect('7DB2BF',x,-558,5,81,.54)
    d.oval('92B8BF/132D3D',0,-564,132,17)
    d.rect('FFA448/FFD473/D77D2A',-130,-476,260,15,k=1)

def leaf(d):
    d.shape('CFF970/52BB58/12785C',(-206,119),(-212,-92,-60,-169,226,-122),(162,78,26,205,-206,119))
    d.shape('338E49/0C5C49',(-206,119),(-16,-3,75,-56,226,-122),(156,66,34,212,-206,119),a=.76)
    d.line('E7FF9A',9,(-272,167),(-98,50,41,-21,226,-122))
    for j in range(5):
        x=j*67-143;y=-.56*x
        d.line('B4EC77',4,(x,y),(x-17,y-62,x+18,y-123+j*11))
        d.line('BAF38A',4,(x,y),(x+47,y+21,x+107,y-5))

def oil(d):
    d.shape('0D2732/070C17/3E4145',(0,-149),(0,-129,-106,-24,-106,32),(-106,177,106,177,106,32),(106,-24,0,-129,0,-149))
    d.line('FDC88C',7,(0,-149),(-23,-91,-106,-16,-106,32),(-106,175,106,175,106,32),(106,-24,0,-129,0,-149))
    d.oval('FFFFFF/BECEDF',-52,23,15,30,.86)
    d.line('859BAC',6,(17,113),(98,89,82,13))

def sugar(d):
    for x,y,a in [(-62,14,-.16),(65,23,.17),(2,-93,.05)]:
        with d.group(x,y,a):
            d.shape('FAFFFF/D6E6EB',(-62,-23),(17,-1),(17,85),(-62,65))
            d.shape('B4DBE7/77A3BF',(17,-1),(68,-34),(68,54),(17,85))
            d.shape('FFFFFF',(-62,-23),(-7,-53),(68,-34),(17,-1))
            i=np.arange(56)
            dots(d,'689DB1',i*23%69-57,i*39.28%65-15,1+i%3,.34)

def plant(d):
    d.oval('061D24',0,145,393,51,.72)
    for i in [-242,-182]:
        d.rect('D9EFFF/789CA2/193445',i,-289,48,351,k=1)
        for j in range(4):d.rect('FF8E52/D93A27',i,-301+58*j,48,27)
    for x,y in [(72,-199),(228,-107)]:
        d.line('91B5C0',25,(x,-65),(x,-253),(x-146,-253),(x-146,51))
        d.oval('B0EEE8/376680',x,y,77,48)
        d.rect('D4F7F8/7C9CB1/223849',x-77,y,154,331+y*-1-204,k=1)
        for a in (y+18,76):d.rect('FFBC4A/CF5D32',x-77,a,154,12)
        d.line('EEF7FF',7,(x-54,y+8),(x-54,97),a=.62)
    d.shape('437888/1F4157',(-328,128),(-328,-98),(-197,-161),(-197,-98),(-68,-161),(-68,-98),(60,-161),(60,128))
    for i in range(3):
        x=-328+i*129
        d.line('91FFD8',7,(x,-98),(x+129,-161))
        d.rect('FFEAA2/FFA447',x+15,-37,90,53)
        d.rect('294858',x+57,-37,6,53)
        d.rect('0B283A',x+19,54,79,74)
    d.rect('AEE1D1/4B7576',-364,126,721,24)

def sphere(d,k):
    d.oval(('CCDDE5/354659/0A1826','FFEEE0/FF624E/88141B','FFFFFF/CFDFE7/7999B1')[k],0,0,46,k=2)
    d.oval('FFFFFF',-13,-16,12,8,.55)

def atom(d,x,y,k=0,s=1):stamp(d,sphere,x,y,s,args=(k,))

def caption(img,txt,x=540,y=1487,sz=42):
    blit(img,ghi_nguon(txt,size=sz),x,y)
