from .scene_01 import *
@directed
def scene(p):
    k,t=p.k,p.t
    bed(p,'10182b/343649/091327')
    if k==1 and t<2.48:
        plate(p,'kiln','Nhà máy minh họa  ·  HandaKiln / CC BY-SA 4.0',1372,(.55,.5),.085)
    elif k==11 and t<5.99:
        plate(p,'bridge','Cầu Bixby  ·  Asamudra / CC BY 3.0',1196,(.5,.59),.11)
    elif k==2 or k==8 and t>6.57 or k==11:
        plate(p,'stone','Đá vôi  ·  neekoh.fi / CC BY 2.0',1338,(.476,.503),.18)
        veil(p,716,1055,strength=.91)
        if k!=8:
            a=sm(t,3.1,4.2) if k==2 else sm(t,6.29,7.08)
            p.box(519,869,465,186,D,.87*a,39)
            p.tag('Ca',399,865,91,W,a);p.tag('O₃',642,865,91,W,a)
            atom(p,'C',514,865,60,a)
    elif k==4 and t<5.17:
        plate(p,'clinker','Clinker  ·  Amit Kenny / CC BY-SA 4.0',1187,(.52,.5),.23)
    elif k in (3,4,5):count(p)
    elif k in (6,7,8):calc(p)
    elif k in (1,9):kiln(p)
    else:capture(p)
