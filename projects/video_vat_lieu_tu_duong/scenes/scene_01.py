from .art import *

def pair(d,t):
    paper(d,t)
    for j,fn in enumerate([oil,sugar]):
        x=302+j*471
        g=ease(t,2.66,4.03)
        f=ease(t,3.34+j*2.37,4.3+j*2.37)
        light(d,x,942,'81FFBF' if j else 'FFBD69',286,410,.55*f)
        stamp(d,jar,x,1409-173*(1-ease(t,.15+j*.46,1.12+j*.46)),1.1-.39*g)
        if f:
            stamp(d,fn,x,792+13*sin(t*2+j),f*.95)
            for i in range(4):
                d.oval('FFFABB',x,933+(t*68+18*i)%68,4,.71)

def chain(d,t):
    for j in range(-2,3):
        x=540+j*182
        y=1100+85*sin(j*1.5+t)
        with d.group(x,y,r=.5*cos(j*1.5+t)):
            for w,c in [(56,'283743'),(42,'E4AD45/FFF5A7/BC6226'),(9,'FFFFDC')]:
                d.line(c,w,(-54,-51),(51,-51),(148,-46,148,49,51,51),(-54,51),(-150,51,-150,-49,-54,-51))

def khung1(img,add,u,D):
    with vector_layer(img) as d:
        if 11.47<u<14.47:
            paper(d,u)
            with d.group(540,1050,s=.7+.28*ease(u,11.5,13),anchor=(540,1050)):chain(d,u)
        else:pair(d,u)
    if 9.5<u<=11.47:caption(img,'Succinic acid',540,1514,56)
    if u>=14.57:caption(img,'?',540,1060,108)
