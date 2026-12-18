"""Mở từ ảnh chụp trên tàu, hạ xuống bãi bùn."""
from core.engine import blit
from core.visual import vector_layer, ease, dots
from ..common import photo, water, note, heading, label, motes, turbine, pipe, R, window, shoal


def khung1(img,add,u,D):
    if u < 2.35:
        blit(img,photo(),540-48*u,910-34*u,1,.87+.085*u)
        with vector_layer(img) as d:
            d.rect('002243',0,0,1080,1920,.11)
        note(img,'Ảnh minh họa Kentish Flats • Back ache, CC0')
        heading(img,'ĐIỆN GIÓ [NGOÀI KHƠI]',window(u,0,2.35))
        return
    dive=ease(u,2.68,4.52)
    top=886-1080*dive
    bed=top+1300
    slide=1120*ease(u,3.55,6.33)
    water(img,u,top,bed,drift=slide)
    with vector_layer(img) as d:
        for i,(x,s) in enumerate([(64,.52),(918,.67),(271,.35),(720,.33),(477,1.22)]):
            turbine(d,x-slide,top,s,u+i*2)
        if slide<600:
            pipe(d,477-slide,top+2,bed,28)
        motes(d,u,top+43,bed-43)
        shoal(d,u,1200-slide+u*42,bed-488,.78,.44)
        for j in range(2):
            k,h,m,n,q=R
            x=(k*1530-slide*.36+105*u)%1400-168
            progress=(m+u*.22+j*.29)%1
            y=bed-10-540*(1-progress)**2
            dots(d,'e3ae72',x[:30],y[:30],3+n[:30]*5,.63*(1-j*.7))
        if dive>.92:
            d.oval('f5bf52',518,bed-5,345,72,.47*ease(u,5,6),3)
    label(img,'Bãi Helgoland',520,945,window(u,5.25,8.15),39)
    heading(img,'[?]',window(u,8.14,10.05),736,153)
    note(img,'Mặt cắt minh họa, không theo tỉ lệ')
