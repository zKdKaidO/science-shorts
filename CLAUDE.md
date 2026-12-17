# Science Shorts

Kênh giải thích khoa học phổ thông bằng hình ảnh, tiếng Việt. Tin tức chỉ giúp tìm câu hỏi. Theo [ranking V2](docs/workflow/ranking.md), mỗi ngày giới thiệu tối đa 3 ý đạt 75/100 và 24/30 khoa học, đã đối chiếu nguồn gốc và cơ chế trong toàn bộ lịch sử. Chưa có kết quả AI thì báo đang chờ. Không chọn thay người dùng.

Đọc [quy trình](docs/workflow/production.md) ở bước đang làm. Người dùng chọn chủ đề và duyệt kịch bản trước khi viết cảnh, tạo giọng hoặc dựng. Kiểm chứng nguồn, quyền tư liệu và lời đọc. Giữ giọng thu và bí mật ngoài Git.

- Thu thập, chấm điểm và soạn lời theo [nguồn](docs/workflow/sources.md), [ranking](docs/workflow/ranking.md) và [kịch bản](docs/workflow/script.md). Chỉ xử lý [hàng đợi](docs/workflow/queue.md) khi được yêu cầu.
- Tạo bằng `py -3.9 create_project.py <ten>`. Trong `projects/video_<ten>/`, viết `video.py`, `script.txt`, `shot_plan.md` và `scenes/scene_NN.py`. Dùng import tương đối. Tư liệu riêng ở `assets/`, lời và mốc ở `voice/`, tệp sinh ở `build/`.
- Mở từng `.claude/skills/<tên>/SKILL.md` đúng lúc. Lập kế hoạch với visual-planning và sound-design. Dựng với visual-illustration, visual-animation và visual-composition. Kiểm bằng visual-review và audio-review.
- Tra `docs/api/` khi dùng `core/`, `audio/`, `geometry/`, `shaders/` và `assets/` chung. Dùng `tools/` cho giọng và đồng bộ. Chạy preview, kiểm hình và tiếng, chạy `preflight.py` và `render.py --preflight` theo quy trình. Áp dụng [tiêu chuẩn nghiệm thu](QUALITY_STANDARD.md). Kiểm MP4 trong `outputs/` trước bàn giao.

Mỗi project độc lập. Không đặt render trong source dùng chung, nhân bản thành phẩm hoặc tạo workspace, ZIP thừa. Không push voice, model, cache hay MP4. Ghi metadata khi chờ duyệt, làm tiếp và hoàn thành theo [vòng đời project](docs/workflow/production.md#vòng-đời-project). Chạy báo cáo sau bàn giao, không tự xác nhận hoặc xóa.
