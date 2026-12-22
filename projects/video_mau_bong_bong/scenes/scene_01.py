from core.khung_doc import *
B='61e5f1'
P='ff9fc2'
D='070d23'
FILM=Surface("""#version 330
#include kit
in vec2 uv; uniform float t,skew;
out vec4 f;
void main(){
 vec2 q=vec2(uv.x,1.-uv.y)*vec2(1080.,1920.)-vec2(503.,866.);
 q.x=(q.x+.10*q.y*skew)/(1.-skew*.24);
 vec2 z=q*vec2(.003,.004);
 float g=noise(2.*z+vec2(0.,-t*.76));
 g+=.6*noise(5.*z+g-vec2(0.,t*.42))+.24*noise(12.*z+vec2(t*.1,g*1.6));
 float thick=max(0.,708.+q.y*1.42+69.*g-73.*t);
 vec3 phase=8.358*(1.-.17*skew)*thick/vec3(634.,532.,436.);
 vec3 l=sin(phase);l=l*l;
 vec3 col=pow(l,vec3(.82))*(.58+.3*g)+.068*l.bgr;
 vec2 m=abs(q)-vec2(325.,236.);
 float a=max(m.x,m.y);
 col=mix(col,vec3(.32,.56,.69)+.42*sin(a*.53),smoothstep(-2.,1.,a));
 col=mix(col,vec3(.022,.035,.075),smoothstep(14.,17.,a));
 f=vec4(col,1.);
}""")
def trace(p,shift,unit=1):
    x=np.linspace(178,881,128)
    base=(x-178)*.029/unit-p.t*1.88
    w=47*np.sin(base)
    v=47*np.sin(base+shift)
    with vector_layer(p.img) as d:
        for j,(y,r,c) in enumerate(((692,w,B),(841,v,B),(1051,v+w,P))):
            d.line('92adc1',2,(169,y),(915,y),a=.62)
            d.line(c,7,*zip(x,y-r))
            d.oval(W,511,y-r[60],9,9)
    for j,s in enumerate(['1','2','Tổng']):p.tag(s,117,[692,841,1051][j],30,B if j<2 else P)
def thin(p):
    k,t,q,u=p.k,p.t,p.q,p.u
    w=172 if k!=7 else 105+83*sm(u,0,.57)+83*sm(u,.67,1)
    x=424
    with vector_layer(p.img) as d:
        d.rect('0c3b64/4282a4/245086',x,625,w,516,k=1)
        d.line('aaf5ff',6,(x,625),(x,1141))
        d.line('cbefff',6,(x+w,625),(x+w,1141))
        for j in range(12):d.oval('bff2ee',x+29+j*57%(w-39),660+(t*12+j*47)%456,5,5,.39)
    c=W if k==3 else B
    routes=[[(124,669),(x,830)],[(x,830),(112,997)],[(x,830),(x+w,830+w*.373),(x,830+w*.746),(112,997+w*.746)]]
    for j,route in enumerate(routes):
        a=1 if k!=3 else sm(u,[.22,.4,.73][j],[.32,.53,.83][j])
        p.path(route,c,7,a)
        for h in range(5):
            p.dot(*along(route,(h*.2+t*.37)%1),8,c,a)
    p.tag('Trước',365,590,30)
    p.tag('Sau',643,590,30)
    if k==4:
        p.path(routes[2][:-1],P,9,q)
        p.tag('Đi thêm',803,943,35,P,q)
    if k==6:
        p.tag('Đỉnh',272,674,31,B)
        p.tag('Đáy',195,858,37,P,q)
        for a in (1,-1):
            xx=np.linspace(132,409,65)
            val=830+a*(xx-x)*.537-30*np.cos((xx-x)*.047)*a
            with vector_layer(p.img) as d:d.line(B if a==1 else P,6,*zip(xx,val),a=1 if a==1 else q)
    if k==7:
        lum=(sin((w-105)/166*pi))**2
        p.glow(810,877,157,183,B,lum)
        p.dot(810,877,86,B,.07+.87*lum)
        p.tag('Ánh phản xạ',808,1011,29,B)
    if k==3:p.tag('Không khí',817,843,31,W)
