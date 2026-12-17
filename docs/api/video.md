# Tra cứu dựng video

Xem [quy trình](../workflow/production.md) hiện hành. Các ví dụ SFX, NHAC và KHUNG bên dưới mô tả API tương thích của dự án cũ. Dự án mới bắt đầu từ projects/template và [audio v2](AUDIO_CONTRACT.md).

## Hợp đồng video.py cũ
```python
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
TEN = "English title"          # bắt buộc
CORE_MIN = (1, 0, 1)           # render.py báo lỗi nếu > core.CORE_VERSION
BANG_AM = "dien_anh"           # "giay_but" | "ky_thuat_so" | "dien_anh" (mặc định dien_anh)
TU_DONG_AM = True              # thẻ chữ tự gắn tiếng (pop, swish, stamp...)
MB_CHU = False                 # CHÚ Ý: core hiện KHÔNG đọc hằng này (chỉ giữ cho đồng bộ)
KHUNG = [(1, "Tên", khung1, 10.5, True, False),   # (số, tên, hàm, thời lượng gốc s, vào, ra)
         (2, "Tên", khung2, 13.9, 0.5, False)]    # bắt buộc, không rỗng
SFX = {1: [(0.3, "blip"), (2.9, "shimmer", 1.2)]}
CUES = {}                      # {khung: [(giây audio, giây hoạt hình gốc)]}
GRAIN = 0.015                  # tuỳ chọn: hạt phim (0 = tắt); mặc định design_tokens.GRAIN
NHAC = None                    # tuỳ chọn: nhạc nền từ thư viện, xem mục "Thư viện âm thanh"
```
- `vào`: `True` = mờ dần từ đen 0,35 s; số giây (vd 0.5) = hoà tan từ khung trước; `False` = cắt thẳng. `ra`: `True` = mờ ra 0,35 s.
- Hàm khung: `def khungN(img, add, u, D)` — `img`/`add` là `Layer` (add = lớp cộng sáng), `u` giây hoạt hình gốc, `D` thời lượng gốc. Trả về `(dx, dy)` rung màn hình hoặc `None`; thường `return impact_shake(u, t0, amp)` (`am_thanh.am_thanh.impact_shake(u, t0, amp=9.0, dur=0.45)`).
- Sự kiện SFX (giây hoạt hình gốc): `(t, name, *args)`. Đặc biệt (xử lý trong `am_thanh.expand`):
  - `(t0, "ticks", t1, rate)` → tick từ t0 tới t1, `rate` cái/giây.
  - `(t0, "beats", t1, bpm0, bpm1)` → heartbeat, nhịp đổi từ bpm0 tới bpm1.
  - Tham số thừa bị bỏ qua và báo 1 lần (vd `"click"` không nhận tham số). Âm nền: `(t, "drone", dur)`.

Tra [API engine](cookbook.md) và [đồ họa](visual.md).

## Lưu ý khi dựng
- Thứ tự vẽ: `Mesh3D` flush trước, `Scene3` và 2D/chữ vẽ đè lên. Hai cái dùng chung `Cam3`, khớp pixel.
- Font Inter (fallback tự động của the_chu) THIẾU glyph: `⊥ ∥ ∠ ∇ ∝ ⋅` (đã kiểm bằng fonttools). Dùng DejaVuSansMono cho các ký hiệu này. Ký hiệu mới → kiểm bằng fonttools trước.
- `click()` không nhận tham số; âm mới phải có mức trong `design_tokens.SFX_LEVEL` (không có → mặc định 1.0, quá to). Âm nền drone/hum để mức rất nhỏ.
- Camera đặt quá gần → vật và chip ra ngoài khung; chip phải kẹp x theo `size_of`, bỏ qua điểm có z ≤ 0.
- Thẻ công thức không chồng lên chip/nhãn khác; mỗi khung ≤ 1 công thức. Chữ quan trọng trong (84,230)–(996,1490); tối đa 2 nhóm chữ lớn cùng lúc.
- Sợi sóng bước sóng nhỏ cần đủ điểm lấy mẫu (`wave_strip(..., n=220)`), thiếu sẽ răng cưa.
- Vật trong suốt (alpha<1) sắp xếp theo tâm — nhiều mặt trong suốt giao nhau cần kiểm bằng mắt.
- Lưới động đổi mỗi khung: GPU cache LRU 512; lưới tĩnh nên `lru_cache`.
- Máy quay và chữ không di chuyển mạnh cùng lúc; camera dùng `cam_path`/`cam_dolly` (ease), không tuyến tính.
- Hàm khung phải thuần theo thời gian (không trạng thái, không random không seed) — pipeline gọi lại bất kỳ mốc nào.

## Voice AI — bản D (G-OmniVoice clone giọng người dùng, chốt 2026-12-08)
- Một môi trường riêng `tts_env/omnivoice/.venv` (uv, Python 3.12, torch 2.8.0+cu128; omnivoice, faster-whisper, librosa, soxr), không đụng Python 3.9 render; script tự chạy lại bằng Python đúng. VieNeu và mọi bản thử khác đã xoá — không dùng lại.
- Cấm CPU: script dừng nếu không có CUDA hoặc mô hình không nằm trên GPU. Tốc độ đọc chỉ báo, người dùng chỉnh trong Camtasia.
- Một lệnh, từ `projects/video_<ten>/script.txt` (`### Khung NN` + `**Voice:**`): `python tools/sinh_voice.py <ten> [--khung 1-3] [--takes 2] [--giong <wav>] [--num-step 32] [--ra <thư mục>] [--force]`.
- Mô hình `g-group-ai-lab/g-omnivoice`, num_step=32, tham chiếu `giong_mau/da_xu_ly/giong_chon.txt` + `.txt` cùng tên làm ref_text; ~3,5 tiếng/s, RTF ~0,17. Cần `hf auth login` (người dùng tự nhập token, không ghi token vào project) và `USE_HUB_KERNELS=NO` (script tự đặt). Giấy phép chưa rõ: card ghi Apache-2.0 nhưng gốc k2-fsa/OmniVoice là CC-BY-NC; tokenizer theo Boson Higgs Audio 2 Community License.
- Mẫu giọng: `giong_mau/mau_XX.{wav,m4a}` + `.txt` → `python tools/kiem_tra_mau.py`; chép lời kiểm tra: `python tools/chep_loi_mau.py`. Không xoá `giong_mau/`.
- Ra `projects/video_<ten>/voice/khung_NN.wav` (48 kHz mono, RMS −20 dBFS, peak ≤ −1), `khung_NN_take_K.wav`, `van_ban_da_doc.txt` (soát), `.cache_voice.json` (khung không đổi không sinh lại). Giữ `voice/` để render lại. Báo cáo tiếng/s, đánh dấu ngoài 3,2–3,8.
- Giọng thu thật luôn thắng: `voice/khung_NN.{m4a,mp3,aac,flac,ogg}` hoặc `.wav` không do script sinh thì không bị ghi đè; bản AI `.wav` cùng khung bị gỡ (core ưu tiên .wav).

## Thư viện âm thanh (audio/library/, module audio/thu_vien_am.py)
- Bộ âm phổ thông kiểu TikTok/Shorts, 12 nhóm: chuyen_canh, riser_drop, nhan_manh, chu_ui, dung_sai, hoi_hop, hai_huoc_nhe, cong_nghe, tin_tuc_tai_lieu, tien_bac_kinh_te, moi_truong_thanh_pho, khoa_hoc_vu_tru (tên nhóm cũ tự đổi qua `NHOM_CU`). Nhạc 7 tâm trạng: upbeat_tre_trung, lofi_chill, cinematic_hung_trang, cang_thang_dieu_tra, tai_lieu_kham_pha, cong_nghe_tuong_lai, cam_xuc_nhe_nhang.
- Âm thật trong `SFX`: `(t, "lib:<nhóm>/<tên>")` hoặc `(t, "lib?:<nhóm>")` (chọn tất định theo tên video, khung, mốc); chỉnh mức: `(t, "lib:...", {"db": -3})`, mức chung `SFX_LEVEL["lib"]`. Âm tổng hợp cũ giữ nguyên. Tên âm có trong `muc_luc.json` hoặc `nghe_thu/danh_muc_<nhóm>.txt`.
- Nhạc nền: `NHAC = {"tam_trang": "tai_lieu_kham_pha", "file": None, "muc": -20, "duck_khi_co_voice": -10, "fade": 1.5}` trong video.py (`muc` = LUFS đích; thư viện chuẩn −23 LUFS). Chọn bài đủ dài nhất ngắn trong tâm trạng, thiếu thì lặp ở điểm lặp; hạ −10 dB dưới giọng, fade đầu/cuối, hạ nhẹ ở chỗ đổi khung; có NHAC thì nền trầm `pad` tắt.
- Nhập: thả file vào `_nhap/<nguồn>/` kèm thông tin giấy phép → `python tools/am_thanh_nhap.py` (WAV 48 kHz, cắt lặng, SFX −14 LUFS tức thời đỉnh, nhạc −23 LUFS tích hợp, BPM, điểm lặp, gợi ý nhóm `can_soat`). Tải CC0: `python tools/am_thanh_tai_freesound.py` (khoá ở `.env`, người dùng tự `--dang-nhap`). Nghe: `python tools/am_thanh_nghe_thu.py`.
- Loại khi tải/nhập: giọng nói, meme/thương hiệu/phim/game, súng thật, âm chói > 8 kHz kéo dài, tiếng cào, SFX quá dài so với nhóm (0,1–3 s; riser_drop/hoi_hop 8 s; moi_truong_thanh_pho 20 s).
- Giấy phép: chỉ CC0 (Freesound, FreePD, OpenGameArt CC0, Kenney), Sonniss GDC, YouTube Audio Library (chỉ YouTube), Pixabay; CC-BY chỉ khi `--cho-cc-by` (tự sinh câu ghi nguồn). CẤM NC, ND, không rõ giấy phép, nhạc tải lại từ YouTube / kênh "no copyright". Thiếu thông tin → không nhập (`bi_loai.csv`). Mỗi file một dòng `giay_phep.csv`.
- Khi dựng: câu ghi nguồn cần thiết tự thêm vào cuối `title.txt`; file chỉ-YouTube → pipeline cảnh báo, không đăng bản đó lên TikTok/Reels. WAV thư viện và `_nhap/` không commit (Sonniss cấm phân phối lại dạng hiệu ứng rời).
