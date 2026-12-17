#version 330
#include kit
in vec3 point;
in vec2 param;
uniform int kind,style;
uniform bool variant,refined;
uniform float t;
uniform vec2 camera;
out vec2 st,local;
out vec3 world;
out float phase;
void main(){
    phase=t*6.65+.63*sin(t*2.5)+.21*sin(t*4.12);
    st=param;local=point.xy;
    vec3 p=point;
    float x=p.x;
    float w=wave(x,phase);
    if(variant){
        p.y*=mix(.72,1.23,smoothstep(.6,1.35,x));
        p.x+=.22*min(x,1.)-.35*max(x-1.,0.);
        if(kind==3)p.y+=.12*st.x;
    }
    if(kind!=0){
        float k=st.x*st.x;
        if(kind<=2)k*=kind==1?1.-st.y:st.y;
        p.y+=k*(.036*sin(phase-4.*x+st.y*1.7)+.006*sin(15.*st.y+phase));
        p.x+=k*.005*sin(13.*st.y+phase-4.*x);
        if(kind==6){
            p.xy=vec2(.28,-.06)+rot(.25*sin(phase+.5))*(p.xy-vec2(.28,-.06));
            p.z+=.07*k*cos(phase);
        }
    }
    float tail=smoothstep(.48,1.8,x);
    float turn=.23*sin(1.55*t+.3)+.14*sin(phase-.8);
    p.z+=tail*.27*w;
    p.y+=.018*x*sin(phase-4.*x)+tail*.098*w;
    p.x-=tail*.115*w*w;
    if(style>0){
        float yaw=style==2?-.335+.82*turn:turn*.65;
        p.x-=.40;
        p.xz=rot(yaw)*p.xz;
        p.x+=.40;
        if(style==1 && kind==0)p.x-=.038*sin(phase)*sin(3.14*x)*(1.-st.y*st.y);
        if(kind>2)p.xy+=st.x*vec2(.02,.035)*w;
    }
    if(kind==0)p.y+=.005*sin(phase*1.8)*exp(-x*23.);
    p.x-=camera.x;
    p.xy=rot(-.29+.102*sin(t*1.83)+.028*sin(phase))*p.xy;
    world=p;
    vec2 q=p.xy*camera.y;
    q+=vec2(.025*cos(t*1.7),.089*sin(1.45*t-.9)+.013*sin(phase));
    gl_Position=vec4(q*vec2(2.,1.125),-p.z,1.);
}

