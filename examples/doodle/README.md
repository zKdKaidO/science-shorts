# Doodle vẽ tay — hình minh hoạ dự phòng

Doodle là **hình** vẽ dần (nét lộ theo bút, xong thì tô màu) đặt cạnh thẻ chữ hiện có. Thứ tự ưu tiên hình
của một khung: ảnh/clip thật (luật kênh) → mô hình 3D → **doodle** → không để khung trống.
Chữ trên hình: `the_chu` (ribbon, chip, formula_card…) và `typography` (line, count…) như mọi video.

Module: `core/ve_tay/` (GPU: nét = con nhộng instanced; lộ ảnh qua mặt nạ 4 kênh, kind 15 trong
`shaders/shapes.frag`). Hàm thuần theo `u` — gọi lại mốc nào cũng ra đúng hình.

## Dùng trong hàm khung

```python
from pathlib import Path
from core.design_tokens import CX, ZONE_TOP
from core.the_chu import chip, pop_in, ribbon, wipe
from core.typography import count, line
from core.ve_tay import BangVe, doodle, moc_khung

THU_MUC = Path(__file__).resolve().parent

def khung1(img, add, u, D):
    M = moc_khung(THU_MUC, 1, D)                 # giây hoạt hình lúc đọc từ khoá (voice thật hoặc ước 3,5 tiếng/s)
    b = BangVe(img, add, u, D)                   # nen=None: giữ nền video; nen="trang_nga": giấy
    wipe(img, ribbon("CỨ 7 NGƯỜI", 56), CX, ZONE_TOP + 30, u, 0.2)
    count(img, 0, 3, CX, 560, u, M("ba người"), unit="trên 7 người", color=b.NHAN)
    b.hang_icon("user", 7, 3, CX, 960, co=200, so_cot=4, t0=M("bảy"))
    b.xong()                                     # luôn gọi cuối (bàn tay 2D nếu bật)
```

Một hình đơn theo từ khoá, không cần BangVe: `doodle(img, add, u, "nhà máy", (540, 900), t0=1.2, D=D)`
→ icon `building-factory-2` vẽ dần rồi tô màu nhấn; trả `None` nếu không có icon hợp (tự chọn hình khác).

## API (b = BangVe(img, add, u, D, nen=None, may_quay=None, tay=None))

Mọi hàm trả `Muc` (hoặc dict) có `.t0`, `.t1` (giây hoạt hình) để nối tiếp: `t0=muc_truoc.t1 + 0.1`.
`mau=None` = màu tự theo nền (xem references/mau.md): `b.MUC` (nét), `b.NHAN` (nhấn), `b.PHU` (phụ).

| Hàm | Việc |
|---|---|
| `b.ve_svg(ten, x, y, co=120, t0, dur=None, toc_do=520)` | icon nét Tabler/Lucide theo path gốc; `ten` = tên file hoặc dùng `tim_tu_khoa()` |
| `b.to_mau(muc_hoac_vung, t0, dur, kieu="dac"/"hachure", khoang=None)` | tô sau viền: kín (lộ qua vệt bút) hoặc gạch chéo bút dạ |
| `b.ve_hinh("mui_ten", a, b)` / `"khoanh", cx, cy, rx, ry` / `"gach_chan", x0, x1, y` / `"khung", x0, y0, x1, y1` / `"duong", a, b` | hình phác Rough.js; `do_day` (px), `seed` |
| `b.hang_icon(ten, n, to, x, y, co, so_cot, t0, nhip=0.22)` | hàng/lưới icon minh hoạ tỉ lệ, tô `to` cái đầu |
| `b.bieu_do_cot(gia_tri, x0, y0, x1, y1, t0, nhan=[...], noi_bat=None, khoanh=True)` | cột phác, cột nổi bật tô nhấn + khoanh |
| `b.bieu_do_duong(gia_tri, x0, y0, x1, y1, t0, dur)` | đường phác + chấm |
| `b.bieu_do_tron(ti_le, cx, cy, r, t0, noi_bat=0)` | tròn phác, tô 1 phần |
| `b.so_do_buoc([(icon_hoac_tu_khoa, nhãn), ...], y, x0, x1, t0, co, khoanh=i, doc=False)` | 2–4 bước + mũi tên + chip nhãn |
| `b.ve_anh(file, x, y, rong, t0, dur_net, dur_to, so_mau=6)` | tranh có sẵn → nét mực → tô theo nhóm màu Lab |
| `b.ve_chu(text, x, y, co, t0)` | (tuỳ chọn, không phát triển thêm) chữ lộ theo xương nét |
| `tim_tu_khoa("bệnh viện")` | từ khoá tiếng Việt (có/không dấu) → tên icon; bảng `TU_KHOA` trong `core/ve_tay/doodle.py` |
| `moc_khung(thu_muc, khung, D)` | `M("từ khoá", lech=0, lan=1)` → t0 khớp lời đọc |

Máy quay 2D (tuỳ chọn): `may_quay=[(0, (540, 960), 1.0), (3.0, (540, 1100), 1.15, 0.9)]` = lúc 3,0 s bắt đầu
đẩy/lia (in_out_cubic, 0,9 s). Không cho máy quay chạy khi đang vẽ chi tiết nhỏ (`CANH_BAO` ghi lại).

## Quy trình cho một khung

1. Khung có tư liệu thật/3D không? Có → không dùng doodle. Không → chọn 1 dạng: hàng icon (tỉ lệ, "x trên y"),
   biểu đồ (so sánh số), sơ đồ bước (quy trình), icon đơn (khái niệm), tranh (đã có ảnh minh hoạ phẳng).
2. Bố cục theo references/bo_cuc.md: ≤ 3 khối mỗi khung (vd ribbon + số + hình), căn giữa nhất quán, trong
   vùng an toàn (84, 230)–(996, 1490).
3. Mốc: `t0` theo từ khoá voice (`moc_khung`); thời lượng vẽ theo references/nhip_ve.md (hình xong TRƯỚC khi
   lời nói chuyển ý; quá dài thì đặt `dur=` để tua nhanh).
4. Màu: để `mau=None`; chỉ 1 màu nhấn cho phần cần chú ý (cột cao nhất, 3/7 người, bước đang nói).
5. Kiểm tra (references/kiem_tra.md):
   - `python examples/doodle/scripts/kiem_tra_doodle.py video_<ten>` — chồng chữ, thời gian ≤ 30 ms, đầu bút
   - `python examples/doodle/scripts/xem_truoc.py video_<ten> [--giay]` — mỗi khung 4 mốc
   - `python preflight.py` như mọi video.

## Bàn tay

Mặc định KHÔNG có tay (`core.ve_tay.bang.TAY = False`). Muốn có: ảnh tay cầm bút nền trắng, giấy phép cho phép
dùng thương mại → `python tools/tach_tay.py <ảnh> --nguon "link + giấy phép"` → `assets/tay/`;
rồi `BangVe(..., tay=True)` hoặc đặt `TAY = True`. Tay chỉ trượt theo đầu nét, lắc nhẹ quanh đầu bút, bóng mờ.

## Bẫy

- Icon nhỏ hơn ~120 px khó đọc trên điện thoại; nét Tabler dày 2/24 cạnh icon.
- `to_mau(kieu="hachure")` trên icon nhỏ trông rối → dùng `"dac"`; hachure hợp vùng lớn (cột, miếng tròn).
- Vòng khoanh bao trọn hộp: bán trục = nửa cạnh × √2 (đã tính sẵn trong `so_do_buoc`); kiểm tra coi khoanh
  CẮT chữ là lỗi, bao trọn chữ là đúng.
- Mặt nạ GPU có 4 kênh: tối đa 4 hình "lộ ảnh" (tô đặc, tranh, ve_chu) đang vẽ CÙNG lúc; thừa thì hiện ngay.
- Thêm từ khoá: sửa `TU_KHOA`, tải SVG Tabler (MIT) vào `assets/icon/tabler/` (outline).
- Số liệu minh hoạ phải ghi rõ "số liệu minh hoạ" hoặc có nguồn (luật kênh).

Tham khảo: references/bo_cuc.md, nhip_ve.md, mau.md, kiem_tra.md, nguon_tham_khao.md.
