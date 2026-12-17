# Checklist doodle

Tự động — `python examples/doodle/scripts/kiem_tra_doodle.py video_<ten>`:
- [ ] Hộp doodle không chồng hộp chữ/thẻ (≥ 6 px; vòng khoanh được bao trọn chữ, không cắt) ở 25/50/75/97 %.
- [ ] Mọi hộp cách mép khung ≥ 20 px.
- [ ] Hàm khung (CPU) và khung GPU (motion blur 3) ≤ 30 ms.
- [ ] Đầu bút (tay 2D giả) lệch đầu nét ≤ 3 px ở 10 mốc đang vẽ.

Bằng mắt — `python examples/doodle/scripts/xem_truoc.py video_<ten> [--giay]`:
- [ ] Hình đúng nghĩa lời đọc (icon đúng từ khoá), xong trước khi lời chuyển ý.
- [ ] ≤ 3 khối mỗi khung, căn nhất quán, icon ≥ 120 px.
- [ ] Đúng 1 màu nhấn; nét sáng trên nền tối / mực đen trên giấy.
- [ ] Tô màu nằm trong viền, không lem ra ngoài rõ rệt.
- [ ] Số liệu có nguồn hoặc ghi "số liệu minh hoạ".

Chung: `python preflight.py`, `python -m pytest -q`, render nháp `python render.py video_<ten> 1-3 --preview --draft`.
