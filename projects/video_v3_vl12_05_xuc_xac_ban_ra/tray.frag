#version 330
#include kit
in vec2 uv;
out vec4 f;
uniform int row;
uniform vec4 spin;
uniform vec4 op;
uniform vec4 hero;
uniform float t;
// Four bits per face; the order is fixed by the recorded roll.
#define LEDGER
float rr0(vec2 p,vec2 r,float d){vec2 q=abs(p)-r+d;return length(max(q,0.))+min(max(q.x,q.y),0.)-d;}
float mask(float d){return 1.-smoothstep(-1.,1.,d);}
float da(vec2 p,float r){return dot(p,p)/(r*r);}
mat2 spinDice(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
float dots(vec2 q,int n){
 vec2 v=abs(q);float r=200.;
 if(n==1||n==3||n==5)r=length(q);
 if(n==2||n==3)r=min(r,min(length(q-.50),length(q+.50)));
 if(n>=4)r=min(r,length(v-.52));
 if(n==6)r=min(r,length(vec2(v.x-.52,v.y)));
 return r;
}
vec3 wood(vec2 p){
 float a=noise(p*vec2(.005,.035));
 float b=.045*sin(p.y*.83+a*9.)+.15*noise(p*vec2(.003,.27))+.06*a;
 return vec3(.29,.131,.068)+b*vec3(.94,.63,.44);
}
vec3 die(vec3 c,vec2 q,float s,int face,vec3 mat){
 float sd=rr0(q,vec2(s),s*.23);
 vec3 m=mat*(.965-.083*q.x/s-.062*q.y/s);
 m+=.12*smoothstep(-3.,-1.,sd);
 float z=dots(q/s,face)*s;
 m=mix(m,vec3(.083,.075,.104)+.14*vec3(smoothstep(.092*s,.154*s,z)),mask(z-.153*s));
 c*=1.-.65*mask(rr0(q-vec2(1.,4.),vec2(s+.7),s*.25));
 return mix(c,m,mask(sd));
}
vec3 cube(vec3 c,vec2 p,vec3 mat){
 float r=hero.z;
 vec3 a=vec3(p-hero.xy,4.*r);vec3 ray=vec3(.0001,.0001,-1.);
 a.xz=spinDice(hero.w)*a.xz;ray.xz=spinDice(hero.w)*ray.xz;
 a.yz=spinDice(hero.w*.57)*a.yz;ray.yz=spinDice(hero.w*.57)*ray.yz;
 vec3 m=1./ray;vec3 o=m*a;vec3 k=abs(m)*r;
 vec3 v=-o-k;vec3 w=-o+k;
 float nearv=max(max(v.x,v.y),v.z);
 if(nearv>min(min(w.x,w.y),w.z))return c;
 vec3 u=(a+ray*nearv)/r;
 vec3 b=step(v.yzx,v)*step(v.zxy,v);
 vec2 q=u.xy;int n=u.z>0.?5:2;
 if(b.x>.5){q=u.zy;n=u.x>0.?6:1;}
 if(b.y>.5){q=u.xz;n=u.y>0.?4:3;}
 vec3 y=mat*(.59+.38*abs(dot(b,ray))-.06*q.y);
 float e=dots(q,n);
 y+=.23*smoothstep(.96,.998,max(abs(q.x),abs(q.y)));
 return mix(y,vec3(.106,.082,.066)+.24*smoothstep(.091,.17,e),mask((e-.159)*r));
}
void main(){
 vec2 p=vec2(uv.x,1.-uv.y)*vec2(1080.,1920.);
 vec3 gold=vec3(1.,.71,.115);vec3 ivory=vec3(.97,.935,.824);
 vec3 c=wood(p)*(.24+.83*exp(-da(p-vec2(510.,882.),518.)));
 c+=vec3(.021,.079,.098);
 vec2 f0=p-vec2(509.,862.);
 float edge=rr0(f0,vec2(416.,320.),51.);
 c*=1.-.6*mask(rr0(f0-vec2(9.,19.),vec2(416.,320.),51.));
 c=mix(c,wood(p)*1.33,mask(edge));
 c+=.21*mask(abs(edge+6.)-1.);
 c=mix(c,vec3(.013,.208,.203)*(.72+.37*exp(-da(f0,324.)))+.046*noise(p*.53),mask(edge+23.));
 c*=1.-.44*exp(-abs(edge+24.)*.067);
 vec2 pitch=vec2(59.,55.);
 int columns=op.x>0.?10:12;
 vec2 h=f0+vec2((float(columns)-1.)*.5,4.5)*pitch+spin.x*vec2(4.*sin(47.*t),3.*cos(42.*t));
 ivec2 id=ivec2(floor(h/pitch+.5));
 int idx=id.y*columns+id.x;
 if(id.x>=0&&id.x<columns&&id.y>=0&&id.y<10&&idx<120){
    uint pack=table_[15*row+idx/8];
    int face=int((pack>>uint((idx%8)*4)) & 15u);
    float seed=hash(vec2(id));
    vec2 q=h-vec2(id)*pitch;
    float x=idx==0?op.y:1.;
    float drop=face==6?spin.y:0.;
    q-=vec2(sin(seed*27.+t*30.),cos(t*26.+seed*48.))*3.*spin.x;
    q*=spinDice((seed-.5)*.22+spin.x*(.17*sin(31.*t+seed*23.)));
    if(face>0&&x>.01&&drop<.996){
      vec3 m=idx==0?mix(ivory,gold,spin.z):(face==6?mix(ivory,vec3(1.,.32,.21),spin.w):ivory);
      if(spin.x>.62)face=int(mod(seed*13.+t*13.,6.))+1;
      c=die(c,q,21.7*x*(1.-drop),face,m);
    }
 }
 c*=1.-.8*op.z;
 if(hero.z>.01)c=cube(c,p,gold);
 c+=.015*(hash(gl_FragCoord.xy)-.5);
 f=vec4(c,1.);
}