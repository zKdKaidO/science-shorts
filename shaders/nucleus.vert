#version 330
uniform float radius;
in vec3 normal;
in vec3 center;
in vec3 pigment;
out vec3 n;
out vec3 albedo;
out float depth;
flat out int particle;
void main() {
    vec3 p = center + normal*radius;
    gl_Position = vec4(p.xy*0.91,-p.z*0.75,1.0);
    particle = gl_InstanceID;
    n = normal;
    depth = p.z;
    albedo = pigment;
}

