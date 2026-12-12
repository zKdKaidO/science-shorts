# science-shorts (thư mục máy: vatly_shorts) — ghi nhớ cho Claude (core 1.0.1)

## 1. Luật kênh (bất di bất dịch)
- Kênh Shorts/TikTok/Reels **khoa học dễ hiểu** tiếng Việt (không còn giới hạn Vật lí): giải thích nhanh, rõ chuyện đời sống và tin đang được quan tâm bằng kiến thức khoa học đã kiểm chứng. Khung 1080×1920 (`engine.W, H`), 60 fps.
- Tên thư mục trên máy giữ `vatly_shorts` (đổi tên sẽ làm hỏng `tts_env`); repo GitHub private `science-shorts`.
- Render CHỈ bằng GPU (RTX 5060 Ti 16GB, ModernGL + NVENC), cấm render CPU. Windows, Python 3.9.13.
- Claude là người dựng video hoàn chỉnh trên GPU của người dùng: sinh voice bản D (`python cong_cu/sinh_voice.py <ten>`) → render (`python render.py video_<ten>`) → kiểm tra file ra → xoá `du_an/video_<ten>/out/` (clip lẻ, bản nháp); bản hoàn chỉnh tự nằm ở `thanh_pham/video_<ten>.mp4`. Giọng thu thật của người dùng (nếu có) luôn được ưu tiên.
- Kiến thức phải chính xác, đã kiểm chứng: chỉ dùng kiến thức khoa học tự nhiên (vật lí, hoá, sinh, địa, thiên văn…) được giới khoa học toàn cầu công nhận là đúng, không giới hạn trong SGK; số liệu theo nguồn chuẩn quốc tế (CODATA, SI, IUPAC, NASA/ESA, WHO/IAEA…). CẤM nội dung gây tranh cãi hay chưa được giới khoa học thống nhất (giả thuyết, giả khoa học, "nghe nói", lịch sử ai phát minh trước đang tranh cãi, chính trị/tôn giáo, lời khuyên y tế cá nhân). Không chắc → bỏ, hoặc nói đúng mức ("khoảng", "thường"), không thổi phồng. Mỗi số liệu/tên/năm trong kịch bản phải kiểm lại trước khi người dùng duyệt; đơn giản hoá cho dễ hiểu nhưng không được sai.
- Chữ trên hình tiếng Việt (từ 11/12/2026; trước đó là tiếng Anh), voice tiếng Việt, tự nhiên. Chỉ nêu tên nhà khoa học chính. Ký hiệu, công thức, đơn vị giữ dạng quốc tế.
- Phụ đề kiểu Shorts: `the_chu.phu_de` + `phu_de_in` (IN HOA, trắng, viền tối, bóng; từ trong `[ngoặc]` đổi vàng). Không dùng dấu "·" ngăn chữ. Xen cảnh thật (ảnh/video NASA, ESA… phạm vi công cộng hoặc giấy phép cho phép) với cảnh code: thật cho "chuyện có thật", code cho "cơ chế bên trong". Mọi cảnh thật phải có dòng ghi nguồn nhỏ trên hình lúc hiện (vd "Ảnh: NASA/JPL-Caltech") và trong `tieu_de.txt`; giữ `assets/CREDIT.txt`.
- Voice không bao giờ đọc công thức; công thức chỉ hiện trên hình, mỗi khung ≤ 1 thẻ công thức, không rối.
- Nhịp đọc đều 3,5 tiếng/giây; thời lượng khung = số tiếng / 3,5 + 0,5 s.
- Hình đẹp, có chuyển động, nhiều góc máy, có SFX; không dùng người que (dùng mô hình 3D mượt).
- Chủ đề: bất kỳ chủ đề khoa học nào (vật lí, hoá, sinh, địa, thiên văn, công nghệ, an toàn đời sống), ưu tiên móc từ tin đang nóng (xem `tai_lieu/NGUON_CHU_DE.md`), theo luật kiến thức ở trên. Người dùng chọn chủ đề và duyệt kịch bản TRƯỚC khi viết code.

## 2. Cấu trúc thư mục và quy trình
- `core/` — engine 2D (Layer), easing, thẻ chữ, typography, camera/Scene3, Mesh3D, gpu_renderer, pipeline (CLI thật), timeline.
- `am_thanh/` — tổng hợp 46 âm (`am_thanh.py` + `bo_sung.py`), tự gắn âm (`tu_dong.py`), `thay_the/<ten>.wav` để thay âm, `python -m am_thanh.nghe_thu`.
- `thu_vien_3d/` — `hinh_hoc` (lưới tam giác), `vat_ly` (hàm SI theo SGK), `hat_nhan`, `y_khoa`.
- `fonts/` — BeVietnamPro, Inter, PatrickHand, DejaVuSansMono. `shaders/` — GLSL. `assets_chung/` — ảnh dùng chung cho `photo_card`.
- `thanh_pham/` — mp4 hoàn chỉnh của MỌI video (không lên git) + `da_dang.json` (sổ đã đăng). Người dùng bấm "Đánh dấu đã đăng" trên web; tới hẹn (mặc định 1 ngày) `web/da_dang.py` xoá đúng file mp4, giữ nguyên `du_an/`. Không tự xoá mp4 chưa đánh dấu.
- `du_an/video_*/` — mỗi video một thư mục nguồn; `video_mau/` là khuôn (`python tao_video_moi.py <ten>`), `video_demo/` là mẫu nhỏ. Các video cũ đầy đủ (lò phản ứng, sóng điện từ, tia X, E10, bình gas, Lorentz) đã xoá khỏi thư mục nhưng còn trong git ở tag `luu-chu-de-cu`: xem bằng `git show luu-chu-de-cu:video_song_dien_tu/canh_a.py`.
- `cong_cu/thu_thap.py` — quét tin theo `nguon_chu_de/nguon.yaml` → `du_lieu/tin_<ngày>.md`; tự chạy lần đầu mở máy mỗi ngày (Task Scheduler `ScienceShorts-ThuThapTin`, đặt bằng `cong_cu/dat_lich_thu_thap.ps1`).
- `quy_trinh/cham_diem.md` — người dùng nói "chấm điểm tin hôm nay" → lọc + chấm 6 tiêu chí → `de_xuat/de_xuat_chu_de_<ngày>.md`. `quy_trinh/khuon_kich_ban.md` — gói nghiên cứu → kịch bản có kế hoạch hình từng khung.
- `web/may_chu.py` — bảng điều khiển web (127.0.0.1:8765, từ xa: https://shorts.zkd.id.vn qua Cloudflare Tunnel + Access). Người dùng nhắn "làm việc trên web" → xử lý `yeu_cau/cho/` theo `quy_trinh/hang_doi_web.md`.
- `render.py` — lệnh dựng; `kiem_tra.py` — kiểm tra môi trường + logic; `tests/` — unittest; `tai_lieu/` — `SO_TAY_API.md`, `HUONG_DAN.md`, `NGUON_CHU_DE.md`, `PHIEN_BAN.txt`, `BAO_CAO.md`.
- Mỗi video `du_an/video_<ten>/`: `video.py`, `the_gioi.py` (helper riêng), `canh_a.py`, `canh_b.py`, `kich_ban.txt` (nội dung markdown), `tieu_de.txt`, `assets/` (tuỳ chọn), `voice/khung_NN.{wav,mp3,m4a,aac,flac,ogg}`. Bàn giao = zip đúng thư mục đó, không kèm `out/`, `__pycache__`.
- Lệnh (cờ thật, parse ở `core/pipeline.py:main`; `render.py` chỉ tự xử lý `--list`, `--draft`):
  - `python render.py --list` · `python render.py <video>` · `python render.py <video> 3` · `<video> 1-3` · `<video> 1-3 --only` (chỉ clip lẻ)
  - `--preview` (4 PNG/khung ở 15/45/75/97 % + `contact.jpg` vào `out/xem_truoc/`), `--draft` (30 fps, RS=1, không motion blur), `--mb N` (0–8, mặc định 3), `--no-sfx`, `--profile`, `--output-root PATH`.
- Thời lượng thật = độ dài voice + 0,35 s (`pipeline.PAD`); thiếu voice → dùng thời lượng trong KHUNG. Hoạt hình tự co giãn theo voice.
- Quy trình: kịch bản (markdown, kiến thức đã kiểm chứng) → người dùng duyệt → code → kiểm tra (mục 6) → Claude sinh voice D + render GPU → dọn clip lẻ → bàn giao `thanh_pham/video_<ten>.mp4` + `tieu_de.txt`.

## 3. Hợp đồng video.py
```python
from canh_a import khung1, ...; from canh_b import ...
TEN = "English title"          # bắt buộc
CORE_MIN = (1, 0, 1)           # render.py báo lỗi nếu > core.CORE_VERSION
BANG_AM = "dien_anh"           # "giay_but" | "ky_thuat_so" | "dien_anh" (mặc định dien_anh)
TU_DONG_AM = True              # thẻ chữ tự gắn tiếng (pop, swish, stamp...)
MB_CHU = False                 # CHÚ Ý: core hiện KHÔNG đọc hằng này (chỉ giữ cho đồng bộ)
KHUNG = [(1, "Tên", khung1, 10.5, True, False),   # (số, tên, hàm, thời lượng gốc s, vào, ra)
         (2, "Tên", khung2, 13.9, 0.5, False)]    # bắt buộc, không rỗng
SFX = {1: [(0.3, "blip"), (2.9, "shimmer", 1.2)]}
CUES = {}                      # {khung: [(giây audio, giây hoạt hình gốc)]}
```
- `vào`: `True` = mờ dần từ đen 0,35 s; số giây (vd 0.5) = hoà tan từ khung trước; `False` = cắt thẳng. `ra`: `True` = mờ ra 0,35 s.
- Hàm khung: `def khungN(img, add, u, D)` — `img`/`add` là `Layer` (add = lớp cộng sáng), `u` giây hoạt hình gốc, `D` thời lượng gốc. Trả về `(dx, dy)` rung màn hình hoặc `None`; thường `return impact_shake(u, t0, amp)` (`am_thanh.am_thanh.impact_shake(u, t0, amp=9.0, dur=0.45)`).
- Sự kiện SFX (giây hoạt hình gốc): `(t, name, *args)`. Đặc biệt (xử lý trong `am_thanh.expand`):
  - `(t0, "ticks", t1, rate)` → tick từ t0 tới t1, `rate` cái/giây.
  - `(t0, "beats", t1, bpm0, bpm1)` → heartbeat, nhịp đổi từ bpm0 tới bpm1.
  - Tham số thừa bị bỏ qua và báo 1 lần (vd `"click"` không nhận tham số). Âm nền: `(t, "drone", dur)`.

## 4. Tra cứu API nhanh
**core.engine**: `W, H = 1080, 1920`; `RECT, DISK, LINE, GLOW, ... = range(14)` (kind cho `Layer.put`).
- `Layer.put(kind,x,y,rx,ry,color,a=1,angle=0,z=0,w=0,image=None)`, `Layer.quad(p0,p1,p2,p3,color,a=1)`
- `line(layer,start,end,color,width=2,a=1,tapered=False)` · `circle(layer,center,radius,color,width=0,a=1)` · `polyline(layer,points,color,width,a=1)`
- `add_glow(layer,x,y,size,color)` · `planet(layer,x,y,R,spin=0,texture=None,a=1)` · `size_of(im)` → (w,h) px khung · `seg(t,a,b)` → 0..1
- `blit(layer,im,x,y,a=1,scale=1)` · `text_line(s,font,size,color)` · `pill(label,...)` · `panel(img,x0,y0,x1,y1,alpha,r)`

**core.hoat_hinh**: `clamp, seg, lerp(a,b,p), remap(v,a,b,c,d), smoothstep`; easing 0..1: `linear, in_quad, out_quad, in_out_quad, in_cubic, out_cubic, in_out_cubic, out_quart, out_expo, in_out_expo, out_back(x,s=1.70158), in_out_back, out_elastic, out_bounce, in_out_sine, ease_out, ease_io`; `spring(x,bounce=.9)`, `spring_phys(t,freq=2.2,damping=.55)`, `tween(u,t0,dur,v0,v1,ease=out_cubic)`, `keys(u,[(t,v,ease)])`, `stagger(i,n,t0,total)`, `hold_pulse(u,t0,period,amp)`, `follow(u,path_fn,lag)`.

**core.design_tokens**: `CX=540`; vùng an toàn `SAFE_L=84, SAFE_R=996, SAFE_T=230, SAFE_B=1490`; `ZONE_TOP=300, ZONE_SUB=390, ZONE_LOW=1450`; màu chữ `INK, MUTED, FAINT, ACCENT, COOL, GOOD, WARN`; màu 3D `C_PROTON, C_NEUTRON, C_ENERGY, C_LINE`; `SFX_LEVEL` (mức từng âm), `SFX_GAIN, PAD_GAIN, DUCK, SFX_LEAD`.

**core.the_chu** — thẻ (trả ảnh PIL):
- `ribbon(text,size=60,color=RED,width=None,fg=WHITE)` · `frame_box(l1,l2="",s1=64,s2=58,...)` · `note(text,size=64,...,w=360,h=260,angle=0,tape=True)`
- `chip(text,size=48,bg,fg=(176,22,30),angle=0,pad=(34,26),font=None)` · `extrude(text,size=120,...)` · `zigzag(l1,l2="",s1=60,s2=56,color=RED,width=880,teeth=9)`
- `formula_card(tokens,size=58,label=None)` (chuỗi hoặc list token, font Inter) · `step(num,text,size=40,active=True)` · `photo_card(name,w=640,h=420,caption="",angle=0)`
- `highlight(text,size=45)`, `strike(text,size=45)`, `bubble(text,tail='left',size=40)`, `badge(number,size=56)`; màu `RED, GREEN, PAPER, INK_DARK, WHITE`.
- Chuyển động `(layer,im,x,y,u,t0,t1=None,...)`: `pop_in(dur=.45,angle=0)`, `slam`, `slide(frm=-1,dist=700,dur=.55)`, `wipe(dur=.5)`, `float_in(frm=(0,160),dur=.7)`, `typewriter_in`, `bounce_in`, `flip_in`; `exit_up(layer,im,x,y,u,t0,t1,dur=.35)`, `shake_card(layer,im,x,y,u,t0,dur=.5)`.
- `TRACE = None` → đặt `[]` để ghi `(x,y,w,h,im)` mọi thẻ đang hiện (test tràn khung).

**core.typography**: `line(layer,s,x,y,u,t0,t1=None,style="h1",color=INK,align="center",...)` · `count(layer,v0,v1,x,y,u,t0,dur=1.4,decimals=0,style="number",color=INK,unit=None,...)` · `callout(img,add,target,anchor,s,u,t0,t1=None,color=INK,...,style="label",sub=None,chip=True)` · `block, tag, underline, number, equation, card`.

**core.khong_gian**: `Cam3(target=(0,0,0),yaw=0,pitch=.25,dist=10,fov=38,roll=0,sx=0,sy=0)` (rad, fov độ); `cam.p(point)` → `(x,y,z)` pixel + độ sâu (z ≤ 0 là sau máy); `cam.px(size,z)`.
- `look_at(eye,target,fov=40,roll=0,sx=0,sy=0)` · `cam_path(u,[(t,Cam3),...])` · `cam_mix(a,b,u)` · `drift(cam,u,yaw_speed=.02,bob=0)` · `cam_orbit(target,yaw0,yaw1,pitch,dist,u,t0,t1)` · `cam_dolly(a,b,u,t0,t1,ease=None,arc=0)` · `cam_shake(cam,u,t0,amp,dur)`.
- `Scene3(cam, fog0=12, fog1=60, fog_amount=.6, near=.15)`: `quads, sphere(p,r,color,a=1,glassy=False), line(p0,p1,color,width=.04,a=1,px=None), strip(P,color,px=3,a=1), polyline, glow(add,p,size,color), beam(add,p0,p1,width,color), flush(img)`.

**core.luoi_3d**: `Mesh3D(cam, fog0=12, fog1=60)`; `.draw(mesh,xform=None,color=(.8,.8,.8),metal=0,alpha=1,glow=0,wire=False)`; `.flush(img)`. `xform` 4×4 float32, `M[:3,3]=vị trí`.

**thu_vien_3d.hinh_hoc** (mét): `sphere_mesh(r=1,n=24)` · `box_mesh(size=(1,1,1),bevel=0)` · `cylinder_mesh(r=1,h=1,n=32,caps=True)` · `lathe(profile_pts,n=32)` [(bán kính,y)] · `tube_along(points,r=.04,n=10,closed=False)` · `helix_tube(R=.5,r=.035,turns=8,length=3,n=10)` · `arrow3d(p0,p1,r_shaft=.04,head_len=.25,head_r=.12)` · `loft(stations,n=24,fine=1,p=2)` · `contact_shadow(center,radius,softness=.35)` · `field_lines_mesh(lines,r=.012)`. Lưới tĩnh nên bọc `lru_cache`.

**46 âm**: pop, tick, whoosh, riser, impact, sub_drop, ding, shimmer, suck, zap, heartbeat, swish, whoosh_rev, downlifter, tape_stop, swoop, click, blip, typewriter, stamp, paper, scribble, card_flip, glitch, thud, punch, gong, glass_ping, success, error_buzz, question, reveal, geiger, laser, electric_hum, sparkle, bubble, sonar, monitor_beep, crackle, warp, clock_tick, countdown_beep, count_up, drone, lab_ambience.

### Mẫu khung (phong cách video_song_dien_tu/canh_a.py)
```python
TOP, FORM_Y, LOW = ZONE_TOP + 30, ZONE_TOP + 230, ZONE_LOW - 30
def scene(cam, fog0=10, fog1=60): return Mesh3D(cam, fog0, fog1), Scene3(cam, fog0, fog1)
def flush(img, m, s3): m.flush(img); s3.flush(img)            # mesh trước, Scene3 sau
def chip_at(img, cam, p, text, u, t0, t1=None, dx=0, dy=-90, fg=(176,22,30), size=40):
    x, y, z = cam.p(p)
    if z <= 0: return
    im = chip(text, size, fg=fg); half = size_of(im)[0] / 2 - 25
    pop_in(img, im, min(max(x + dx, half + 40), W - half - 40), y + dy, u, t0, t1)   # kẹp lề
def khung2(img, add, u, D):
    cam = cam_path(u, [(0.0, Cam3((0,0,0), yaw=0.05, pitch=0.05, dist=17, sy=60)),
                       (D,   Cam3((1.6,.6,.6), yaw=0.95, pitch=0.30, dist=13.5, sy=60))])
    m, s3 = scene(cam, 8, 40)
    m.draw(arrow3d((1,0,0), (1, 2.2*out_back(seg(u, 2, 2.6)), 0)), color=(1.25,.32,.30), glow=.4)
    flush(img, m, s3)                                          # rồi mới tới 2D/chữ
    chip_at(img, cam, (0.5, 2.0, 0), "E", u, 2.4, dy=0)
    wipe(img, ribbon("ELECTROMAGNETIC WAVE", 54), CX, TOP, u, 0.3, 11.3)
    pop_in(img, formula_card("c = λf", 58, "speed of light"), CX, LOW, u, 9.2)   # ≤ 1 công thức
    return impact_shake(u, 11.5, 5.0)
```
Ma trận `T(v)`, `S(k)`, `Rz(t)` tự định nghĩa trong canh_a.py / the_gioi.py của từng video (không có trong core).

## 5. Bẫy đã gặp (bắt buộc nhớ)
- Thứ tự vẽ: `Mesh3D` flush trước, `Scene3` và 2D/chữ vẽ đè lên. Hai cái dùng chung `Cam3`, khớp pixel.
- Font Inter (fallback tự động của the_chu) THIẾU glyph: `⊥ ∥ ∠ ∇ ∝ ⋅` (đã kiểm bằng fonttools). Dùng helper vẽ riêng bằng DejaVuSansMono như `perp_card` trong `video_song_dien_tu/the_gioi.py` (tag git `luu-chu-de-cu`). Ký hiệu mới → kiểm bằng fonttools trước.
- `click()` không nhận tham số; âm mới phải có mức trong `design_tokens.SFX_LEVEL` (không có → mặc định 1.0, quá to). Âm nền drone/hum để mức rất nhỏ.
- Camera đặt quá gần → vật và chip ra ngoài khung; chip phải kẹp x theo `size_of`, bỏ qua điểm có z ≤ 0.
- Thẻ công thức không chồng lên chip/nhãn khác; mỗi khung ≤ 1 công thức. Chữ quan trọng trong (84,230)–(996,1490); tối đa 2 nhóm chữ lớn cùng lúc.
- Sợi sóng bước sóng nhỏ cần đủ điểm lấy mẫu (`wave_strip(..., n=220)`), thiếu sẽ răng cưa.
- Vật trong suốt (alpha<1) sắp xếp theo tâm — nhiều mặt trong suốt giao nhau cần kiểm bằng mắt.
- Lưới động đổi mỗi khung: GPU cache LRU 512; lưới tĩnh nên `lru_cache`.
- Tên module `canh_a`, `canh_b`, `the_gioi` trùng giữa các video — render.py tự xoá cache; đừng import chéo giữa video.
- Máy quay và chữ không di chuyển mạnh cùng lúc; camera dùng `cam_path`/`cam_dolly` (ease), không tuyến tính.
- Hàm khung phải thuần theo thời gian (không trạng thái, không random không seed) — pipeline gọi lại bất kỳ mốc nào.
- Tốc độ đã đo trên RTX 5060 Ti (2026-12-08, video_tia_x_gamma, 14 khung, 60 fps, h264_nvenc): 2:48 video dựng trong ~3 phút (25–179 fps/khung, khung 3D nặng chậm nhất); file ~140 MB.

## Voice AI — bản D (G-OmniVoice clone giọng người dùng, chốt 2026-12-08)
- Một môi trường riêng `tts_env/omnivoice/.venv` (uv, Python 3.12, torch 2.8.0+cu128; omnivoice, faster-whisper, librosa, soxr), không đụng Python 3.9 render; script tự chạy lại bằng Python đúng. VieNeu và mọi bản thử khác đã xoá — không dùng lại.
- Cấm CPU: script dừng nếu không có CUDA hoặc mô hình không nằm trên GPU. Tốc độ đọc chỉ báo, người dùng chỉnh trong Camtasia.
- Một lệnh, từ `du_an/video_<ten>/kich_ban.txt` (`### Khung NN` + `**Voice:**`): `python cong_cu/sinh_voice.py <ten> [--khung 1-3] [--takes 2] [--giong <wav>] [--num-step 32] [--ra <thư mục>] [--force]`.
- Mô hình `g-group-ai-lab/g-omnivoice`, num_step=32, tham chiếu `giong_mau/da_xu_ly/giong_chon.txt` (hiện `mau_06.wav`) + `.txt` cùng tên làm ref_text; ~3,5 tiếng/s, RTF ~0,17. Cần `hf auth login` (người dùng tự nhập token, không ghi token vào project) và `USE_HUB_KERNELS=NO` (script tự đặt). Giấy phép chưa rõ: card ghi Apache-2.0 nhưng gốc k2-fsa/OmniVoice là CC-BY-NC; tokenizer theo Boson Higgs Audio 2 Community License.
- Mẫu giọng: `giong_mau/mau_XX.{wav,m4a}` + `.txt` → `python cong_cu/kiem_tra_mau.py`; chép lời kiểm tra: `python cong_cu/chep_loi_mau.py`. Không xoá `giong_mau/`.
- Ra `du_an/video_<ten>/voice/khung_NN.wav` (48 kHz mono, RMS −20 dBFS, peak ≤ −1), `khung_NN_take_K.wav`, `van_ban_da_doc.txt` (soát), `.cache_voice.json` (khung không đổi không sinh lại). Giữ `voice/` để render lại. Báo cáo tiếng/s, đánh dấu ngoài 3,2–3,8.
- Giọng thu thật luôn thắng: `voice/khung_NN.{m4a,mp3,aac,flac,ogg}` hoặc `.wav` không do script sinh thì không bị ghi đè; bản AI `.wav` cùng khung bị gỡ (core ưu tiên .wav).
- Phiên âm: `phien_am.txt` (gốc project), dòng `từ gốc = cách đọc`. Số/đơn vị/kí hiệu tự đổi chữ (`cong_cu/chuan_hoa_vb.py`, thử: `python cong_cu/chuan_hoa_vb.py "2,45 kV"`).
- Phụ đề khớp lời: sau khi sinh voice chạy `python cong_cu/moc_phu_de.py <ten>` (faster-whisper large-v3, GPU) → `voice/moc_chu.json`; trong `video.py` đặt `CUES = cues_tu_moc(voice, {khung: danh_sách_cụm})` (mẫu: `du_an/video_tau_odyssey/video.py`). Bản chép lời này cũng dùng để soát đọc sai (vd lặp chữ) — sinh `--takes 3 --ra <thư mục tạm>` rồi chọn bản khớp nhất.
- Sửa khung đọc sai: thêm dòng phiên âm hoặc sửa câu Voice trong `kich_ban.txt` → chạy lại `--khung N` (văn bản đổi nên tự sinh lại); cùng văn bản mà muốn bản khác → `--khung N --takes 3 --force`. "Tia X" đôi khi đọc ngắn — nghe lại khung có chữ này.

## 6. Kiểm tra trước khi bàn giao
- Logic 61 mốc/khung bằng Layer giả + kiểm NaN: **có** — `python kiem_tra.py` (chạy mọi `video_*`, kèm kiểm ffmpeg/NVENC/46 âm). Unittest: `python -m unittest discover tests`.
- Test tràn khung (duyệt `the_chu.TRACE`, mép thẻ cách viền ≥ 20 px): **chưa có** script (chỉ có hook `TRACE`).
- Render xem trước bằng GPU: **có** — `python render.py <video> 1-3 --preview --draft`, xem `out/xem_truoc/contact.jpg`, sửa trước khi giao.
- Âm thanh (đủ số khung, độ dài khớp KHUNG): **chưa có** script riêng; `am_khung_XX.wav` chỉ sinh khi render thật.
