from .helpers_b import (
    E,
    PD8,
    bubble,
    cap,
    cell,
    cos,
    desk,
    dust,
    fish,
    flash,
    garden,
    halo,
    mint,
    oxygen,
    sea,
    sin,
    tag,
    tank,
    treatment,
    vector_layer,
    word,
)


def khung8(img,add,u,D):
    air=E(u,4.72,5.66)
    desk(img,u) if 3.58<=u<12.24 else sea(img,u,.26*(1-air))
    with vector_layer(img) as d:
        dust(d,u)
        if u<3.58:
            garden(d,u)
            for i in range(3):
                x=306+i*248+53*cos(u*2+i)
                y=736+121*cos(2*u+4*i)
                halo(d,x,y,246,'5de8a8',.29)
                cell(d,u+i,x,y,1.12+.19*sin(u*2+i),i*2+.31*u)
            for i in range(3):flash(d,305+202*i,538+467*(i%2),.68+.37*sin(u*4+i))
        elif u<9.9:
            with d.group(540,774,s=1+.4*(1-E(u,3.58,4.27)),anchor=(540,774)):
                tank(d,u,air)
        elif u<12.24:
            treatment(d,u)
        else:
            garden(d,u)
            for j in range(3):
                fish(d,u+2*j,(u-12.24)*(126+11*j)+165-269*j,536+70*j+45*sin(2*u+j),.39,.17*cos(j+2*u))
            x=126+524*E(u,12.18,16.7)+22*sin(3*u)
            y=935+48*sin(2*u)-66*E(u,16.09,18.9)
            fish(d,u,x,y,1.21,.12*cos(u*2))
            for i in range(4):
                p=(u*.83+i*.25)%1
                bubble(d,x+285+21*sin(p*11),y-228*p,9+14*p,a=1-p)
    if 3.58<=u<9.9:
        oxygen(img,1.1+5.8*E(u,4.8,8.1))
        word(img,'BỂ SỤC KHÍ',540,1186,43,mint,E(u,4.62,5.09))
    if 9.9<=u<12.24:
        tag(img,'XỬ LÝ MÀU',332,370,314)
        tag(img,'LỌC HẠT',750,370,302)
    cap(img,u,PD8)
