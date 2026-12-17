# Giai đoạn 3 — Gói nghiên cứu → kịch bản → kế hoạch hình từng khung

Đầu ra: `projects/video_<ten>/script.txt` (markdown, đúng khuôn dưới; `tools/sinh_voice.py` đọc các dòng `### Khung NN` + `**Voice:**`).
Người dùng duyệt kịch bản TRƯỚC khi viết code (cổng 2).

## Bước 1 — Gói nghiên cứu (trước khi viết chữ nào của voice)
- Đọc tin gốc chỉ để lấy sự kiện/mốc thời gian (≥ 2 báo khớp nhau).
- Tra cơ chế và số liệu ở nguồn tầng 2–3 (`docs/workflow/sources.md`), ghi vào bảng "Số liệu" với trạng thái `chắc` / `cần kiểm`.
- Liệt kê "hiểu sai phổ biến" cần tránh hoặc cần đính chính.
- Chính trị/thời sự: chỉ nêu sự kiện và bối cảnh có nguồn chính thống; mỗi phía liên quan được trình bày đúng lời nguồn gốc; không tính từ đánh giá, không kêu gọi.

## Bước 2 — Bố cục (video 60–90 s, 6–8 khung; tối đa 2:30 nếu chủ đề cần)
1. **Móc** (1 khung): chuyện đang xảy ra + câu hỏi "vì sao".
2. **Cơ chế** (3–5 khung): mỗi khung **một ý**, đi từ cái nhìn thấy → cái bên trong.
3. **Kết** (1 khung): trả lời gọn câu hỏi ở móc + 1 điều người xem nên nhớ/làm (nếu là an toàn thì theo đúng khuyến cáo cơ quan chuyên môn).

## Bước 3 — Khuôn file kịch bản

```markdown
# <TÊN CHỦ ĐỀ> — kịch bản (bản 1, chờ duyệt)

**Thời lượng:** khoảng X giây · N khung · T tiếng
**Nhịp đọc:** 3,5 tiếng/giây; thời lượng khung = số tiếng / 3,5 + 0,5 s (`python tools/dem_tieng.py`).
**Đọc:** công thức chỉ hiện trên hình. Giữ chính tả tiếng Anh theo Phát âm C, chỉ sửa cách đọc riêng sau khi nghe thấy lỗi.
**Ranh giới nội dung:** điều KHÔNG nói (theo luật kênh).
**Tin gốc (móc):** <link 1>, <link 2>

## Bố cục
- Phần 1 — Móc (khung 1): …
- Phần 2 — Cơ chế (khung 2–5): …
- Phần 3 — Kết (khung 6): …
- **Màu cố định:** <vật → màu>, giữ nguyên suốt video.
- **Phong cách camera:** <ví dụ: mở rộng → cận cảnh → toàn cảnh>.

---

### Khung 01 — <tên khung>   `[NN tiếng · ~S s]`

**Voice:** <câu đọc tiếng Việt tự nhiên, không đọc công thức>

**Kiến thức:** <ý khoa học của khung + nguồn>
**Hình ảnh & chuyển động:** <điều cần thấy, phương pháp dự kiến, diễn biến, ảnh hoặc clip cần tìm sau duyệt nếu hữu ích, vai trò sự kiện hay minh họa>
**Góc máy:** <ví dụ: cam_dolly từ xa vào cận, yaw 0 → 0.6>
**Chữ trên hình:** <tiếng Việt, giữ nguyên thuật ngữ tiếng Anh, tối đa 2 nhóm chữ lớn cùng lúc>
**Công thức:** <tối đa 1, hoặc —>
**Âm thanh:** <tên trong 46 âm của am_thanh>
**Tham chiếu engine:** <helper theo cảnh, ví dụ core.tu_lieu, vector_layer, Mesh3D, draw_formula>

---
(… các khung tiếp …)

## Số liệu dùng trong kịch bản
| Số liệu | Giá trị | Nguồn (tầng 2–3) | Trạng thái |
|---|---|---|---|

## Bảng nguồn (bắt buộc khi có số liệu hoặc sự kiện thời sự; cũng chép vào mô tả `title.txt`)
| # | Nguồn | Đơn vị phát hành | Ngày | Link | Dùng cho khung |
|---|---|---|---|---|---|

## Hiểu sai phổ biến đã tránh
- …
```

## Bước 4 — Tự kiểm trước khi đưa người dùng duyệt
- Đếm tiếng từng khung khớp số ghi ở tiêu đề khung (`tools/dem_tieng.py`).
- Không câu Voice nào đọc công thức hay ký hiệu; ≤ 1 công thức/khung; chữ trên hình là tiếng Việt.
- Mọi số liệu có dòng trong bảng; dòng `cần kiểm` được nêu rõ khi gửi duyệt.
- Không nêu tên nạn nhân, không quy trách nhiệm, không đoán nguyên nhân một vụ cụ thể.
- Có bảng nguồn ở cuối; chính trị/thời sự: đọc lại toàn bộ Voice và chữ trên hình để chắc trung lập, không xúc phạm tôn giáo, dân tộc, cá nhân.
