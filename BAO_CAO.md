# BÁO CÁO — BỘ KHUNG `vatly_shorts` core v1

Ngày bàn giao: **16/11/2026**.

## Phạm vi nguồn

Nguồn đã đọc trực tiếp: `video_xa_tri.zip` gồm **45 entries**, code xạ trị 10 cảnh. Các module chính `engine`, `gpu_renderer`, `khong_gian`, `design_tokens`, `typography`, `the_chu`, `make_video`, `timeline`, `am_thanh`, `hat_nhan`, `y_khoa`, `canh_a`, `canh_b`, shader, fonts và tests. File `doan_thay_the_y_khoa.py` được nhắc tới trong đề bài **không được cung cấp**. Vì vậy, phần người bệnh đã được tạo mới tương thích chữ ký hàm `patient(s3,a,slide,mask,glass)`, không tuyên bố là bản phục hồi của file đã thiếu.

## 8 giai đoạn

### 1. Đọc và lập bản đồ mã gốc — Hoàn thành

- `engine.Layer`: ghi lệnh vẽ 2D; CPU chỉ tính vị trí, không tạo pixel.
- `gpu_renderer.Renderer`: GLFW/ModernGL, atlas proton/neutron, shader 2D/quad, post, YUV trên GPU, readback, NVENC.
- `khong_gian.Scene3`: máy quay Cam3, tọa độ, mặt tứ giác; **tính chiếu và màu mặt trên CPU**, OpenGL raster ở bước tiếp theo.
- `the_chu`, `typography`: thẻ PIL tạo một lần rồi GPU render texture.
- `make_video`: lập kế hoạch voice + 0,35s, SFX, cache theo hash, concat và AAC.
- `am_thanh`: 11 âm cũ; `y_khoa`, `hat_nhan`: đạo cụ theo từng video.

### 2. Tái cấu trúc không thay đổi bản ghi vẽ — Đã xác minh ở bản chuyển nguyên trạng

Đã tạo bản chuyển cảnh **tạm thời**, dùng nguyên mô hình người bệnh gốc, tính SHA256 cho lớp hình/ảnh/chuyển động ở **20 mốc × 10 cảnh**. So sánh với mã nguồn gốc:

```text
200/200 bản ghi lệnh vẽ trùng khớp SHA256
cmp_exit: 0
```

**Sau phép so sánh này**, chương trình mới thay hàm `patient()` bằng hình học mới và thêm các khả năng GPU bổ sung. Do đó, con số 200/200 chỉ chứng minh quá trình **di chuyển mã không làm sai bản gốc tại bước 2**, không chứng minh đầu ra mới pixel-identical hoặc đã chạy GPU. Folder `video_xatri_kiemtra` đã được xóa trước khi đóng ZIP.

### 3. `hoat_hinh.py` và máy quay — Hoàn thành logic

Đã thêm easing, `tween`, `keys`, `stagger`, `hold_pulse`, `follow`, `spring_phys`, `cam_orbit`, `cam_dolly`, `cam_shake`. `spring()` dùng lại công thức cũ. Bài test easing/keys qua.

### 4. Âm thanh — Hoàn thành phần thiết kế & chạy thực tế CPU

- Giữ 11 âm gốc, bổ sung 35 âm → **46 tên âm**.
- Hàm tổng hợp stereo 48kHz bằng NumPy, ngẫu nhiên được seed; thay bằng `am_thanh/thay_the`.
- Bank `giay_but`, `ky_thuat_so`, `dien_anh`; ducking gốc; biến tấu seed ổn định, EQ/reverb nhẹ.
- Có `tu_dong.py` thu sự kiện từ `pop_in`, `slam`, `slide`, `wipe`, `float_in`; bỏ tự động nếu gần SFX thủ công dưới 0,12 giây; giới hạn 4 tự động/giây.
- Đã chạy `python -m am_thanh.nghe_thu`, **46 file WAV riêng + `tat_ca.wav`** được tạo trong quá trình thử, **không đóng gói audio build artifacts**.
- Giới hạn: tự động gắn âm mới bao phủ 5 kiểu thẻ phổ biến; chưa thu trực tiếp mọi sự kiện `count/equation/callout` như mong muốn trong đặc tả.

### 5. Chữ — Đạt một phần

Giữ thẻ và cách tạo texture PIL ban đầu. Thêm `highlight`, `strike`, `bubble`, `badge`, `formula_card`; chuyển động `typewriter_in`, `bounce_in`, `flip_in`, `exit_up`, `shake_card`. Test tạo thẻ qua.

**Chưa hoàn thành:** fallback glyph tự động theo từng ký tự thiếu của font; quy tắc không quá 2 khối/không chồng nhau 15% chưa kiểm tự động xuyên suốt mọi cảnh. Một số thẻ mới tạo nét trang trí tĩnh thay vì nét được vẽ theo thời gian.

### 6. Mesh3D và motion blur — Đã triển khai code, chưa kiểm GPU thật

- `core/luoi_3d.py` ghi lệnh mesh; `shaders/mesh.vert`, `mesh.frag` tô sáng Blinn-Phong, depth FBO, pass trong suốt và wireframe.
- `gpu_renderer` bổ sung FBO depth và post compositing cùng cách vẽ 2D cũ.
- Motion blur dùng **3 mẫu mặc định**, có `--mb 0..8`, 180° shutter, tích lũy vào float FBO trên GPU; `--draft` tắt motion blur.
- Hình GPU được đổi YUV BT.709 bởi shader đã có từ tham chiếu và gửi qua NVENC. **Không chuyển frame 2D thành bitmap bằng CPU.**

**Khác biệt với đặc tả:** cơ chế blur v1 hiện tích lũy *sau post/bloom* của từng mẫu, không phải cộng Scene FBO rồi bloom một lần. Tính năng `MB_CHU=False` chưa có lớp tách blur cho chữ riêng. `Scene3.quads/flush` cũ vẫn còn vòng lặp CPU qua các mặt, chưa hoàn thành vector hóa khối cũ. Wireframe chưa có nét chuyên dụng khử răng cưa. Cần xác minh thực tế shader, chiều mặt, màu và YUV trên GPU NVIDIA.

### 7. Hình học/vật lý/người bệnh — Đã triển khai và test CPU

- `thu_vien_3d/hinh_hoc.py`: sphere, box/bevel, cylinder, loft, lathe, tube_along, helix, arrow3d, contact_shadow, field_lines_mesh, text_billboard.
- `thu_vien_3d/vat_ly.py`: các nhóm cơ học, dao động, điện/từ, quang học, khí lí tưởng và phân rã; đơn vị SI; nhiều bài test đối chiếu công thức giải tích qua.
- Đã chuyển `hat_nhan.py`, `y_khoa.py`; `mask_mesh` đổi vector bán kính `(0.235,0.20,0.185)`.
- `patient()` mới có vùng đầu, mắt, cổ, torso, hai tay/chân, áo bệnh nhân và chăn; thử 3 trạng thái tạo hình học thành công (không mask, có mask, glass>0).
- **Giới hạn:** hình bệnh nhân là **mô hình minh họa bằng hình học**, không phải người thật/đã rig/asset Blender. Hình học một số đạo cụ giản lược. Cần kiểm tra khoa học và hình ảnh bằng mắt.

### 8. Khung mẫu/demo/kiểm thử/tài liệu/đóng gói — Hoàn thành bản bàn giao có giới hạn

- `render.py`, `tao_video_moi.py`, `kiem_tra.py`, `video_mau` hai cảnh, `video_demo` sáu cảnh.
- Có HUONG_DAN.md, SO_TAY_API.md (dưới 450 dòng), HUONG_DAN_AM_THANH.md, PHIEN_BAN.txt.
- Có kiểm tra cú pháp **35 file Python với grammar 3.9** qua `ast.parse(..., feature_version=(3,9))` trên Python 3.13; chưa chạy interpreter Python 3.9 thật.
- Thử logic `video_mau` và `video_demo` ở **61 mốc/cảnh**: không lỗi. Trộn WAV tổng hợp cho các video mẫu thành công.

## Kết quả kiểm thử — Chạy thực tế

```text
python -m unittest discover -s tests -v
Ran 23 tests in 0.266s
OK (skipped=1)
```

**22 bài đạt, 1 bài GPU skip** vì sandbox này không cài `glfw/moderngl` và không có RTX NVIDIA. Không có MP4 hay PNG GPU thật được render trong môi trường bàn giao. Người dùng cần chạy trên Windows RTX 5060 Ti.

```text
python kiem_tra.py
✘ Python 3.13.5, khuyên dùng Python 3.9.x
✔ ffmpeg, ffprobe, h264_nvenc có sẵn trong môi trường
✔ 46 tên âm
✔ video_demo: 6 cảnh × 61 mốc, CPU TB 15.88 ms, max 109.47 ms
✔ video_mau: 2 cảnh × 61 mốc, CPU TB 0.45 ms, max 18.09 ms
✔ Bỏ qua GPU: thiếu moderngl/glfw
```

Mục tiêu **CPU ≤ 8ms/frame cho cảnh trung bình chưa đạt ở demo 3D phức tạp** (đặc biệt cảnh nhiều phân tử). GPU chưa đo FPS; **không được suy diễn** tốc độ render hoặc chất lượng đã tăng. Bản `--draft` đặt FPS=30 và RS=1 trước khi nạp scene mới.

## Quyết định tự chọn

1. Thiếu file người bệnh: tạo nội dung thay thế mới; giữ API và báo thiếu nguồn, không đoán nội dung nguyên bản.
2. Giữ kiến trúc Shader/ModernGL/NVENC gốc; thêm pass GPU mesh thay vì viết lại toàn bộ lõi hoạt họa vốn đã chạy.
3. Không đưa `video_xatri` đã chuyển đổi vào ZIP; chỉ để video mẫu và demo, đúng yêu cầu.
4. Vì không có GPU, ưu tiên kiểm thử CPU và báo cáo trung thực giới hạn; không tự động tải asset từ mạng.
5. **Không phân phối lại file font** trong ZIP; người dùng đã có các font trong ZIP gốc và sẽ tự chép vào `fonts/` để dùng.
6. Chưa tích hợp hoàn toàn font glyph fallback, vectorize Scene3, kiểm tra collision thẻ, GPU screenshot test; coi là việc cần bổ sung trước khi đánh dấu core v1 là nghiệm thu đầy đủ.

## Các việc nên chạy trên RTX 5060 Ti trước khi đưa vào sản xuất

```powershell
py -3.9 -m pip install -r requirements.txt
python kiem_tra.py
python render.py video_demo --draft --preview
python render.py video_demo --mb 0 --only
python render.py video_demo
```

Kiểm tra bằng mắt: shader mesh không đen/nhấp nháy, normal không đảo, chiều ảnh đúng, chữ không tràn, FBO transparent, motion blur, FBO YUV không sai màu, âm thanh không clipping, và clip 60 FPS chuẩn. Nếu lỗi phần nào, **không dùng pipeline mới thay cho bản video xạ trị đang chạy ổn** cho đến khi xác minh được nguyên nhân.

---

## Rà soát của Claude (core 1.0.1)

Đã chạy lại trên OpenGL phần mềm (EGL): 23 unittest qua; dựng ảnh 6 cảnh demo; chạy trọn đường ống
(âm thanh → clip → ghép mp4) cho `video_mau` bằng bộ mã hoá thay thế: video 60 fps + âm thanh đúng 12,000 s.

Lỗi đã sửa: thiếu fonts/; Mesh3D lật dọc so với Scene3; rò bộ nhớ lưới GPU; pháp tuyến/vật trong suốt;
âm mới quá to; người bệnh chưa đúng bản đã duyệt; thiếu fallback font. Chi tiết: PHIEN_BAN.txt.
Còn lại (không chặn sản xuất): Scene3 cũ chưa vector hoá; motion blur cộng sau bloom (đúng hình, tốn GPU hơn);
demo 6 cảnh còn đơn giản. Tốc độ trên RTX 5060 Ti chưa đo được — chạy `python kiem_tra.py` trước.
