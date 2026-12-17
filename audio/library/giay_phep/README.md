# Giấy phép âm thanh — quy tắc và bản sao

Chỉ nhận vào thư viện (kiểm bằng `tools/am_thanh_nhap.py`, thiếu thông tin là loại):

| Nguồn | Giấy phép | Ghi nguồn | Nền tảng | Cần lưu |
|---|---|---|---|---|
| Freesound | CC0 1.0 (chỉ lọc CC0) | không | mọi nền tảng | `.json` do script tải ghi |
| Sonniss GDC Bundle | Sonniss GDC Bundle License | không | mọi nền tảng | `sonniss/nguon.json`, bản PDF giấy phép ở đây |
| Kenney | CC0 1.0 | không | mọi nền tảng | `License.txt` của gói (tự chép vào `kenney/`) |
| YouTube Audio Library | điều khoản YouTube | tuỳ bài | **chỉ YouTube** | ảnh chụp dòng giấy phép (chép vào `youtube/`) |
| Pixabay | Pixabay Content License | không | mọi nền tảng | chứng nhận tải (chép vào `pixabay/`) |
| CC-BY (chỉ khi `--cho-cc-by`) | CC BY | **có**, tự sinh câu | mọi nền tảng | `.json` có url, tác giả |

CẤM: CC-BY-NC, CC-BY-ND, Sampling+, file không rõ giấy phép, nhạc tải lại từ YouTube hay kênh "no copyright".

## Sonniss — phiên bản đang áp dụng
Trang https://sonniss.com/gdc-bundle-license (đọc ngày 15/12/2026): "The License – #GameAudioGDC Bundle",
Version 2.0, hiệu lực 27/08/2026, áp dụng cho bản tải từ ngày đó. Tóm tắt (KHÔNG thay bản gốc):
- Giấy phép toàn cầu, không độc quyền, miễn phí bản quyền; dùng cho dự án cá nhân và thương mại, không cần ghi nguồn.
- Được đồng bộ vào video của mình và trình chiếu công khai trong video đó.
- Cấm bán hoặc phân phối lại âm thanh dưới dạng hiệu ứng rời (kể cả đã chỉnh sửa); cấm dùng để huấn luyện AI.
- Bản tải trước 27/08/2026 theo phiên bản giấy phép đăng vào ngày tải (lưu trữ ở /gdc-bundle-license/previous-versions/).
- Luật Anh. Bản trên web là bản có hiệu lực, bản kèm trong gói có thể cũ.
**Việc cần làm tay:** mở trang trên, in ra PDF (Ctrl+P → Lưu thành PDF), lưu thành
`sonniss/Sonniss_GDC_Bundle_License_v2.0_<ngày>.pdf` trong thư mục này.

## Hệ quả cho repo
- WAV trong `sfx/`, `nhac/` không commit (xem .gitignore): repo chỉ giữ mục lục và giấy phép.
- File `nen_tang = youtube` không được dùng cho bản đăng TikTok/Reels; khi dựng, pipeline in cảnh báo.
