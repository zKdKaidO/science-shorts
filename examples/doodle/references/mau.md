# Màu doodle

Màu tự lấy theo nền khi `mau=None` (`bang_mau_net` trong `core/ve_tay/bang.py`):

| Nền | Nét (`b.MUC`) | Nhấn (`b.NHAN`) | Phụ (`b.PHU`) |
|---|---|---|---|
| Tối mặc định của kênh | `design_tokens.INK` (242,244,248) | `ACCENT` hổ phách (255,190,105) | `MUTED` (158,167,190) |
| Video có `CHU_DE` (core/bang_mau) | `chu` của chủ đề | `nhan_chinh` | `chu_phu` |
| Giấy `nen="trang_nga"` | bút dạ đen (28,28,30) | đỏ cam (226,74,38) | xám nâu (110,104,96) |

- Giấy: `GIAY["trang_nga"]` (246,241,230) / thớ (236,229,212) / sáng (251,248,241) — sau hậu kỳ đo được ≈ (236,234,226); "trang", "kraft" có sẵn.
  Nền giấy vẽ trên GPU (kiểu nền "giay", không đổi theo thời gian, vignette 0,12).
- Chỉ MỘT màu nhấn mỗi khung cho phần cần chú ý; phần còn lại dùng nét/phụ.
- Tô "hachure" dùng màu phụ cho phần thường, nhấn cho phần nổi bật (như `bieu_do_cot`).
- Không viết tay tuple màu trong khung video mới (kiem_mau_cung.py cảnh báo) — lấy `b.MUC/NHAN/PHU`.
