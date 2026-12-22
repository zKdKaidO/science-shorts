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

from core.cong_thuc import draw_formula
C='61F7FD'
Y='FFCE54'

def boat(d):
    d.oval('021D34',0,75,349,34,.53)
    for i in [-170,-138]:
        d.rect('FFD057/DF5928',i,-171,28,107)
        d.rect('311E2A',i,-181,28,28)
    d.rect('EEF6FF/83A7B6',-182,-120,347,108)
    for i in range(8):
        d.rect('033454/1C7881',-157+i*41,-90,23,34)
    d.shape('E8FFFF/95B5CE',(-73,-116),(-102,-188),(142,-188),(124,-113))
    for i in range(6):
        x=-78+i*35
        d.rect('286582/0D2645',x,-174,26,38)
        d.line('9DCEDA',3,(x+4,-150),(x+15,-170))
    d.rect('FFD266/D06129',-113,-203,260,16)
    for x in [-48,66]:
        d.line('E7FDFF',7,(x,-199),(x,-304))
        d.line('F9F9F0',8,(x-38,-261),(x+38,-261))
        d.oval('FFFDE2/8AB4D6',x,-303,26)
    d.line('E1F7FF',8,(-240,-42),(-240,-170),(-324,-90))
    d.line('E1F7FF',4,(-321,-90),(-321,-46))
    d.rect('FFAF35',-343,-62,44,28)
    for x in range(-318,335,27):
        d.line('FFFFFF',3,(x,-88),(x,-23))
    d.line('E5FFFF',4,(-317,-86),(334,-86))
    outline=((-361,-46),(149,-46),(219,-83),(379,-86),(316,33),(245,91),(170,100),(-233,90),(-320,38))
    d.shape('FF8851/ED4829/861D37',*outline)
    d.line('FFF0C8',11,*outline[:4])
    d.shape('273550/08172C',(-329,21),(322,20),(280,68),(189,99),(-241,93))
    d.rect('253C4B',-62,89,124,27)
    d.rect(C,-50,112,100,11)
    for x in range(-204,252,55):
        d.oval('FCF4DE',x,-16,11)
        d.oval('0C2338',x,-16,7)

def sea(d,t,x=540,s=.53,y=785,tilt=0):
    sky(d,t,'040921/29366A/E36252')
    light(d,842,y,'FF9060',519,310,.97)
    d.oval('FFF6B6/FF9360',837,y,82)
    d.rect('0B7399/073C6A/030C29',0,y,1080,1950-y)
    for i in range(7):
        z=i*197+35*sin(t+i)
        d.shape('4EEAFF/0B3D69',(z,y),(z+83,y),(z-75,1620),(z-410,1620),a=.084)
    stamp(d,boat,x,y+4*sin(t*2),s,r=tilt)
    light(d,x,y+117*s,C,86,41,.72)
    pts=[(i,y+6*sin(i/29+t*2)+5*sin(i/64-t)) for i in range(-32,1140,15)]
    d.line('ACFAFF',6,*pts)
    i=np.arange(48)
    dots(d,'B0FBFF',(i*334-57*t)%1160,y+10+i*57%133,6+i%16,.34,2)
    dots(d,'A2F3FF',(i*334+24*np.cos(i+t))%1080,y+125+i*137%1130,i%3+1,.51)
    return y+s*118

def bed(d,y=1460,m=0):
    d.shape('BE945F/583F48/180F28',(-400,y+940*m),(1480,y-940*m),(1480,2600),(-400,2600))
    for j in range(4):
        pts=[(x,y-(x-540)*m+j*77+(7*j*cos(x/90) if j else 0)) for x in range(-50,1180,52)]
        d.line(('FFDB90','DE9655','854642','402944')[j],6+j*5,*pts)
    i=np.arange(117);x=i*173%1110
    dots(d,'FCD377',x,y-(x-540)*m+24+i*313%462,3+i%6,.47,3)

def ray(d,p,v,c,w=6,a=1):
    d.line(c,w*4,p,v,a=a*.1)
    d.line(c,w,p,v,a=a)

def ping(d,x,y,r=1,back=False):
    col=Y if back else C
    light(d,x,y,col,131*r,98*r,.8)
    for i in range(3):
        w=r*(43+i*39);z=y+(1 if back else -1)*i*26
        d.line(col,9-i,(x-w,z),(x,z+(-1 if back else 1)*w*.42,x+w,z),a=1-.23*i)
    d.oval('FFFFFF',x,y,11*r)

def note(img,txt,x,y,sz=46):
    blit(img,ghi_nguon(txt,size=sz),x,y)
