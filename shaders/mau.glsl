// Đổi giá trị hiển thị (sRGB) <-> tuyến tính. Bản "mở rộng": giữ dấu và giữ giá trị > 1 (màu phát sáng).
// Mọi phép pha màu (alpha, cộng sáng, mipmap, MSAA, motion blur, hoà tan) làm trên giá trị tuyến tính.
vec3 lin(vec3 c) { vec3 a = abs(c); return sign(c) * mix(a / 12.92, pow((a + 0.055) / 1.055, vec3(2.4)), step(0.04045, a)); }
vec3 srgb(vec3 c) { vec3 a = abs(c); return sign(c) * mix(a * 12.92, 1.055 * pow(a, vec3(1.0 / 2.4)) - 0.055, step(0.0031308, a)); }
