#version 330
// Hoà tan giữa khung trước (a) và khung hiện tại (b), k: 0 -> 1
in vec2 uv;
uniform sampler2D a;
uniform sampler2D b;
uniform float k;
#include "mau.glsl"
out vec4 frag;
void main(){
    frag = vec4(srgb(mix(lin(texture(a, uv).rgb), lin(texture(b, uv).rgb), k)), 1.0);   // hoà tan trong tuyến tính
}
