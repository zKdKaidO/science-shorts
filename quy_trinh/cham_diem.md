# Giai đoạn 2 — Chấm điểm tin và đề xuất chủ đề

Đầu vào: `du_lieu/tin_<ngày>.md` (+ `.jsonl`). Đầu ra: `de_xuat/de_xuat_chu_de_<ngày>.md`.
Người dùng nói *"chấm điểm tin hôm nay"* → Claude làm đúng các bước dưới.

## 1. Lọc cứng (trượt một điều là loại, không chấm)
- Chính trị, quân sự, ngoại giao, tôn giáo, tội phạm, tranh chấp pháp lý, chuyện đời tư.
- Một vụ việc cụ thể mà cơ quan chức năng chưa kết luận nguyên nhân (chỉ được dùng làm móc chung, không đoán nguyên nhân vụ đó).
- Khoa học chưa ngã ngũ: nghiên cứu đơn lẻ kiểu "X liên quan Y" (tương quan), giả thuyết, tin "có thể" thổi phồng.
- Lời khuyên y tế cá nhân (thuốc, liều, chẩn đoán). Dinh dưỡng/an toàn chung thì được nếu có nguồn WHO/cơ quan chuyên môn.
- Quảng cáo sản phẩm/hãng (triển lãm xe, ra mắt điện thoại…).

## 2. Chấm 6 tiêu chí (1–5 điểm, có trọng số)
| Tiêu chí | Trọng số | 5 điểm khi… |
|---|---|---|
| **Móc** — độ nóng, gần người xem VN | ×3 | đang xảy ra ở VN, nhiều báo cùng đưa, người xem tự trải qua |
| **Dễ hiểu** — giải thích nhanh | ×3 | cả video quy về **1 cơ chế chính**, nói xong trong 60–90 s, không cần kiến thức nền nặng |
| **Chắc chắn** — kiến thức đã được công nhận | ×2 | cơ chế có trong sách giáo khoa/nguồn tầng 2–3, số liệu tra được |
| **Hình** — dựng được bằng engine 3D | ×2 | có vật/hiện tượng nhìn thấy được để mô phỏng (phân tử, dòng khí, lớp đất…) |
| **Ích** — có ích cho người xem | ×1 | giúp an toàn, đỡ hiểu sai, hoặc trả lời câu "vì sao" ai cũng thắc mắc |
| **Mới** — chưa làm, ít kênh làm | ×1 | chưa có trong `de_xuat/` cũ, góc nhìn khác báo |

Điểm tổng tối đa 60. Đề xuất 3–5 chủ đề điểm cao nhất, ưu tiên ≥ 1 chủ đề VN và ≥ 1 chủ đề thế giới.
Gộp các tin cùng một hiện tượng thành một chủ đề (đếm số báo đưa tin để tính Móc).

## 3. Mỗi chủ đề đề xuất ghi
- Tên tạm (tiếng Việt) + tiêu đề tiếng Anh trên hình.
- Tin gốc (link) — chỉ để làm móc.
- **Câu móc** 1 câu cho khung 1.
- **Cơ chế chính** trong 1–2 câu, và 3–5 ý sẽ đi qua.
- Hình dự kiến (2–3 cảnh chủ lực).
- Nguồn tầng 2–3 sẽ dùng để kiểm chứng.
- Điểm từng tiêu chí + rủi ro/ranh giới (cái gì KHÔNG nói).

## 4. Sau khi người dùng chọn
→ `quy_trinh/khuon_kich_ban.md`: gói nghiên cứu → kịch bản có kế hoạch hình từng khung → người dùng duyệt.
