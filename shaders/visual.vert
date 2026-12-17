#version 330
in vec2 p;
in vec2 q;
in vec3 low,mid,high;
in vec2 info;
out vec2 uv;
out vec3 a,b,c;
out vec2 data;
void main(){
    gl_Position=vec4(p/vec2(540,-960)+vec2(-1,1),0,1);
    uv=q;a=low;b=mid;c=high;data=info;
}
