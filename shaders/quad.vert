#version 330
// Tứ giác lồi tuỳ ý (mặt khối 3D đã chiếu ra màn hình). 4 đỉnh theo thứ tự vòng quanh.
in vec4 pa;     // p0.xy, p1.xy
in vec4 pb;     // p2.xy, p3.xy
in vec4 color;
uniform vec2 canvas;
flat out vec2 q0;
flat out vec2 q1;
flat out vec2 q2;
flat out vec2 q3;
flat out vec4 ink;
void main() {
    vec2 P[4] = vec2[4](pa.xy, pa.zw, pb.xy, pb.zw);
    q0 = P[0]; q1 = P[1]; q2 = P[2]; q3 = P[3];
    ink = color;
    int order[4] = int[4](0, 1, 3, 2);
    vec2 c = (P[0] + P[1] + P[2] + P[3]) * 0.25;
    vec2 p = P[order[gl_VertexID]];
    vec2 d = p - c;
    float L = length(d);
    p += (L > 1e-4 ? d / L : vec2(0.0)) * 2.0;   // nới 2 px cho viền khử răng cưa
    gl_Position = vec4(2.0 * p / canvas - 1.0, 0.0, 1.0);
}
