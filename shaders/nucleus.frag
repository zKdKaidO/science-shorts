#version 330
in vec3 n;
in vec3 albedo;
in float depth;
flat in int particle;
uniform sampler2D neighbors;
#include "mau.glsl"
out vec4 frag;
void main() {
    vec3 N = normalize(n);
    vec3 L = normalize(vec3(-0.45,-0.64,0.87));
    float key = max(dot(N,L),0.0);
    float fill = max(dot(N,normalize(vec3(0.65,0.2,0.7))),0.0);
    float spec = pow(max(dot(N,normalize(L+vec3(0,0,1))),0.0),24.0);
    float contact = mix(0.66,1.0,smoothstep(-0.45,0.88,depth));
    float occlusion = 0.0;
    for (int i=0; i<8; ++i) {
        vec3 toOther = texelFetch(neighbors,ivec2(i,particle),0).xyz-N;
        float d = max(length(toOther),0.8);
        occlusion += max(dot(N,toOther/d),0.0)/(d*d);
    }
    contact *= clamp(1.0-0.25*occlusion,0.58,1.0);
    vec3 c = albedo*(0.26+0.68*key+0.13*fill)*contact + vec3(0.11)*spec;
    frag = vec4(lin(c),1.0);
}
