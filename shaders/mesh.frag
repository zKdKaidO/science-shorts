#version 330
in vec3 v_normal;
in vec3 v_world;
in float v_depth;
uniform vec3 color;
uniform vec3 eye;
uniform float metal;
uniform float glow;
uniform float alpha;
uniform float fog0;
uniform float fog1;
#include "mau.glsl"
out vec4 frag;
void main() {
    vec3 n=normalize(v_normal);
    vec3 light=normalize(vec3(-0.35,0.85,0.45));
    vec3 v=normalize(eye-v_world);
    if (dot(n,v)<0.0) n=-n;          // mặt trong (ống hở, mặt sau vật trong suốt): lật pháp tuyến về phía máy quay
    vec3 h=normalize(light+v);
    float diff=max(dot(n,light),0.0);
    float spec=pow(max(dot(n,h),0.0),32.0);
    float hemis=.5+.5*n.y;
    vec3 rgb=color*(.25 + .60*diff + .20*hemis) + vec3(spec)*metal*.8 + color*glow;
    float fres=pow(1.0-max(dot(n,v),0.0),4.0);
    rgb+=color*fres*0.16;
    float fog=clamp((v_depth-fog0)/max(.001,fog1-fog0),0.0,1.0)*0.6;
    rgb=mix(rgb,vec3(.03,.04,.09),fog);
    frag=vec4(lin(rgb)*alpha,alpha);      // ánh sáng tính như cũ, pha màu (MSAA, trong suốt) trong tuyến tính
}
