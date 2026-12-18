from ..art import *
from ..spec import optics, chart

def khung6(img,add,u,D):
    bg(img,u)
    if u<5.55:
        with pen(img) as d:optics(d,u,True)
        title(img,'[GIA NHIỆT] TRONG CHÂN KHÔNG',1,261,48)
        word(img,'Máy dò',792,715,36,ORANGE,E(u,2,2.54))
        credit(img,'Minh họa • Hồng ngoại được tô màu')
        veil(img,E(u,5.27,5.55))
    else:
        chart(img,E(u,5.59,7.16),E(u,6.94,8.12))
        title(img,'[CÁC DẤU HIỆU] HIỆN RA',E(u,6.21,6.71),288,56)
        veil(img,1-E(u,5.55,5.84))
