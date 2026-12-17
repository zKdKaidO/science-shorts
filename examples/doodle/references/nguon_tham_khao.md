# Nguồn tham khảo và giấy phép

| Nguồn | Giấy phép | Dùng thế nào |
|---|---|---|
| iart-ai/explainer-video-skills, skill `whiteboard-animation` (https://github.com/iart-ai/explainer-video-skills) | MIT, © 2026 iart.ai | Chỉ ĐỌC để học quy trình: vẽ nét theo thứ tự, tay bám đầu nét bằng cùng một tiến độ, nhấc tay giữa nét, tô sau viền, kiểm bằng dừng hình giữa nét. Không chép code. |
| letuandat131/whiteboard-animation-vi (https://github.com/letuandat131/whiteboard-animation-vi) | CC0 1.0 (phần code gốc của tác giả) | Học thuật toán bản đồ mực (lọc song phương + CLAHE + ngưỡng thích nghi + bỏ đốm) và tô theo nhóm màu Lab k-means — viết lại trong `core/ve_tay/anh.py`. KHÔNG dùng ảnh bàn tay, tranh mẫu, trọng số mô hình, phần Grid (MIT SRT Whiteboard) của repo này. |
| Rough.js (https://github.com/rough-stuff/rough) | MIT, © 2019 Preet Shihn — `assets/giay_phep/roughjs_MIT.txt` | Chuyển thể thuật toán đường phác (Bézier lệch, bowing, nét đôi), ellipse chồng đầu, hachure sang Python: `core/ve_tay/phac.py`. |
| Tabler Icons (https://github.com/tabler/tabler-icons) | MIT, © Paweł Kuna — `assets/giay_phep/tabler-icons_MIT.txt` | SVG outline trong `assets/icon/tabler/`. |
| Be Vietnam Pro, Patrick Hand (Google Fonts) | SIL OFL 1.1 — `assets/giay_phep/*_OFL.txt` | Font cho `ve_chu` tuỳ chọn. |

Không dùng skill trả phí "Vẽ Tay — Video Doodle" trên các chợ skill. Không có ảnh bàn tay trong repo; ảnh tay do
người dùng cung cấp phải có giấy phép rõ (ghi trong `assets/tay/meta.json` trường `nguon`).
