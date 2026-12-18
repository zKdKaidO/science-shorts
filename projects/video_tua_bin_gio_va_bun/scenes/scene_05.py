"""Vệt trộn mở rộng theo gió rồi thu hẹp phía xuôi gió."""
import numpy as np
from core.visual import vector_layer, dots, ease
from ..common import water, pipe, arrows, turbine, window, motes, note, label, R


def khung5(img,add,u,D):
    enter=ease(u,.48,1.94)
    move=ease(u,8.74,10.94)
    weak=ease(u,10.45,12.74)
    mix=.12+.86*ease(u,5.05,7.64)-.90*weak
    top=779-350*enter+236*move
    mid=top+242
    px=497+1055*enter-1330*move
    water(img,u,top,mid+490,mid,mix,drift=move*131)
    # Giảm tốc vệt gió mà không đảo hướng.
    clock=u-.72*max(0,u-11.2)
    with vector_layer(img) as d:
        motes(d,u,top+35,mid+376,46)
        if px<1150:
            turbine(d,px,top,1.,u,aspect=.59)
            pipe(d,px,top+3,mid+490,23)
        arrows(d,u,top-243,1.14,.94,13,px+80,-80,'0b527a')
        if px<1010:
            arrows(d,clock,top-243,.89,.94-.23*weak,9,1030-px,px+93,'0b527a')
        k,i,m,n,j=R
        xx=(k*1220+70*u)%1220-50
        yy=mid+(i-.5)*239+(np.sin(xx*.018-u*2+j*2)*100+73*np.sin(m*6+u*1.9))*mix
        dots(d,'acffee',xx[:80],np.maximum(top+27,yy[:80]-64),2+4*n[:80],.74)
        dots(d,'7cbfff',xx[80:],yy[80:]+64,2+4*n[80:],.89)
        for j in range(4):
            a=window(u,5.71,9.62)
            phase=np.linspace(.2,5.3,42)+u*1.87
            xx=165+245*j+81*np.cos(phase)
            yy=mid+135*mix*np.sin(phase)
            d.line('fff8ca',np.linspace(.5,6,42),*zip(xx,yy),a=a*.84)
            d.oval('fff8ca',xx[-1],yy[-1],8,a=a)
    label(img,'Nước ít mặn',502,mid-125,window(u,2.04,5.53))
    label(img,'Nước mặn hơn',502,mid+151,window(u,3.51,5.53))
    label(img,'Trộn mạnh hơn',515,995,window(u,6.55,8.91))
    label(img,'Vùng khuất gió',715,267,window(u,10.62,D))
    note(img,'Mặt cắt minh họa ở vùng cửa sông')
