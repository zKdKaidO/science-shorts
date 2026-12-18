from ..art import *
from ..spec import optics, chart

def khung5(img,add,u,D):
    bg(img,u)
    if u<5.65:
        r=u>=3.32
        with pen(img) as d:
            optics(d,u-3.32 if r else u,False,r)
        title(img,'[TIA X]' if not r else 'ÁNH SÁNG [HẮT LẠI]',1,276,57)
        if not r:
            p=E(u,1.6,2.05)
            word(img,'Fe',522,544,117,GOLD,p)
            word(img,'Hàm lượng thấp',527,1050,48,GOLD,p)
        credit(img,'Sơ đồ minh họa')
        veil(img,win(u,3.13,3.51,.19)+E(u,5.51,5.65))
    else:
        title(img,'[KHOÁNG VẬT] NÀO?',1-E(u,D-.35,D-.12),280,60)
        chart(img,E(u,5.65,6.65),E(u,6.08,6.57),True)
        with pen(img) as d:
            for j in range(7):
                x=229+99*j
                k=E(u,6.5+.18*j,6.87+.18*j) if j in (0,2,3,5) else 0
                rock(d,x,1118,.36,1-k*.82)
                d.line('fb896e',6,(x-26,1124),(x+25,1071),a=k)
        veil(img,1-E(u,5.65,5.81))
