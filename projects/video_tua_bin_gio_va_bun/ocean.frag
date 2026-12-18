#version 330
#include kit
in vec2 uv;
uniform float t, top, bed, divide, mixing, offset, opacity;
out vec4 f;
float cloud(vec2 p) {
    return noise(p)*.52+noise(p*2.17)*.27+noise(p*4.66)*.14+noise(p*9.1)*.07;
}
void main(){
    vec2 p=vec2(uv.x,1.-uv.y)*vec2(1080.,1920.);
    float x=p.x+offset;
    float w=sin(.013*x-1.4*t)*5.+sin(x*.037+2.*t)*2.7+noise(vec2(.06*x,t)) * 4.;
    float z=p.y-top-w;
    float d=sat(z/1250.);
    float haze=cloud(vec2(x*.003-t*.09,p.y*.008));
    vec3 col;
    if(z<0.){
        float h=sat(-z/800.);
        col=ramp(vec3(1.,.83,.64),vec3(.39,.73,.86),vec3(.09,.33,.56),h);
        col+=smoothstep(.5,.76,haze)*vec3(.39,.27,.2)*smoothstep(.0,.38,h);
        float sun=length(vec2(p.x-830.,p.y-top+230.));
        col+=vec3(.36,.27,.12)*exp(-sun/220.)+vec3(.5,.5,.4)*soft(sun-59.,2.);
        if(z> -42.+w*.9) {
            float r=noise(vec2(.02*x+t*.4,p.y*.38));
            col=mix(vec3(.07,.37,.52),vec3(.63,.82,.8),r)+vec3(.48,.23,.08)*exp(-abs(p.x-830.)/160.);
        }
    }else{
        col=ramp(vec3(.04,.69,.76),vec3(.025,.275,.42),vec3(.016,.078,.17),d);
        float dist=p.y-divide;
        float curl=sin(.017*x-t*1.2+sin(.02*dist+t))*.58+sin(.031*x+t*.8+.009*dist)*.25;
        float band=dist+curl*(12.+143.*mixing)+(haze-.5)*(22.+235.*mixing);
        float width=20.+mixing*118.;
        float strat=smoothstep(-width,width,band);
        if(divide>0.){
            vec3 upper=mix(vec3(.18,.83,.76),vec3(.01,.46,.54),sat(z/540.));
            col=mix(upper,col*vec3(.88,.76,1.08),strat);
            col+=vec3(.18,.32,.27)*exp(-abs(band)/(6.+75.*mixing))*.52;
        }
        float rayx=(x-400.+.32*z)/(970.+.45*z);
        float r=noise(vec2(rayx*12.,t*.24))+.5*noise(vec2(rayx*38.,t*.21))+.23*noise(vec2(rayx*101.,t*.4));
        col+=vec3(.15,.22,.18)*pow(r,2.)*(1.-.85*d)*.72;
        col+=vec3(.03,.1,.135)*(haze-.42);
        col+=vec3(.34,.35,.24)*pow(max(0.,1.-z/180.),2.)*noise(vec2(.024*x,z*.18+t*.8));
        float sand=p.y-bed;
        if(sand> -135.){
            float rip=sin(x*.008+.4)+.42*sin(.027*x);
            float line=sand-11.*rip-(noise(vec2(x*.104,.41))-.5)*6.;
            vec2 floorUV=vec2(x*.024,sand*.085);
            float grain=noise(floorUV)+noise(floorUV*4.)*.6+noise(floorUV*10.)*.42;
            float edge=exp(-max(0.,line)/105.);
            vec3 mud=mix(vec3(.11,.077,.10),vec3(.68,.43,.24),edge);
            mud+=vec3(.36,.3,.21)*(grain-1.)*(.28+.72*edge);
            mud+=vec3(.28,.33,.21)*edge*smoothstep(.57,.81,haze);
            mud+=vec3(.22,.16,.08)*soft(line-4.,6.);
            col=mix(col,vec3(.075,.30,.32)+.09*grain,.36*smoothstep(-124.,-70.,sand+24.*sin(x*.013)));
            col=mix(col,mud,smoothstep(-2.,1.,line));
        }
    }
    col+=vec3(.69,.91,.8)*.6*exp(-abs(z)*.23);
    col*=1.-.45*smoothstep(1180.,1570.,p.y);
    col*=1.-.36*dot(uv-.5,uv-.5);
    col+=.035*(hash(floor(p))-.5);
    f=vec4(col,opacity);
}
