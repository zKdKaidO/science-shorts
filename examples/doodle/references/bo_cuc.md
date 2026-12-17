# Bố cục khung dọc 9:16 (1080×1920) có doodle

- Vùng an toàn chữ/hình quan trọng: (84, 230)–(996, 1490) (`design_tokens.SAFE_*`). Dưới 1490 để phụ đề.
- Tối đa **3 khối** mỗi khung, xếp dọc, căn giữa (CX = 540) — nhất quán cả video:
  1. tiêu đề: `ribbon` ở `ZONE_TOP + 30` (≈ 330);
  2. số liệu / câu chính: `count` hoặc `line(style="h1")` ở 520–600;
  3. hình doodle: tâm 860–1000, cao ≤ 520 px; nhãn/chú thích nhỏ ở 1260–1360.
- Cỡ đọc được trên điện thoại: icon ≥ 120 px (đẹp nhất 160–220), nhãn chip 34–40, chú thích `h2` (48);
  nét vẽ ≥ 4 px (`do_day`), icon Tabler tự dày 2/24 × cạnh.
- Hàng icon: ≤ 4 cột mỗi hàng khi co = 200 (4 × 224 = 896 px); 7 người → 4 + 3; 10 → 5 + 5 (co 160).
- Biểu đồ cột: hộp (150, 620)–(930, 1180), 3–6 cột, nhãn dưới trục cách 40 px.
- Sơ đồ bước: ngang 3 bước x0 = 210, x1 = 870, co = 190; 4 bước → co 150 hoặc `doc=True` (xếp dọc).
- Doodle không chồng chữ (kiểm bằng `the_chu.TRACE`, khoảng cách ≥ 6 px); vòng khoanh được BAO chữ, không cắt.
- Nền: giữ nền của video (tối hoặc chủ đề). Nền giấy (`nen="trang_nga"`) chỉ khi cả video đi phong cách giấy.
