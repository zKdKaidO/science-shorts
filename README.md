# Science Shorts

Công cụ sản xuất video dọc 1080 × 1920, 60 fps trên Windows với Python 3.9.13, ModernGL, GPU NVIDIA và FFmpeg có NVENC. Đọc [quy trình](docs/workflow/production.md) và [tiêu chuẩn nghiệm thu](QUALITY_STANDARD.md) trước khi bàn giao.

## Chạy trên máy đã cấu hình

~~~powershell
py -3.9 render.py --list
py -3.9 create_project.py ten_moi
py -3.9 render.py video_ten_moi 1 --preview --draft --preflight
~~~

Sau khi người dùng duyệt kịch bản, chỉnh `projects/video_ten_moi/script.txt`, `shot_plan.md`, `video.py` và `scenes/`. Lưu tư liệu riêng ở `assets/` cùng CREDIT, giọng và mốc ở `voice/`. `build/` chứa tệp sinh khi dựng. Bản cuối vào `outputs/`. Bản tham chiếu Roman V2 tại máy production ở `references/roman_v2.mp4`.

Xem [hướng dẫn AI](AGENTS.md), [bảy skill theo nhiệm vụ](CLAUDE.md), [API](docs/api/cookbook.md), [hình](docs/api/visual.md), [âm thanh](docs/api/AUDIO_CONTRACT.md), [preflight](docs/api/preflight.md), [xếp hạng](docs/workflow/ranking.md) và [dashboard](docs/workflow/dashboard.md).

## Khôi phục source

Dùng nhánh `ve-tay` hoặc giải nén checkpoint source đã kiểm SHA-256 vào thư mục mới. Kiểm tra `requirements.txt` trước khi cài trên máy mới. Cần FFmpeg và FFprobe trên PATH. Bổ sung bốn font local theo `assets/fonts/README.txt`, kho âm có quyền dùng và cấu hình riêng từ bản lưu của chủ máy. Không đặt thông tin xác thực trong source.

Khôi phục riêng `data/` gồm lịch sử chủ đề và hàng đợi, `outputs/da_dang.json`, project đang làm và bản tham chiếu. Với giọng cá nhân, giữ `giong_mau/` và môi trường riêng `tts_env/omnivoice/.venv/` theo [hướng dẫn giọng](docs/api/video.md). Git và checkpoint code không lưu các dữ liệu đó. Không tự chạy script đăng ký lịch trên máy đang vận hành.

~~~powershell
$env:VISUAL_GPU = '1'
py -3.9 -B -m pytest tests -p no:cacheprovider -q
py -3.9 preflight.py template --mode preview
~~~

Kiểm quyền tài nguyên và giấy phép riêng trước khi phân phối. Ảnh mẫu có [ghi công](examples/visual03b/CREDIT.txt). Bộ kiểm ảnh dùng [fixture nội bộ](tests/fixtures/README.md).

## Quản lý project

Chạy `py -3.9 tools/project_lifecycle.py` để xem các thư mục cần xác nhận và dung lượng. Công cụ không xóa file. Xem [cách cập nhật trạng thái và bảo vệ project](docs/workflow/production.md#vòng-đời-project).
