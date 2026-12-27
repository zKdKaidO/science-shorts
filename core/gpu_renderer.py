"""Một context GLFW ẩn trên GPU NVIDIA. Mọi điểm ảnh được vẽ bằng OpenGL:
dựng cảnh, bloom, tone-map và cả bước đổi màu RGB -> YUV 4:2:0 cho NVENC."""

from collections import OrderedDict
import os
from time import perf_counter
import glfw
import moderngl as gl
import numpy as np
from PIL import ImageColor
from .timeline import scene_time
from . import design_tokens
from .khong_gian import CY3

from .engine import H, W, RS, ROOT, FPS, ease_io, PALETTES, NUCLEONS, QUADS, Layer, IMAGE, WHITE, load_archive

SHADERS = ROOT / "shaders"
MSAA = 4            # số mẫu khử răng cưa cho Mesh3D (giới hạn bởi GL_MAX_SAMPLES)
FULL_VERTEX = """#version 330
in vec2 corner;
out vec2 uv;
void main() { uv=corner*0.5+0.5; gl_Position=vec4(corner,0.0,1.0); }
"""


def shader(name):
    src = (SHADERS / name).read_text(encoding="utf8")
    for lib in ("mau.glsl", "nhieu.glsl", "nen.glsl"):
        src = src.replace('#include "{}"'.format(lib), (SHADERS / lib).read_text(encoding="utf8"))
    return src


def sphere_mesh(stacks=18, slices=32):
    lat, lon = np.meshgrid(
        np.linspace(0, np.pi, stacks + 1), np.linspace(0, 2 * np.pi, slices + 1), indexing="ij"
    )
    vertices = np.stack((np.sin(lat) * np.cos(lon), np.sin(lat) * np.sin(lon), np.cos(lat)), axis=-1)
    a = np.arange(stacks * (slices + 1)).reshape(stacks, -1)[:, :-1].ravel()
    b = a + slices + 1
    indices = np.stack((a, b, a + 1, b, b + 1, a + 1), axis=-1)
    return vertices.astype("f4"), indices.astype("u4")


def packed_nucleons(kind, seed):
    # A rotated close-packed lattice gives contact and a readable silhouette.
    rng = np.random.default_rng(seed)
    pts = np.indices((13, 13, 13)).reshape(3, -1).T - 6
    pts = pts[pts.sum(axis=1) % 2 == 0]
    pts = pts + rng.uniform(-0.14, 0.14, pts.shape)
    count, protons = NUCLEONS[kind]
    pts = pts[np.argsort(np.linalg.norm(pts, axis=1))[:count]]
    rotation, _ = np.linalg.qr(rng.normal(size=(3, 3)))
    pts = pts @ rotation
    scale = 0.87 / np.linalg.norm(pts, axis=1).max()
    palette = np.array([ImageColor.getrgb(c) for c in PALETTES[kind]]) / 255.0
    ids = np.zeros(count, int)
    if len(palette) > 1:
        ids[protons:] = 1
        rng.shuffle(ids)
    colors = palette[ids] * rng.uniform(0.96, 1.04, (count, 1))
    return np.column_stack((pts * scale, colors)).astype("f4"), scale * 0.76


class Renderer:
    def __init__(self, profile=False, archive=None, motion_samples=3):
        self.window = self.ctx = None
        self.motion_samples = max(0,min(8,int(motion_samples)))
        self._pack_buffers = []
        self._sync_readback = os.environ.get("VISUAL_SYNC_READBACK") == "1"
        self.mesh_buffers = OrderedDict()
        self.textures = OrderedDict()
        self.profile = profile
        self.times = dict(frames=0, state=0.0, submit=0.0, gpu=0.0, read=0.0)
        if not glfw.init():
            raise RuntimeError("Không khởi tạo được GLFW. Hãy chạy trong phiên Windows có GPU NVIDIA.")
        try:
            glfw.window_hint(glfw.VISIBLE, glfw.FALSE)
            glfw.window_hint(glfw.CONTEXT_VERSION_MAJOR, 3)
            glfw.window_hint(glfw.CONTEXT_VERSION_MINOR, 3)
            glfw.window_hint(glfw.OPENGL_PROFILE, glfw.OPENGL_CORE_PROFILE)
            self.window = glfw.create_window(32, 32, "Physics shorts renderer", None, None)
            if not self.window:
                raise RuntimeError("Không tạo được context OpenGL 3.3 trên GPU.")
            glfw.make_context_current(self.window)
            self.ctx = gl.create_context(require=330)
            info = self.ctx.info
            self.device = info["GL_RENDERER"]
            print(
                f"Backend: ModernGL / GLFW | OpenGL vendor: {info['GL_VENDOR']}\n"
                f"OpenGL renderer / selected GPU: {self.device}\n"
                f"OpenGL version: {info['GL_VERSION']} | FFmpeg encoder: h264_nvenc",
                flush=True,
            )
            if "nvidia" not in info["GL_VENDOR"].lower() or any(
                name in self.device.lower() for name in ("llvmpipe", "software", "warp", "gdi generic")
            ):
                raise RuntimeError(
                    "GPU NVIDIA bắt buộc. Hãy chọn GPU hiệu năng cao cho python.exe trong Windows Graphics."
                )
            self._setup()
            self.photo = load_archive(archive) if archive else None
        except BaseException:
            self.close()
            raise

    def _target(self, width, height, dtype, depth=False):
        tex = self.ctx.texture((width, height), 4, dtype=dtype)
        tex.repeat_x = tex.repeat_y = False
        depth_attachment = self.ctx.depth_renderbuffer((width,height)) if depth else None
        return self.ctx.framebuffer([tex], depth_attachment=depth_attachment), tex

    def _setup(self):
        ctx = self.ctx
        self.quad = ctx.buffer(np.array([(-1, -1), (1, -1), (-1, 1), (1, 1)], "f4"))
        self.shape = ctx.program(vertex_shader=shader("shapes.vert"), fragment_shader=shader("shapes.frag"))
        self.instances = ctx.buffer(reserve=16384 * 12 * 4, dynamic=True)
        self.vao = ctx.vertex_array(
            self.shape,
            [(self.quad, "2f", "corner"), (self.instances, "4f 4f 4f /i", "box", "color", "params")],
        )
        self.shape["canvas"] = (W, H)
        # Tứ giác khử răng cưa cho các mặt khối 3D (dùng chung bộ đệm instance)
        self.quadprog = ctx.program(vertex_shader=shader("quad.vert"), fragment_shader=shader("quad.frag"))
        self.quad_vao = ctx.vertex_array(self.quadprog, [(self.instances, "4f 4f 4f /i", "pa", "pb", "color")])
        self.quadprog["canvas"] = (W, H)
        self.quadprog["pixscale"] = float(RS)
        self.premul = ctx.program(vertex_shader=FULL_VERTEX, fragment_shader=shader("nhan_alpha.frag"))
        self.premul_quad = ctx.vertex_array(self.premul, [(self.quad, "2f", "corner")])
        self.premul["goc"] = 9
        self.shape["nuclei"] = 0
        self.shape["artwork"] = 1
        for prog in (self.shape, self.quadprog):
            if "dich" in prog:
                prog["dich"] = 10
            if "mat_na" in prog:
                prog["mat_na"] = 11
        self.post = ctx.program(vertex_shader=FULL_VERTEX, fragment_shader=shader("post.frag"))
        self.screen = ctx.vertex_array(self.post, [(self.quad, "2f", "corner")])
        self.post["scene"] = 2
        self.post["highlights"] = 3
        self.post["picture"] = 5
        xanh = np.load(SHADERS / "nhieu_xanh_64.npy").astype("f4")
        self.xanh = ctx.texture((64, 64), 1, ((xanh + 0.5) / xanh.size).tobytes(), dtype="f4")
        self.xanh.filter = (gl.NEAREST, gl.NEAREST)
        self.xanh.use(8)
        self.post["xanh"] = 8
        # Cảnh vẽ ở RS lần độ phân giải; bước hậu kỳ lấy mẫu tuyến tính đúng tâm khối RS×RS -> khử răng cưa.
        self.scene, self.scene_tex = self._target(W * RS, H * RS, "f2", depth=True)
        self.dich, self.dich_tex = self._target(W * RS, H * RS, "f2")     # bản sao cảnh cho bien_the="blend_cu"
        self.mn, self.mn_tex = self._target(W * RS, H * RS, "f2")        # mặt nạ nét vẽ tay (core/ve_tay)
        self.bien_the = None      # móc thử đợt 3: None | "giam_alpha" | "blend_cu" (vật trong suốt ở lớp img)
        # Mesh3D vẽ vào FBO đa mẫu (MSAA) rồi resolve (glBlitFramebuffer) vào cảnh RS: 4 mẫu x RS^2.
        self.msaa = min(MSAA, int(ctx.max_samples))
        self.ms = None
        if self.msaa >= 2:
            size = (W * RS, H * RS)
            self.ms = ctx.framebuffer(
                [ctx.renderbuffer(size, 4, samples=self.msaa, dtype="f2")],
                ctx.depth_renderbuffer(size, samples=self.msaa))
        self.bright, self.bright_tex = self._target(W // 4, H // 4, "f2")
        # Giữ 16 bit tới bước cuối; chỉ lượng tử hoá 8 bit một lần, có dither (post.frag pass 3, yuv.frag).
        self.output, self.output_tex = self._target(W, H, "f2")
        self.rgba8, self.rgba8_tex = self._target(W, H, "f1")
        # Chuyển cảnh hoà tan (cross-dissolve) giữa hai khung: trộn trên GPU
        self.prev_out, self.prev_tex = self._target(W, H, "f2")
        self.mixed, self.mixed_tex = self._target(W, H, "f2")
        self.mixer = ctx.program(vertex_shader=FULL_VERTEX, fragment_shader=shader("mix.frag"))
        self.mix_quad = ctx.vertex_array(self.mixer, [(self.quad, "2f", "corner")])
        self.mixer["a"] = 6
        self.mixer["b"] = 7
        self.final, self.final_tex = self.output, self.output_tex
        # GPU time supersampling: buffer RGB high precision, không về CPU giữa các mẫu.
        self.accum, self.accum_tex = self._target(W,H,"f2")
        self.accum_program = ctx.program(vertex_shader=FULL_VERTEX, fragment_shader=shader("accum.frag"))
        self.accum_quad = ctx.vertex_array(self.accum_program,[(self.quad,"2f","corner")])
        self.accum_program["picture"] = 5
        self.mesh_program = ctx.program(vertex_shader=shader("mesh.vert"),fragment_shader=shader("mesh.frag"))
        # nhánh bộ đèn + vật liệu (core/anh_sang.py, core/vat_lieu.py): chương trình riêng, không đụng mesh.frag cũ
        self.mesh_program_vl = ctx.program(vertex_shader=shader("mesh_vl.vert"),fragment_shader=shader("mesh_vl.frag"))
        # Đổi màu sang YUV420 (BT.709) trên GPU: FFmpeg không phải chuyển đổi bằng CPU.
        self.yuv = ctx.program(vertex_shader=FULL_VERTEX, fragment_shader=shader("yuv.frag"))
        self.yuv_quad = ctx.vertex_array(self.yuv, [(self.quad, "2f", "corner")])
        self.yuv["picture"] = 5
        self.yuv["xanh"] = 8
        self.planes = []
        for w, h in ((W, H), (W // 2, H // 2), (W // 2, H // 2)):
            tex = ctx.texture((w, h), 1, dtype="f1")
            self.planes.append((ctx.framebuffer([tex]), tex, w * h))
        self.yuv_bytes = bytearray(W * H * 3 // 2)
        self.atlas = self._bake_atlas()
        self.atlas.use(0)
        self.pixels = bytearray(W * H * 4)
        self.timer = ctx.query(time=True) if self.profile else None

    def _bake_atlas(self):
        ctx = self.ctx
        tile = 416
        size = (tile * 3, tile * 3)
        ms = ctx.simple_framebuffer(size, components=4, samples=4, dtype="f2")
        atlas_fb, atlas = self._target(*size, "f2")
        program = ctx.program(vertex_shader=shader("nucleus.vert"), fragment_shader=shader("nucleus.frag"))
        verts, indices = sphere_mesh()
        vbo, ibo = ctx.buffer(verts), ctx.buffer(indices)
        data = ctx.buffer(reserve=256 * 6 * 4)
        neighbors = ctx.texture((8, 256), 4, dtype="f4")
        neighbors.use(4)
        program["neighbors"] = 4
        mesh = ctx.vertex_array(
            program, [(vbo, "3f", "normal"), (data, "3f 3f /i", "center", "pigment")], ibo
        )
        ms.use()
        ms.clear(0, 0, 0, 0, depth=1)
        ctx.enable_only(gl.DEPTH_TEST)
        for index, kind in enumerate(PALETTES):
            cloud, radius = packed_nucleons(kind, index + 71)
            data.write(cloud)
            # Local sphere centers in units of nucleon radius, for contact occlusion.
            xyz = cloud[:, :3]
            offsets = (xyz[None, :, :] - xyz[:, None, :]) / radius
            distance = np.linalg.norm(offsets, axis=2)
            # Hạt nhân nhỏ (alpha: 4 nucleon) có ít hơn 8 lân cận: phần thiếu đặt rất xa (không che sáng).
            k = min(8, len(cloud) - 1)
            nearest = np.argsort(distance, axis=1)[:, 1 : k + 1]
            table = np.zeros((len(cloud), 8, 4), dtype="f4")
            table[:, :, :3] = 100.0
            table[:, :k, :3] = offsets[np.arange(len(cloud))[:, None], nearest]
            neighbors.write(table, viewport=(0, 0, 8, len(cloud)))
            program["radius"] = radius
            ctx.viewport = (index % 3 * tile, index // 3 * tile, tile, tile)
            mesh.render(instances=len(cloud))
        ctx.copy_framebuffer(atlas_fb, ms)
        atlas.build_mipmaps()
        atlas.filter = (gl.LINEAR_MIPMAP_LINEAR, gl.LINEAR)
        # A draft skips the accumulation pass. Its first clear must restore a
        # live framebuffer, not the temporary multisample atlas released below.
        self.scene.use()
        for resource in (mesh, data, ibo, vbo, program, neighbors, ms, atlas_fb):
            resource.release()
        return atlas

    def _nhan_alpha(self, im):
        """Tải ảnh lên GPU và nhân trước alpha trên GPU (texture f2). Giữ nguyên framebuffer và blend đang dùng."""
        ctx = self.ctx
        goc = ctx.texture(im.size, 4, im.tobytes())
        tex = ctx.texture(im.size, 4, dtype="f2")
        fbo = ctx.framebuffer([tex])
        dang_dung = ctx.fbo
        ctx.disable(gl.BLEND)
        goc.use(9)
        fbo.use()
        self.premul_quad.render(gl.TRIANGLE_STRIP)
        dang_dung.use()
        ctx.enable(gl.BLEND)          # _texture chỉ được gọi trong _draw, nơi blend luôn bật
        fbo.release(); goc.release()
        return tex

    def _texture(self, im):
        key = id(im)
        if key in self.textures:
            self.textures.move_to_end(key)
            return self.textures[key][1]
        tex = self._nhan_alpha(im)
        tex.repeat_x = tex.repeat_y = False
        tex.build_mipmaps()
        tex.filter = (gl.LINEAR_MIPMAP_LINEAR, gl.LINEAR)
        tex.anisotropy = 4.0
        self.textures[key] = (im, tex)
        if len(self.textures) > 96:
            _, (_, old) = self.textures.popitem(last=False)
            old.release()
        return tex

    def _mesh_gpu(self, mesh, vl=False):
        # Bộ nhớ đệm LRU: lưới tĩnh (lru_cache) dùng lại VBO; lưới động (mũi tên, ống đổi mỗi khung)
        # bị đẩy ra và giải phóng VRAM khi vượt 512 lưới -> không rò bộ nhớ GPU khi dựng video dài.
        key=id(mesh) if not vl else (id(mesh),"vl")
        hit=self.mesh_buffers.get(key)
        if hit is not None and hit[0] is mesh:
            self.mesh_buffers.move_to_end(key)
            return hit[3]
        if hit is not None:
            _,vbo,ibo,vao=self.mesh_buffers.pop(key)
            vao.release();vbo.release();ibo.release()
        verts=np.asarray(mesh.vertices,dtype="f4")
        norms=np.asarray(mesh.normals,dtype="f4")
        indices=np.asarray(mesh.indices,dtype="u4").reshape(-1)
        interleaved=np.column_stack((verts,norms)).astype("f4")
        vbo=self.ctx.buffer(interleaved.tobytes())
        ibo=self.ctx.buffer(indices.tobytes())
        vao=self.ctx.vertex_array(self.mesh_program_vl if vl else self.mesh_program,[(vbo,"3f 3f","in_pos","in_normal")],ibo)
        self.mesh_buffers[key]=(mesh,vbo,ibo,vao)
        while len(self.mesh_buffers)>512:
            _,(_,v0,i0,a0)=self.mesh_buffers.popitem(last=False)
            a0.release();v0.release();i0.release()
        return self.mesh_buffers[key][3]

    def _dat_vat_lieu(self,p,job):
        """Uniform bộ đèn + vật liệu cho mesh_vl.frag (core/anh_sang.py, core/vat_lieu.py)."""
        from .anh_sang import bo_den
        from .vat_lieu import tu_mau
        den=job.den if job.den is not None else bo_den(design_tokens.ANH_SANG or "studio")
        vl=job.vl if job.vl is not None else tu_mau(job.color,job.metal)
        for ten,gt in list(den.uniform().items())+list(vl.uniform().items()):
            if p.get(ten,None) is None:
                continue
            if ten in ("den_vt","den_mau"):
                p[ten].write(np.asarray(gt,dtype="f4").tobytes())
            elif ten=="den_tam":
                p[ten].write(np.asarray(gt,dtype="f4").tobytes())
            else:
                p[ten].value=gt

    def _draw_mesh(self, layer):
        jobs=getattr(layer,"mesh_jobs",())
        if not jobs:return
        p=self.mesh_program
        opaque=[j for j in jobs if j.alpha>=0.999]
        transparent=[j for j in jobs if j.alpha<0.999]
        if transparent:
            transparent.sort(key=lambda j: -float(np.linalg.norm(j.camera.eye - np.asarray(j.xform)[:3,3])))
        for translucent, group in ((False,opaque),(True,transparent)):
            self.ctx.enable(gl.DEPTH_TEST)
            if translucent:
                self.ctx.depth_mask = False
                self.ctx.enable(gl.BLEND)
                self.ctx.blend_func=(gl.ONE,gl.ONE_MINUS_SRC_ALPHA)
            else:
                self.ctx.depth_mask = True
                self.ctx.disable(gl.BLEND)
            for job in group:
                if not np.asarray(job.mesh.indices).size:
                    continue
                moi=getattr(job,"vl",None) is not None or getattr(job,"den",None) is not None
                p=self.mesh_program_vl if moi else self.mesh_program
                cam=job.camera
                r,u,f=cam.r,cam.u,cam.f
                eye=cam.eye
                view=np.array([[*r,-r@eye],[*u,-u@eye],[*(-f),f@eye],[0,0,0,1]],dtype="f4")
                near,far=0.15,1000.0
                fx=2*cam.focal/W;fy=2*cam.focal/H
                # Khớp đúng phép chiếu của Cam3.project (y màn hình hướng xuống, tâm (W/2+sx, CY3+sy))
                # để lưới GPU và các hình 2D/Scene3 nằm đúng chồng lên nhau.
                proj=np.array([[fx,0,-2*cam.sx/W,0],[0,-fy,-(2*(CY3+cam.sy)/H-1),0],
                    [0,0,-(far+near)/(far-near),-2*far*near/(far-near)],
                    [0,0,-1,0]],dtype="f4")
                model=np.asarray(job.xform,dtype="f4")
                mvp=proj@view@model
                p["model"].write(np.ascontiguousarray(model.T).tobytes())
                p["mvp"].write(np.ascontiguousarray(mvp.T).tobytes())
                p["eye"].value=tuple(float(v) for v in eye)
                p["color"].value=tuple(float(v) for v in job.color)
                if not moi: p["metal"].value=float(job.metal)
                p["glow"].value=float(job.glow)
                p["alpha"].value=float(job.alpha)*(0.7 if self.bien_the=="giam_alpha" and job.alpha<0.999 else 1.0)
                p["fog0"].value=float(job.fog0)
                p["fog1"].value=float(job.fog1)
                if moi: self._dat_vat_lieu(p,job)
                self.ctx.wireframe=bool(job.wire)
                vao=self._mesh_gpu(job.mesh,moi)
                if translucent:
                    # Vật trong suốt: vẽ mặt sau trước rồi mặt trước -> không lộ vệt răng cưa của mặt khuất.
                    self.ctx.front_face="cw"           # phép chiếu lật trục y nên chiều quấn trên màn hình đảo
                    self.ctx.enable(gl.CULL_FACE)
                    for face in ("front","back"):
                        self.ctx.cull_face=face
                        vao.render(gl.TRIANGLES)
                    self.ctx.disable(gl.CULL_FACE)
                    self.ctx.front_face="ccw"
                else:
                    vao.render(gl.TRIANGLES)
            self.ctx.wireframe=False
        self.ctx.depth_mask = True
        self.ctx.disable(gl.DEPTH_TEST)
        self.ctx.disable(gl.BLEND)

    def _draw(self, layer, trong_suot=False):
        if trong_suot and self.bien_the:
            return self._draw_bien_the(layer)
        for image, records in layer.groups:
            if not len(records):
                continue
            if getattr(image, "_visual_batch", False):
                if getattr(self, "_visual", None) is None:
                    from .visual_gpu import VisualGPU
                    self._visual = VisualGPU(self.ctx)
                self._visual.draw(image, records, getattr(layer, "visual_neutral", False))
                continue
            if image is not None and image is not QUADS:
                self._texture(image).use(1)
            array = np.asarray(records, dtype="f4")
            if array.nbytes > self.instances.size:
                self.instances.orphan(array.nbytes)
            self.instances.write(array)
            if image is QUADS:
                self.quad_vao.render(gl.TRIANGLE_STRIP, vertices=4, instances=len(array))
            else:
                self.vao.render(gl.TRIANGLE_STRIP, vertices=4, instances=len(array))

    def _draw_bien_the(self, layer):
        """Vật trong suốt (alpha < 1) của lớp img: x0,7 alpha, hoặc pha kiểu cũ từng vật một (đọc lại đích mỗi lần)."""
        for image, records in layer.groups:
            if not len(records):
                continue
            if getattr(image, "_visual_batch", False):
                raise ValueError("Visual batches do not support experimental alpha overrides")
            if image is not None and image is not QUADS:
                self._texture(image).use(1)
            arr = np.asarray(records, dtype="f4")
            ia = 11 if image is QUADS else 7
            mo = arr[:, ia] < 0.999
            if self.bien_the == "giam_alpha":
                arr[mo, ia] *= 0.7
                lo = [arr]
            else:
                lo, i = [], 0                       # giữ đúng thứ tự vẽ: cụm đục vẽ chung, vật trong suốt vẽ lẻ
                while i < len(arr):
                    j = i + 1
                    while j < len(arr) and mo[j] == mo[i] and not mo[i]:
                        j += 1
                    lo.append(arr[i:j])
                    i = j
            for a in lo:
                cu = self.bien_the == "blend_cu" and a[0, ia] < 0.999
                if cu:
                    self.ctx.copy_framebuffer(self.dich, self.scene)
                    self.scene.use()
                    self.dich_tex.use(10)
                    self._cong(3)
                if a.nbytes > self.instances.size:
                    self.instances.orphan(a.nbytes)
                self.instances.write(np.ascontiguousarray(a))
                (self.quad_vao if image is QUADS else self.vao).render(gl.TRIANGLE_STRIP, vertices=4, instances=len(a))
                if cu:
                    self._cong(0)

    def _ve_mat_na(self, kenh):
        """Vẽ nét mặt nạ (vệt bút, con nhộng trắng) vào 4 kênh của self.mn, trộn MAX; ảnh kind 15 đọc lại."""
        ctx = self.ctx
        self.mn.use()
        self.mn.clear(0.0, 0.0, 0.0, 0.0)
        ctx.blend_func = (gl.ONE, gl.ONE)
        ctx.blend_equation = gl.MAX
        self._cong(2)
        for i, ds in enumerate(kenh):
            if not len(ds):
                continue
            self.mn.color_mask = tuple(j == i for j in range(4))
            arr = np.ascontiguousarray(np.concatenate(ds).astype("f4"))
            if arr.nbytes > self.instances.size:
                self.instances.orphan(arr.nbytes)
            self.instances.write(arr)
            self.vao.render(gl.TRIANGLE_STRIP, vertices=4, instances=len(arr))
        self.mn.color_mask = (True, True, True, True)
        ctx.blend_equation = gl.FUNC_ADD
        ctx.blend_func = (gl.ONE, gl.ONE_MINUS_SRC_ALPHA)
        self._cong(0)
        self.scene.use()
        self.mn_tex.use(11)

    def _pass(self, target, number):
        target.use()
        self.post["pass"] = number
        self.screen.render(gl.TRIANGLE_STRIP)

    def _render(self, img, add, shake, fade, target=None):
        ctx = self.ctx
        ctx.enable_only(0)
        if getattr(img, "visual_neutral", False):
            if (fade != 1 or any(shake) or img.mesh_jobs or img.photo_alpha or self.bien_the
                    or any(len(k) for k in getattr(img, "mat_na", ()))
                    or any(len(r) for _, r in add.groups)
                    or any(len(r) and not getattr(im, "_visual_batch", False) for im, r in img.groups)):
                raise ValueError("Display-space resolve requires a pure visual layer without fade or shake")
            self.scene.use()
            self.scene.clear()
            ctx.enable(gl.BLEND)
            ctx.blend_func = (gl.ONE, gl.ONE_MINUS_SRC_ALPHA)
            self._draw(img)
            ctx.disable(gl.BLEND)
            # Reuse production's linear sampler and crossfade pass at the first endpoint.
            self.scene_tex.use(6)
            self.scene_tex.use(7)
            self.mixer["k"] = 0.0
            (target or self.output).use()
            self.mix_quad.render(gl.TRIANGLE_STRIP)
            return
        self.atlas.use(2)
        self.atlas.use(3)
        self.post["warm"] = img.warm
        self._dat_nen(getattr(img, "nen", None))
        if self.ms is not None and getattr(img, "mesh_jobs", ()):
            # nền + Mesh3D trong FBO đa mẫu, resolve sang cảnh; Scene3 và 2D vẽ đè sau như cũ
            self.ms.clear(depth=1.0)
            self._pass(self.ms, 0)
            self._draw_mesh(img)
            ctx.copy_framebuffer(self.scene, self.ms)
            self.scene.use()
        else:
            self.scene.clear(depth=1.0)
            self._pass(self.scene, 0)
            self._draw_mesh(img)
        ctx.enable(gl.BLEND)
        ctx.blend_func = (gl.ONE, gl.ONE_MINUS_SRC_ALPHA)
        self._cong(0)
        if any(len(k) for k in getattr(img, "mat_na", ())):
            self._ve_mat_na(img.mat_na)
        self._draw(img, trong_suot=True)
        ctx.blend_func = (gl.ONE, gl.ONE)
        self._cong(1)
        self._draw(add)
        self._cong(0)
        ctx.disable(gl.BLEND)
        self.scene_tex.use(2)
        self._pass(self.bright, 1)
        self.bright_tex.use(3)
        self.post["shake"] = shake
        self.post["fade"] = fade
        self._pass(target or self.output, 2)
        if self.photo is not None and img.photo_alpha > 0:
            # Composite archival pixels after the simulation and its post-processing.
            layer = Layer()
            alpha = img.photo_alpha
            layer.put(0, W / 2, H / 2, W, H, (0.018, 0.020, 0.024), alpha)
            scale = min((W - 100) / self.photo.width, (H - 420) / self.photo.height)
            layer.put(
                IMAGE,
                W / 2,
                H / 2,
                self.photo.width * scale / 2,
                self.photo.height * scale / 2,
                WHITE,
                alpha,
                image=self.photo,
            )
            ctx.enable(gl.BLEND)
            ctx.blend_func = (gl.ONE, gl.ONE_MINUS_SRC_ALPHA)
            self._cong(2)               # ghi thẳng giá trị hiển thị: ảnh này dán SAU hậu kỳ
            self._draw(layer)
            self._cong(0)

    def _dat_nen(self, cfg):
        """Uniform nền chủ đề (core/nen.py) cho post pass 0; cfg None -> nen_kieu = 0, nền cũ."""
        if "nen_kieu" not in self.post:
            return
        if cfg is None:
            self.post["nen_kieu"] = 0
            return
        kieu, n0, n1, n2, t, k, vig = cfg
        self.post["nen_kieu"] = kieu
        for ten, v in (("nen0", n0), ("nen1", n1), ("nen2", n2)):
            self.post[ten] = tuple(v)
        self.post["nen_t"], self.post["nen_k"], self.post["nen_vig"] = t, k, vig

    def _cong(self, mode):
        self.shape["cong"] = mode
        self.quadprog["cong"] = mode

    def _scene(self, row, seconds):
        img, add = Layer(), Layer()
        animated, reference = scene_time(row, seconds)
        if design_tokens.NEN and design_tokens.CHU_DE:      # video mới: nền chủ đề mặc định, khung có thể đổi
            from .nen import nen
            nen(img, None, design_tokens.NEN, animated)
        shake = row["fn"](img, add, animated, reference) or (0.0, 0.0)
        return img, add, shake

    def _render_at(self,row,seconds):
        # Một thời điểm mẫu có thể không trùng lưới frame; hỗ trợ blur lấy mẫu tuỳ ý.
        seconds=max(0.0,min(row["D"]-1e-8,seconds))
        duration=row["D"]
        img,add,shake=self._scene(row,seconds)
        fade_in=row["fin"] is True
        fade=min(1.0,seconds/.35 if fade_in else 1.0,(duration-seconds)/.35 if row["fout"] else 1.0)
        xf=row.get("xfade",0.0)
        prev=row.get("prev")
        blend=prev is not None and xf>0 and seconds<xf
        if blend:
            p_img,p_add,p_shake=self._scene(prev,prev["D"]-1.0/FPS+seconds)
            self._render(p_img,p_add,p_shake,1.0,target=self.prev_out)
        self._render(img,add,shake,max(0.0,fade))
        if blend:
            self.ctx.disable(gl.BLEND)
            self.prev_tex.use(6)
            self.output_tex.use(7)
            self.mixer["k"]=ease_io(seconds/xf)
            self.mixed.use()
            self.mix_quad.render(gl.TRIANGLE_STRIP)
            self.final,self.final_tex=self.mixed,self.mixed_tex
        else:
            self.final,self.final_tex=self.output,self.output_tex

    def _compose(self,row,index):
        start=perf_counter()
        seconds=index/FPS
        samples=self.motion_samples
        if self.timer:
            self.timer.__enter__()
        if samples<=1:
            self._render_at(row,seconds)
        else:
            self.accum.use()
            self.accum.clear(0,0,0,0)
            for j in range(samples):
                # Góc màn trập 180°; jitter đều, tất định, không sinh ngẫu nhiên.
                dt=.5*((j+.5)/samples-.5)/FPS
                self._render_at(row,seconds+dt)
                self.accum.use()
                self.final_tex.use(5)
                self.accum_program["weight"] = 1.0/samples
                self.ctx.enable(gl.BLEND)
                self.ctx.blend_func=(gl.ONE,gl.ONE)
                self.accum_quad.render(gl.TRIANGLE_STRIP)
                self.ctx.disable(gl.BLEND)
            self.accum_tex.use(5)
            self._pass(self.output, 4)      # tổng tuyến tính -> giá trị hiển thị
            self.final,self.final_tex=self.output,self.output_tex
        if self.timer:
            self.timer.__exit__(None,None,None)
            self.times["gpu"] += self.timer.elapsed * 1e-9
        elapsed=perf_counter()-start
        self.times["state"]+=elapsed
        self.times["frames"]+=1
        if index%30==0:glfw.poll_events()

    def _hoan_thien(self, program, index):
        """Tham số bước cuối: số khung (nhiễu xanh xê dịch) và cường độ hạt phim."""
        self.xanh.use(8)
        program["khung"] = int(index)
        program["hat"] = float(getattr(design_tokens, "GRAIN", 0.0))

    def frame(self, row, index):
        """Ảnh RGBA (dùng cho preview PNG). Bộ nhớ trả về được dùng lại ở lần gọi sau."""
        self._compose(row, index)
        read_start = perf_counter()
        self._hoan_thien(self.post, index)
        self.final_tex.use(5)
        self.ctx.disable(gl.BLEND)
        self._pass(self.rgba8, 3)
        self.rgba8.read_into(self.pixels, components=4, alignment=1)
        self.times["read"] += perf_counter() - read_start
        return self.pixels

    def _write_yuv(self, row, index, target):
        self._compose(row, index)
        read_start = perf_counter()
        self._hoan_thien(self.yuv, index if getattr(design_tokens, "HAT_DONG", False) else 0)
        self.final_tex.use(5)
        offset = 0
        for plane, (fbo, _, size) in enumerate(self.planes):
            fbo.use()
            self.yuv["plane"] = plane
            self.yuv_quad.render(gl.TRIANGLE_STRIP)
            fbo.read_into(target, components=1, alignment=1, write_offset=offset)
            offset += size
        self.times["read"] += perf_counter() - read_start

    def frame_yuv(self, row, index):
        """Synchronous YUV420p reference. The next call reuses this bytearray."""
        self._write_yuv(row, index, self.yuv_bytes)
        return self.yuv_bytes

    def _prepare_readback(self, row, index):
        """Check the first frame against the same three FBOs before streaming."""
        self.frame_yuv(row, index)
        start = perf_counter()
        try:
            for _ in range(2):
                self._pack_buffers.append(self.ctx.buffer(reserve=len(self.yuv_bytes)))
            for buf in self._pack_buffers:
                offset = 0
                for fbo, _, size in self.planes:
                    fbo.read_into(buf, components=1, alignment=1, write_offset=offset)
                    offset += size
                if buf.read() != self.yuv_bytes:
                    raise ValueError("Dữ liệu YUV trong bộ đệm không khớp")
        except (gl.Error, ValueError, MemoryError) as exc:
            self._sync_readback = True
            self._release_pack_buffers()
            print(f"Không dùng PBO, chuyển sang đọc đồng bộ: {exc}", flush=True)
        else:
            print("YUV420p: 2 PBO, khung đầu khớp từng byte", flush=True)
        self.times["read"] += perf_counter() - start

    def _release_pack_buffers(self):
        while self._pack_buffers:
            self._pack_buffers.pop().release()

    def _download(self, buf):
        start = perf_counter()
        buf.read_into(self.yuv_bytes)
        self.times["read"] += perf_counter() - start
        return self.yuv_bytes

    def iter_yuv(self, row, indices):
        """Submit frame n before downloading n-1. Consume each result immediately."""
        pending = None
        for index in indices:
            if self._sync_readback:
                yield self.frame_yuv(row, index)
            elif not self._pack_buffers:
                self._prepare_readback(row, index)
                yield self.yuv_bytes
            else:
                a, b = self._pack_buffers
                current = b if pending is a else a
                self._write_yuv(row, index, current)
                if pending is not None:
                    yield self._download(pending)
                pending = current
        if pending is not None:
            yield self._download(pending)

    def close(self):
        if self.ctx:
            self._release_pack_buffers()
            for _, texture in self.textures.values():
                texture.release()
            self.textures.clear()
            for mesh,vbo,ibo,vao in self.mesh_buffers.values():
                vao.release();vbo.release();ibo.release()
            self.mesh_buffers.clear()
            if getattr(self, "_visual", None) is not None:
                self._visual.close()
                self._visual = None
            self.ctx.release()
            self.ctx = None
        if self.window:
            glfw.destroy_window(self.window)
            self.window = None
        glfw.terminate()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()
