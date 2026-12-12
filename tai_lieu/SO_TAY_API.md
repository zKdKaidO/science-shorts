# Sổ tay API — vatly_shorts core v1

## Thứ tự phụ thuộc

`core.engine` → `core.design_tokens`/`core.hoat_hinh` → `core.typography`/`core.the_chu` → `core.khong_gian` → `core.luoi_3d` → `core.gpu_renderer` → `core.pipeline` → `render.py`.

`thu_vien_3d.{hinh_hoc,vat_ly,hat_nhan,y_khoa}` dùng các thư viện `core`, không được tạo import ngược về pipeline. `am_thanh.{am_thanh,bo_sung,tu_dong}` chỉ tổng hợp tiếng, dùng callback thời gian.

## Quy ước

- Khung 1080×1920; tọa độ 2D (0,0) góc trên trái, y tăng xuống; 3D x ngang/y lên/z độ sâu.
- Đầu vào màu 3D float RGB 0..1; >1 cho bloom; chữ PIL sử dụng RGB 0..255.
- `Layer()` chứa lệnh vẽ; GPU diễn giải và dựng pixel. Không tạo bitmap nền mỗi frame bằng CPU.
- `khungN(img, add, u, D)`: hàm thuần theo thời gian; `u`/`D` đơn vị giây của timeline hoạt họa **gốc**.
- Đặt chữ quan trọng trong `(84,230)`–`(996,1490)`. Tối đa hai nhóm chữ lớn cùng lúc, mỗi khung một công thức.
- Camera ưu tiên `cam_path`/`cam_dolly`/`in_out_cubic` (không tuyến tính trừ vận động vật lý thật).
- Máy quay và chữ không nên di chuyển mạnh cùng lúc; thẻ ra nhanh hơn vào. Chữ đứng yên giữ sắc nét.

## Dựng video

`du_an/video_<ten>/video.py`:

```python
from canh_a import khung1, khung2
TEN='Tên video'
CORE_MIN=(1,0,0)
BANG_AM='giay_but'
TU_DONG_AM=True
MB_CHU=False
KHUNG=[(1,'Mở đầu',khung1,8.0,False,False),
       (2,'Ví dụ',khung2,9.0,0.6,True)]
SFX={1:[(1.1,'pop')],2:[(2.0,'whoosh')]}
CUES={}  # {khung: [(giây audio, giây hoạt hình gốc)]}
```

Các lệnh: `python render.py --list`, `python render.py video_demo`, `video_demo 1`, `video_demo 1-3 --only`, `--preview`, `--draft`, `--mb 5`, `--no-sfx`, `--profile`.

## core.engine

- `Layer`: `layer.put(kind,x,y,rx,ry,color,a,angle,z,w,image)` vẽ GPU 2D; `layer.quad(p0,p1,p2,p3,color,a)` tứ giác.
- `line(layer,start,end,color,width,a)`, `circle(layer,center,radius,color,width,a)`, `add_glow(layer,x,y,size,color)`, `neutron(...)`.
- `blit(layer,img,x,y,a,scale)`, `blit_crop(...)`, `text_line(s,font,size,color)`, `panel(...)`, `pill(...)`.
- `seg(t,a,b)`, `clamp(x,a,b)`, `ease_out`, `ease_io`: bí danh cũ, giữ tương thích.

## core.hoat_hinh

- `clamp`, `seg`, `lerp`, `remap`, `smoothstep`.
- Easing 0..1: `linear`, `in_quad`, `out_quad`, `in_out_quad`, `in_cubic`, `out_cubic`, `in_out_cubic`, `out_quart`, `out_expo`, `in_out_expo`, `out_back`, `in_out_back`, `out_elastic`, `out_bounce`, `in_out_sine`.
- `spring(x,bounce=.9)`, `spring_phys(t,freq=2.2,damping=.55)`.
- `tween(u,t0,dur,v0,v1,ease)`, `keys(u,[(t,value,ease),...])`, `stagger(i,n,t0,total)`, `hold_pulse(u,t0,period,amp)`, `follow(u,path_fn,lag)`.

## core.khong_gian

- `Cam3(target,yaw,pitch,dist,fov,roll,sx,sy)`; góc radian trừ fov độ.
- `look_at(eye,target,fov)`, `cam_mix(a,b,u)`, `cam_path(u,keys)`, `drift(cam,u)`, `cam_orbit(...)`, `cam_dolly(...)`, `cam_shake(...)`.
- `Scene3(cam)` API cũ: `quads`, `sphere`, `nucleus`, `line`, `strip`, `glow`, `beam`, `flush(img)`.

## core.luoi_3d

```python
from core.khong_gian import Cam3
from core.luoi_3d import Mesh3D
from thu_vien_3d.hinh_hoc import sphere_mesh
from core.engine import Layer
cam=Cam3(dist=6)
img=Layer()
m3=Mesh3D(cam)
m3.draw(sphere_mesh(.5,24),color=(.9,.4,.3),metal=.3)
m3.flush(img)
```

- `Mesh3D.draw(mesh,xform=None,color=(...),metal=0,alpha=1,glow=0,wire=False)`, `flush(img)` ghi lệnh mesh dùng GPU depth + Blinn-Phong.
- Ma trận `xform` shape (4,4), điểm theo cột; phép tịnh tiến: `M[:3,3]=position`.
- Vật alpha<1 vẽ pass riêng, sắp xếp theo khoảng cách tâm; cần kiểm tra nếu nhiều mặt trong suốt giao nhau.

## thu_vien_3d.hinh_hoc (mét)

- `Mesh(vertices,normals,indices)`; normals đơn vị, indices tam giác.
- `sphere_mesh(r,n)`, `box_mesh(size,bevel)`, `cylinder_mesh(r,h,n,caps)`.
- `loft(stations,n,fine,p)` với stations tuple `(x,cy,cz,ry,rz)`.
- `lathe(profile_pts,n)` với `(bán kính,y)`; `tube_along(points,r,n,closed)`; `helix_tube(R,r,turns,length,n)`.
- `arrow3d(p0,p1,r_shaft,head_len,head_r)`, `contact_shadow(center,radius,softness)`, `field_lines_mesh(lines,r)`.
- `text_billboard(img_pil,pos3d,cam,layer=None,alpha=1)`: trả xy ảnh chữ hướng camera.

## thu_vien_3d.vat_ly (SI)

- `nem_xien(v0,goc_do,g,h0,t)`, `tam_xa`, `do_cao_cuc_dai`, `thoi_gian_bay`.
- `roi_tu_do(h0,t,g,v0)`, `chuyen_dong_bien_doi_deu(x0,v0,a,t)`.
- `con_lac_don(L,theta0,t,g,nho)`, `con_lac_lo_xo(k,m,A,phi,t)`.
- `va_cham(m1,v1,m2,v2,kieu='dan_hoi'|'mem')`, `nang_luong(m,v,h,g)`.
- `dien_truong(q_list,pos_list,P)`, `duong_suc_dien(q_list,pos_list,so_duong,buoc)`.
- `tu_truong_day_thang(I,P,a,direction)`, `tu_truong_ong_day(n,I,axis)`, `tu_truong_nam_cham_luong_cuc(m,P)`, `duong_suc_tu(field_fn,starts)`.
- `mach_rlc(R,L,C,U0,f,t)`, `qua_do_rc(R,C,E,t)`.
- `khuc_xa(n1,n2,i)` (radian, None nếu phản xạ toàn phần); `tia_qua_lang_kinh(A,n,i)`, `tia_qua_thau_kinh_mong(f,vat,tia)`, `anh_qua_thau_kinh(f,d)`.
- `khi_li_tuong(n,T,V)`, `mo_phong_phan_tu(N,T,hop,t,seed)`; `phan_ra(N0,T_ban_ra,t)`, `chuoi_phan_ra(N0,half_lives,t)`.
- Vật lý chỉ đại diện SGK; giải gần đúng và giả thiết giản lược phải được nói rõ trong lời đọc.

## core.the_chu / core.typography

- Thẻ sẵn có `extrude`, `ribbon`, `frame_box`, `note`, `chip`, `zigzag`, `step`, `photo_card`.
- Thẻ mới `highlight`, `strike`, `bubble`, `badge`, `formula_card`.
- Chuyển động `pop_in`, `slam`, `slide`, `wipe`, `float_in`, `typewriter_in`, `bounce_in`, `flip_in`, `exit_up`, `shake_card`.
- `typography.line`, `block`, `tag`, `callout`, `underline`, `number`, `count`, `equation`, `card`.
- Font theo vai trò: BeVietnamPro-Black/ExtraBold/Light, PatrickHand, Inter (có sẵn trong `fonts/`). Chuỗi có ký tự font thiếu (Δ → Φ α β γ ₁...) **tự đổi sang Inter** (cần `fonttools`, đã có trong requirements).
- `formula_card(text, size=58, label=None)` — thẻ trắng vạch đỏ, `label` là dòng nhỏ phía trên (vd "Ch.4 · mass defect"). Tối đa 1 thẻ/khung.
- Ảnh thật: `photo_card(name)` tìm `<video>/assets/<name>.jpg` rồi `assets_chung/`.

## am_thanh

- `am_thanh.sound(name,*args)` → stereo float32 48kHz.
- `am_thanh.build_track(events,n,to_real,level,lead=.04)` → (n,2) float32; `am_thanh.duck(voice,depth)`.
- Tùy chọn `BANG_AM`: `giay_but`, `ky_thuat_so`, `dien_anh`; `TU_DONG_AM` trong video.py.
- `SFX={1:[(2.4,'ding',1.1),...]}`; `('ticks',t0,t1,rate)`, `('beats',t0,t1,bpm0,bpm1)`.
- 46 âm: `pop tick whoosh riser impact sub_drop ding shimmer suck zap heartbeat swish whoosh_rev downlifter tape_stop swoop click blip typewriter stamp paper scribble card_flip glitch thud punch gong glass_ping success error_buzz question reveal geiger laser electric_hum sparkle bubble sonar monitor_beep crackle warp clock_tick countdown_beep count_up drone lab_ambience`.
- Thay file `am_thanh/thay_the/<ten>.wav`; chạy `python -m am_thanh.nghe_thu` để nghe thử.

## Kinh nghiệm dựng (core 1.0.1)

- `Mesh3D` và `Scene3` dùng CHUNG máy quay `Cam3`, khớp toạ độ pixel; lưới (Mesh3D) vẽ trước, Scene3/2D/chữ vẽ đè.
- Lưới động (mũi tên, ống đổi theo thời gian) được GPU giữ tối đa 512 cái (LRU) → không rò VRAM. Lưới tĩnh nên `lru_cache`.
- Ma trận: dùng các hàm `T, S, Rx, Ry, Rz` (xem `git show luu-chu-de-cu:video_lo_phan_ung/the_gioi.py`) — 4×4 float32, nhân phải-sang-trái.
- Nhãn bám vật: `cam.p(point)` → (x, y, z); kẹp x theo bề rộng thẻ (`size_of(im)`) để thẻ không tràn mép.
- Âm: hàm âm có số tham số khác nhau (`click()` không nhận tham số). Tham số thừa bị bỏ qua và báo một lần.
- Mức âm mặc định của 46 âm nằm ở `design_tokens.SFX_LEVEL` (âm nền drone/hum rất nhỏ).
- Video mẫu đầy đủ 12 khung để tham khảo: `video_lo_phan_ung/` trong tag git `luu-chu-de-cu` (đã xoá khỏi thư mục làm việc).

## Hạn chế

Shader đã được dựng thử trên OpenGL phần mềm (đúng logic, chưa đo tốc độ GPU thật). Chạy `python kiem_tra.py` trên máy NVIDIA trước khi dựng video dài. Hình người là mô hình hình học minh hoạ, không phải mesh có xương.
