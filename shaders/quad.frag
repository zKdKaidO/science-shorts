#version 330
// Khử răng cưa theo khoảng cách tới 4 cạnh; mép chung giữa hai mặt kề nhau không bị hở.
flat in vec2 q0;
flat in vec2 q1;
flat in vec2 q2;
flat in vec2 q3;
flat in vec4 ink;
uniform float pixscale;   // số điểm ảnh thiết bị trên 1 pixel cảnh (siêu lấy mẫu RS)
uniform int cong;
#include "mau.glsl"
out vec4 frag;
// cong 3: pha alpha kiểu cũ (giá trị hiển thị) trên màu đích đọc từ bản sao cảnh `dich`; trả về sao cho
// phép trộn ONE, ONE_MINUS_SRC_ALPHA cho đúng lin(mix(srgb(đích), màu, a)). Chỉ dùng cho móc thử bien_the.
uniform sampler2D dich;
vec4 cu_tren_dich(vec3 hien_thi, float a) {
    vec3 d = texelFetch(dich, ivec2(gl_FragCoord.xy), 0).rgb;
    return vec4(lin(mix(srgb(max(d, 0.0)), hien_thi, a)) - (1.0 - a) * d, a);
}
float edge(vec2 a, vec2 b, vec2 p, float s) {
    vec2 e = b - a;
    float L = length(e);
    if (L < 1e-3) return 1e3;
    return s * dot(p - a, vec2(-e.y, e.x) / L);
}
void main() {
    vec2 p = gl_FragCoord.xy / pixscale;
    float area = (q1.x - q0.x) * (q2.y - q0.y) - (q2.x - q0.x) * (q1.y - q0.y)
               + (q2.x - q0.x) * (q3.y - q0.y) - (q3.x - q0.x) * (q2.y - q0.y);
    float s = area >= 0.0 ? 1.0 : -1.0;
    float d = min(min(edge(q0, q1, p, s), edge(q1, q2, p, s)), min(edge(q2, q3, p, s), edge(q3, q0, p, s)));
    float a = ink.a * clamp(d * pixscale + 1.0, 0.0, 1.0);
    if (cong == 3) { frag = cu_tren_dich(ink.rgb, a); return; }
    frag = cong == 0 ? vec4(lin(ink.rgb) * a, a) : (cong == 1 ? vec4(lin(ink.rgb * a), a) : vec4(ink.rgb * a, a));
}
