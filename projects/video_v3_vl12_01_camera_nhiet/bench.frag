#version 330
#include kit
in vec2 uv;
out vec4 f;
uniform float t;
uniform vec4 a;
uniform vec4 b;
uniform int mode;
float sq1(float x){return x*x;}
float ga(vec2 v,vec2 r){return exp(-dot(v/r,v/r));}
float g(float v,float s){return exp(-sq1(v/s));}
float m(float d){return 1.-smoothstep(-1.,1.,d);}
float sd(vec2 p,vec2 s,float r){vec2 h=abs(p)-s+r;return length(max(h,vec2(0)))+min(0.,max(h.x,h.y))-r;}
vec3 back(vec2 p){
 vec3 c=mix(vec3(.026,.073,.122),vec3(.095,.32,.357),ga(p-vec2(689.,798.),vec2(782.,602.)));
 c+=.07*vec3(.42,.8,1.)*g(p.x+.54*p.y-630.,210.)*g(p.y-500.,580.);
 c+=vec3(.055,.07,.08)*ga(p-vec2(235.,680.),vec2(350.,430.));
 for(int i=0;i<8;i++){
  float w=float(i);
  c+=vec3(.18,.15,.083)*.49*ga(p-vec2(52.+mod(319.*w,1200.),776.+190.*cos(w*13.85)+16.*sin(.34*t+w)),vec2(13.+mod(122.*w,29.)));
 }
 if(p.y>1100.){
  vec2 q=vec2((p.x-540.)*810./(p.y-450.),p.y);
  float j=noise(q*vec2(.003,.028));
  float n=.04*cos(q.y*.7+j*16.)+.18*noise(q*vec2(.002,.13))+.085*j;
  vec3 wood=(vec3(.41,.2,.11)+n*vec3(.94,.77,.64))*(.73+.6*ga(p-vec2(340.,1150.),vec2(688.,262.)));
  wood*=1.-.14*g(mod(q.y,223.)-2.,2.);
  c=mix(c,wood,smoothstep(1100.,1150.,p.y));
 }
 c*=1.-.68*smoothstep(1195.,1480.,p.y);
 c*=.6+.40*smoothstep(383.,602.,p.y);
 return c;
}
vec3 tin(vec3 c,vec2 p,float hot){
 // Local cylinder in orthographic view. The torn patch wraps in angular coordinates.
 float h=a.x,turn=a.y;
 float x=p.x/144.,sx=sqrt(max(0.,1.-x*x));
 float u=asin(clamp(x,-1.,1.));
 float y=p.y-19.*sx;
 float r=144.-10.*smoothstep(181.,211.,abs(y));
 float edge=max(abs(p.x)-r,abs(y)-213.);
 float z=abs(y);
 float top=length(vec2(p.x,p.y+214.)/vec2(135.,19.));
 float I=.54+.16*cos(x*3.45)+.16*cos(u*7.26+.7)+.45*g(x+.55,.157)+.42*g(x-.73,.069)-.21*g(x-.39,.16);
 vec3 steel=vec3(.83,.94,1.)*I+vec3(.16,.067,.024)*smoothstep(35.,231.,p.y);
 steel+=vec3(.02,.07,.09)*g(x+.05,.15)+.035*noise(vec2(x*9.,p.y*1.3));
 float seam=abs(z-193.);
 steel*=.95+.08*cos(z*1.57)*smoothstep(165.,185.,z);
 steel-=.25*g(seam,2.);
 steel+=.3*g(seam-4.,1.4);
 steel+=.35*g(abs(p.x)-r+3.,2.);
 float ang=mod(u+turn,6.2831853)-3.14159265;
 float X=ang*144.;
 float notch=abs(y+8.)-125.;
 float patch=m(max(max(abs(X)-46.,notch),X*0.86-y-115.+noise(vec2(X*1.34,15.))*4.));
 vec3 tape=vec3(.042,.053,.068)+I*.070+.024*noise(p*.48)+.04*g(X+44.,1.7);
 steel=mix(steel,tape,patch);
 vec3 cold=vec3(.051,.188,.63)+vec3(.003,.118,.24)*sx+.043*g(x-.38,.09);
 vec3 ir=mix(cold,mix(vec3(.083,.41,.89),vec3(1.,.848,.176)+.15*sx,hot),patch);
 ir+=.032*noise(p*.17)+hot*vec3(.34,.074,.021)*ga(vec2(X,y),vec2(57.,109.))*m(abs(y)-181.);
 vec3 body=mix(steel,ir,h);
 c=mix(c,body,m(edge));
 if(top<1.04){
 vec3 cap=vec3(.28,.38,.44)+.24*noise(p*.018)+.42*g(top-.92,.032)-.27*g(top-.83,.035);
 c=mix(c,mix(cap,cold,h),m((top-1.)*34.));
 }
 float lip=abs(abs(y)-214.);
 c=mix(c,mix(vec3(.42,.48,.52)+.27*cos(lip*.8)+.25*I,cold*.8,h),m(max(lip-6.,abs(p.x)-137.)));
 return c;
}
void main(){
 vec2 p=vec2(uv.x,1.-uv.y)*vec2(1080.,1920.);
 vec3 c=back(p);
 if(mode==1 ||mode==2||mode==3||mode==9){
  vec2 q=(p-vec2(512.,867.))/a.z;
  for(int j=0;j<2;j++){
   if(mode==3 && j==0)continue;
   vec2 w=q-vec2((float(j)*2.-1.)*213.+a.w,0.);
   c*=1.-.71*ga(w-vec2(28.,299.),vec2(204.,38.));
   float y=w.y;
   float u=length((w-vec2(0.,263.))/vec2(188.,38.));
   float e=length((w-vec2(0.,291.))/vec2(188.,38.));
   vec3 pad=vec3(.44,.198,.095)+.145*g(w.x+33.,122.)+.068*noise(w*vec2(.009,.22));
   c=mix(c,pad*.72,m((min(e,u)-1.)*65.));
   c=mix(c,pad*1.14,m((u-1.)*65.));
   c*=1.-.77*ga(w-vec2(9.,236.),vec2(132.,29.));
   if(abs(w.x)<153.)c=tin(c,w,float(j));
   float d=length(vec2(abs(w.x)-float(j)*16.,y-314.));
   c=mix(c,vec3(1.,.88,.56),m(d-8.7));
  }
 }
 c+=.020*(hash(gl_FragCoord.xy)-.5);
 f=vec4(c,1.);
}