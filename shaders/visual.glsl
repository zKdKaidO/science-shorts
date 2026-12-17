float sat(float x){return clamp(x,0.,1.);}
float hash(vec2 p){
    vec3 a=fract(p.xyx*vec3(.1031,.103,.0973));
    a+=dot(a,a.yzx+33.33);
    return fract((a.x+a.y)*a.z);
}
float noise(vec2 p){
    vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f);
    return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),mix(hash(i+vec2(0,1)),hash(i+1.),f.x),f.y);
}
float soft(float d,float w){return 1.-smoothstep(-w,w,d);}
vec3 ramp(vec3 a,vec3 b,vec3 c,float x){return mix(mix(a,b,smoothstep(0.,.56,x)),c,smoothstep(.56,1.,x));}
vec3 lightWrap(vec3 n,vec3 l,vec3 pigment){
    float key=max(0.,dot(n,l));
    float rim=pow(1.-sat(n.z),3.);
    vec3 h=normalize(l+vec3(0,0,1));
    return pigment*(vec3(.62,.48,.52)+.65*key)+vec3(.99,.84,.55)*(.21*pow(max(0.,dot(h,n)),24.)+.3*rim);
}
float wave(float x,float phase){return sin(phase-x*5.4)+.17*sin(phase*1.61-7.*x);}
mat2 rot(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
