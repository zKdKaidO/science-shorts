from core.khung_doc import *
B='62ebff'
Y='ffda71'
D='0b1930'
M='446580/e6e8e3/536a8a'
def water(d):
    d.oval('e1fbff/24699c/57e8ff',0,0,51,51)
    d.oval('051f4c/68dff4',0,1,46,46)
    d.oval('c4fff6',-12,-26,22,9,.87)
    d.oval('ffffff',17,-15,6,6)
    d.line('b4ebff',4,(-29,17),(-4,50,31,20))
def fog(d):
    g=np.random.default_rng(33)
    d.oval('bddeed',505,876,537,405,.88,3)
    dots(d,'d3ffff',g.normal(507,168,810),g.normal(884,95,810),2,.41)
def rotor(d):
    d.oval('96b1bb/12263b',0,0,118,118)
    d.oval('0c223b',0,0,99,99)
    for j in range(7):
        with d.group(0,0,r=2*pi*j/7):
            d.shape('fef7dc/6d8797',(0,0),(33,-17,67,-49,83,-24),(93,6,48,30,0,0))
    d.oval(M,0,0,26,26)
def collector(d):
    d.rect(M,0,0,176,319,k=1)
    d.rect('294a62/1595b3',18,17,141,284)
    for x in range(36,155,24):d.rect('88c3d8/e1e8ee/407792',x,9,13,301,k=1)
def pipe(p,route,t,c=B,a=1):
    for color,w in [('050e26',49),('bdcbd9',37),('162741',28)]:p.path(route,color,w,a)
    p.flow(route,c,8,10,.21,a)
def reservoir(p,x,y,f,c=B):
    with vector_layer(p.img) as d:
        d.oval('162332',x,y+117,98,26)
        d.rect(M,x-98,y-115,196,232,k=1)
        d.oval('a2b4b9/344763',x,y-114,98,29)
        d.rect('071c33',x-81,y-97,162,196)
        d.rect('1d4b6d/'+c,x-79,y+99-186*f,158,max(.1,186*f))
        d.oval(c,x,y+99-186*f,79,9)
        for j in range(6):d.rect('cce1ec',x+47,y-78+j*31,28,5)
def mist(p,x,y,X,Y,a=1):
    for j in range(15):
        z=(j*.307+p.t*.238)%1
        p.dot(mix(x,X,z),mix(y,Y,z)+21*cos(j*7+z*8),5+j%3,'dbfaff',a*.76)
def credit(p,key,caption,z,x=.5,y=.5):
    plate(p,key,caption+'  ·  NASA',z,(x,y),.093)
