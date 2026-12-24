# API âm thanh và lời đọc

Đường dẫn tính từ thư mục repo. Xem thêm [hợp đồng](AUDIO_CONTRACT.md).

## Trộn

- Nếu dự án V2 cần nghe rõ tiếng của chính vật thí nghiệm, có thể đặt bảng âm riêng ở `assets/foley.json`. Khi nạp bằng `core.projects.load_video`, bảng này giữ giọng, tắt nhạc và nền, thay các hiệu ứng bằng mẫu ghi công trong dự án. Trường `script` là SHA-256 của byte gốc trong `script.txt`. Trường `cue` là danh sách các mục có `khung`, `t` (giây thực trong cảnh), `am` (dạng `mau:gong.wav`), `muc` (−40 đến −20) và `ly_do`. Bỏ tệp này nếu muốn sử dụng bản phối trong `video.py`.

- `core.pipeline.configure(config, directory)` rồi `prepare_audio(rows, out, use_sfx=True)` là đường chính. Gọi `plan()` để lấy rows, mỗi row được gắn `audio`.
- `audio.design.tron.dung_timeline(rows, voices_dir, cfg, video_name, sfx_cu_dict=None, auto_events=None, real_time=None, dung_sfx=True, level=None, lead=0.04, sfx_gain=0.55, fps=60)` trả tuple mix, dict lớp và báo cáo. Với `t_hh` phải truyền `core.timeline.real_time`.
- `moc.BoMoc(rows, voice_dir=None, real_time=None)` có `giay(m)`, `tim_tu(k, chu, lan=1, cuoi=False)`. Mốc giây video `{"t":3.2}`, giây thực cục bộ `{"khung":1,"t":2}`, giây hoạt hình `{"khung":1,"t_hh":1}`, lời `{"khung":1,"tu":"James Webb","lan":1}`, `{"ranh_gioi":2}` hoặc `{"cuoi_video":true}`. Cộng `lech` tính bằng giây.
- `giong.xu_ly(voice, cfg)` trả tín hiệu và thông tin. Ghi đè preset bằng dict có `preset`, `hpf_hz`, `eq` dạng danh sách (kiểu, Hz, Q, dB), `nen`, `muc_lufs`. Chặn EQ ngoài ±6 dB và nén trên 4:1.
- `nhac.lam_nhac(cfg, bo, n, seed)` trả nhạc và thông tin. `nguon` là `tu_tao` hoặc `thu_vien`. Mood `kham_pha`, `bi_an`, `hao_hung`, `cang_thang`, `nhe_nhang`, `lich_su`, `khong_gian`. Có thể truyền dict theo khung. Nhạc tự sinh dùng `bpm`, `seed`, `hop_am` dạng [(mốc, tên)], `mat_do` theo khung (pad, arp, sub), `lang` dạng [{"tu": mốc, "den": mốc, "db": -30}]. Nhạc thư viện chọn một bài theo `file` hoặc `tam_trang`, kiểm ID, giấy phép và file. `neu_thieu` mặc định `loi`, có thể `tat` hoặc `tu_tao`. Trước khi phát hành kiểm ghi công và nền tảng theo dữ liệu nguồn.
- `nen_khong_gian.lam_ambience(cfg, n)` nhận tên `khong_gian`, `phong`, `gio`, `lib:nhom/ten` hoặc dict có `loai`, `muc_lufs`, `duck_db`.
- `sfx.dung_track(c, bo, n, lech_dinh=0.12)` nhận `c=sfx.cau_hinh(cfg)`, trả stereo, bảng cue và cảnh báo. Mỗi cue có mốc, `am`, `ly_do`, tùy chọn `muc` LUFS tức thời, `tham_so`, `can` dạng `dau`, `dinh` hoặc `cuoi`. `chuyen_khung=True` hoặc dict có `am`, `bo_qua` và `rieng`. `kiem_lan_loi(bang, sfx_d, voice, nguong_db=-3.0)` đo bus sau duck trong 300 ms quanh đỉnh theo khối 20 ms.
- `dsp.duck_gain(sidechain, depth_db, nguong_db=-38.0, attack=0.06, release=0.45, lookahead=0.08, n=None)` nhận độ sâu âm. `dsp.master(x, dich_lufs=-14.0, tran_db=-1.0, lap=3)` là helper riêng. Pipeline truyền trần −2. Đo bằng `dsp.lufs(x)` và `dsp.true_peak_db(x)` lấy mẫu dư 4×.

## Văn bản

~~~python
from tools import loi_doc as ld
loi = ld.tach("Kính {James Webb|Giêm Uép|toc=1.06} mới")
assert loi["hien_thi"] == "Kính James Webb mới"
assert loi["tts"] == "Kính Giêm Uép mới"
ld.kiem_chu("Kính James Webb mới", loi)
~~~

- `ld.tu_dien(*paths)` hợp nhất theo thứ tự truyền. `ld.tach(text, bang=None)` chuẩn hóa và tạo nhóm. `ld.can(loi, words, wav)` nhận hàng đã gắn SHA và danh sách [chữ, đầu giây, cuối giây, xác suất]. `ld.moc(vd)` đọc các khung v2 tin cậy, trả None khi dùng v1.
- `tools.moc_phu_de.cues_tu_moc(voice_dir, cum_theo_khung, lead=0.05)` nhận dict khung → [(chữ, đầu hoạt hình, cuối hoạt hình)]. Kết quả là CUES theo thứ tự (giây audio, giây hoạt hình). Đặt tên riêng trong một cụm.
- `tools.nhip_doc.xu_ly(vd, k, duyet)` trả True khi ghi, False nếu đã xử lý cùng cấu hình. `doi_giay(t, doan)` nhận giây và danh sách (mẫu đầu, mẫu cuối loại trừ, số mẫu mới). `keo(x, a, b, toc)` là DSP cấp thấp không quản lý cache, chỉ dùng cô lập để kiểm thử.
- `audio.design.tai_nguyen.kiem(cfg, rows, durs, directory)` trả ghi chú hoặc ném lỗi. Preflight chuyển sang `AUDIO_V2_OK`, `AUDIO_V2_WARNING` hoặc `AUDIO_V2_INVALID`.

