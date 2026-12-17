# 02 — Hợp đồng Production Preflight (`science-shorts.preflight/1`)

## Lệnh

```powershell
python preflight.py video_x                    # production (mặc định), in dễ đọc
python preflight.py video_x --json             # chỉ JSON trên stdout
python preflight.py video_x --mode preview     # chỉ xuất PNG: không cần NVENC; thiếu voice = cảnh báo
python preflight.py projects/video_x --mau 121      # thư mục bất kỳ có video.py; 121 mốc/khung
python preflight.py video_x --output-root D:\ra         # kiểm quyền ghi đúng nơi render.py sẽ ghi
python preflight.py video_x --chi-tiet                  # in cả từng khung voice PASS
python preflight.py                                     # KHÔNG ĐỔI: kiểm tra cũ toàn bộ project
```

Code nằm ở `validation/preflight.py`. `preflight.py` chỉ chuyển sang preflight khi có tham số.

Preflight **không** render, không sinh voice, không sửa file project. Việc duy nhất có ghi đĩa:
- tạo rồi xoá ngay một file tạm để thử quyền ghi ở `outputs/` và thư mục project (hoặc ở `--output-root`);
- mở MP4 đích ở chế độ `r+b` rồi đóng, không ghi gì, để phát hiện file đang bị khoá.

Ngoài ra preflight mở và đóng một context OpenGL ẩn, và mã hoá thử NVENC ra `null`.

## Chế độ

| | production | preview |
|---|---|---|
| GPU NVIDIA | bắt buộc (ERROR) | bắt buộc (ERROR). Preview cũng render bằng GPU; dự án không có chế độ CPU hợp lệ (CLAUDE.md: cấm render CPU) |
| NVENC | bắt buộc, có mã hoá thử | không cần (`ENV_NVENC_NOT_REQUIRED`, PASS) |
| Thiếu voice / thư mục voice | ERROR | WARNING |
| Thiếu `moc_chu.json` (khi dùng `cues_tu_moc`) | ERROR | WARNING |
| Thiếu `tieu_de.txt` | ERROR | WARNING |
| MP4 đích bị khoá | ERROR | không kiểm (preview không ghi MP4) |

## Mức và exit code

- Mỗi mục kiểm có một mức: `PASS`, `WARNING` hoặc `ERROR`.
- Trạng thái tổng: có ERROR thì là `ERROR`; không có ERROR nhưng có WARNING thì là `WARNING`; còn lại `PASS`.

| Exit | Ý nghĩa |
|---|---|
| 0 | Không có ERROR (trạng thái PASS hoặc WARNING) |
| 1 | Có ít nhất một ERROR: chưa đủ điều kiện sản xuất. Project không tồn tại cũng là kết quả kiểm định, nên exit 1 |
| 2 | Sai cú pháp lệnh (argparse) |
| 3 | Lỗi nội bộ của preflight (bug). Có `--json` thì stdout là `{"status":"CLI_ERROR",…}`, traceback ra stderr. **Không bao giờ** trả 0 |

`video.py` ném exception khi nạp là lỗi cấu hình project: `PROJECT_CONFIG_INVALID`, exit 1. Exception xảy ra **sau** khi đã nạp xong và nằm ngoài hàm cảnh thì coi là bug của preflight: exit 3.

## JSON (`--json`)

stdout chỉ chứa đúng một JSON. Mọi dòng mà engine in ra (Renderer, cảnh báo ảnh…) được gom vào `engine_output`, tối đa 40 dòng cuối.

```json
{
 "schema": "science-shorts.preflight/1",
 "status": "ERROR",
 "project": "video_x",
 "mode": "production",
 "summary": {"passed": 20, "warnings": 0, "errors": 3},
 "checks": [
  {"status": "ERROR", "code": "VOICE_MISSING", "category": "am",
   "message": "Khung 3 (Nhấp nháy giả, nhấp nháy thật) không có voice — engine sẽ im lặng dùng thời lượng gốc 15.10s",
   "hint": "Sinh voice cho khung này: python tools/sinh_voice.py x --khung 3",
   "scene": 3, "path": "projects/video_x/voice/khung_03.wav", "details": null},
  {"status": "ERROR", "code": "ASSET_CLIP_MISSING", "category": "hinh",
   "message": "Thiếu thư mục cảnh thật projects/video_x/build/clip_nhap_nhay — engine sẽ im lặng bỏ trống cảnh (khung 1)",
   "hint": "Chạy chuan_bi_canh_that.py của project hoặc chép lại thư mục clip",
   "scene": 1, "path": "projects/video_x/build/clip_nhap_nhay", "details": {"scenes": [1]}},
  {"status": "PASS", "code": "ENV_GPU_OK", "category": "moi_truong",
   "message": "GPU OpenGL: NVIDIA GeForce RTX 5060 Ti/PCIe/SSE2", "hint": null, "scene": null, "path": null, "details": null}
 ],
 "engine_output": ["Backend: ModernGL / GLFW | OpenGL vendor: NVIDIA Corporation", "..."]
}
```


Quy ước các trường:
- Mọi mục trong `checks` có đúng 8 khoá: `status`, `code`, `category`, `message`, `hint`, `scene`, `path`, `details`.
- `category` thuộc `moi_truong | du_an | hinh | am | canh`.
- `path` tương đối với gốc repo. File ngoài repo thì để đường dẫn tuyệt đối.
- `scene` là số khung, hoặc `null`.

**Riêng tư.** JSON không chứa:
- nội dung `.env`, token;
- nội dung lời đọc, `moc_chu.json`, văn bản kịch bản.

Với voice, JSON chỉ có tên file, thời lượng, codec, sample rate và số kênh.

## Mã lỗi ổn định

**Môi trường**

| Mã | Mức | Ý nghĩa |
|---|---|---|
| `ENV_PYTHON_OK` / `ENV_PYTHON_VERSION` | PASS / WARNING | Python 3.9 hoặc khác |
| `ENV_LIBS_OK` / `ENV_LIB_MISSING` | PASS / ERROR | numpy, PIL, moderngl, glfw, glcontext |
| `ENV_FFMPEG_OK` / `ENV_FFMPEG_MISSING`, `ENV_FFPROBE_OK` / `ENV_FFPROBE_MISSING` | PASS / ERROR | |
| `ENV_NVENC_OK` / `ENV_NVENC_MISSING` / `ENV_NVENC_FAILED` / `ENV_NVENC_UNKNOWN` | PASS / ERROR ×3 | production: thiếu trong danh sách / mã hoá thử lỗi / không có ffmpeg |
| `ENV_NVENC_NOT_REQUIRED` | PASS | preview |
| `ENV_GPU_OK` / `ENV_GPU_UNAVAILABLE` / `ENV_GPU_NOT_NVIDIA` | PASS / ERROR / ERROR | |
| `ENV_OUTPUT_WRITABLE` / `ENV_OUTPUT_NOT_WRITABLE` | PASS / ERROR | |
| `ENV_DISK_LOW` / `ENV_DISK_FULL` | WARNING (< 2 GB) / ERROR (< 200 MB) | |
| `ENV_OUTPUT_FILE_FREE` / `ENV_OUTPUT_LOCKED` | PASS / ERROR | `outputs/<video>.mp4` đang mở trong Camtasia… |

**Dự án**

| Mã | Mức | Ý nghĩa |
|---|---|---|
| `PROJECT_NOT_FOUND` | ERROR | |
| `PROJECT_LOAD_OK` / `PROJECT_CONFIG_INVALID` | PASS / ERROR | cú pháp, import, exception khi nạp; `details.where` = `file:dòng` |
| `PROJECT_FIELD_MISSING` | ERROR | thiếu `TEN` / `KHUNG` |
| `PROJECT_KHUNG_OK` / `PROJECT_KHUNG_INVALID` | PASS / ERROR | rỗng, sai 6 phần tử, số trùng, hàm không gọi được, thời lượng ≤ 0, "vào" sai |
| `PROJECT_CORE_TOO_OLD` | ERROR | |
| `PROJECT_TIEU_DE_OK` / `PROJECT_TIEU_DE_MISSING` | PASS / ERROR (production), WARNING (preview) | |
| `PROJECT_KICH_BAN_OK` / `PROJECT_KICH_BAN_MISSING` | PASS / WARNING | |

**Tài nguyên hình**

| Mã | Mức | Ý nghĩa |
|---|---|---|
| `ASSET_IMAGES_OK` | PASS | số ảnh mà cảnh mở thành công |
| `ASSET_MISSING` / `ASSET_EMPTY` / `ASSET_UNREADABLE` | ERROR | ảnh mà cảnh mở: không có / 0 byte / hỏng định dạng |
| `ASSET_CLIP_OK` / `ASSET_CLIP_MISSING` / `ASSET_CLIP_EMPTY` | PASS / ERROR / ERROR | thư mục `clip_*` mà cảnh quét |
| `ASSET_PHOTO_FALLBACK` | WARNING | `photo_card` không thấy ảnh, engine dùng fallback đã khai báo |
| `ASSET_CLIP_UNVERIFIED` | WARNING | code gọi `clip("x")` nhưng lần chạy thử không chạm tới, và thư mục không có |
| `ASSET_ARCHIVE_MISSING` | WARNING | fallback đã khai báo của pipeline |
| `CREDIT_MISSING` | WARNING | `assets/` có ảnh hoặc cảnh thật mà thiếu `CREDIT.txt` |

**Tài nguyên âm**

| Mã | Mức | Ý nghĩa |
|---|---|---|
| `VOICE_OK` | PASS | `details`: duration_s, codec, sample_rate, channels |
| `VOICE_DIR_MISSING` / `VOICE_MISSING` | ERROR / WARNING theo chế độ | |
| `VOICE_EMPTY` / `VOICE_UNREADABLE` | ERROR | 0 byte / ffprobe lỗi, không có luồng audio, thời lượng ≤ 0 |
| `VOICE_DUPLICATE` / `VOICE_ORPHAN` / `VOICE_NOT_PROBED` | WARNING | |
| `CUES_MOC_OK` / `CUES_MOC_MISSING` / `CUES_MOC_INVALID` / `CUES_MOC_KHUNG_MISSING` / `CUES_MOC_STALE` | PASS / ERROR-WARNING theo chế độ / ERROR / WARNING / WARNING | |
| `SFX_OK` / `SFX_INVALID` / `SFX_UNKNOWN` / `SFX_LIB_MISSING` / `SFX_LIB_FILE_MISSING` | PASS / ERROR ×4 | |
| `SFX_SCENE_UNKNOWN` | WARNING | |
| `MUSIC_OK` / `MUSIC_MISSING` / `MUSIC_FILE_MISSING` | PASS / ERROR / ERROR | |
| `MUSIC_YOUTUBE_ONLY` | WARNING | |

**Chạy thử cảnh**

| Mã | Mức | Ý nghĩa |
|---|---|---|
| `SCENE_OK` | PASS | |
| `SCENE_EXCEPTION` / `SCENE_NAN` | ERROR | `details`: `u` (giây), `where` (`file:dòng`) |

Các mã trên ổn định trong schema `/1`. Muốn thêm mã thì được; đổi nghĩa mã cũ thì phải nâng schema.

