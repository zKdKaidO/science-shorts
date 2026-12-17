#version 330
in vec2 uv;
in float layer;
uniform int style;
out vec4 f;
void main(){
    float a=abs(uv.y-.5);
    vec3 c=mix(vec3(.015,.087,.139),vec3(.12,.59,.492),uv.x*.66+uv.y*.19);
    c+=.062*(1.-smoothstep(.01,.058,a));
    c*=1.-layer*.21;
    if(style==0)c=mix(c,vec3(.12,.48,.41),.44);
    f=vec4(c,(.39+.24*layer)*smoothstep(0.,.095,uv.x));
}

