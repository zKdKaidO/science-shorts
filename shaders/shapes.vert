#version 330
in vec2 corner;
in vec4 box;       // center and half extents, in scene pixels
in vec4 color;
in vec4 params;    // primitive, rotation, shape-specific parameters
uniform vec2 canvas;
out vec2 uv;
out vec2 local;
flat out vec2 extent;
flat out vec4 ink;
flat out vec4 mode;
void main() {
    uv = corner * 0.5 + 0.5;
    local = corner * box.zw;
    extent = box.zw;
    ink = color;
    mode = params;
    float c = cos(params.y), s = sin(params.y);
    vec2 pixel = box.xy + mat2(c,s,-s,c) * local;
    // Row zero is the bottom framebuffer row, so readback is already top-down.
    gl_Position = vec4(2.0 * pixel / canvas - 1.0, 0.0, 1.0);
}
