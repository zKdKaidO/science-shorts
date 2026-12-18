from .helpers_b import (
    E,
    PD6,
    bag,
    cap,
    cell,
    desk,
    dust,
    flash,
    mint,
    model,
    put,
    rbc,
    sin,
    snow,
    tag,
    vector_layer,
    word,
)


def khung6(img,add,u,D):
    if 4.65<=u<12.21:
        model(img,u,u>=9.25)
    else:
        desk(img,u)
        with vector_layer(img) as d:
            if u<4.65:
                put(d,bag,540,754,1.29+.084*sin(u*2),.17*sin(u*3))
                for j in range(7):
                    a=E(u,1.39+.15*j,1.91+.15*j)
                    x=218+107*j;y=748+36*(-1)**j+25*sin(u*3)
                    if j:d.line(snow,18,(x-107,y-72*(-1)**j),(x,y),a=a)
                    d.oval('d9faff/48779a/13234e',x,y,54,a=a)
            elif u<14.76:
                d.rect('471332/9d2147/250e2c',0,0,1080,1920)
                for j in range(11):
                    put(d,rbc,(371*j+148*u)%1540-230,(111*j)%541+(950 if j%2 else 10),.64,.71*sin(u+j))
                put(d,rbc,385,805,1.45,-.35)
                k=E(u,12.24,12.94)
                with d.group(763-185*k,417+276*k,r=-.41):
                    d.line(snow,25,(0,0),(178,0))
                    d.oval('b8d7ed/23354f',0,0,85)
                    d.oval('ff865c/b2223b',178,0,79)
                    if k>.94:flash(d,-76,0,1.2+.54*sin(u*6))
            else:
                put(d,bag,530+46*sin(u*1.6),757,1.33,.23*sin(u*2.3))
                for i in range(3):
                    cell(d,u+i,254+316*i,1098+73*sin(i+u*2),.6,-1.3+.7*i)
            dust(d,u)
        if 12.21<=u<14.76:
            tag(img,'CO GẮN HEMOGLOBIN',540,300,581)
            word(img,'Hb',372,815,77)
            k=E(u,12.24,12.94)
            word(img,'C',763-185*k,417+276*k,55)
            word(img,'O',926-185*k,346+276*k,55,a=k)
        else:tag(img,'POLYETHYLENE    /    PE',540,320,605,mint)
    cap(img,u,PD6)
