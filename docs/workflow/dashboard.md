# Bảng điều khiển web

- **Trên máy:** http://127.0.0.1:8765
- **Từ xa:** https://shorts.zkd.id.vn. Phải đăng nhập Cloudflare Access (ứng dụng `science-shorts`, chính sách `science-shorts-owner`, mã một lần gửi qua email).

## Thành phần
| Phần | Ở đâu | Tự bật |
|---|---|---|
| Server (`web/may_chu.py`, chỉ nghe 127.0.0.1) | project | Task `ScienceShorts-Web`, 30 s sau đăng nhập |
| Cloudflare Tunnel `science-shorts` (id 545e1fe1-…) | `%USERPROFILE%\.cloudflared\science-shorts.yml` + file khoá `.json` (KHÔNG đưa lên git) | Task `ScienceShorts-Tunnel`, 45 s sau đăng nhập |
| DNS | CNAME `shorts.zkd.id.vn` → tunnel (do `cloudflared tunnel route dns` tạo) | — |
| Khoá đăng nhập | Cloudflare Zero Trust → Access → Applications → `science-shorts` | — |

Đặt lại cả hai task: `powershell -ExecutionPolicy Bypass -File web\dat_lich_web.ps1`.
Server chạy ẩn mà dừng: xem lỗi ở `web/loi_web.txt`. Tunnel chạy ẩn qua `web/chay_tunnel.py` (tự bật lại khi dừng): xem `%USERPROFILE%\.cloudflared\science-shorts.log`.

## Dùng
1. Bấm trên trang: chọn tin, chấm điểm, chọn đề xuất, duyệt kịch bản, góp ý từng khung, thêm cách đọc. Mỗi lần bấm ghi một file vào `data/requests/cho/`.
2. Nhắn Claude **"làm việc trên web"**. Claude xử lý hàng đợi theo `docs/workflow/queue.md` rồi chuyển file sang `data/requests/xong/`, kèm kết quả.
3. Video xong hiện ở tab Video, cột "Xong, chờ đăng": xem, tải về, chép tiêu đề.
4. Đăng xong bấm **Đánh dấu đã đăng**, chọn giữ file 1/3/7 ngày hoặc không tự xoá. Tới hẹn, server (`web/da_dang.py`, kiểm tra mỗi 10 phút) xoá `outputs/video_<ten>.mp4`; kịch bản, code, giọng trong `projects/` giữ nguyên. Trước giờ đó bấm **Bỏ đánh dấu** để huỷ. Dựng lại video thì phải đánh dấu lại.

## Gỡ bỏ
- `Unregister-ScheduledTask -TaskName ScienceShorts-Web,ScienceShorts-Tunnel -Confirm:$false`
- `cloudflared tunnel delete science-shorts`, rồi xoá CNAME `shorts` trên Cloudflare.

Bản `references/roman_v2.mp4` chỉ để xem. Khi không có đầu ra mới cho Roman V2, dashboard dùng đường dẫn này và ẩn nút đánh dấu đăng cho bản tham chiếu. Sổ đăng và thao tác dọn có hẹn chỉ áp dụng với `outputs/`. Danh sách trên web hiển thị các project còn thư mục. Dùng `data/history.csv` khi cần tra nội dung đã làm.
