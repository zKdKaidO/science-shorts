# Nhịp vẽ

- Tốc độ theo độ dài nét (px/s, toạ độ khung): icon 520, hình phác 1300, tô 2200, tranh: nét 1400 / tô 4200.
  Trong mỗi nét: vận tốc hình thang (tăng tốc 15 % đầu, giảm tốc 15 % cuối). Nhấc bút giữa hai nét:
  0,07–0,3 s theo khoảng cách (nét nối liền < 2,5 px thì không nhấc).
- `dur=` ép tổng thời gian một mục (tua nhanh/chậm đều cả nét lẫn nhấc bút).
- Mốc bắt đầu = lúc đọc từ khoá (`moc_khung(...)("từ khoá")`), có thể sớm 0,1–0,3 s (`lech=-0.2`).
- Hình phải XONG trước khi lời chuyển sang ý kế; nếu không kịp:
  - icon: `dur=0.4–0.8`; hàng icon: `nhip=0.15–0.25` (icon sau bắt đầu khi icon trước chưa xong);
  - biểu đồ: `dur_cot=0.3`; sơ đồ: mỗi bước ≈ 0,8 s icon + 0,45 s mũi tên;
  - hình phụ (khung, gạch chân) có thể vẽ 0,3–0,5 s.
- Giữ hình đứng yên ≥ 0,8 s sau khi xong để người xem đọc. Không vẽ quá 2 hình cùng lúc.
- Máy quay 2D (nếu dùng): chuyển 0,7–1,0 s in_out_cubic, chỉ ở khoảng lặng giữa hai hình.
