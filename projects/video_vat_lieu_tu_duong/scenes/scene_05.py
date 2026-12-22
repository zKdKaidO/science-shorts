from .art import *

def khung5(img,add,u,D):
    with vector_layer(img) as d:
        paper(d,u)
        if u<9.32:
            light(d,540,1034,'55D1BC',624,620,.64)
            d.oval('EDFFFD/71C8CC',540,1040,402)
            d.oval('235865/13314B',540,1040,386)
            d.oval('0F6273/149395/053757',540,1040,365,k=2)
            i=np.arange(134)
            x=540+np.sin(i*27+u*.16)*np.sqrt(i/135)*330
            y=1040+np.cos(i*27+u*.16)*np.sqrt(i/135)*330
            beads(d,x,y,6+i%12)
            beads(d,x[::3],y[::3],11+i[::3]%15,'68EDE0')
            for j in range(0,130,7):stamp(d,shard,x[j],y[j],.6,r=u+j)
        else:
            stamp(d,plant,540,1194,1.2)
            q=ease(u,12,12.55)
            light(d,235,781,'FFB736',190,171,.74*q)
            d.shape('FFF8AC/FFAB24',(269,647),(145,801),(216,801),(168,919),(320,752),(240,752),a=q)
            if u>12.6:
                d.shape('EDFFFF/59B4C8',(510,665),(510,734),(431,878),(635,878),(562,734),(562,665))
                d.shape('FFA87A/FD6531',(484,787),(455,865),(613,865),(577,787))
                d.rect('60CDA9',497,651,77,24)
            stamp(d,jar,819,897,ease(u,13.07,13.83)*.43)
            i=np.arange(22)
            dots(d,'FFF2BC',239+(i*34+u*80)%604,1428,5)
    if 4.99<u<9.29:caption(img,'Hỗn hợp  ·  phóng đại',540,1534,39)
    if u>14.28:caption(img,'Thu hồi  ·  Làm sạch  ·  Cô đặc',540,1520,41)
