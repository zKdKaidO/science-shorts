from .common import setup
from geometry.hinh_hoc import arrow3d, tube_along, lathe

def khung4(img,add,u,D):
    m=setup(img,u,'CONVERGING LENS')
    profile=((0.,-.9),(.13,-.75),(.22,-.25),(.25,0),(.22,.25),(.13,.75),(0.,.9))
    m.draw(lathe(profile,32),color=(.36,.74,.95),alpha=.39,metal=.4)
    m.draw(arrow3d((-2.6,-.5,0),(-2.6,.6,0)),color=(.9,.63,.34))
    for yy in (-.25,0,.25):
        pts=[(-3,yy,0),(0,yy,0),(2.,0,0)]
        m.draw(tube_along(pts,.024),color=(.96,.82,.4),glow=.5)
    m.flush(img);return (0,0)
