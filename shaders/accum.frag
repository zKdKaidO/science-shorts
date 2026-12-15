#version 330
in vec2 uv;
uniform sampler2D picture;
uniform float weight;
#include "mau.glsl"
out vec4 frag;
void main(){frag=vec4(lin(texture(picture,uv).rgb)*weight,1.0);}   // cộng mẫu motion blur trong tuyến tính
