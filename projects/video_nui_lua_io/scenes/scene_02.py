from .scene_01 import *
@directed
def scene(p):
    k,t,u,q=p.k,p.t,p.u,p.q
    bed(p,'070a1b/151933/040a16',('673a39',661,873,553,417,.52,3))
    p.stars()
    if k in (1,11):
        z=sm(t,p.at-1.7,p.at+.77)*(1-sm(u,.76,.97))
        plume(p,z)
    elif k==2 and u<.34:plate(p,'io','Io  ·  NASA / JHUAPL / SwRI',1111)
    elif k in (2,8):
        if k==8 and u>.74:plume(p,.99);return
        e=.15*sin(2*t) if k==8 else 0
        with vector_layer(p.img) as d:
            if k==2:stamp(d,giant,1085,859,1.42)
            with d.group(443 if k==2 else 515,889,s=1.6*(1+e),sy=1.6*(1-e)):
                stamp(d,moon,0,0)
                for j,c in enumerate(['a93f2e/6f221b','ff8934/a42821','ffcf5a/ff4130']):
                    d.oval(c,0,0,112-22*j,112-22*j,q)
                d.oval('ffd169',0,0,93,99,.73*q,3)
                d.line('ff762c',9,(14,3),(26,-46),(20,-69),(48,-119),a=q)
                d.oval('ff9631',49,-115,63,56,q,3)
        p.tag('Lát cắt minh họa',509,1158,30,Y)
        model(p)
    elif k in (3,6):
        with vector_layer(p.img) as d:
            if k==3:
                h=143*(.5-.5*cos(t*3.68))
                with d.group(502,798):rubber(d,h)
                d.oval('ff5924',502,810+h,195,149,.72*q,3)
            else:
                with d.group(303,824,s=.62):rubber(d,138*sm(t,0,1.3))
                stamp(d,moon,737,861,1.16,sy=.83)
        model(p)
        if k==3:
            p.tag('Công của tay',511,682,37,W)
            arrow(p,514,975,514,1064,Y,a=q)
            p.tag('Nhiệt',514,1134,41,C,q)
        else:p.tag('Giữ cố định',509,1105,40,Y,q)
    elif k in (4,5):
        f=0 if k==4 else sm(t,p.at+1.23,p.at+3.4)
        with vector_layer(p.img) as d:
            stamp(d,giant,1134,890,1.92)
            stamp(d,moon,458,884,1.21+f*.25,sy=1.17-.17*f)
        p.tag('Sao Mộc',821,627,32,Y)
        p.tag('Io',459,1097,38,Y)
        for j,x in enumerate((287,458,628)):
            y=957-j*73
            dx=[91,147,225][j]-147*f
            if abs(dx)>9:arrow(p,x,y,x+dx,y,B if j!=1 else Y,w=11)
            p.dot(x,y,10,'142139');p.dot(x,y,6,W)
            p.tag(['Xa','Tâm','Gần'][j],x,y-47,27,W,1,149,D)
        if k==5:
            p.tag('Tại mỗi điểm  −  tại tâm Io',513,1153,30,B,q)
        model(p,'Lực  ·  mô phỏng' if k==4 else 'So với tâm Io  ·  phóng đại',343)
    elif k in (7,9):orbit_scene(p)
    else:
        turns=sm(u,.19,.94)
        with vector_layer(p.img) as d:
            stamp(d,giant,505,857,.42)
            for j,(radius,cycles,phi,c) in enumerate([(107,4,0,Y),(180,2,0,B),(258,1,pi*.5,'f8ad98')]):
                ang=np.linspace(0,2*pi,95)
                a=sm(t,j*1.25,j*1.25+.5)
                d.line(c,3,*zip(505+radius*np.cos(ang),857+radius*np.sin(ang)),a=.73*a)
                z=turns*2*pi*cycles+phi
                x=505+radius*cos(z);y=857+radius*sin(z)
                d.oval(c,x,y,16+j*2,16+j*2,a)
                d.oval(c,x,y,48,48,.8*a,3)
        for j,(name,c) in enumerate(zip(('Io  × 4','Europa  × 2','Ganymede  × 1'),(Y,B,'f8ad98'))):
            p.tag(name,204+299*j,1159,29,c,sm(t,j*1.25,j*1.25+.5),279)
        model(p,'Vòng quay mô phỏng',274)
