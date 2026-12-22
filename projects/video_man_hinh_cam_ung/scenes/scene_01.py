from core.khung_doc import *
from core.engine import blit_crop
Y='ffdb58'
B='52deff'
V='b785ff'
D='0d122d'
def frame(p,y):
    p.box(510,y+6,862,446,'080b1b',1,66)
    p.box(510,y,863,443,'9babc1',1,66)
    p.box(510,y,852,433,'111120',1,61)
    p.box(510,y,817,403,'161736',1,54)
    p.dot(134,y,14,'000214')
    p.dot(138,y,4,'494f7f')
def digit(d,tip=False):
    # Section through a nail and the compliant fingertip
    d.shape('a44d42/fcb683/fdd4ae',(-181,-264),(-21,-232),(39,-170,78,-29,34,-9),(-59,34,-100,-68,-181,-264),k=1)
    for j in range(7):
        d.line('b76755',2,(-63+j*7,-72+j*6),(-39+j*6,-52+j*5,-52+j*8,-35+j*4),a=.59)
    if tip:
        d.shape('f29b87/ffe5d5/fffffa',(2,-167),(64,-139,90,-41,109,79),(82,79),(52,-5,41,-69,2,-167))
        d.line('fffef4',5,(28,-131),(62,-88,89,49,95,73))
    else:d.shape('ffe2d1/f2a297',(5,-168),(50,-134,86,-57,48,-44),(34,-75))
def pad(d):
    d.shape('ad5947/ffc693/df8169',(-49,254),(-57,-4),(-58,-89,55,-89,58,-4),(53,254),k=1)
    d.shape('fde1cd/eba48d',(-34,14),(-40,-37,-32,-47,0,-47),(39,-49,42,-36,38,12),(36,50,-29,55,-34,14))
    d.line('ffe9cd',4,(-24,-26),(-15,-41,18,-39,26,-32))
    for j in range(3):d.line('b96355',3,(-35,115+j*7),(1,128+j*5,37,116+j*7))
def glass(d):
    d.rect('9eaace/35376a/080817',71,901,889,162)
    d.rect('88c7f1/314480',71,872,889,31)
    d.line('c5eeff',4,(75,872),(964,872))
    d.rect('b87afb/4e2095',147,942,314,42)
    d.rect('42dbff/1478a4',531,942,331,42)
    d.rect('616194/0b1735',71,1063,889,35)
def grid(p,x,y,g,centers=(),phase=None,base=True):
    with vector_layer(p.img) as d:
        for j in range(5):
            for i in range(9):
                z=x+(i-4)*g;h=y+(j-2)*g
                a=max([0]+[exp(-((z-X)**2+(h-H)**2)/(1.17*g*g)) for X,H in centers])
                hit=phase!=None and j==phase
                d.rect('2c3458' if base else '5050a3',z-g*.47,h-g*.47,g*.94,g*.94)
                d.rect(B if hit else 'a9aeec',z-g*.45,h-g*.45,g*.9,g*.9,.53 if hit else .06+.08*sin(i*2+j)**2)
                d.rect(Y,z-g*.45,h-g*.45,g*.9,g*.9,a)
        for X,H in centers:
            d.oval(Y,X,H,119,119,.42,3)
            d.oval(W,X,H,9,9)
def gesture(p,start):
    q=sm(p.t,start,start+2.9)
    xx=69+128*q
    frame(p,880)
    img=picture(p.root/'assets/webb.jpg')
    w=408+355*q
    frac=191/w
    blit_crop(p.img,img,510,880,.5-frac,.5+frac,1,w/size_of(img)[0])
    with vector_layer(p.img) as d:
        for a in (-1,1):
            x=510+xx*a;y=880-a*67
            d.oval(Y,x,y,92,92,.55,3)
            stamp(d,pad,x,y,.93,-.44*a)
    p.tag('Ảnh ESA/Webb, NASA & CSA, G. Mahler  ·  CC BY 4.0',514,1167,24,W,1,836,D)
