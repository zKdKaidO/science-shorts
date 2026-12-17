"""Renderer-owned batch resources. GL blend, target and viewport belong to Renderer."""
from collections import OrderedDict
from contextlib import ExitStack
from .engine import ROOT, H, RS

SHADERS = ROOT / "shaders"


def _source(name):
    return (SHADERS / name).read_text(encoding="utf8")


def _wrap(src, fragment=False):
    # The production scene texture stores its top row at GL y=0.
    version, body = src.split("\n", 1)
    if version.strip() != "#version 330":
        raise ValueError("Expected GLSL 330")
    body = body.replace("#include kit", _source("visual.glsl"))
    tail = "void main(){visualMain(); gl_Position.y=-gl_Position.y;}"
    if fragment:
        body = body.replace("gl_FragCoord.xy", f"vec2(gl_FragCoord.x,{H*RS}.0-gl_FragCoord.y)")
        body = body.replace("out vec4 f;", "vec4 f;")
        body += "\n" + _source("mau.glsl")
        tail = """uniform bool visualDisplay;
out vec4 visualResult;
void main(){
    visualMain();
    float a=clamp(f.a,0.,1.);
    vec3 rgb=clamp(f.rgb,0.,1.);
    visualResult=vec4((visualDisplay?rgb:lin(rgb))*a,a);
}"""
    return version+"\n#define main visualMain\n"+body+"\n#undef main\n"+tail


class VisualGPU:
    def __init__(self, ctx):
        self.ctx = ctx
        self.cache = OrderedDict()

    def _build(self, obj):
        with ExitStack() as stack:
            def keep(resource):
                stack.callback(resource.release)
                return resource

            if obj is None:
                vs, fs = _source("visual.vert"), _source("visual.frag")
            else:
                vs, fs = obj.vertex or _source("visual_screen.vert"), obj.fragment
            program = keep(self.ctx.program(vertex_shader=_wrap(vs), fragment_shader=_wrap(fs, True)))
            index = buf = None
            bindings = []
            if obj is None:
                buf = keep(self.ctx.buffer(reserve=65536, dynamic=True))
                bindings = [(buf,"2f 2f 3f 3f 3f 2f","p","q","low","mid","high","info")]
            elif obj.mesh:
                buf = keep(self.ctx.buffer(obj.mesh[0]))
                index = keep(self.ctx.buffer(obj.mesh[1]))
                bindings = [(buf,"3f 2f","point","param")]
            vao = keep(self.ctx.vertex_array(program, bindings, index))
            return stack.pop_all(), vao, buf

    def draw(self, command, records, display):
        obj = command.surface
        if obj not in self.cache:
            self.cache[obj] = self._build(obj)
            if len(self.cache) > 32:
                self.cache.popitem(last=False)[1][0].close()
        self.cache.move_to_end(obj)
        _, vao, buf = self.cache[obj]
        if "visualDisplay" in vao.program:  # constant black/white may fold the conversion
            vao.program["visualDisplay"].value = display
        if obj is None:
            if records.nbytes > buf.size:
                buf.orphan(records.nbytes)
            buf.write(records)
            vao.render(vertices=len(records))
        else:
            # No stale values when a resource is used by two scenes.
            for name in vao.program:
                if name not in ("point","param","gl_VertexID","visualDisplay"):
                    vao.program[name].value = command.uniforms[name]
            vao.render(vertices=-1 if obj.mesh else 3)

    def close(self):
        while self.cache:
            self.cache.popitem()[1][0].close()
