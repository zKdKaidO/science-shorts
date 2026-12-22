# Thiết kế thành phẩm

- Điều cần thấy — Đồng hồ chạy cả hai chiều, còn độ sâu chỉ đo một chiều từ đầu dò.
- Mốc xuyên bài — Tàu khảo sát thân đỏ có vòm radar trắng và đầu dò sáng dưới lườn.
- Chất liệu và ánh sáng — Bầu trời chạng vạng, biển lam sâu, tia đi xanh lơ, phản hồi vàng và lưới địa hình đa sắc.
- Quan hệ chữ và hình — Lời đọc trắng nhấn vàng hoặc ngọc trên nền tối phía trên, dưới tàu dành cho đường âm và thước.

## Khung 01 · Sáu hay ba?

- Chủ thể — Tàu khảo sát có buồng lái, cột radar và đầu dò
- Hình đầu — Thân đỏ cắt sóng giữa ánh hoàng hôn
- Cụm lời đổi hình — một xung âm
- Chuyển động — Theo vòm sóng đi xuống và phản hồi vàng lên lại đáy tàu
- Hình chốt — Đồng hồ bốn giây và câu đố hai lựa chọn
- Bố cục — Từ boong tàu sang mặt cắt. Lời đọc trắng nhấn vàng hoặc ngọc trên nền tối phía trên, dưới tàu dành cho đường âm và thước.
- Tư liệu — Ảnh NOAA đa chùm không mô tả câu đố xung đơn nên dựng mặt cắt
- Kiểm tra — Chưa bật đáp án trước lời giải

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Một con tàu chạy qua vùng biển xanh thẫm. Dưới đáy tàu, máy phát ra một xung âm rất ngắn. Bốn giây sau, đầu thu bắt được tiếng vọng. Nếu âm thanh đi trong nước biển với tốc độ khoảng một nghìn năm trăm mét mỗi giây, đáy biển cách tàu sáu kilômét hay chỉ có ba? |
| Ý khoa học | Trong bài toán giả định, vận tốc trung bình là 1.500 m/s, thời gian đi và về là 4 s. [1] |
| Quyết định sử dụng | Hoạt hình theo thời gian, Ảnh NOAA đa chùm không mô tả câu đố xung đơn nên dựng mặt cắt |
| Bảng màu | Bầu trời chạng vạng, biển lam sâu, tia đi xanh lơ, phản hồi vàng và lưới địa hình đa sắc. |
| Dàn chữ | Lời đọc trắng nhấn vàng hoặc ngọc trên nền tối phía trên, dưới tàu dành cho đường âm và thước. |
| Nhịp chữ | Theo WAV từng tiếng, neo ở “một xung âm”, chuyển cụm ở ranh giới nghĩa |
| Camera | Từ boong tàu sang mặt cắt |
| Tài nguyên | Tự vẽ toàn khung, xem assets/CREDIT.txt |
| Công thức hoặc sơ đồ | — · Một xung rời đầu dò của tàu, đồng hồ bắt đầu đếm. Giữ kín đáp số. |
| Sau render | build/preview · Chưa bật đáp án trước lời giải |
| Nền | Nhạc tổng hợp hạ dưới giọng, mở tò mò, giữa khám phá, chốt nhẹ |
| Cue | Dự kiến sonar ở “một xung âm” dẫn mắt theo chuyển động, kiểm lúc trộn |

## Khung 02 · Đồng hồ khứ hồi

- Chủ thể — Xung tròn kèm đồng hồ cạnh đường truyền
- Hình đầu — Đầu dò ở trên đáy ngang
- Cụm lời đổi hình — nó chạm nền biển
- Chuyển động — Chia lượt đi làm hai giây minh họa chậm rồi trở về, hạ đáy để so sánh
- Hình chốt — Phần đường tăng có cả lượt về
- Bố cục — Mặt cắt đứng cố định. Lời đọc trắng nhấn vàng hoặc ngọc trên nền tối phía trên, dưới tàu dành cho đường âm và thước.
- Tư liệu — Hoạt hình cho phép dừng ở giây thứ hai
- Kiểm tra — Đếm 2 ở đáy, 4 trên tàu, 5 với đáy sâu hơn

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Mình đặt một chiếc đồng hồ ngay cạnh xung âm. Qua một giây, nó đã đi được khoảng một kilômét rưỡi. Hết giây thứ hai, trong mô hình đáy phẳng này, nó chạm nền biển rồi phản xạ. Hai giây còn lại dành cho hành trình trở về. Máy trên tàu đã bấm giờ cho cả chuyến khứ hồi. Nếu nền biển nằm sâu thêm bảy trăm năm mươi mét, tín hiệu phải đi thêm từng ấy theo cả hai chiều, mất thêm khoảng một giây. |
| Ý khoa học | Mỗi chiều truyền dài 3 km. Nếu tăng 750 m mỗi chiều thì quãng đường tăng 1.500 m. [1] |
| Quyết định sử dụng | Hoạt hình theo thời gian, Hoạt hình cho phép dừng ở giây thứ hai |
| Bảng màu | Bầu trời chạng vạng, biển lam sâu, tia đi xanh lơ, phản hồi vàng và lưới địa hình đa sắc. |
| Dàn chữ | Lời đọc trắng nhấn vàng hoặc ngọc trên nền tối phía trên, dưới tàu dành cho đường âm và thước. |
| Nhịp chữ | Theo WAV từng tiếng, neo ở “nó chạm nền biển”, chuyển cụm ở ranh giới nghĩa |
| Camera | Mặt cắt đứng cố định |
| Tài nguyên | Tự vẽ toàn khung, xem assets/CREDIT.txt |
| Công thức hoặc sơ đồ | — · Theo xung chạm đáy ở giây thứ hai và trở về ở giây thứ tư. Đối chiếu đáy sâu thêm. |
| Sau render | build/preview · Đếm 2 ở đáy, 4 trên tàu, 5 với đáy sâu hơn |
| Nền | Nhạc tổng hợp hạ dưới giọng, mở tò mò, giữa khám phá, chốt nhẹ |
| Cue | Dự kiến tick ở “nó chạm nền biển” dẫn mắt theo chuyển động, kiểm lúc trộn |

## Khung 03 · Chia đôi quãng đường

- Chủ thể — Hai nhánh đường đo và đầu dò dưới lườn
- Hình đầu — Hai lượt cạnh nhau dưới tàu
- Cụm lời đổi hình — chia đôi
- Chuyển động — Thu hai nhánh về một, sau đó cận đường nước và đường chuẩn
- Hình chốt — Tàu nổi theo triều, mốc chung đứng yên
- Bố cục — Cận thước đo. Lời đọc trắng nhấn vàng hoặc ngọc trên nền tối phía trên, dưới tàu dành cho đường âm và thước.
- Tư liệu — Phóng đại độ chìm để thấy vị trí đo
- Kiểm tra — Giữ đáp án 3000 m đến đúng lúc giọng đọc

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Vậy lấy tốc độ nhân thời gian rồi chia đôi, ta được ba nghìn mét tính từ đầu dò hướng thẳng xuống. Nếu muốn ghi độ sâu tính từ mặt biển, người khảo sát còn phải tính vị trí đầu dò bên dưới mặt nước. Khi ghép nhiều chuyến đo, họ cũng cần một mốc độ cao chung để xử lí ảnh hưởng của thủy triều. |
| Ý khoa học | Chia đôi độ dài khứ hồi để tìm khoảng cách một chiều. Mốc đầu dò khác mặt nước và mốc thủy triều. [1, 3, 4] |
| Quyết định sử dụng | Hoạt hình theo thời gian, Phóng đại độ chìm để thấy vị trí đo |
| Bảng màu | Bầu trời chạng vạng, biển lam sâu, tia đi xanh lơ, phản hồi vàng và lưới địa hình đa sắc. |
| Dàn chữ | Lời đọc trắng nhấn vàng hoặc ngọc trên nền tối phía trên, dưới tàu dành cho đường âm và thước. |
| Nhịp chữ | Theo WAV từng tiếng, neo ở “chia đôi”, chuyển cụm ở ranh giới nghĩa |
| Camera | Cận thước đo |
| Tài nguyên | Tự vẽ toàn khung, xem assets/CREDIT.txt |
| Công thức hoặc sơ đồ | d=vt/2 · Gấp đường về lên đường đi. Đánh dấu đầu dò, mặt biển và đường chuẩn thủy triều. |
| Sau render | build/preview · Giữ đáp án 3000 m đến đúng lúc giọng đọc |
| Nền | Nhạc tổng hợp hạ dưới giọng, mở tò mò, giữa khám phá, chốt nhẹ |
| Cue | Dự kiến ding ở “chia đôi” dẫn mắt theo chuyển động, kiểm lúc trộn |

## Khung 04 · Sườn dốc dưới tàu

- Chủ thể — Sườn núi nghiêng và tia vuông góc
- Hình đầu — Đáy phẳng chuyển thành dốc
- Cụm lời đổi hình — đáy biển nghiêng
- Chuyển động — Quạt tia gặp sườn, đánh sáng điểm gần hơn lệch trục đứng
- Hình chốt — So độ sâu sai khi đặt nhầm lên trục
- Bố cục — Cắt ngang sườn dốc. Lời đọc trắng nhấn vàng hoặc ngọc trên nền tối phía trên, dưới tàu dành cho đường âm và thước.
- Tư liệu — Hình cắt cho thấy đường ngắn nhất
- Kiểm tra — Chân vuông góc phải nằm trên sườn dốc

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Mọi chuyện bắt đầu thú vị khi đáy biển nghiêng. Một xung phát rộng có thể nhận phản xạ từ nhiều điểm ở khoảng cách khác nhau. Tiếng vọng quay về đầu tiên chưa chắc đến từ đúng điểm thẳng dưới sống tàu. Nếu cứ đặt tất cả các điểm đo ngay dưới chân mình, bản đồ sườn núi ngầm sẽ bị vẽ sai. |
| Ý khoa học | Trên sườn dốc, điểm gần nhất trong vùng phát rộng có thể lệch khỏi phương thẳng đứng. [2, 3] |
| Quyết định sử dụng | Hoạt hình theo thời gian, Hình cắt cho thấy đường ngắn nhất |
| Bảng màu | Bầu trời chạng vạng, biển lam sâu, tia đi xanh lơ, phản hồi vàng và lưới địa hình đa sắc. |
| Dàn chữ | Lời đọc trắng nhấn vàng hoặc ngọc trên nền tối phía trên, dưới tàu dành cho đường âm và thước. |
| Nhịp chữ | Theo WAV từng tiếng, neo ở “đáy biển nghiêng”, chuyển cụm ở ranh giới nghĩa |
| Camera | Cắt ngang sườn dốc |
| Tài nguyên | Tự vẽ toàn khung, xem assets/CREDIT.txt |
| Công thức hoặc sơ đồ | — · Tô điểm hồi âm gần nhất trên sườn dốc và điểm thẳng dưới đầu dò. |
| Sau render | build/preview · Chân vuông góc phải nằm trên sườn dốc |
| Nền | Nhạc tổng hợp hạ dưới giọng, mở tò mò, giữa khám phá, chốt nhẹ |
| Cue | Dự kiến pop ở “đáy biển nghiêng” dẫn mắt theo chuyển động, kiểm lúc trộn |

## Khung 05 · Dải quét

- Chủ thể — Bộ quét gắn dưới tàu và dải đo
- Hình đầu — Quạt tia mở từ giữa ra hai bên
- Cụm lời đổi hình — một hàng điểm
- Chuyển động — Lần lượt giữ các vệt quét trên lưới chuyển động phối cảnh
- Hình chốt — Lưới địa hình có thung và đỉnh
- Bố cục — Nghiêng dần qua góc nhìn trên cao. Lời đọc trắng nhấn vàng hoặc ngọc trên nền tối phía trên, dưới tàu dành cho đường âm và thước.
- Tư liệu — Dựa nguyên lý NOAA, tự dựng địa hình giả định để thấy từng hàng quét
- Kiểm tra — Lưới đáy có trước sau và không nhảy

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Trên tàu khảo sát hiện đại, hệ thống nhiều chùm âm có thể đo theo cả một dải hướng sang hai bên. Biết hướng và thời gian truyền, người ta ước lượng vị trí từng mảnh đáy biển. Mỗi lần tàu tiến lên, thêm một hàng điểm xuất hiện. Những hàng điểm nối nhau dần hiện thành thung lũng, sườn dốc và các đỉnh núi. |
| Ý khoa học | Thời gian và góc của từng chùm cho phép dựng dải độ sâu. [2, 3] |
| Quyết định sử dụng | Hoạt hình theo thời gian, Dựa nguyên lý NOAA, tự dựng địa hình giả định để thấy từng hàng quét |
| Bảng màu | Bầu trời chạng vạng, biển lam sâu, tia đi xanh lơ, phản hồi vàng và lưới địa hình đa sắc. |
| Dàn chữ | Lời đọc trắng nhấn vàng hoặc ngọc trên nền tối phía trên, dưới tàu dành cho đường âm và thước. |
| Nhịp chữ | Theo WAV từng tiếng, neo ở “một hàng điểm”, chuyển cụm ở ranh giới nghĩa |
| Camera | Nghiêng dần qua góc nhìn trên cao |
| Tài nguyên | Tự vẽ toàn khung, xem assets/CREDIT.txt |
| Công thức hoặc sơ đồ | — · Các chùm âm xòe hình quạt, từng hàng điểm ghép thành địa hình. |
| Sau render | build/preview · Lưới đáy có trước sau và không nhảy |
| Nền | Nhạc tổng hợp hạ dưới giọng, mở tò mò, giữa khám phá, chốt nhẹ |
| Cue | Dự kiến reveal ở “một hàng điểm” dẫn mắt theo chuyển động, kiểm lúc trộn |

## Khung 06 · Một chiếc thước biết cong

- Chủ thể — Tia xiên qua các tầng nước
- Hình đầu — Đầu dò ở mặt cắt nước phân lớp
- Cụm lời đổi hình — có thể cong
- Chuyển động — So đường xiên lý tưởng với tia uốn, hạ thiết bị đo vào cột nước
- Hình chốt — Tàu cùng tia cong chạm đáy lệch tia thẳng
- Bố cục — Cắt lớp rồi kéo rộng. Lời đọc trắng nhấn vàng hoặc ngọc trên nền tối phía trên, dưới tàu dành cho đường âm và thước.
- Tư liệu — Minh họa khúc xạ thay cho dữ liệu chuyến tàu cụ thể
- Kiểm tra — Tia xiên mới đổi hướng trong các tầng nằm ngang

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Còn một việc phải làm trước khi tin chiếc thước âm thanh này. Tốc độ âm thay đổi theo nhiệt độ, độ mặn và áp suất, khiến đường truyền có thể cong qua các lớp nước. Vì thế tàu còn đo đặc tính của cột nước bên dưới. Bốn giây ban đầu đủ để ta tính nhẩm một con số, nhưng để vẽ cả đáy đại dương, ta cần biết âm thanh đã đi theo con đường nào. |
| Ý khoa học | Nhiệt độ, độ mặn và áp suất ảnh hưởng đến vận tốc âm. Cần hiệu chỉnh khúc xạ. [3, 4] |
| Quyết định sử dụng | Hoạt hình theo thời gian, Minh họa khúc xạ thay cho dữ liệu chuyến tàu cụ thể |
| Bảng màu | Bầu trời chạng vạng, biển lam sâu, tia đi xanh lơ, phản hồi vàng và lưới địa hình đa sắc. |
| Dàn chữ | Lời đọc trắng nhấn vàng hoặc ngọc trên nền tối phía trên, dưới tàu dành cho đường âm và thước. |
| Nhịp chữ | Theo WAV từng tiếng, neo ở “có thể cong”, chuyển cụm ở ranh giới nghĩa |
| Camera | Cắt lớp rồi kéo rộng |
| Tài nguyên | Tự vẽ toàn khung, xem assets/CREDIT.txt |
| Công thức hoặc sơ đồ | — · Qua các lớp nước khác nhau, so sánh đường âm cong với đường lý tưởng rồi trở về con tàu. |
| Sau render | build/preview · Tia xiên mới đổi hướng trong các tầng nằm ngang |
| Nền | Nhạc tổng hợp hạ dưới giọng, mở tò mò, giữa khám phá, chốt nhẹ |
| Cue | Dự kiến shimmer ở “có thể cong” dẫn mắt theo chuyển động, kiểm lúc trộn |

## Soát hình ea68195cdad39614e03d
- 01 @ 8.45 s — Tia vàng đã trở về dưới tàu, đồng hồ chạm 4,0 s trong khi giọng đọc tiếng vọng. Đáp án chưa lộ.
- 02 @ 11.42 s — Xung chạm nền ở 2,0 s, mốc 4,0 s khi về và 5,0 s khi hạ thêm 750 m. Đã nghe các số trên WAV.
- 03 @ 3.78 s — Đã tách phép chia khỏi tia sáng bằng nền tối, sau khi đọc ba nghìn mới hiện kết quả. Nhãn mặt biển được dời khỏi thân tàu.
- 04 @ 12.10 s — Điểm vàng trên dốc lệch sang phải so với điểm thẳng dưới tàu, hai nhãn tách nhau.
- 05 @ 14.25 s — Các hàng chấm đã nối thành sườn, quạt sáng vẫn hiện rõ ở đầu dải.
- 06 @ 20.86 s — Đường vàng và đường chấm kết thúc ở hai vị trí khác nhau. Chữ nào xuất hiện cuối câu. Đã nghe cả bài, kiểm lại phép tính trong bản phối. SHA khớp và máy không báo che lời.
