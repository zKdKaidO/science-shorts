# Nguồn fixture

- `images/` giữ bốn ảnh gốc của bộ kiểm thử hình. `tests/reference_frame.py` tạo khung tổng hợp. `waves/` giữ các hàm cần cho khung 2, 5, 9 của bộ sóng điện từ từ tag `luu-chu-de-cu`, cùng thời lượng và chuyển cảnh. Chạy `py -3.9 -m pytest tests/test_anh.py -s`. Không đặt lại chuẩn khi chưa duyệt.
- `visual/` giữ bốn PNG gốc của Visual Handoff L02 và L03. `samples.npz` chứa tổng RGB uint16 theo ô 8 × 8 từ 25 mốc của ba MP4 gốc, không chứa video hoặc âm. Để tái tạo, dùng `CASES` và `decode` của `examples.visual03a.verify` trên bản gốc với cùng danh sách mốc, `rgb.reshape(240,8,135,8,3).sum((1,3), dtype="uint16")` cho mỗi khóa `<name>-mp4-<index>`, rồi `numpy.savez_compressed`.
- Chạy `py -3.9 -m examples.visual03a.verify tests/build/visual --video` để so PNG đầy đủ và video theo ô. Thêm thư mục handoff trước đường dẫn đầu ra chỉ khi muốn đối chiếu từng pixel MP4 gốc. Không dùng số liệu theo ô thay cho phép đo từng pixel.
- Audio v2 dùng tín hiệu thử do test sinh. Ảnh thiên văn ở `examples/visual03b/` có `CREDIT.txt` riêng.
