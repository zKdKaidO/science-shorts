// Nền có chiều sâu (đợt 3, core/nen.py). Kết quả là màu TUYẾN TÍNH, trộn từ 3 tầng nền của chủ đề:
// mau = n0 + k * (w1 * (n1 - n0) + w2 * (n2 - n0)), w1 + w2 <= 1, rồi nhân vignette.
// k do Python tính để tương phản độ chói trong nền <= 1,12:1 (giới hạn đề ra 1,15).
uniform int nen_kieu;          // 0 = nền cũ; 1 gradient, 2 lưới, 3 hạt bokeh, 4 giấy
uniform vec3 nen0, nen1, nen2;
uniform float nen_t, nen_k, nen_vig;

float bam(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
vec2 bam2(vec2 p) { return fract(sin(vec2(dot(p, vec2(127.1, 311.7)), dot(p, vec2(269.5, 183.3)))) * 43758.5453); }
float nhieu_tron(vec2 p) {
    vec2 i = floor(p), f = fract(p);
    vec2 s = f * f * (3.0 - 2.0 * f);
    return mix(mix(bam(i), bam(i + vec2(1, 0)), s.x), mix(bam(i + vec2(0, 1)), bam(i + vec2(1, 1)), s.x), s.y);
}
float fbm(vec2 p) {
    float v = 0.0, a = 0.5;
    for (int i = 0; i < 5; i++) { v += a * nhieu_tron(p); p = p * 2.03 + vec2(17.1, 9.2); a *= 0.5; }
    return v;
}
// đường lưới mảnh, rộng ~ w pixel (toạ độ pixel khung 1080x1920)
float duong(vec2 px, float buoc, float w) {
    vec2 d = abs(fract(px / buoc + 0.5) - 0.5) * buoc;
    return 1.0 - smoothstep(0.0, w, min(d.x, d.y));
}

vec3 nen_moi(vec2 uv) {
    vec2 px = uv * vec2(1080.0, 1920.0);
    vec2 p = (uv - 0.5) * vec2(1.0, 1.7778);
    float t = nen_t;
    vec2 c1 = vec2(-0.28 + 0.10 * sin(0.13 * t), 0.42 + 0.07 * cos(0.11 * t));
    vec2 c2 = vec2(0.30 + 0.09 * cos(0.10 * t + 1.3), -0.38 + 0.08 * sin(0.12 * t + 0.7));
    float w1 = exp(-dot(p - c1, p - c1) / 0.26);
    float w2 = 0.75 * exp(-dot(p - c2, p - c2) / 0.34);
    if (nen_kieu == 2) {                                  // lưới: ô nhỏ 40 px, ô lớn 200 px, trôi rất chậm
        vec2 q = px + vec2(0.0, 6.0 * t);
        w2 = 0.35 * w2 + 0.45 * duong(q, 40.0, 1.1) + 0.55 * duong(q, 200.0, 1.6);
        w1 *= 0.6;
    } else if (nen_kieu == 3) {                           // bokeh: mỗi ô 220 px một đốm mềm, trôi lên
        vec2 q = px + vec2(4.0 * sin(0.2 * t), 10.0 * t);
        vec2 o = floor(q / 220.0);
        float b = 0.0;
        for (int j = -1; j <= 1; j++) for (int i = -1; i <= 1; i++) {
            vec2 cell = o + vec2(i, j);
            vec2 r = bam2(cell);
            vec2 tam = (cell + 0.2 + 0.6 * r) * 220.0;
            float R = 30.0 + 50.0 * bam(cell + 3.7);
            float sang = step(0.45, bam(cell + 9.1)) * (0.5 + 0.5 * r.y);
            b = max(b, sang * (1.0 - smoothstep(R * 0.55, R, length(q - tam))));
        }
        w2 = 0.5 * w2 + 0.8 * b;
    } else if (nen_kieu == 4) {                           // giấy: thớ sợi dọc + đốm, không trôi
        float n = fbm(px * vec2(0.012, 0.05)) * 0.6 + fbm(px * 0.09) * 0.4;
        w1 = 0.55 * w1 + 0.9 * smoothstep(0.35, 0.75, n);
        w2 *= 0.5;
    }
    float s = w1 + w2;
    if (s > 1.0) { w1 /= s; w2 /= s; }
    vec3 c = nen0 + nen_k * (w1 * (nen1 - nen0) + w2 * (nen2 - nen0));
    float r = length(p * vec2(1.0, 0.75));
    return c * (1.0 - nen_vig * smoothstep(0.35, 1.25, r));
}
