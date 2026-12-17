# Science Shorts · sản xuất video

## Quy trình

Chỉ có hai cổng của quy trình nội dung là người dùng chọn chủ đề và duyệt kịch bản. Nếu đã có lựa chọn hoặc duyệt trong phiên thì tiếp tục từ đó. Đọc từng `.claude/skills/<tên>/SKILL.md` đúng lúc, kể cả khi Claude Code chưa tự kích hoạt.

1. **Đề xuất**. Đọc `docs/workflow/ranking.md`, đối chiếu nguồn và tin đã làm, trình danh sách đã xếp hạng để người dùng chọn. Không tự chọn thay.
2. **Kịch bản**. Theo `docs/workflow/script.md`, kiểm nguồn, viết tiếng Việt và dự trù 3,5 tiếng/giây. Mỗi `### Khung NN` có một dòng `**Voice:**`. Giọng không đọc công thức.
3. **Chờ duyệt kịch bản** trước khi viết scene, sinh voice hay dựng video.
4. **Lập kế hoạch**. Nếu chưa có thư mục dự án, tạo bằng `python create_project.py <ten>`. Đọc [visual-planning](../../.claude/skills/visual-planning/SKILL.md) và `sound-design`, điền `shot_plan.md`. Trước khi viết cảnh, chủ động tìm ảnh hoặc clip thật khi giúp nhận diện đối tượng, thấy diễn biến hoặc hiểu bối cảnh. Chọn kỹ thuật, màu, camera, mood, nguồn và ý nghĩa từng cue. Đây là mốc dự kiến.
5. **Lời và thời gian**. Giữ giọng thu thật. Với giọng AI chạy `python tools/sinh_voice.py <ten>` rồi `python tools/moc_phu_de.py <ten>`. Kiểm tên, SHA WAV và mốc, chia cụm hiển thị. Dùng `pipeline.plan()` sau khi nạp CUES để chốt thời lượng thực, điểm chuyển cảnh và cue. Nếu đổi giọng phải kiểm lại toàn bộ mốc bị ảnh hưởng.
6. **Dựng cảnh**. Đọc `visual-illustration` khi chọn hình và vật liệu, `visual-animation` khi thiết kế chuyển động và `visual-composition` khi đặt máy, ánh sáng, tư liệu và chữ. Chọn ảnh, clip, 2D, 2.5D, 3D hoặc hybrid theo nội dung. `core.visual` cho hình học và lớp vector, `core.cong_thuc.draw_formula` cho tối đa một công thức MathText mỗi khung khi cần. Thời gian u đã qua CUES, không đổi lần hai.
7. **Preview**. Chạy `python render.py video_<ten> --preview --draft` để xem PNG. Thử đoạn có tiếng bằng `python render.py video_<ten> 1-2 --draft` với phạm vi phù hợp.
8. **Review**. Áp dụng [tiêu chuẩn nghiệm thu](../../QUALITY_STANDARD.md). Đọc `visual-review`, xem ảnh và chuyển động tại các mốc nhạy cảm. Đọc `audio-review`, nghe giọng, tên, nhạc, duck và đuôi cue, xem `build/am_thanh_v2.json`. So chữ hiển thị với giọng thật.
9. **Sửa** lỗi đáng kể, dựng lại phần ảnh hưởng và kiểm lại. Không thêm cổng duyệt.
10. **Preflight**. Chạy `python preflight.py video_<ten> --mode production --json`. Xử lý ERROR, đánh giá từng WARNING. Cấm tạo voice giả, file rỗng hoặc thư mục asset trống để qua kiểm tra.
11. **Production**. Chạy `python render.py video_<ten> --preflight`. Cờ này kiểm đúng phạm vi trước renderer. Exit 1 là lỗi kiểm định, 2 sai tham số, 3 lỗi thực thi preflight. Dừng và sửa nếu khác 0.
12. **Bàn giao**. Xem MP4, kiểm luồng hình/âm, FPS, thời lượng, màu, chữ, nguồn và đỉnh sau AAC. Giao `outputs/video_<ten>.mp4` và `title.txt`. Dọn clip tạm của chính lượt dựng sau khi kiểm xong. Giữ stem và báo cáo âm thanh. Preflight đạt chưa đủ để kết luận về chất lượng.

## Mặc định đã duyệt

- GPU ModernGL + NVENC, Windows Python 3.9.13. G-OmniVoice bản D giữ nguyên mô hình, tham chiếu và môi trường riêng, chạy CUDA. Không ghi đè giọng thu, không tự sinh lại voice cũ. Không đổi tên repo trên đĩa, không đưa giọng cá nhân, token hoặc yêu cầu riêng lên Git.
- **Phát âm C**. Giữ chính tả tiếng Anh và tốc độ tự nhiên. Chỉ override từ đọc sai sau khi kiểm, ở `pronunciation.txt` của project hoặc từng cụm Voice. Không chuyển phiên âm lên hình. Không tăng tốc mặc định. Mốc thấp thì dùng mốc hình an toàn và kiểm lại, không bịa thời gian. Thời lượng thật theo WAV + 0,35 giây, làm tròn lên frame.
- **Bản phối B**. Project mới bật `AM_THANH` phiên bản 2. Chọn âm theo kịch bản, có thể để yên. Giữ đường cũ và cấu hình cũ khi project không bật v2. Đọc [hợp đồng](../api/AUDIO_CONTRACT.md) và [API](../api/API_REFERENCE.md).
- Thay hai cảnh kỹ thuật, lời, tiêu đề và màu mẫu khi làm nội dung. Giữ phụ đề rõ, nguồn ảnh tối giản trên hình và đủ credit trong `assets/CREDIT.txt` cùng mô tả. Dựng hình thuần theo thời gian, camera và chữ không cùng di chuyển mạnh.

## Luật kênh và vận hành

- Kênh Shorts/TikTok/Reels **giải thích dễ hiểu** tiếng Việt, đa chủ đề (từ 15/12/2026; trước đó chỉ khoa học): giải thích nhanh, rõ chuyện đời sống và tin đang được quan tâm bằng kiến thức, nguồn đã kiểm chứng. Khung 1080×1920 (`engine.W, H`), 60 fps.
- Kiến thức phải chính xác, đã kiểm chứng: phần khoa học dùng điều được giới khoa học toàn cầu công nhận, số liệu theo nguồn chuẩn quốc tế (CODATA, SI, IUPAC, NASA/ESA, WHO/IAEA…). CẤM giả thuyết trình bày như sự thật, giả khoa học, "nghe nói", tranh cãi ai phát minh trước, lời khuyên y tế cá nhân. Không chắc → bỏ, hoặc nói đúng mức ("khoảng", "thường"), không thổi phồng. Mỗi số liệu/tên/năm trong kịch bản phải kiểm lại trước khi người dùng duyệt; đơn giản hoá cho dễ hiểu nhưng không được sai.
- Được làm chủ đề xã hội, kinh tế, khoa học, thiên văn, tin tức, chính trị/thời sự quốc tế ở mức giải thích sự kiện.
- Bắt buộc: dựa trên nguồn chính thống, ghi nguồn trong mô tả (`title.txt`); trình bày trung lập, không bày tỏ quan điểm đảng phái, không kêu gọi; không xúc phạm tôn giáo, dân tộc, cá nhân.
- Chính trị trong nước và tôn giáo: chỉ làm khi người dùng yêu cầu rõ và duyệt kịch bản, kèm danh sách nguồn.
- Mọi kịch bản có số liệu, sự kiện thời sự phải có bảng nguồn ở cuối file kịch bản (`script.txt`).
- Chữ trên hình tiếng Việt (từ 11/12/2026; trước đó là tiếng Anh), voice tiếng Việt, tự nhiên. Chỉ nêu tên nhà khoa học chính. Ký hiệu, công thức, đơn vị giữ dạng quốc tế.
- Phụ đề kiểu Shorts dùng `the_chu.phu_de` + `phu_de_in` (IN HOA, trắng, viền tối, bóng, từ trong `[ngoặc]` đổi vàng). Không dùng dấu "·" ngăn chữ.
- Chọn ảnh, footage, diễn họa hoặc kết hợp theo giá trị giải thích, không mặc định 3D và không đặt chỉ tiêu cảnh thật. Với project đang làm, được tự tìm và tải tư liệu công khai có quyền sử dụng phù hợp đã xác minh, không cần hỏi từng file. Ưu tiên nguồn chính thức, tổ chức khoa học và kho mở. Không tải nếu quyền chưa rõ, phải trả phí, cần tài khoản riêng hoặc phải vượt hạn chế truy cập. Nếu không có tư liệu phù hợp, tiếp tục diễn họa bằng code.
- Chỉ gọi là tư liệu sự kiện khi đã xác minh đúng sự kiện. Ghi “Ảnh minh họa” hoặc “Video minh họa” cho tư liệu thay thế. Giữ nguồn ngắn, rõ suốt lúc hiện ảnh hoặc clip, ghi công đầy đủ theo giấy phép trong `assets/CREDIT.txt` và `title.txt`.
- Hình đẹp, có chuyển động, nhiều góc máy, có SFX; không dùng người que. Khi cần mô hình 3D, tạo hình mượt.
- `outputs/` giữ một MP4 cuối cho mỗi video và sổ `da_dang.json`. Nút “Đánh dấu đã đăng” chỉ ghi dấu nội bộ. Không tự xóa MP4, không dùng dấu này làm xác nhận hoàn thành.
- `web/may_chu.py` — bảng điều khiển web (127.0.0.1:8765, từ xa: https://shorts.zkd.id.vn qua Cloudflare Tunnel + Access). Người dùng nhắn "làm việc trên web" → xử lý `data/requests/cho/` theo `docs/workflow/queue.md`.

Xem [tra cứu dựng video](../api/video.md) cho hợp đồng cũ, API, giới hạn GPU, thư viện, bản quyền, lỗi thường gặp và công cụ. [Ví dụ vẽ tay](../../examples/doodle/README.md) là trợ giúp riêng khi dùng nét vẽ tay.

## Đường dẫn khi dựng

Từ gốc repo, `py -3.9 create_project.py <ten>` sao khuôn sang `projects/video_<ten>/`. Có thể tạo khuôn khi viết bản nháp để dashboard đọc `script.txt`. Giữ nguyên cảnh mẫu đến khi có duyệt. Sau duyệt, thay từng `scenes/scene_NN.py` và danh sách `CANH` trong `video.py`. Dùng `from .scenes.scene_01 import khung1` và `from .common import ...` trong cảnh. Không thêm project vào `sys.path`. Trong cảnh, lấy gốc project bằng `Path(__file__).resolve().parents[1]` nếu file nằm trực tiếp trong `scenes/`.

Đặt tư liệu gốc ở `assets/` của dự án, dùng chung qua `core.the_chu.find_asset`. Truyền `goc / "build" / "clip_ten"` cho cả `chuan_bi_clip` và `clip`. Sau khi thay nguồn, chuẩn bị lại clip trước khi dựng. Cất mốc giọng ở `voice/`. Xem `build/preview/`, giữ MP4 cuối ở `outputs/`. Sau bàn giao, ghi lịch sử theo [quy tắc chống trùng](ranking.md).

## Vòng đời project

Dùng một sổ `data/history.csv` trên máy. `create_project.py` ghi ID, ngày tạo, tên và chủ đề tạm từ tên thư mục, trạng thái `in_progress`. Không tái sử dụng ID cũ. Cập nhật tên thật, chủ đề và nguồn khi viết lời. Mỗi project dùng dữ liệu riêng, không nhập từ project khác. Chỉ render vào `build/` của chính nó và `outputs/`. Không tạo ZIP, workspace hoặc MP4 trùng.

Chạy từ gốc repo. Các dòng sau minh họa từng mốc, không chạy cả khối. Thay `video_ten` bằng ID thực.

~~~powershell
py -3.9 tools/project_lifecycle.py update video_ten --status pending_review --title "Tiêu đề" --topic "Chủ đề và góc giải thích"
py -3.9 tools/project_lifecycle.py update video_ten --status in_progress
py -3.9 tools/project_lifecycle.py update video_ten --status completed
py -3.9 tools/project_lifecycle.py update video_ten --confirm
py -3.9 tools/project_lifecycle.py update video_ten --status published
py -3.9 tools/project_lifecycle.py update video_ten --protect
py -3.9 tools/project_lifecycle.py
~~~

- Chờ duyệt dùng `pending_review`. Khi duyệt, cập nhật dòng đầu kịch bản rồi ghi `in_progress`. Mở lại để sửa cũng dùng trạng thái này, xóa mốc hoàn thành và xác nhận cũ. Chưa rõ dùng `unknown`.
- Bàn giao ghi `completed` vào ngày hoàn thành. Với dữ liệu cũ chỉ nhập `--created-on` và `--completed-on` khi biết ngày (YYYY-MM-DD). Ghi `--primary-source` nếu cần. Chỉ sau khi người dùng xác nhận hoàn thành mới dùng `--confirm`, ghi ngày hiện tại. Đã xác minh đăng mới ghi `published`, thêm `--youtube-url` nếu có. `--protect` giữ riêng, `--unprotect` chỉ khi được phép. Roman V2 luôn được bảo vệ.
- Sau bàn giao chạy lệnh cuối, mặc định chỉ đọc. Chỉ xem xét `completed` hoặc `published` đã qua 7 ngày lịch kể từ xác nhận, với ngày hoàn thành không muộn hơn xác nhận. Không dùng mtime. Kiểm tra tên project trong tiến trình, hàng đợi, mã và cấu hình, cùng file đang mở trên Windows. Báo tổng byte trong thư mục source, không cộng MP4 ngoài thư mục. Không phát hiện chắc chắn đường dẫn tạo động hoặc phiên chỉnh sửa chưa lưu.
- Trước khi dọn, người dùng kiểm tra lại phiên đang dùng và xác nhận từng mục. Chỉ sau khi người dùng đã chuyển source ra ngoài, ghi `py -3.9 tools/project_lifecycle.py update video_ten --status cleaned`. Sổ vẫn giữ chủ đề cho ranking. Không đánh dấu đã dọn chỉ vì thiếu thư mục.
