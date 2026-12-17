#version 330
in vec3 v_normal;
in vec3 v_world;
in vec3 v_local;
in float v_depth;
uniform vec3 color;
uniform vec3 eye;
uniform float glow;
uniform float alpha;
uniform float fog0;
uniform float fog1;
#include "mau.glsl"
out vec4 frag;

// ---------------------------------------------------------------- ÁNH SÁNG + VẬT LIỆU (core/anh_sang.py, core/vat_lieu.py)
// Shader riêng cho nhánh vật liệu; video cũ vẫn dùng mesh.frag nguyên bản (giống hệt từng bit).
uniform int so_den;              // tối đa 4 đèn
uniform vec4 den_vt[4];          // w = 0: xyz là HƯỚNG tới đèn; w = 1: xyz là VỊ TRÍ đèn điểm
uniform vec3 den_mau[4];         // màu × cường độ (giá trị hiển thị, có thể > 1)
uniform float den_tam[4];        // đèn điểm: bán kính tắt dần (m)
uniform vec3 troi, dat;          // ánh sáng trời (từ trên) và ánh hắt từ dưới
uniform vec3 mau_suong;
uniform float suong_k;           // độ đậm sương tối đa
uniform float van_nuoc;          // vân sóng ánh sáng dưới nước (cường độ), cộng vào đèn 0
uniform float t_anh;             // thời gian (giây) cho vân nước
// vật liệu: hai dải màu A (gốc) và B (đầu kia của trục chuyển màu), mỗi dải tối / giữa / sáng (đã lệch sắc)
uniform vec3 a_toi, a_giua, a_sang, b_toi, b_giua, b_sang;
uniform vec4 vl_truc;            // xyz trục trong vật, w = 1 nếu có chuyển màu
uniform vec2 vl_doan;            // đoạn chiếu lên trục: [tu, den] -> 0..1
uniform float vl_bong;           // độ nhẵn 0..1 (vệt sáng gọn hơn khi lớn)
uniform float vl_kim;            // kim loại 0..1: vệt sáng mang màu vật
uniform float vl_thau;           // ánh sáng thấm (vật mềm) 0..1
uniform float vl_vien;           // ánh viền khi đèn ở sau vật
uniform float vl_phat;           // tự phát sáng
uniform int vl_van;              // 0 không, 1 đốm, 2 vải dệt, 3 xước, 4 vảy
uniform float vl_van_k, vl_van_tan;

float bam3(vec3 p) { return fract(sin(dot(p, vec3(127.1, 311.7, 74.7))) * 43758.5453); }
float nhieu3(vec3 p) {
    vec3 i = floor(p), f = fract(p);
    vec3 s = f * f * (3.0 - 2.0 * f);
    float a = mix(mix(bam3(i), bam3(i + vec3(1, 0, 0)), s.x), mix(bam3(i + vec3(0, 1, 0)), bam3(i + vec3(1, 1, 0)), s.x), s.y);
    float b = mix(mix(bam3(i + vec3(0, 0, 1)), bam3(i + vec3(1, 0, 1)), s.x), mix(bam3(i + vec3(0, 1, 1)), bam3(i + vec3(1, 1, 1)), s.x), s.y);
    return mix(a, b, s.z);
}
float fbm3(vec3 p) { return 0.55 * nhieu3(p) + 0.3 * nhieu3(p * 2.03 + 7.1) + 0.15 * nhieu3(p * 4.11 + 3.7); }

// vân bề mặt -> lệch độ sáng (-1..1) của dải màu
float van(vec3 p) {
    vec3 q = p * vl_van_tan;
    if (vl_van == 1) return fbm3(q) * 2.0 - 1.0;
    if (vl_van == 2) {                                     // vải dệt chéo (twill) + sợi lốm đốm
        float d = sin((q.x + q.y + q.z) * 6.2832) * 0.3 + sin((q.x - q.y + q.z) * 31.4) * 0.12;
        return clamp(d + (fbm3(q * vec3(4.0, 0.8, 4.0)) - 0.5) * 1.3, -1.0, 1.0);   // sợi dọc lốm đốm (bạc màu)
    }
    if (vl_van == 3) {                                     // xước dài một chiều
        float s = nhieu3(vec3(q.x * 0.6, q.y * 25.0, q.z * 0.6));
        return (smoothstep(0.78, 0.95, s) - 0.15) * 2.0 + (fbm3(q) - 0.5) * 0.5;
    }
    if (vl_van == 4) {                                     // vảy: ô lục giác mờ
        vec2 g = q.xz * vec2(1.0, 1.15);
        vec2 c = fract(g) - 0.5;
        return (0.25 - dot(c, c)) * 3.0;
    }
    return 0.0;
}

vec3 day_mau(vec3 toi, vec3 giua, vec3 sang, float x) {
    if (x < 0.5) return mix(toi, giua, smoothstep(0.0, 1.0, x / 0.5));
    return mix(giua, sang, smoothstep(0.0, 1.0, min(1.0, (x - 0.5) / 0.5))) * (1.0 + 0.35 * max(0.0, x - 1.0));
}

float van_song(vec2 p, float t) {                          // vân sáng đáy nước (caustic) rẻ tiền
    vec2 q = p * 1.6;
    float c = 0.0;
    for (int i = 0; i < 3; i++) {
        q += vec2(sin(q.y * 1.3 + t * 0.9 + float(i)), cos(q.x * 1.1 - t * 0.7));
        c += 0.5 / (1.0 + 9.0 * abs(sin(q.x) * sin(q.y)));
    }
    return c / 1.5;
}

vec3 to_vat_lieu(vec3 n, vec3 v) {
    float lum_w = 0.0;
    vec3 E = mix(dat, troi, 0.5 + 0.5 * n.y);              // ánh sáng nền theo hướng mặt
    vec3 S = vec3(0.0);                                    // vệt sáng
    vec3 R = vec3(0.0);                                    // ánh viền
    float mu = mix(8.0, 96.0, vl_bong);
    float fres = pow(1.0 - max(dot(n, v), 0.0), 3.0);
    for (int i = 0; i < 4; i++) {
        if (i >= so_den) break;
        vec3 L; float k = 1.0;
        if (den_vt[i].w > 0.5) {
            vec3 d = den_vt[i].xyz - v_world;
            float r = length(d);
            L = d / max(r, 1e-4);
            k = 1.0 / (1.0 + (r * r) / max(1e-3, den_tam[i] * den_tam[i]));
        } else {
            L = normalize(den_vt[i].xyz);
        }
        vec3 c = den_mau[i] * k;
        if (i == 0 && van_nuoc > 0.0) c *= 1.0 + van_nuoc * (van_song(v_world.xz, t_anh) - 0.45);
        float ndl = dot(n, L);
        float w = vl_thau * 0.6;
        float diff = max((ndl + w) / (1.0 + w), 0.0);
        E += c * diff;
        vec3 h = normalize(L + v);
        S += c * pow(max(dot(n, h), 0.0), mu) * (ndl > 0.0 ? 1.0 : 0.0) * (0.15 + 0.85 * vl_bong);
        R += c * fres * max(0.0, dot(-L, v) + 0.35);       // đèn sau vật -> viền sáng màu đèn
    }
    float lum = dot(E, vec3(0.2126, 0.7152, 0.0722));
    vec3 tint = E / max(lum, 1e-3);                        // sắc của ánh sáng tới (độ chói 1)
    float g = 0.0;
    if (vl_truc.w > 0.5) g = clamp((dot(v_local, normalize(vl_truc.xyz)) - vl_doan.x) / max(1e-4, vl_doan.y - vl_doan.x), 0.0, 1.0);
    float x = 0.72 * lum + vl_van_k * van(v_local) * 0.5;      // mặt đủ sáng (lum ~1) rơi giữa "giữa" và "sáng"
    vec3 base = mix(day_mau(a_toi, a_giua, a_sang, x), day_mau(b_toi, b_giua, b_sang, x), g);
    vec3 giua = mix(a_giua, b_giua, g);
    vec3 rgb = base * mix(vec3(1.0), tint, 0.55);
    rgb += S * mix(vec3(1.0), giua * 1.6, vl_kim) * (1.0 - 0.5 * vl_thau);
    rgb += R * vl_vien * mix(vec3(1.0), giua, 0.35);
    rgb += vl_thau * 0.25 * a_sang * max(0.0, dot(tint, vec3(0.33))) * fres;   // mép vật mềm trong hơn
    rgb += giua * vl_phat;
    return rgb;
}

void main() {
    vec3 n=normalize(v_normal);
    vec3 v=normalize(eye-v_world);
    if (dot(n,v)<0.0) n=-n;          // mặt trong (ống hở, mặt sau vật trong suốt): lật pháp tuyến về phía máy quay
    vec3 rgb = to_vat_lieu(n, v) + color * glow;
    float fog = clamp((v_depth - fog0) / max(.001, fog1 - fog0), 0.0, 1.0) * suong_k;
    rgb = mix(rgb, mau_suong, fog);
    frag = vec4(lin(rgb) * alpha, alpha);
}
