# Giai đoạn 2 — Chấm điểm tin và đề xuất chủ đề

Đầu vào: `data/news/tin_<ngày>.md` (+ `.jsonl`). Đầu ra: `data/proposals/de_xuat_chu_de_<ngày>.md`.
Người dùng nói *"chấm điểm tin hôm nay"* → Claude làm đúng các bước dưới.

## 1. Lọc cứng (trượt một điều là loại, không chấm)
- Chính trị trong nước, tôn giáo (chỉ làm khi người dùng yêu cầu rõ; khi đó ghi riêng ở cuối file đề xuất, không chấm chung).
- Tin chính trị/thời sự quốc tế không trình bày trung lập được, hoặc chỉ có nguồn bình luận, không có nguồn chính thống (văn bản gốc, tổ chức quốc tế, hãng tin lớn).
- Tội phạm, tranh chấp pháp lý, chuyện đời tư.
- Một vụ việc cụ thể mà cơ quan chức năng chưa kết luận nguyên nhân (chỉ được dùng làm móc chung, không đoán nguyên nhân vụ đó).
- Khoa học chưa ngã ngũ: nghiên cứu đơn lẻ kiểu "X liên quan Y" (tương quan), giả thuyết, tin "có thể" thổi phồng.
- Lời khuyên y tế cá nhân (thuốc, liều, chẩn đoán). Dinh dưỡng/an toàn chung thì được nếu có nguồn WHO/cơ quan chuyên môn.
- Quảng cáo sản phẩm/hãng (triển lãm xe, ra mắt điện thoại…).

## 2. Chấm 6 tiêu chí (1–5 điểm, có trọng số)
| Tiêu chí | Trọng số | 5 điểm khi… |
|---|---|---|
| **Móc** — độ nóng, gần người xem VN | ×3 | đang xảy ra ở VN, nhiều báo cùng đưa, người xem tự trải qua |
| **Dễ hiểu** — giải thích nhanh | ×3 | cả video quy về **1 cơ chế chính**, nói xong trong 60–90 s, không cần kiến thức nền nặng |
| **Chắc chắn** — kiến thức đã được công nhận | ×2 | cơ chế có trong sách giáo khoa/nguồn tầng 2–3, số liệu tra được; tin thời sự có ≥ 2 nguồn chính thống khớp nhau |
| **Hình** — khả năng giải thích trực quan | ×2 | có thể làm rõ ý chính bằng ảnh, footage, diễn họa hoặc kết hợp, không ưu tiên riêng 3D |
| **Ích** — có ích cho người xem | ×1 | giúp an toàn, đỡ hiểu sai, hoặc trả lời câu "vì sao" ai cũng thắc mắc |
| **Mới** — chưa làm, ít kênh làm | ×1 | đối chiếu sổ lịch sử và `data/proposals/`, góc nhìn khác báo |

Điểm tổng tối đa 60. Đề xuất 3–5 chủ đề điểm cao nhất, ưu tiên ≥ 1 chủ đề VN và ≥ 1 chủ đề thế giới.
Gộp các tin cùng một hiện tượng thành một chủ đề (đếm số báo đưa tin để tính Móc).

## 3. Mỗi chủ đề đề xuất ghi
- Tên tạm bằng tiếng Việt, giữ đúng chính tả tên riêng và thuật ngữ tiếng Anh.
- Tin gốc (link) — chỉ để làm móc.
- **Câu móc** 1 câu cho khung 1.
- **Cơ chế chính** trong 1–2 câu, và 3–5 ý sẽ đi qua.
- Hình dự kiến cho 2–3 cảnh chủ lực, nêu tư liệu cần tìm nếu có ích.
- Nguồn tầng 2–3 sẽ dùng để kiểm chứng.
- Điểm từng tiêu chí + rủi ro/ranh giới (cái gì KHÔNG nói; với chính trị/thời sự: các phía liên quan, cách trình bày trung lập).

## 4. Sau khi người dùng chọn
→ `docs/workflow/script.md`: gói nghiên cứu → kịch bản có kế hoạch hình từng khung → người dùng duyệt.

## Lịch sử và chống trùng

Trước khi chấm, đọc `data/history.csv` tại máy sản xuất. So cả tiêu đề, chủ đề và góc giải thích, kể cả các phiên bản có cùng nội dung. Đối chiếu thêm các kịch bản đang làm, đề xuất trong `data/proposals/` và mã đã đánh dấu ở `outputs/da_dang.json`. `data/news/da_thay.json` chỉ ghi bài đã quét. Nếu thiếu sổ trên máy mới, khôi phục dữ liệu riêng trước khi kết luận chủ đề chưa từng làm.

Đối chiếu mọi dòng, kể cả `cleaned` đã mất source. Không lọc theo thư mục còn tồn tại. Cập nhật một dòng UTF-8 theo `project_id` qua [công cụ vòng đời](production.md#vòng-đời-project). Giữ tên, góc giải thích, nguồn, ngày, trạng thái và URL YouTube nếu đã xác minh. Dấu đăng nội bộ không xác nhận xuất bản hay cho phép dọn. Không ghi token hoặc đường dẫn riêng.
