#version 330
in vec2 uv;
uniform sampler2D scene;
uniform sampler2D highlights;
uniform int pass;
uniform float warm, fade;
uniform vec2 shake;
uniform sampler2D picture;
#include "nhieu.glsl"
out vec4 frag;
void main(){
    if(pass==0){
        vec2 p=(uv-vec2(0.5,0.47))*vec2(1.125,2.0);
        float r=length(p);
        vec3 base=mix(vec3(0.021,0.032,0.080),vec3(0.051,0.029,0.035),warm);
        vec3 tint=mix(vec3(0.083,0.115,0.234),vec3(0.205,0.087,0.086),warm);
        frag=vec4(mix(base,tint,pow(max(0.0,1.0-r),1.6)),1.0);
    } else if(pass==1){
        vec3 bright=vec3(0.0);
        vec2 stepUV=1.0/vec2(textureSize(scene,0));
        for(int y=-1;y<=1;y++) for(int x=-1;x<=1;x++)
            bright+=max(texture(scene,uv+vec2(x,y)*stepUV*2.0).rgb-0.72,0.0);
        frag=vec4(bright/9.0,1.0);
    } else if(pass==3){
        // Bước cuối trước khi lượng tử hoá 8 bit (ảnh RGBA): hạt phim + dither ±1 LSB nhiễu xanh
        ivec2 q=ivec2(gl_FragCoord.xy);
        vec3 c=hat_phim(texture(picture,uv).rgb,q);
        frag=vec4(c+vec3(dither(q,0),dither(q,1),dither(q,2)),1.0);
    } else {
        vec2 p=uv-shake/vec2(textureSize(scene,0));
        vec2 stepUV=1.0/vec2(textureSize(highlights,0));
        vec3 halo=vec3(0.0);
        for(int y=-2;y<=2;y++) for(int x=-2;x<=2;x++)
            halo+=texture(highlights,p+vec2(x,y)*stepUV*1.65).rgb*float((3-abs(x))*(3-abs(y)));
        vec3 c=texture(scene,p).rgb+halo*(0.20/81.0);
        c=min(c,0.78)+0.22*(1.0-exp(-max(c-0.78,0.0)/0.22));
        frag=vec4(pow(max(c*fade,0.0),vec3(1.0/1.04)),1.0);
    }
}
