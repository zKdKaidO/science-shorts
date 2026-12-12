# vatly_shorts — Hướng dẫn sử dụng lõi v1

## 1. Điều kiện

- Windows 10/11, NVIDIA GeForce RTX với OpenGL 3.3 trở lên, driver NVIDIA đầy đủ.
- **Python 3.9.x** (tham chiếu 3.9.13), FFmpeg + ffprobe trong `PATH` với `h264_nvenc`.
- Dùng **PowerShell**, mở ở thư mục `vatly_shorts`.
- **Font:** bản ZIP này **không phân phối lại các tệp font**. Hãy chép các tệp font từ `video_xa_tri.zip` của bạn, thư mục `video_xatri/fonts/`, vào `vatly_shorts/fonts/` trên máy mình. Các tệp ảnh/thanh âm của video khác cũng do bạn tự sao chép và chịu trách nhiệm giấy phép.

## 2. Cài đặt

```powershell
cd 'G:\UserData\Downloads\vatly_shorts'
py -3.9 -m pip install -r requirements.txt
python kiem_tra.py
python render.py --list
```

Nếu có nhiều bản Python, thay `python` bằng `py -3.9` thống nhất trong các lệnh sau.

## 3. Thử với video demo

```powershell
python render.py video_demo --preview
python render.py video_demo --draft
python render.py video_demo
```

Bản `--preview` cần GPU để tạo ảnh, không phải chế độ CPU fallback. Kết quả nằm trong `thanh_pham/` (bản nháp và ảnh xem trước: `du_an/video_demo/out/`).

## 4. Tạo video riêng

```powershell
python tao_video_moi.py con_lac_lo_xo
```

Sau đó chỉnh `du_an/video_con_lac_lo_xo/video.py`, `canh_a.py`, `kich_ban.txt` và `tieu_de.txt`. Thêm file ghi âm vào `du_an/video_con_lac_lo_xo/voice/khung_01.m4a`, v.v.

```powershell
python render.py video_con_lac_lo_xo --preview
python render.py video_con_lac_lo_xo 2-5 --only
python render.py video_con_lac_lo_xo 3
python render.py video_con_lac_lo_xo --draft
python render.py video_con_lac_lo_xo --mb 5
python render.py video_con_lac_lo_xo --no-sfx
python render.py video_con_lac_lo_xo --profile
python render.py video_con_lac_lo_xo
```

Kết quả cuối: `thanh_pham/video_con_lac_lo_xo.mp4`. Trong `du_an/video_con_lac_lo_xo/`: clip lẻ `out/khung_XX.mp4`; hình xem trước: `out/xem_truoc/` và `contact.jpg`.

## 5. Giọng đọc và nhịp video

Mỗi khung dùng một file voice có tên `khung_XX.wav/mp3/m4a/aac/flac/ogg`. Thời lượng thực = độ dài audio + 0,35 giây; thiếu audio → dùng số giây trong `KHUNG`. Cảnh tự co giãn từ thời gian gốc; có thể tinh chỉnh mốc từng câu bằng `CUES` trong `video.py`.

Khuyến cáo thu âm 3 tiếng Việt/giây (không đọc công thức); hình chỉ hiện từ khóa tiếng Anh.

## 6. Thiết lập đầu ra

Bản thật: **1080 × 1920, 60 FPS, RS=2**, NVENC H.264/YUV420/BT.709, AAC 48 kHz. `--draft` chạy **30 FPS, RS=1**, bỏ motion blur. `--mb 0..8` thay số mẫu temporal motion blur; mặc định 3.

## 7. Âm thanh

Cấu hình `BANG_AM` trong `video.py`: `giay_but`, `ky_thuat_so`, `dien_anh`. Đặt file âm thay thế vào `am_thanh/thay_the/<ten_am>.wav`. Nghe thử 46 âm:

```powershell
python -m am_thanh.nghe_thu
```

Bản `tat_ca.wav` sẽ nằm tại `am_thanh/nghe_thu/`. Bật/tắt âm theo thẻ bằng `TU_DONG_AM=True/False`; tắt mọi SFX lúc render bằng `--no-sfx`.

## 8. Camtasia

Import MP4 nguồn đúng **1080 × 1920, 60 FPS**. Đặt Project Canvas cùng kích thước và tốc độ khung hình; nếu sửa lời thuyết minh, ưu tiên ghi âm riêng và giữ nguyên mốc chuyển động.

## 9. Khắc phục lỗi

- **Không có NVIDIA/OpenGL:** cập nhật driver, trong `Settings → System → Display → Graphics` chọn High performance cho `python.exe`.
- **Không có NVENC:** kiểm tra `ffmpeg -encoders | findstr nvenc`.
- **WinError 5/32:** đóng MP4 đang mở trong Camtasia/trình phát rồi chạy lại.
- **Thiếu fonts:** chép lại từ ZIP gốc theo mục 1; không cần tải từ trang lạ.
- **Video giọng dài:** chỉnh `CUES` nếu hoạt họa và lời không khớp theo sự kiện; tăng/giảm tốc độ giọng quá nhiều không được khuyến khích.
- **Không có GPU khi chạy trong sandbox:** các unit test CPU vẫn chạy; **không được coi như đã xác minh render GPU**.

## 10. Giới hạn v1

Model người bệnh được **tự viết lại từ các mặt cắt elip**, không phải asset giải phẫu chuẩn/đã rig. Một số hàm thư viện 3D còn ở mức minh họa; hãy kiểm tra mô hình và vật lý bằng mắt trước khi đưa vào bài giảng. Xem `BAO_CAO.md`.
