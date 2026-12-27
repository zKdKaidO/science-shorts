#version 330
#include kit
in vec2 uv;
uniform int mode;
uniform float t;
uniform vec4 mov;
uniform vec4 extra;
out vec4 f;

// Screen coordinates in poster pixels. Main key light from the kitchen window at upper left.
float sq(float x){return x*x;}
float spot(vec2 p, vec2 radii){return exp(-dot(p/radii,p/radii));}
float rr(vec2 p,vec2 b,float r){vec2 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,q.y),0.)-r;}
vec3 table(vec2 p){
  vec2 q=rot(.12)*p;
  float n=noise(q*vec2(.0035,.021));
  float fiber=sin(q.y*.58+6.*n+3.*noise(q*vec2(.002,.06)));
  float sun=soft(abs(q.x+.26*q.y-570.)-380.,130.);
  float board=fract(q.y/235.);
  vec3 wood=vec3(.49,.238,.133)+vec3(.23,.16,.12)*noise(q*vec2(.006,.145))+.05*n+.028*fiber;
  wood*=.90+.14*hash(vec2(floor(q.y/235.)));
  wood*=.94+.24*sun-.44*exp(-board*108.);
  // Linen with over-under stripes
  vec2 w=rot(-.31)*(p-vec2(-115.,930.));
  float edge=w.x+sin(w.y*.014)*3.-278.;
  wood*=1.-.41*exp(-abs(edge-9.)*.065);
  if(edge<0.){
    vec3 cloth=mix(vec3(.49,.055,.06),vec3(.99,.878,.62),.50+.25*cos(w.y*.061)+.25*cos(w.x*.061));
    cloth+=.022*(sin(w.x*2.4)+sin(w.y*2.1));
    cloth*=.85+.09*cos(w.x*.055)+.08*sin(w.x*.073);
    if(abs(edge+22.)<1.6 || abs(edge+12.)<1.) cloth*=.57;
    wood=cloth;
  }
  return wood;
}
vec3 dish(vec3 col,vec2 p,float R){
  vec2 q=p/R;
  float r=length(q);
  col*=1.-.76*soft(length(q-vec2(.08,.105))-.982,.147);
  if(r>=1.) return col;
  float light=-dot(q,vec2(.6,.8));
  float g=hash(floor(p*.58));
  vec3 glaze=vec3(.036,.349,.394)+light*.078+vec3(.02,.15,.14)*smoothstep(.7,.93,r);
  glaze+=vec3(.04,.17,.2)*pow(sat(light),6.);
  glaze+=.095*noise(p*.054)+.041*(g-.5);
  glaze*=.58+.42*smoothstep(.69,.85,r)+.42*soft(r-.68,.065);
  glaze+=.008*cos(r*460.);
  glaze*=1.-.31*soft(abs(r-.965)-.009,.003);
  glaze+=vec3(.9,.86,.74)*(.25+.69*sat(light))*exp(-sq((r-.977)/.012));
  glaze=mix(glaze,vec3(.925,.715,.39)+light*.15,soft(abs(r-.994)-.006,.002)+.84*soft(abs(r-.916)-.004,.003));
  if(g>.969)glaze*=.72;
  return glaze;
}
// The narrowing upper pole comes from the changing width of the egg cross-section.
// firm=1 hard cooked, softw=1 low temperature albumen. z grows downward.
vec3 halfegg(vec3 c, vec2 p,float R,float angle,float firm,float softw){
  vec2 q=rot(angle)*p/R;
  q.y/=1.25;
  q.x/=(1.+q.y*.137);
  float rho=length(q);
  float edge=softw*(noise(q*3.)-.5)*.062;
  float dist=rho+edge;
  c*=1.-.7*soft(length(q-vec2(.04,.118))-1.,.154);
  if(dist>1.1)return c;
  float edgeLight=dot(q,vec2(.61,.78));
  if(rho>1.0-edge && length(q-vec2(0.,.076))+edge<1.)c=vec3(.83,.687,.505)-.22*edgeLight;
  if(dist>1.)return c;
  float n=noise(q*19.4);
  vec3 white=vec3(.992,.961,.862)-(.04+.16*smoothstep(.925,1.,dist))*edgeLight;
  white+=.017*n+.015*(hash(floor(q*R))-.5);
  white+=.056*soft(abs(dist-.968)-.008,.01);
  white=mix(white,vec3(.729,.840,.794)+.08*n+.08*sin(q.x*6.+q.y*3.+t*.45),softw*.78);
  vec2 yy=(rot(-angle)*vec2(q.x*(1.+q.y*.137),(q.y-.13)*1.25));
  float yl=length(yy);
  float r=yl+.011*(n-.5);
  white*=1.-.245*exp(-abs(r-.562)/.056);
  c=mix(white,vec3(.78,.854,.804),softw*soft(abs(dist-.947)-.039,.021)*.43);
  if(r>.566) return c+.3*softw*spot(q+vec2(.298,.657),vec2(.193,.105));
  vec2 v=yy/.555;
  v.x+=.011*sin(v.y*5.+t*2.15)*sin(t*1.21)*(1.-firm);
  vec3 yolk=ramp(vec3(1.,.767,.087),vec3(.981,.42,.014),vec3(.838,.198,.012),length(v+vec2(.055,.14)));
  yolk+=vec3(.028,.086,.005)*n;
  yolk+=.045*noise(v*29.);
  yolk+=vec3(.12,.22,.03)*pow(sat(v.y+.18),4.);
  vec2 s=v+vec2(.331,.426)+vec2(.042,.016)*sin(t*1.52);
  vec2 s0=rot(.55)*s;
  float refl=soft(rr(s0,vec2(.25,.085),.074),.031)*smoothstep(.015,.047,abs(s0.x-.055));
  yolk+=vec3(.96,1.,.9)*(.64*refl+.85*spot(s0-vec2(.27,.149),vec2(.058,.049))
                     +.67*spot(s0+vec2(.272,-.184),vec2(.068,.044)));
  yolk+=vec3(.83,.798,.54)*exp(-sq((r-.489)/.015))*sat(v.x+.18)*sat(v.y+.4);
  float textureMix=.6*noise(v*17.)+.25*noise(v*64.)+.15*hash(floor(v*R*.6));
  vec3 hard=vec3(.92,.661,.151)+vec3(.26,.33,.235)*(textureMix-.35)-.17*r;
  hard=mix(hard,vec3(.969,.841,.46),.49*smoothstep(.411,.55,r));
  return mix(yolk,hard,firm);
}
vec3 wall(vec2 p){
  vec2 tile=vec2(p.x/169.+.3,p.y/127.+.02);
  tile.x+=.5*mod(floor(tile.y),2.);
  float n=hash(floor(tile));
  vec2 edge=abs(fract(tile)-.5);
  float grout=soft(max(edge.x/.486,edge.y/.481)-1.,.017);
  vec3 c=mix(vec3(.077,.169,.186), vec3(.065,.296,.309)+.043*n,grout);
  c+=.063*exp(-abs(edge.y-.436)*64.)*step(.5,fract(tile.y))*grout;
  c+=.015*noise(p*.065);
  float x=p.x+p.y*.59-580.;
  c+=vec3(.12,.15,.106)*soft(abs(x)-225.,34.)*smoothstep(8.,30.,abs(x+15.));
  c*=.59+.37*sat(p.y/1000.);
  if(p.y>1157.)c=table(vec2(p.x,p.y*2.1))*(1.-.28*exp(-abs(p.y-1157.)/16.));
  return c;
}
vec3 background(vec2 p){
  vec2 q=p-vec2(514.,897.);
  vec3 c=vec3(.019,.093,.133)+vec3(.035,.178,.186)*spot(q,vec2(675.,600.));
  c+=.012*noise(p*.028);
  return c;
}
vec3 eggThermal(vec3 c,vec2 p,vec2 center,float R, float rim, float inside, float deep,float view){
  vec2 q=(p-center)/R;
  vec2 s=q;
  s.y/=1.194;
  s.x/=(1.+.129*s.y);
  float rho=length(s);
  if(rho>1.08) return c;
  c*=1.-.55*soft(length(s-vec2(.025,.04))-.973,.07);
  if(rho>1.)return c;
  float nd=-dot(s,vec2(.6,.8));
  vec3 shell=vec3(.848,.478,.242)+nd*.18+.12*(hash(floor(q*R))-.5);
  if(rho>.974)return shell;
  if(rho>.953)return vec3(1.,.921,.732);
  float trend=mix(deep,inside,smoothstep(.06,.665,rho));
  trend=mix(trend,rim,smoothstep(.683,.97,rho));
  vec3 hue=ramp(vec3(.176,.718,.925),vec3(1.,.829,.312),vec3(.957,.21,.067),trend);
  vec3 alb=vec3(.976,.958,.826)+nd*.06;
  vec3 hot=mix(alb,hue,.865);
  float pulse=abs(fract((1.-rho)*6.25+.019*sin(t*1.4))-.5);
  hot+=.062*soft(pulse-.025,.012);
  float d=length(q-vec2(0.,.111));
  vec3 yolk=ramp(vec3(1.,.573,.033),vec3(1.,.76,.085),vec3(.944,.308,.0),d*1.82);
  yolk+=.22*spot(q+vec2(.182,.115),vec2(.13,.088));
  vec3 comp=mix(alb,yolk,soft(d-.52,.008));
  hot=mix(hot,mix(hot,yolk,.36),soft(d-.52,.008));
  hot=mix(hot,vec3(.384,.192,.084),.57*soft(abs(d-.52)-.006,.003));
  return mix(comp,hot,view);
}
void main(){
  vec2 p=vec2(uv.x,1.-uv.y)*vec2(1080.,1920.);
  vec3 col;
  if(mode==0){col=background(p)+.055*noise(p*.011);}
  else if(mode==1){
    col=wall(p);
    col*=.505+.495*smoothstep(440.,745.,p.y);
  }else if(mode==2){
    vec2 q=p-vec2(517.,790.);
    vec2 world=rot(-.035*sin(.51*t))*q/mov.x;
    col=dish(table(p),world,465.);
    col=halfegg(col,world-vec2(-mov.y,-40.),187.,.42,.0,.0);
    col=halfegg(col,world-vec2(mov.y,54.),187.,-.369,.0,.0);
  }else if(mode==3){
    col=table(p);
    vec2 l=p-vec2(mov.x,948.);
    vec2 r=p-vec2(mov.y,948.);
    col=dish(col,l,mov.z);
    col=dish(col,r,244.);
    col=halfegg(col,l,mov.z*.626,.169,1.,.0);
    col=halfegg(col,r,152.,-.164,.0,1.);
  }else if(mode==8){
    col=table(p);
    vec2 q=p-vec2(519.,781.);
    vec2 l=q-vec2(-mov.x,-54.);
    vec2 r=q-vec2(mov.x,54.);
    col=dish(col,l,mov.y);
    col=dish(col,r,mov.y);
    col=halfegg(col,l,mov.y*.63,.10,1.,0.);
    col=halfegg(col,r,mov.y*.63,-.153,0.,1.);
    if(mov.z>1.) {
      col=dish(col,q,mov.z);
      col=halfegg(col,q,mov.z*.64,extra.x,0.,0.);
    }
  }else{
    col=background(p);
    if(mode==4||mode==5){
      vec2 q=(p-mov.xy)/mov.z;
      float a=noise(vec2(q.x*2.-.1*t,q.y*3.-t*.28));
      float b=sin(p.y*.056+2.25*a+t*1.68);
      vec3 tint=mix(vec3(.0,.432,.678),vec3(.868,.187,.028),mov.w);
      col=mix(col,tint,(.26+.25*a+.054*b)*spot(q,vec2(1.745,1.58)));
    }
    col=eggThermal(col,p,mov.xy,mov.z,extra.x,extra.y,extra.z,extra.w);
  }
  float edge=length((p-vec2(522.,907.))/vec2(1010.,1415.));
  col*=1.-.43*smoothstep(.42,.887,edge);
  if(mode==2||mode==4||mode==6||mode==8) col*=1.-.58*smoothstep(1107.,1331.,p.y);
  else col*=.568+.432*smoothstep(373.,641.,p.y);
  col+=.014*(hash(gl_FragCoord.xy)-.5);
  f=vec4(col,1.);
}
