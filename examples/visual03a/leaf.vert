#version 330
in vec3 point;
in vec2 param;
out vec2 uv;
out float layer;
uniform float t;
void main(){
    layer=point.z;uv=param;
    vec2 p=point.xy;
    p.x+=.065*sin(t*.97+layer+p.y*7.)*p.y+.018*t*(1.+layer);
    p.y+=.012*sin(9.*p.x+t*1.3)*p.y;
    gl_Position=vec4(2.*p-1.,0.,1.);
}

