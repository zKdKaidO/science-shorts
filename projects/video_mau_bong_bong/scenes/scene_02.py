from .scene_01 import *

@directed
def scene(p):
    k,t,u,q=p.k,p.t,p.u,p.q
    bed(p,'060b19/162443/080c1b')
    if k==1 or (k==12 and u>.43):
        if k==12 or u<.51:plate(p,'soap','Dietmar Rabich  ·  CC BY-SA 4.0',2050,(.46,.444),.05)
        else:plate(p,'film','Simon Raffy  ·  CC BY 4.0',1286,(.50,.43),.11)
    elif k in (2,9,10):
        r=sm(t,p.at-.6,p.at+1.7) if k==10 else 0
        z=(t*.14 if k==2 else 1.8+u*5.55 if k==9 else 2.6)
        surface(p.img,FILM,t=float(z),skew=float(r))
        model(p,'Mô phỏng tua nhanh' if k==9 else 'Mô phỏng',301)
        if k!=10:
            for s in (-1,1):
                arrow(p,505+408*s,741,505+334*s,741,W,a=q if k==2 else 1,w=6)
            p.dot(506,741,17,W,1 if k==9 else q,3)
        if k==10:
            p.tag('Cùng độ dày',553,1145,32,B)
            arrow(p,850,644,814-102*r,722,W)
    elif k in (3,4,6,7):
        thin(p);model(p,'Phóng đại',807)
    elif k==5:
        trace(p,pi*sm(u,.4,.67))
        p.tag('Cộng hai dao động',524,594,30)
    elif k==8:
        for j,(c,period) in enumerate([('ff566a',241),('69acff',171)]):
            x=np.linspace(122,740,112);y=746+j*211
            wave=y-46*np.sin(x*2*pi/period-t*1.88)
            with vector_layer(p.img) as d:
                d.line(c,7,*zip(x,wave))
            p.l(206,y+65,206+period,y+65,c,4,q)
            for xx in (206,206+period):p.l(xx,y+52,xx,y+78,c,4,q)
            p.dot(858,y,52,c,(.96 if j else .14)*sm(u,.38,.54))
        p.tag('Một độ dày  ·  hai bước sóng',504,602,30,W)
        p.tag('Ví dụ  ·  xanh phản xạ mạnh hơn',519,1133,31,B,sm(u,.53,.68))
    elif k==11:
        plate(p,'thin','R. D. Anderson  ·  CC BY-SA 3.0',1050,(.47,.59),0,y=910)
        p.dot(310,1082,75,W,q,4)
        arrow(p,537,949,424,1033,W,a=q,w=6)
    else:
        with vector_layer(p.img) as d:
            d.rect('619cb4/0e3851/95b4c4',341,834,329,295,k=1)
            d.oval('c4e6f4',505,1126,164,22)
            d.rect('bddcd6/4098b3',351,893,309,230,.69)
            d.oval('aff4f2',506,891,155,19)
            y=964-232*sm(u,.02,.39)
            d.oval('ff8479',505,y,106,92)
            d.oval('62eff6/f1e96b/ca79e3',505,y,93,82)
            d.rect('ff806b',493,y-203,24,127)
            d.oval('9ee2ef',505,y,83,72,.63)
        model(p)
