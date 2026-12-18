"""Hạt tiếp đáy khi tốc độ ngang giảm. Các hạt khác tiếp tục trôi."""
from math import exp,sin
import numpy as np
from core.visual import vector_layer, ease, dots
from ..common import water, motes, grain, arrows, note, label, window, R


def khung6(img,add,u,D):
    dive=ease(u,1.96,3.64)
    focus=ease(u,7.35,9.12)
    bed=1400-303*dive
    clock=min(u,2.66)+1.45*(1-exp(-max(0,u-2.66)*.69))
    x=134+116*clock
    r=23+17*focus
    ground=bed+11*(sin(x*.008+.4)+.42*sin(x*.027))
    fall=ease(u,1.08,8.79)
    y=ground-r*.84-(1-fall)*(ground-664)+11*sin(3*u)*(1-fall)
    water(img,u,334-510*dive,bed,570-487*dive,.12-.09*ease(u,.24,2.31))
    with vector_layer(img) as d:
        motes(d,u,417-367*dive,bed-105,60)
        arrows(d,clock,bed-227,1,.91*(1-focus))
        k,i,m,n,j=R
        xx=(k*1290+clock*179)%1290-100
        floor=bed+11*(np.sin(xx*.008+.4)+.42*np.sin(xx*.027))
        yy=floor-3-4*n-8*j-(1-np.minimum(1.,u*(.035+i*.13)))*(m*493+155)
        dots(d,'d99750',xx,yy,3+4*n,.78)
        d.oval('2a1420',x,ground,3*r,.38*r,.7*fall,3)
        grain(d,x,y,r,min(u,8.79),ring=u<8.79)
    label(img,'Hai lớp nước',539,328,window(u,.07,2.02))
    label(img,'Dòng sát đáy',490,576,window(u,3.41,7.11),39)
    note(img,'Hạt bùn phóng đại  /  Mặt cắt minh họa')
