# Science Shorts

Kênh giải thích khoa học phổ thông bằng hình ảnh, tiếng Việt. Tin tức chỉ giúp tìm câu hỏi. Theo [ranking V2](docs/workflow/ranking.md), mỗi ngày giới thiệu tối đa 3 ý đạt 75/100 và 24/30 khoa học, đã đối chiếu nguồn gốc và cơ chế trong toàn bộ lịch sử. Chưa có kết quả AI thì báo đang chờ. Không chọn thay người dùng.

Bắt đầu ở [hướng dẫn chung](CLAUDE.md). Chỉ mở skill liên quan đến nhiệm vụ. Chờ người dùng chọn đề tài và duyệt lời trước khi sản xuất. Tách nguồn của từng video trong `projects/` khỏi engine dùng chung và kết quả ở `build/`, `outputs/`.

Với thay đổi code, xem [API dựng](docs/api/cookbook.md), [hình](docs/api/visual.md), [âm](docs/api/API_REFERENCE.md) hoặc [kiểm định](docs/api/preflight.md) theo phạm vi. Kiểm tra caller trong `tools/`, `validation/`, `examples/` và `web/`. Chạy `py -3.9 -m pytest tests` với `VISUAL_GPU=1` trên máy NVIDIA. Không tự cập nhật ảnh chuẩn, chạy tác vụ lịch, ghi đè dữ liệu riêng hoặc đưa media chưa rõ quyền lên Git.

Mỗi project tự chứa dữ liệu riêng. Chỉ ghi render trung gian vào build của project, giữ một MP4 cuối. Không tạo workspace hoặc ZIP thừa, không đưa giọng, model, cache hay MP4 lên GitHub. Cập nhật trạng thái ở từng mốc và chạy báo cáo chỉ đọc sau bàn giao theo [vòng đời project](docs/workflow/production.md#vòng-đời-project). Chỉ ghi xác nhận khi người dùng đã xác nhận. Không tự xóa.
