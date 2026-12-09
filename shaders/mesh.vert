#version 330
in vec3 in_pos;
in vec3 in_normal;
uniform mat4 mvp;
uniform mat4 model;
out vec3 v_normal;
out vec3 v_world;
out float v_depth;
void main() {
    vec4 world = model * vec4(in_pos,1.0);
    v_world = world.xyz;
    v_normal = normalize(mat3(transpose(inverse(model))) * in_normal);
    gl_Position = mvp * vec4(in_pos,1.0);
    v_depth = gl_Position.w;
}
