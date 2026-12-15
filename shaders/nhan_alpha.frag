#version 330
// Ảnh PIL (alpha thẳng, 8 bit) -> texture alpha nhân trước 16 bit. Mipmap sinh SAU bước này
// nên khi thu nhỏ, phần trong suốt (đen, alpha 0) không còn làm tối rìa chữ.
uniform sampler2D goc;
out vec4 frag;
void main() {
    vec4 t = texelFetch(goc, ivec2(gl_FragCoord.xy), 0);
    frag = vec4(t.rgb * t.a, t.a);
}
