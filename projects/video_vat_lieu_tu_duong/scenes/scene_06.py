from .art import *
from .scene_01 import pair

def bin_used(d):
    d.shape('9ABFCB/5A857F/0C4549',(-105,-77),(105,-77),(82,124),(-82,124),k=1)
    d.rect('E7F4CB/549EA9',-124,-103,248,26)
    d.line('AFE9D5',15,(-45,-99),(-45,-122),(45,-122),(45,-99))
    for j in [-1,0,1]:d.line('C2FFF7',8,(j*45,-43),(j*40,88),a=.66)
    for j in [-1,1]:d.oval('082632',j*69,125,21)

def khung6(img,add,u,D):
    names=['Nguồn gốc','Sản xuất','Sau sử dụng']
    with vector_layer(img) as d:
        if u<2.87:
            pair(d,9+u)
            stamp(d,leaf,539,990,.52,r=.2)
        else:
            paper(d,u)
            for j,fn in enumerate([oil,plant,bin_used]):
                x=210+j*329
                a=ease(u,2.83+j*.19,3.36+j*.19)
                high=1. if (3.92<u<5.76 and j==0 or 5.76<=u<8 and j==1 or 8<=u<10.97 and j==2 or 10.97<=u<14.58 and j==0 or u>=14.58 and j>0) else .33
                light(d,x,1045,'49FFB6' if not j else 'FBC461',264,333,high*.73)
                d.oval('092939/0A4150',x,1053,154,154,a=.94*a)
                if j==0 and u>11.63:fn=sugar
                stamp(d,fn,x,1053+(21 if j==1 else 0)+7*sin(u*2+j),[.87,.42,.84][j]*a,a=.47+.53*high)
    if u>=3.8:
        for j,x in enumerate([210,539,868]):
            caption(img,names[j],x,1290,36)
            if u>12.23 and j==0:caption(img,'Từ đường',x,1412,36)
            elif u>17.4 or u<12.23:caption(img,'?',x,1411,64)
