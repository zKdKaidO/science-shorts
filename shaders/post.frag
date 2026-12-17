#version 330
in vec2 uv;
uniform sampler2D scene;
uniform sampler2D highlights;
uniform int pass;
uniform float warm, fade;
uniform vec2 shake;
uniform sampler2D picture;
#include "mau.glsl"
#include "nhieu.glsl"
#include "nen.glsl"
out vec4 frag;
const float NGUONG_LIN=0.4793;   // lin(0.72)
const float BLOOM_LIN=0.0086;    // = lin(0.20*(1-0.72)) / (1-NGUONG_LIN): quầng quanh vật trắng sáng như cũ
vec3 goi(vec3 c){ return min(c,0.78)+0.22*(1.0-exp(-max(c-0.78,0.0)/0.22)); }   // nén mềm cũ (từng kênh)
// Nén sáng: đỉnh <= 1 giữ đúng đường cũ (màu đặc không đổi); vượt 1 thì chia theo đỉnh (giữ tỉ lệ kênh,
// không lệch sắc độ), độ sáng theo đường cũ của màu xám cùng đỉnh, hoà dần về trắng tối đa 25 %.
vec3 nen_sang(vec3 c){
    float p=max(max(c.r,c.g),c.b);
    if(p<=1.0) return goi(c);
    float g=goi(vec3(p)).r;
    vec3 b=goi(c/p)*(g/goi(vec3(1.0)).r);
    return mix(b,vec3(g),0.25*(1.0-exp(-1.6*(p-1.0))));
}
void main(){
    if(pass==0 && nen_kieu>0){
        frag=vec4(nen_moi(uv),1.0);                      // nền chủ đề (video mới), đã tuyến tính
    } else if(pass==0){
        vec2 p=(uv-vec2(0.5,0.47))*vec2(1.125,2.0);
        float r=length(p);
        vec3 base=mix(vec3(0.021,0.032,0.080),vec3(0.051,0.029,0.035),warm);
        vec3 tint=mix(vec3(0.083,0.115,0.234),vec3(0.205,0.087,0.086),warm);
        frag=vec4(lin(mix(base,tint,pow(max(0.0,1.0-r),1.6))),1.0);
    } else if(pass==1){
        // Bloom trong tuyến tính: năng lượng vượt ngưỡng 0.72 (giá trị hiển thị như cũ)
        vec3 bright=vec3(0.0);
        vec2 stepUV=1.0/vec2(textureSize(scene,0));
        for(int y=-1;y<=1;y++) for(int x=-1;x<=1;x++)
            bright+=max(texture(scene,uv+vec2(x,y)*stepUV*2.0).rgb-NGUONG_LIN,0.0);
        frag=vec4(bright/9.0,1.0);
    } else if(pass==4){
        frag=vec4(srgb(max(texture(picture,uv).rgb,0.0)),1.0);   // motion blur cộng trong tuyến tính -> hiển thị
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
        // Quầng cộng trong tuyến tính, hệ số chỉnh để quầng trên nền tối sáng đúng như cũ (đo: kiem_tra_tham_my).
        vec3 e=srgb(max(texture(scene,p).rgb+halo*(BLOOM_LIN/81.0),0.0));
        e+=0.20*max(e-0.72,0.0);          // phần bloom tự thân của vùng sáng phẳng, như đường cũ
        frag=vec4(pow(max(nen_sang(e)*fade,0.0),vec3(1.0/1.04)),1.0);
    }
}
