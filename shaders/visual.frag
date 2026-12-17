#version 330
#include kit
in vec2 uv,data;
in vec3 a,b,c;
out vec4 f;
void main(){
    float h=data.y==1.?uv.x:uv.y;
    if(data.y==2.)h=length(uv-.5)*2.;
    vec3 rgb=ramp(a,b,c,h);
    float alpha=data.x;
    if(data.y==3.)alpha*=1.-smoothstep(.0,.51,length(uv-.5));
    if(data.y==4.)rgb+=.15*(noise(gl_FragCoord.xy*.046)-.5)+.09*(noise(gl_FragCoord.xy*.17)-.5);
    rgb+=.032*(hash(gl_FragCoord.xy)-.5);
    f=vec4(rgb,alpha);
}
