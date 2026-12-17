#version 330
#include kit
in vec2 uv;
uniform int style;
uniform bool refined;
uniform float t;
out vec4 f;
void main(){
    vec2 p=uv;
    float drift=t*.045;
    float glow=exp(-length((p-vec2(.33,1.09))*vec2(1.,1.25))*2.1);
    vec3 c=ramp(vec3(.014,.077,.155),vec3(.026,.276,.333),vec3(.25,.693,.668),p.y);
    c+=vec3(.23,.18,.09)*glow;
    float x=p.x+.51*p.y+drift;
    float rays=noise(vec2(x*12.,t*.13))+.28*noise(vec2(x*37.,t*.09));
    c+=vec3(.104,.162,.14)*(rays-.6)*p.y;
    float surface=noise(vec2(p.x*7.+drift,(p.y+sin(p.x*8.+t)*.006)*110.));
    c+=vec3(.42,.39,.25)*smoothstep(.85,1.,p.y)*smoothstep(.48,.89,surface);
    for(int layer=0;layer<3;layer++){
        float k=float(layer);
        float pos=p.x*(7.+k*2.)+k*3.6+sin(4.*p.y+t*.65+k)*.45+drift*(1.+k*2.);
        float id=floor(pos);
        float h=hash(vec2(id,k+8.));
        float tall=(.09+.37*h)*(1.-k*.22)*(.62+1.22*abs(p.x-.5));
        float y=p.y/tall;
        float d=fract(pos)-.5;
        float w=(.12+.27*h)*sin(3.14159*pow(sat(y),.73));
        float mask=soft(abs(d)-w,.035+(2.-k)*.042)*soft(y-1.,.015);
        vec3 leaf=mix(vec3(.012,.075,.118),vec3(.066,.405,.363),sat(.23+.55*y-.21*k));
        leaf+=.05*soft(abs(d)-.025,.022)+.033*soft(d,.02);
        c=mix(c,leaf,mask*(.36+.31*k));
    }
    if(style==0){
        c=mix(vec3(.16,.52,.51),vec3(.99,.957,.81),smoothstep(-.17,.63,p.y));
        c+=.051*(noise(p*500.)-.5)+.025*(noise(p*23.)-.5);
        c-=.047*smoothstep(.7,1.,p.y)*surface;
    }
    if(style==2)c*=vec3(.59,.77,1.);
    if(style>0)c+=.021*noise(p*17.+drift);
    if(refined)c+=.009*(hash(gl_FragCoord.xy)-.5);
    f=vec4(c,1);
}

