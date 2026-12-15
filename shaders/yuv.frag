#version 330
// Đổi RGB (đã tone-map) sang YUV 4:2:0 BT.709 dải hẹp ngay trên GPU.
// plane 0 = Y (đủ phân giải), 1 = U (Cb), 2 = V (Cr) ở nửa phân giải:
// lấy mẫu tuyến tính đúng tâm khối 2x2 nên GPU tự lấy trung bình 4 điểm ảnh.
in vec2 uv;
uniform sampler2D picture;
uniform int plane;
#include "mau.glsl"
#include "nhieu.glsl"
out vec4 frag;
void main(){
    vec3 c = texture(picture, uv).rgb;
    ivec2 q = ivec2(gl_FragCoord.xy);
    if (plane == 0) c = hat_phim(c, q);        // hạt chỉ ở độ sáng; U, V là trung bình 2x2 nên bỏ qua
    float y = dot(c, vec3(0.2126, 0.7152, 0.0722));
    float v;
    if (plane == 0) v = (16.0 + 219.0*y)/255.0;
    else if (plane == 1) v = (128.0 + 224.0*(c.b - y)/1.8556)/255.0;
    else v = (128.0 + 224.0*(c.r - y)/1.5748)/255.0;
    frag = vec4(v + dither(q, plane), 0.0, 0.0, 1.0);   // dither ±1 LSB trước khi ghi 8 bit
}
