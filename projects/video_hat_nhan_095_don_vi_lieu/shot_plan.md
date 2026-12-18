# Có thể đổi thẳng từ becquerel sang sievert không?

Bản lời đã duyệt. 1 000 Bq tương ứng trung bình 1 000 phân rã mỗi giây. Ví dụ độc lập về hấp thụ 1 J / 1 kg = 1 Gy rồi 1 J / 2 kg = 0,5 Gy. Không đổi trực tiếp Bq sang Sv.

Không có hệ số đổi Bq sang Sv dùng chung. Hai ví dụ không liên hệ bằng một phép tính. Không đưa ngưỡng sức khỏe cá nhân. 

Cỡ dọc 1080 × 1920. Vùng tiêu đề và nhãn y = 246–395, vật thể ở 430–1030, phép tính ở 1080–1220, phụ đề quanh 1356. Không in số bài. Thời gian thực, mốc đổi trạng thái và SHA-256 từng WAV ghi tại build/timeline.json sau căn.

## Một nhãn mẫu

Trên nhãn của một mẫu vật trong tài liệu có ghi một nghìn becquerel. Một người đọc xong hỏi ngay, vậy đứng cạnh nó thì cơ thể nhận bao nhiêu bức xạ? Nếu bạn đang tìm một phép đổi đơn vị giống như đổi kilômét sang mét, hãy tạm cất máy tính. Chúng ta còn thiếu gần như toàn bộ hành trình từ nguồn đến người.

| Hạng mục | Quyết định |
|---|---|
| Hiểu khi tắt tiếng | Đã biết liều chưa? Đối chiếu nguồn 1. Xem bảng nguồn script.txt. |
| Chủ thể và chuyển động | Đặt nhãn 1 000 Bq ở phía nguồn, để trống hai đồng hồ hấp thụ và liều có trọng số. Không nối bằng dấu bằng. |
| Tư liệu | Sơ đồ 2D và lớp 2.5D để kiểm soát đại lượng, thứ tự, đường đi và tỉ lệ minh họa. |
| Bảng màu | Bq hổ phách, Gy lam, Sv tím, mỗi màu đi kèm nhãn. |
| Góc máy | Toàn cảnh mở câu hỏi. Đi dọc ba vị trí nguồn, vật hấp thụ, đánh giá liều rồi trở lại nhãn. |
| Bố cục | Nền chuyển sắc → vật chính → đường dẫn → nhãn → phụ đề. Nhấn vào “Đã biết liều chưa?”. |
| Phép tính | — Giữ hai vế và đơn vị đến sau lời kết quả. |
| Nhạc và giọng | bi_an, duck −13 dB, giọng bản B, phát âm C. Nhấn nhẹ khi đặt câu hỏi. |
| Hiệu ứng | pop -37 dB, đỉnh tại lần chuyển ý hình đầu tiên. Khớp với mốc lời thật. |
| Kiểm tra | Mốc 15%, 45%, 75%, 97% và hai phía điểm chuyển. Xem build/preview và kết quả sau AAC. Kiểm khoảng cách với nhãn, đồng bộ đại lượng và từ chuyên môn. |

## Hoạt độ

Bắt đầu với chiếc đồng hồ thứ nhất đặt ngay tại nguồn. Một becquerel tương ứng với trung bình một phân rã hạt nhân mỗi giây. Vậy mẫu có hoạt độ một nghìn becquerel đang có tốc độ phân rã trung bình một nghìn lần mỗi giây ở thời điểm xét. Con số ấy mô tả những gì diễn ra bên trong mẫu.

| Hạng mục | Quyết định |
|---|---|
| Hiểu khi tắt tiếng | Tại nguồn. Đối chiếu nguồn 1. Xem bảng nguồn script.txt. |
| Chủ thể và chuyển động | Vòng thời gian một giây, các chớp biểu diễn biến đổi hạt nhân. Bộ đếm chỉ tốc độ trung bình, không phải số photon máy ghi. |
| Tư liệu | Sơ đồ 2D và lớp 2.5D để kiểm soát đại lượng, thứ tự, đường đi và tỉ lệ minh họa. |
| Bảng màu | Bq hổ phách, Gy lam, Sv tím, mỗi màu đi kèm nhãn. |
| Góc máy | Cận chi tiết đối chiếu. Đi dọc ba vị trí nguồn, vật hấp thụ, đánh giá liều rồi trở lại nhãn. |
| Bố cục | Nền chuyển sắc → vật chính → đường dẫn → nhãn → phụ đề. Nhấn vào “Tại nguồn”. |
| Phép tính | 1 000 Bq = 1 000 phân rã/s (trung bình) Giữ hai vế và đơn vị đến sau lời kết quả. |
| Nhạc và giọng | bi_an, duck −13 dB, giọng bản B, phát âm C. Tách nhịp khi đổi trạng thái. |
| Hiệu ứng | tick -36 dB, đỉnh tại lần chuyển ý hình đầu tiên. Khớp với mốc lời thật. |
| Kiểm tra | Mốc 15%, 45%, 75%, 97% và hai phía điểm chuyển. Xem build/preview và kết quả sau AAC. Kiểm khoảng cách với nhãn, đồng bộ đại lượng và từ chuyên môn. |

## Năng lượng tới đâu

Mỗi kiểu phân rã có thể phát ra những loại hạt hoặc photon với năng lượng khác nhau. Một phần bức xạ đi về hướng khác, một phần bị vật liệu xung quanh giữ lại. Ngay cả phần đi tới cơ thể cũng có thể truyền một phần năng lượng rồi tiếp tục đi. Đếm sự kiện ở nguồn vẫn chưa cho biết bao nhiêu năng lượng dừng lại trong mô.

| Hạng mục | Quyết định |
|---|---|
| Hiểu khi tắt tiếng | Phát ra và hấp thụ. Đối chiếu nguồn 1. Xem bảng nguồn script.txt. |
| Chủ thể và chuyển động | Tách đường hạt đi lệch, bị cản, xuyên qua và truyền một phần năng lượng. Chỉ giữ phần năng lượng để lại trong vật. |
| Tư liệu | Sơ đồ 2D và lớp 2.5D để kiểm soát đại lượng, thứ tự, đường đi và tỉ lệ minh họa. |
| Bảng màu | Bq hổ phách, Gy lam, Sv tím, mỗi màu đi kèm nhãn. |
| Góc máy | Cắt vào mô hình. Đi dọc ba vị trí nguồn, vật hấp thụ, đánh giá liều rồi trở lại nhãn. |
| Bố cục | Nền chuyển sắc → vật chính → đường dẫn → nhãn → phụ đề. Nhấn vào “Phát ra và hấp thụ”. |
| Phép tính | — Giữ hai vế và đơn vị đến sau lời kết quả. |
| Nhạc và giọng | kham_pha, duck −13 dB, giọng bản B, phát âm C. Giảm nhạc dưới phần giải thích. |
| Hiệu ứng | Giữ khoảng cho lời, không thêm cue. |
| Kiểm tra | Mốc 15%, 45%, 75%, 97% và hai phía điểm chuyển. Xem build/preview và kết quả sau AAC. Kiểm khoảng cách với nhãn, đồng bộ đại lượng và từ chuyên môn. |

## Liều hấp thụ

Đồng hồ thứ hai đo liều hấp thụ. Ta lấy năng lượng mà một phần vật chất hấp thụ chia cho khối lượng của phần đó. Một gray nghĩa là mỗi kilôgam hấp thụ một joule. Thử chia đều cùng một joule cho hai kilôgam vật chất xem. Mỗi kilôgam giờ nhận nửa joule, nên liều hấp thụ trung bình cũng chỉ còn nửa gray.

| Hạng mục | Quyết định |
|---|---|
| Hiểu khi tắt tiếng | Cùng 1 J chia cho hai khối lượng. Đối chiếu nguồn 1, 2. Xem bảng nguồn script.txt. |
| Chủ thể và chuyển động | Dùng ví dụ độc lập. 1 J trên 1 kg cho 1 Gy, giữ nguyên 1 J và gấp đôi khối lượng. Chỉ ghi J, đọc jun. |
| Tư liệu | Sơ đồ 2D và lớp 2.5D để kiểm soát đại lượng, thứ tự, đường đi và tỉ lệ minh họa. |
| Bảng màu | Bq hổ phách, Gy lam, Sv tím, mỗi màu đi kèm nhãn. |
| Góc máy | Chính diện, giữ điểm neo. Đi dọc ba vị trí nguồn, vật hấp thụ, đánh giá liều rồi trở lại nhãn. |
| Bố cục | Nền chuyển sắc → vật chính → đường dẫn → nhãn → phụ đề. Nhấn vào “Cùng 1 J chia cho hai khối lượng”. |
| Phép tính | 1 J / 2 kg = 0,5 Gy Giữ hai vế và đơn vị đến sau lời kết quả. |
| Nhạc và giọng | kham_pha, duck −13 dB, giọng bản B, phát âm C. Để lời dẫn rõ, không chồng hiệu ứng. |
| Hiệu ứng | Giữ khoảng cho lời, không thêm cue. |
| Kiểm tra | Mốc 15%, 45%, 75%, 97% và hai phía điểm chuyển. Xem build/preview và kết quả sau AAC. Kiểm khoảng cách với nhãn, đồng bộ đại lượng và từ chuyên môn. |

## Trọng số

Tới chiếc đồng hồ thứ ba, ta cần cân nhắc thêm loại bức xạ. Cùng liều hấp thụ, những loại bức xạ khác nhau có thể gây tác động sinh học khác nhau. Trong bảo vệ bức xạ, người ta tính đến loại bức xạ khi xác định liều tương đương. Khi tính liều hiệu dụng, người ta còn xét độ nhạy của từng mô. Các đại lượng ấy dùng đơn vị sievert.

| Hạng mục | Quyết định |
|---|---|
| Hiểu khi tắt tiếng | Hai đại lượng dùng Sv. Đối chiếu nguồn 1, 2. Xem bảng nguồn script.txt. |
| Chủ thể và chuyển động | Từ liều hấp thụ thêm trọng số bức xạ cho liều tương đương. Thêm trọng số mô cho liều hiệu dụng. Không minh họa một hệ số cố định. |
| Tư liệu | Sơ đồ 2D và lớp 2.5D để kiểm soát đại lượng, thứ tự, đường đi và tỉ lệ minh họa. |
| Bảng màu | Bq hổ phách, Gy lam, Sv tím, mỗi màu đi kèm nhãn. |
| Góc máy | Cận kết quả. Đi dọc ba vị trí nguồn, vật hấp thụ, đánh giá liều rồi trở lại nhãn. |
| Bố cục | Nền chuyển sắc → vật chính → đường dẫn → nhãn → phụ đề. Nhấn vào “Hai đại lượng dùng Sv”. |
| Phép tính | — Giữ hai vế và đơn vị đến sau lời kết quả. |
| Nhạc và giọng | kham_pha, duck −13 dB, giọng bản B, phát âm C. Một nhịp xác nhận kết quả. |
| Hiệu ứng | glass_ping -40 dB, đỉnh tại lần chuyển ý hình đầu tiên. Khớp với mốc lời thật. |
| Kiểm tra | Mốc 15%, 45%, 75%, 97% và hai phía điểm chuyển. Xem build/preview và kết quả sau AAC. Kiểm khoảng cách với nhãn, đồng bộ đại lượng và từ chuyên môn. |

## Trở về nhãn

Quay lại nhãn ban đầu, một nghìn becquerel chỉ trả lời câu hỏi nguồn đang biến đổi nhanh chừng nào. Muốn đi tiếp cần biết đồng vị, đường phơi nhiễm, khoảng cách, thời gian và nhiều điều kiện khác. Lần tới thấy hai bản tin đưa hai con số bức xạ rất khác nhau, hãy xem tên chiếc đồng hồ mà mỗi bản tin đang đọc trước khi so độ lớn.

| Hạng mục | Quyết định |
|---|---|
| Hiểu khi tắt tiếng | Bq không đủ để suy ra Sv. Đối chiếu nguồn 1. Xem bảng nguồn script.txt. |
| Chủ thể và chuyển động | Đặt nhãn Bq trở lại phía nguồn. Từng dữ kiện còn thiếu hiện theo nhịp đọc. Để dấu hỏi ở phía cơ thể. |
| Tư liệu | Sơ đồ 2D và lớp 2.5D để kiểm soát đại lượng, thứ tự, đường đi và tỉ lệ minh họa. |
| Bảng màu | Bq hổ phách, Gy lam, Sv tím, mỗi màu đi kèm nhãn. |
| Góc máy | Trở lại bố cục mở đầu. Đi dọc ba vị trí nguồn, vật hấp thụ, đánh giá liều rồi trở lại nhãn. |
| Bố cục | Nền chuyển sắc → vật chính → đường dẫn → nhãn → phụ đề. Nhấn vào “Bq không đủ để suy ra Sv”. |
| Phép tính | — Giữ hai vế và đơn vị đến sau lời kết quả. |
| Nhạc và giọng | nhe_nhang, duck −13 dB, giọng bản B, phát âm C. Hạ nền sau câu chốt. |
| Hiệu ứng | Giữ khoảng cho lời, không thêm cue. |
| Kiểm tra | Mốc 15%, 45%, 75%, 97% và hai phía điểm chuyển. Xem build/preview và kết quả sau AAC. Kiểm khoảng cách với nhãn, đồng bộ đại lượng và từ chuyên môn. |
