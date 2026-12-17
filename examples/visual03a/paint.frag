#version 330
#include kit
in vec2 st,local;
in vec3 world;
in float phase;
uniform int kind,style;
uniform bool variant,refined;
uniform float t;
out vec4 f;
const vec3 cream=vec3(1.,.942,.756),ink=vec3(.118,.079,.137);
vec3 vermilion(){return variant?vec3(.1,.52,.68):vec3(.925,.203,.084);}
vec3 amber(){return variant?vec3(.62,.92,.81):vec3(1.,.625,.141);}
float stripe(float d,float r){return soft(abs(d)-r,.00095);}
void main(){
    float u=st.x,v=st.y;
    vec3 hot=vermilion(),gold=amber();
    if(kind!=0){
        float folds=v*(kind<=2?23.:14.)+.4*sin(4.*v+2.*u)+.19*sin(phase-4.*u+v*8.);
        float ray=fract(folds);
        float rib=soft(abs(ray-.5)-.052,.04);
        float scallop=.003*cos(folds*6.283);
        float fade=smoothstep(.55,1.,u+scallop);
        vec3 c=ramp(hot*.64,hot,gold,u+.19*sin(v*6.+u));
        c=mix(c,cream,fade*.92);
        c+=.064*cos(6.283*folds)+.26*rib*vec3(1.,.86,.51);
        c=mix(c,cream,.85*soft(min(v,1.-v)-.015,.008));
        if(style==0)c=mix(c,ink,.69*soft(min(v,1.-v)-.009,.006));
        if(style>0)c*=.94+.15*sin(folds*1.16+phase*.7-u*6.);
        if(style==0)c=mix(c,hot,fade*.23);
        if(kind==6)c=mix(c,hot,.44*(1.-u));
        if(kind<=2)c=mix(hot,c,smoothstep(.0,.32,u));
        float alpha=(.97-.33*fade+.16*rib)*soft(u-.988-scallop,.004);
        if(kind<=2)alpha=mix(alpha,1.,1.-smoothstep(.08,.3,u));
        f=vec4(c,alpha);
        return;
    }
    float x=local.x,y=local.y;
    float top=v*.5+.5;
    float gill=.245-.035*pow((y+.014)/.132,2.)+.006*sin(phase*1.72);
    vec3 c=ramp(cream,gold,hot,sat(top*1.24-.1+.06*sin(x*12.)));
    float cloud=noise(local*9.)+.35*noise(local*24.);
    float ivory=soft(.46-cloud+.24*v+.24*sin(13.*x),.035)*smoothstep(.2,.38,x);
    c=mix(c,cream,ivory*.95);
    c=mix(c,hot,.32*soft(x-.22,.05));
    if(style==0)c=mix(c,hot*.51,.64*smoothstep(.78,.81,v));
    if(style==0)c=mix(c,vec3(.96,.31,.12),.2*noise(local*83.));
    float area=smoothstep(gill,gill+.04,x)*(1.-smoothstep(.87,.98,x));
    vec2 tile=local*vec2(23.,28.);
    tile.x+=.5*mod(floor(tile.y),2.);
    vec2 cell=fract(tile)-.5;
    float arc=cell.x+.87*cell.y*cell.y-.18;
    float gleam=hash(floor(tile));
    c*=1.-area*.21*soft(abs(arc)-.025,.035);
    c+=area*(.14+.16*gleam)*soft(abs(arc+.09)-.04,.04)*vec3(1.,.93,.68);
    c+=area*.11*(gleam-.5);
    c=mix(c,hot*.51,.64*stripe(x-gill,.003)*soft(abs(y+.015)-.124,.014));
    c+=cream*.27*stripe(x-gill+.008,.0025)*soft(abs(y+.015)-.118,.015);
    float mouth=y+.010+.016*sin(36.*x)-.005*sin(phase*1.8)*exp(-23.*x);
    c=mix(c,ink,.91*stripe(mouth,.0028)*soft(x-.067,.006));
    c+=.25*stripe(mouth+.009,.003)*soft(x-.061,.006);
    if(style==0){
        c*=.83+.21*top;
        c=mix(c,ink,.83*smoothstep(.96,.998,abs(v)));
    }else{
        vec3 n=style==2?normalize(cross(dFdx(world),dFdy(world))):
            normalize(vec3((x-.43)*1.02,v,sqrt(max(0.,1.-v*v))));
        if(n.z<0.)n=-n;
        vec3 sun=normalize(vec3(-.43+.22*sin(t*1.7),.85,.58));
        c=lightWrap(n,sun,c);
        if(style==2){
            c*=mix(vec3(.62,.78,.98),vec3(1.03,.98,.92),smoothstep(-.7,.6,n.y));
            c+=vec3(.99,.89,.48)*area*.57*pow(gleam,5.)*soft(length(cell)-.31,.17)*pow(sat(dot(n,normalize(sun+vec3(0,0,1)))),9.);
        }
        c-=max(vec3(0),c-.88)*.58;
        c+=.11*pow(max(0.,sin(21.*world.x+11.*world.y+2.*sin(world.y*17.+t)+t)),8.)*top;
        vec2 q=rot(-.25*sin(phase+.5))*(local-vec2(.28,-.06));
        c*=1.-.34*exp(-pow((q.y+.56*q.x+.03)*16.,2.)-pow((q.x-.124)*8.,2.));
    }
    vec2 e=local-vec2(.126,.043);
    if(variant)e.y*=.72;
    float d=length(e);
    c*=1.-.36*soft(d-.048,.012);
    c=mix(c,ink,soft(d-.044,.001));
    c=mix(c,mix(gold,cream,sat(.48-e.y*15.)),soft(d-.039,.001));
    c=mix(c,ink*.63,soft(length(e+vec2(.006,.001))-.029,.001));
    c+=vec3(.12,.21,.29)*soft(d-.027,.003)*smoothstep(.0,.03,e.y);
    c=mix(c,vec3(1),soft(length(e-vec2(-.014,.013))-.009,.001));
    c=mix(c,cream,soft(length(e-vec2(.011,-.012))-.004,.001));
    c=mix(c,hot,smoothstep(.865,1.,x)*.95);
    if(style==0)c+=.045*(noise(local*415.)-.5);
    f=vec4(c,1);
}


