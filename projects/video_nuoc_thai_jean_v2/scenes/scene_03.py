from .helpers_a import (
    E,
    PD3,
    bubble,
    cap,
    cell,
    cos,
    dust,
    fish,
    garden,
    grain,
    halo,
    mint,
    oxygen,
    put,
    sea,
    sin,
    sun,
    tag,
    tau,
    vector_layer,
    word,
)


def khung3(img,add,u,D):
    danger=E(u,11.86,15.16)
    sea(img,u,.78*danger)
    with vector_layer(img) as d:
        dust(d,u)
        if u<5.4:
            for i in range(6):
                h=E(u,1.73+.17*i,2.54+.19*i) if i else .19+.81*E(u,1.31,2.45)
                a=i*tau/6+.33*u
                x=540+310*h*cos(a);y=787+274*h*sin(a)
                cell(d,u+i,x,y,1.02*(h if i else 1),a+.24*sin(u*3+i))
                k=(u*.67+.37*i)%1
                if u<2.6:
                    put(d,grain,540+214*(1-E(u,.43+i*.15,1.55+i*.15))*cos(a),781+204*(1-E(u,.43+i*.15,1.55+i*.15))*sin(a),.81*(1-E(u,.8+i*.15,1.55+i*.15)),a+u)
                else:
                    bubble(d,540+316*k*cos(a),785+265*k*sin(a),34*(1-E(k,.65,1)))
        elif u<11.84:
            for j,x in enumerate([312,767]):
                d.shape('76dbe1/143f5f',(x-183,521),(x+183,521),(x+183,974),(x+171,1013,x-171,1013),(x-183,974))
                d.rect(['2182a7/075678','234667/122e50'][j],x-174,532,348,435)
                d.oval('97eadf' if j==0 else '365c72',x,535,180,24)
                d.line('c5fff8',6,(x-160,581),(x-160,931),a=.51)
                for i in range(30 if j else 1):
                    X=x+(i%5-2)*61 if j else x
                    Y=603+(i//5)*62 if j else 763
                    h=E(u,5.5+.055*i,5.97+.055*i)
                    if h:bubble(d,X+3*cos(i*3+u),Y+4*sin(i+u*2),23*h)
                if not j:halo(d,x,765,101,'a6fff5',.18)
        else:
            garden(d,u)
            fish(d,u,584+63*danger,695+230*danger+22*sin(3*u),1.19,-.16+.49*danger,danger)
            for i in range(4):
                p=(u*.75+i*.25)%1
                bubble(d,813+20*cos(p*12),630-274*p,19*(1-danger),a=1-p)
    if u<5.4:
        oxygen(img,8-4*E(u,.5,5.4))
        tag(img,'O₂',540,788,156,mint,E(u,2.6,3))
    elif u<11.84:
        tag(img,'LƯỢNG O₂    /    20 °C',540,303,584,mint)
        for x,s in [(313,'1 L nước'),(770,'1 L không khí')]:word(img,s,x,450,42)
        word(img,'Bão hòa • nước ngọt',314,1063,31,mint)
        word(img,'1    /    30',540,1154,73,sun,E(u,8.64,9.1))
    else:oxygen(img,4-3.75*danger)
    cap(img,u,PD3)
