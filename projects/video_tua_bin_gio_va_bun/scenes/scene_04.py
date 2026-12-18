"""Dòng tách sau trụ. Một số hạt bùn được đưa lên."""
import numpy as np
from core.visual import vector_layer, ease, dots
from ..common import water, grain, note, heading, pipe, window, motes, R


def khung4(img,add,u,D):
    slide=253*ease(u,5.2,7.5)
    px=357-slide
    water(img,u,-302,1167,drift=slide)
    with vector_layer(img) as d:
        motes(d,u,85,1120,120)
        for j in range(11):
            s=np.linspace(-.36,1.05,52)
            x=s*1080
            yy=432+j*51+62*np.exp(-((x-px)/149)**2)*np.sign(j-4.5)
            yy+=32*np.sin(x*.009-u*2+j)*np.clip((x-px)/230,0,1)
            d.line('86e8ec',3,*zip(x,yy),a=.32)
            xx=(u*278+j*236)%1370-180
            trail=np.linspace(xx-121,xx,10)
            d.line('cffaf8',np.linspace(.3,6,10),*zip(trail,np.interp(trail,x,yy)),a=.68)
        pipe(d,px,-260,1167,94)
        for j in range(4):
            q=ease(u,1.32+j*.31,2.68+j*.29)
            ang=np.linspace(0,8.6,58)
            rr=np.linspace(1,.12,58)*(151-j*15)*q
            phase=ang-2.84*u+j*1.9
            cx=px+239+(j%2)*274+36*np.sin(2*u+j)
            cy=738+(j//2)*222+sinus(u,j)
            if q>.02:
                d.line('b2efff',np.linspace(1,8,58),*zip(cx+rr*np.cos(phase),cy+.76*rr*np.sin(phase)),a=.71*q)
        k,i,m,n,j=R
        dt=np.maximum(0,u-3.07-1.5*i)
        ang=dt*2.82
        xx=px+157+292*k+dt*78+np.sin(ang)*89
        yy=1158-n*18-(58+162*m)*dt+47*(np.cos(ang)-1)
        dots(d,'f6b668',xx,yy,3+7*j,.82*ease(u,2.9,3.74))
        f=ease(u,0,5.54)
        x=123+493*f+128*ease(u,6,9)
        y=493-102*np.sin(f*3.2)+103*ease(u,6,9)
        # Hạt đi vòng qua phía gần máy của trụ, phóng to khi đến gần người xem.
        near=np.exp(-((x-px)/102)**2)
        grain(d,x,y+near*126,26+21*near+22*ease(u,5.46,6.9),u)
    heading(img,'[XOÁY] SAU CHÂN TRỤ',window(u,1.53,5.32))
    heading(img,'[?]',window(u,5.53,D),329,108)
    note(img,'Minh họa dòng nước quanh trụ')


def sinus(t,j):
    return 37*np.cos(1.7*t+j)
