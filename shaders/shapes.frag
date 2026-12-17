#version 330
in vec2 uv;
in vec2 local;
flat in vec2 extent;
flat in vec4 ink;
flat in vec4 mode;
uniform sampler2D nuclei;
uniform sampler2D artwork;
uniform sampler2D mat_na;   // mặt nạ nét vẽ tay (4 kênh), cùng cỡ với cảnh
uniform int cong;   // 0: pha alpha (tuyến tính) | 1: cộng sáng | 2: ghi giá trị hiển thị (ảnh lưu trữ sau hậu kỳ)
#include "mau.glsl"
out vec4 frag;
// cong 3: pha alpha kiểu cũ (giá trị hiển thị) trên màu đích đọc từ bản sao cảnh `dich`; trả về sao cho
// phép trộn ONE, ONE_MINUS_SRC_ALPHA cho đúng lin(mix(srgb(đích), màu, a)). Chỉ dùng cho móc thử bien_the.
uniform sampler2D dich;
vec4 cu_tren_dich(vec3 hien_thi, float a) {
    vec3 d = texelFetch(dich, ivec2(gl_FragCoord.xy), 0).rgb;
    return vec4(lin(mix(srgb(max(d, 0.0)), hien_thi, a)) - (1.0 - a) * d, a);
}
vec4 ra(vec3 rgb, float a) { if (cong == 3) return cu_tren_dich(rgb, a); return cong == 0 ? vec4(lin(rgb) * a, a) : (cong == 1 ? vec4(lin(rgb * a), a) : vec4(rgb * a, a)); }
float coverage(float d) { return clamp(0.5-d,0.0,1.0); }
// ---- nhiễu 3D cho hành tinh thủ tục
float h3(vec3 p){ p = fract(p*0.3183099+0.1); p *= 17.0; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); }
float vnoise(vec3 x){
    vec3 i = floor(x), f = fract(x); f = f*f*(3.0-2.0*f);
    return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x), mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),
               mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x), mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);
}
float fbm(vec3 p){ float v=0.0, a=0.5; for(int i=0;i<6;i++){ v+=a*vnoise(p); p=p*2.03+vec3(1.7,9.2,3.1); a*=0.5; } return v; }
void main() {
    int kind = int(mode.x);
    vec3 rgb = ink.rgb;
    float a = ink.a;
    if (kind == 0) { // rounded rectangle
        float r = min(mode.z,min(extent.x,extent.y)-1.0);
        vec2 q = abs(local) - extent + 1.0 + r;
        a *= coverage(length(max(q,0.0))+min(max(q.x,q.y),0.0)-r);
    } else if (kind == 1) { // disk or circular outline
        float d = length(local) - extent.x + 1.0;
        a *= coverage(mode.z > 0.0 ? abs(d + mode.z*0.5)-mode.z*0.5 : d);
    } else if (kind == 2) { // capsule with optional taper from tail to head
        float halfLine = mode.z, w = mode.w;
        float t = clamp((local.x+halfLine)/max(2.0*halfLine,0.001),0.0,1.0);
        float taper = w < 0.0 ? mix(0.18,1.0,t) : 1.0;
        a *= coverage(length(vec2(max(abs(local.x)-halfLine,0.0),local.y))-abs(w)*taper)*taper;
    } else if (kind == 3) {
        a *= max(exp(-6.1*dot(local/extent,local/extent))-0.00224,0.0)/0.99776;   // về đúng 0 ở mép quad (tuyến tính lộ mép)
    } else if (kind == 4) {
        vec2 tile = vec2(mod(mode.z,3.0), floor(mode.z/3.0));
        frag = texture(nuclei,(tile+uv)/3.0)*a; // premultiplied MSAA edges
        return;
    } else if (kind == 5) {
        vec2 st = uv;
        if (mode.w > 0.0) st.y = mix(mode.z, mode.w, uv.y);   // dải cắt dọc [v0, v1] (mặt nạ chữ)
        if (mode.w < 0.0) st.x = mix(mode.z, -mode.w, uv.x);  // dải cắt ngang [u0, u1] (quét chữ)
        vec4 tex = texture(artwork,st);              // tuyến tính, alpha đã nhân trước (gpu_renderer._nhan_alpha)
        if (cong == 3) frag = cu_tren_dich(srgb(tex.rgb/max(tex.a,1e-6))*rgb, tex.a*a);
        else if (cong == 2) frag = vec4(srgb(tex.rgb/max(tex.a,1e-6))*rgb*tex.a*a, tex.a*a);
        else frag = vec4(lin(rgb)*tex.rgb*a, tex.a*a);
        return;
    } else if (kind == 15) {   // ảnh lộ dần theo mặt nạ nét vẽ tay (core/ve_tay), kênh mode.z
        vec4 tex = texture(artwork, uv);
        float m = texelFetch(mat_na, ivec2(gl_FragCoord.xy), 0)[int(mode.z + 0.5)];
        frag = vec4(lin(rgb) * tex.rgb * a * m, tex.a * a * m);
        return;
    } else if (kind == 14) { // HÀNH TINH (Trái Đất): ảnh thật equirect nếu có (mode.w>0.5), không thì thủ tục
        float R = extent.x / 1.10;                        // quad rộng hơn đĩa 10% cho quầng khí quyển
        vec2 p = local / R; p.y = -p.y;
        float d = length(p);
        vec3 L = normalize(vec3(-0.55, 0.45, 0.70));       // hướng Mặt Trời
        vec3 atm = vec3(0.35, 0.62, 1.25);
        if (d > 1.0) {                                    // quầng khí quyển ngoài mép
            float halo = exp(-(d-1.0)*22.0);
            float lit = clamp(dot(normalize(p), normalize(L.xy))*0.6+0.5, 0.0, 1.0);
            rgb = atm * 0.9; a *= halo * lit * 0.85 * smoothstep(1.10, 1.0, d);
        } else {
            vec3 n = vec3(p, sqrt(1.0-d*d));
            float ct = cos(0.41), stt = sin(0.41);         // trục nghiêng 23,5°
            vec3 q = vec3(n.x*ct - n.y*stt, n.x*stt + n.y*ct, n.z);
            float lon = atan(q.x, q.z) + mode.z, lat = asin(clamp(q.y,-1.0,1.0));
            vec3 sp = vec3(cos(lat)*sin(lon), sin(lat), cos(lat)*cos(lon));
            vec3 col; float ocean;
            if (mode.w > 0.5) {
                col = srgb(texture(artwork, vec2(fract(lon/6.2831853+0.5), 0.5 - lat/3.1415926)).rgb);
                ocean = smoothstep(0.04, 0.15, col.b - col.r);
            } else {
                float h = fbm(sp*2.2 + 4.0);
                float land = smoothstep(0.52, 0.56, h);
                ocean = 1.0 - land;
                float dry = fbm(sp*5.0+11.0);
                vec3 green = mix(vec3(0.10,0.30,0.10), vec3(0.20,0.36,0.14), dry);
                vec3 desert = vec3(0.62,0.50,0.32);
                vec3 landc = mix(green, desert, smoothstep(0.55,0.70,dry) * (1.0-smoothstep(0.75,1.0,abs(sp.y))));
                vec3 sea = mix(vec3(0.01,0.07,0.22), vec3(0.03,0.22,0.42), smoothstep(0.40,0.52,h));
                col = mix(sea, landc, land);
                float ice = smoothstep(0.80, 0.86, abs(sp.y) + 0.06*fbm(sp*6.0));
                col = mix(col, vec3(0.92,0.95,1.0), ice);
                float cl = smoothstep(0.50, 0.72, fbm(sp*3.4 + vec3(mode.z*0.6, 0.0, 7.0)));
                col = mix(col, vec3(0.97), cl*0.85);
                ocean *= 1.0 - cl;
            }
            float diff = clamp(dot(n, L), 0.0, 1.0);
            float day = smoothstep(-0.12, 0.25, dot(n, L));
            vec3 H = normalize(L + vec3(0,0,1));
            float spec = pow(max(dot(n, H), 0.0), 60.0) * ocean * 0.8;
            rgb = col * (0.04 + 1.05*diff) + vec3(1.0,0.95,0.85)*spec;
            float rim = pow(1.0 - n.z, 2.6);
            rgb = mix(rgb, atm, rim * 0.75 * (0.25 + day)) ;
            rgb *= mix(0.12, 1.0, day);
            a *= coverage((d - 1.0) * R);
        }
    } else if (kind == 6) { // absorber rod, brushed cylindrical cross section
        float n = sqrt(max(0.0,1.0-pow(abs(local.x/extent.x),2.0)));
        rgb *= 0.32+0.50*n+0.16*exp(-40.0*pow(uv.x-0.33,2.0));
    } else if (kind == 7) { // moderator band
        a *= smoothstep(0.0,0.14,min(uv.y,1.0-uv.y));
    } else if (kind == 8) { // machined square fuel channel
        float edge = min(extent.x-abs(local.x),extent.y-abs(local.y));
        rgb *= mix(0.49,0.91+0.10*(1.0-uv.y),smoothstep(0.3,2.8,edge));
        rgb += 0.09*ink.rgb*exp(-pow((local.y+extent.y-2.0)/1.0,2.0));
        a *= coverage(0.5-edge);
    } else if (kind == 9) { // khối cầu chiếu sáng; mode.z > 0.5: cầu trong mờ sáng viền
        vec2 p = local/extent;
        float z = sqrt(max(0.0,1.0-dot(p,p)));
        vec3 N = vec3(p, z);
        vec3 L = normalize(vec3(-0.45,-0.64,0.87));
        float key = max(dot(N,L),0.0);
        float spec = pow(max(dot(N,normalize(L+vec3(0.0,0.0,1.0))),0.0),28.0);
        float edge = coverage(length(local)-extent.x+1.0);
        if (mode.z < 0.5) {
            rgb = ink.rgb*(0.20+0.88*key) + vec3(0.32)*spec;
            a *= edge;
        } else {
            float rim = pow(1.0-z,2.2);
            rgb = ink.rgb*(0.62+0.55*key) + vec3(0.22)*spec;
            a *= edge*(0.20+0.80*rim);
        }
    } else if (kind == 10) { // lá kim loại mỏng, ánh kim chạy dọc, mode.w = pha ánh kim
        float r = min(3.0,min(extent.x,extent.y)-0.5);
        vec2 q = abs(local) - extent + 1.0 + r;
        a *= coverage(length(max(q,0.0))+min(max(q.x,q.y),0.0)-r);
        float band = pow(max(0.0,sin(3.14159*(uv.y*0.9+0.05)+mode.w)),6.0);
        float brushed = 0.04*sin(local.y*0.9+local.x*0.07);
        rgb = ink.rgb*(0.62+0.30*uv.x+brushed) + vec3(1.0,0.93,0.70)*0.55*band;
    } else if (kind == 11) { // photon: sóng sin, mode.z = biên độ, mode.w = bước sóng (px)
        float y = mode.z*sin(6.28318*local.x/max(mode.w,1.0));
        float slope = mode.z*6.28318/max(mode.w,1.0)*cos(6.28318*local.x/max(mode.w,1.0));
        float d = abs(local.y-y)/sqrt(1.0+slope*slope);
        float ends = smoothstep(0.0,0.18,(extent.x-abs(local.x))/max(extent.x,1.0));
        a *= coverage(d-1.6)*ends;
    } else if (kind == 12) { // đám mây mật độ mềm (electron / điện tích)
        vec2 p = local/extent;
        float d2 = dot(p,p);
        a *= clamp((exp(-2.6*d2)-exp(-2.6))/(1.0-exp(-2.6)),0.0,1.0);
    } else if (kind == 13) { // chùm sáng mềm (đèn chiếu, tia X): mờ dần theo mặt cắt và hai đầu
        vec2 p = local/extent;
        a *= exp(-3.2*p.y*p.y) * smoothstep(1.0, 0.82, abs(p.x));
    }
    frag = ra(rgb, a);
}
