// Dùng chung cho post.frag và yuv.frag: dither nhiễu xanh, hạt phim, đổi sRGB <-> tuyến tính.
uniform sampler2D xanh;   // nhiễu xanh 64x64 (cong_cu/tao_nhieu_xanh.py), R = (hạng + 0.5) / 4096
uniform int khung;        // số khung: nhiễu xê dịch mỗi khung, không đứng yên
uniform float hat;        // cường độ hạt phim (design_tokens.GRAIN), 0 = tắt

// sRGB mở rộng: giữ nguyên giá trị > 1 (màu phát sáng) theo cùng đường cong
vec3 lin(vec3 c) { vec3 a = abs(c); return sign(c) * mix(a / 12.92, pow((a + 0.055) / 1.055, vec3(2.4)), step(0.04045, a)); }
vec3 srgb(vec3 c) { vec3 a = abs(c); return sign(c) * mix(a * 12.92, 1.055 * pow(a, vec3(1.0 / 2.4)) - 0.055, step(0.0031308, a)); }

float nhieu_xanh(ivec2 p, int kenh) {
    int k = khung * 3 + kenh;
    ivec2 lech = ivec2(fract(vec2(float(k)) * vec2(0.7548777, 0.5698403)) * 64.0);   // dãy R2: dời đều
    return fract(texelFetch(xanh, (p + lech) & 63, 0).r + float(k) * 0.6180340);
}
// Phân bố tam giác (TPDF) trên (-1, 1): sai số lượng tử không còn phụ thuộc vào tín hiệu
float tam_giac(float u) { return u < 0.5 ? sqrt(2.0 * u) - 1.0 : 1.0 - sqrt(2.0 - 2.0 * u); }
float dither(ivec2 p, int kenh) { return tam_giac(nhieu_xanh(p, kenh)) / 255.0; }

uvec3 pcg3(uvec3 v) {
    v = v * 1664525u + 1013904223u;
    v.x += v.y * v.z; v.y += v.z * v.x; v.z += v.x * v.y;
    v ^= v >> 16u;
    v.x += v.y * v.z; v.y += v.z * v.x; v.z += v.x * v.y;
    return v;
}
// Hạt phim: nhiễu gần Gauss (độ lệch chuẩn 1), độ sáng tuyến tính dao động ~ sqrt(L) như nhiễu photon,
// nhân đều 3 kênh nên không lệch màu. Áp trong không gian tuyến tính.
vec3 hat_phim(vec3 c, ivec2 p) {
    if (hat <= 0.0) return c;
    vec3 u = vec3(pcg3(uvec3(p, khung))) / 4294967295.0;
    float n = (u.x + u.y + u.z - 1.5) * 2.0;
    vec3 l = lin(max(c, 0.0));
    float L = dot(l, vec3(0.2126, 0.7152, 0.0722));
    return srgb(l * clamp(1.0 + hat * n * inversesqrt(max(L, 1e-4)), 0.0, 3.0));
}
