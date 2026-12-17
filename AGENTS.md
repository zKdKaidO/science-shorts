# Science Shorts

Bắt đầu ở [hướng dẫn chung](CLAUDE.md). Chỉ mở skill liên quan đến nhiệm vụ. Chờ người dùng chọn đề tài và duyệt lời trước khi sản xuất. Tách nguồn của từng video trong `projects/` khỏi engine dùng chung và kết quả ở `build/`, `outputs/`.

Với thay đổi code, xem [API dựng](docs/api/cookbook.md), [hình](docs/api/visual.md), [âm](docs/api/API_REFERENCE.md) hoặc [kiểm định](docs/api/preflight.md) theo phạm vi. Kiểm tra caller trong `tools/`, `validation/`, `examples/` và `web/`. Chạy `py -3.9 -m pytest tests` với `VISUAL_GPU=1` trên máy NVIDIA. Không tự cập nhật ảnh chuẩn, chạy tác vụ lịch, ghi đè dữ liệu riêng hoặc đưa media chưa rõ quyền lên Git.
