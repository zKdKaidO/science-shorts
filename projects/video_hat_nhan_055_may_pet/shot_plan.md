# Máy PET ghép hai chớp sáng thành ảnh bằng cách nào?

Bản lời đã duyệt. Một cặp đầu dò → một đường. Mỗi photon xấp xỉ 511 keV khi hủy cặp gần như đứng yên. Đối chiếu đo thời gian bay và tích lũy nhiều hướng, dùng dữ liệu mô phỏng.

Đường đáp ứng không cho một điểm duy nhất. Vị trí hủy cặp khác điểm phát positron. Không chẩn đoán qua vùng sáng. Ảnh PET của NIH 301 × 227 quá nhỏ để làm rõ đầu dò. Dùng sơ đồ vòng và tín hiệu giả lập.

Cỡ dọc 1080 × 1920. Vùng tiêu đề và nhãn y = 246–395, vật thể ở 430–1030, phép tính ở 1080–1220, phụ đề quanh 1356. Không in số bài. Thời gian thực, mốc đổi trạng thái và SHA-256 từng WAV ghi tại build/timeline.json sau căn.

## Hai đèn lóe sáng

Trên vòng tròn này, hai đèn chớp gần như cùng lúc. Nếu mình nhờ bạn đánh dấu nơi vừa phát ra tín hiệu, có lẽ bạn sẽ chấm vào chính giữa hai đèn. Nhưng thử nhìn xem. Mình dời điểm phát sang bên trái, vẫn đúng hai đèn ấy sáng lên. Vậy bằng cách nào máy chụp có thể dựng được cả một bức ảnh?

| Hạng mục | Quyết định |
|---|---|
| Hiểu khi tắt tiếng | Có phải ở chính giữa? Đối chiếu nguồn 1. Xem bảng nguồn script.txt. |
| Chủ thể và chuyển động | Hiện hai đầu dò đối diện. Dịch điểm hủy cặp dọc cùng dây cung. Vẫn đúng cặp đèn đó, độ lệch thời gian có thể đổi. |
| Tư liệu | Sơ đồ 2D và lớp 2.5D để kiểm soát đại lượng, thứ tự, đường đi và tỉ lệ minh họa. |
| Bảng màu | Đầu dò lam, photon vàng, chất đánh dấu xanh ngọc. |
| Góc máy | Toàn cảnh mở câu hỏi. Mặt cắt ngang vòng máy, cận mô rồi về bản đồ. |
| Bố cục | Nền chuyển sắc → vật chính → đường dẫn → nhãn → phụ đề. Nhấn vào “Có phải ở chính giữa?”. |
| Phép tính | — Giữ hai vế và đơn vị đến sau lời kết quả. |
| Nhạc và giọng | bi_an, duck −13 dB, giọng bản B, phát âm C. Nhấn nhẹ khi đặt câu hỏi. |
| Hiệu ứng | pop -37 dB, đỉnh tại lần chuyển ý hình đầu tiên. Khớp với mốc lời thật. |
| Kiểm tra | Mốc 15%, 45%, 75%, 97% và hai phía điểm chuyển. Xem build/preview và kết quả sau AAC. Kiểm khoảng cách với nhãn, đồng bộ đại lượng và từ chuyên môn. |

## Chất đánh dấu

Đây là mô hình máy PET. Trước khi chụp, người ta đưa một lượng nhỏ chất đánh dấu vào cơ thể theo chỉ định chuyên môn. Chất này mang một đồng vị phóng xạ có thể phát ra hạt gọi là positron. Tùy chất được chọn, nó tập trung nhiều hay ít ở từng mô, giúp ta theo dõi một quá trình đang diễn ra trong cơ thể.

| Hạng mục | Quyết định |
|---|---|
| Hiểu khi tắt tiếng | Hoạt động của mô. Đối chiếu nguồn 1, 3. Xem bảng nguồn script.txt. |
| Chủ thể và chuyển động | Cắt lớp vòng PET, phóng to chất đánh dấu trong hai vùng mô giả lập. Dùng mật độ chấm và chú giải, không dùng dữ liệu bệnh nhân. |
| Tư liệu | Sơ đồ 2D và lớp 2.5D để kiểm soát đại lượng, thứ tự, đường đi và tỉ lệ minh họa. |
| Bảng màu | Đầu dò lam, photon vàng, chất đánh dấu xanh ngọc. |
| Góc máy | Cận chi tiết đối chiếu. Mặt cắt ngang vòng máy, cận mô rồi về bản đồ. |
| Bố cục | Nền chuyển sắc → vật chính → đường dẫn → nhãn → phụ đề. Nhấn vào “Hoạt động của mô”. |
| Phép tính | — Giữ hai vế và đơn vị đến sau lời kết quả. |
| Nhạc và giọng | bi_an, duck −13 dB, giọng bản B, phát âm C. Tách nhịp khi đổi trạng thái. |
| Hiệu ứng | Giữ khoảng cho lời, không thêm cue. |
| Kiểm tra | Mốc 15%, 45%, 75%, 97% và hai phía điểm chuyển. Xem build/preview và kết quả sau AAC. Kiểm khoảng cách với nhãn, đồng bộ đại lượng và từ chuyên môn. |

## Hủy cặp

Trong kiểu phân rã ta đang xét, positron được phát ra và đi một quãng ngắn trong mô. Positron có cùng khối lượng với electron nhưng điện tích trái dấu. Khi đã chậm lại và gặp một electron, hai hạt có thể hủy cặp, thường tạo thành hai photon năng lượng cao bay theo hai hướng gần như ngược nhau.

| Hạng mục | Quyết định |
|---|---|
| Hiểu khi tắt tiếng | Hai hướng gần đối nhau. Đối chiếu nguồn 1. Xem bảng nguồn script.txt. |
| Chủ thể và chuyển động | Đoạn ngắn từ phát positron đến lúc hủy cặp với electron. Hai photon đi gần ngược chiều từ điểm thứ hai. Ghi mô hình gần đứng yên. |
| Tư liệu | Sơ đồ 2D và lớp 2.5D để kiểm soát đại lượng, thứ tự, đường đi và tỉ lệ minh họa. |
| Bảng màu | Đầu dò lam, photon vàng, chất đánh dấu xanh ngọc. |
| Góc máy | Cắt vào mô hình. Mặt cắt ngang vòng máy, cận mô rồi về bản đồ. |
| Bố cục | Nền chuyển sắc → vật chính → đường dẫn → nhãn → phụ đề. Nhấn vào “Hai hướng gần đối nhau”. |
| Phép tính | E mỗi photon ≈ 511 keV Giữ hai vế và đơn vị đến sau lời kết quả. |
| Nhạc và giọng | kham_pha, duck −13 dB, giọng bản B, phát âm C. Giảm nhạc dưới phần giải thích. |
| Hiệu ứng | tick -36 dB, đỉnh tại lần chuyển ý hình đầu tiên. Khớp với mốc lời thật. |
| Kiểm tra | Mốc 15%, 45%, 75%, 97% và hai phía điểm chuyển. Xem build/preview và kết quả sau AAC. Kiểm khoảng cách với nhãn, đồng bộ đại lượng và từ chuyên môn. |

## Nhận cặp

Thử che đi một nửa vòng máy. Một đầu dò ghi nhận tín hiệu, nhưng photon có thể đã đến từ nhiều hướng. Mở nửa vòng còn lại ra, ta thấy đầu dò phía đối diện cũng vừa sáng. Máy kiểm tra xem hai tín hiệu có đến đủ gần nhau về thời gian và có năng lượng phù hợp hay không.

| Hạng mục | Quyết định |
|---|---|
| Hiểu khi tắt tiếng | Cùng cửa sổ thời gian. Đối chiếu nguồn 1, 2. Xem bảng nguồn script.txt. |
| Chủ thể và chuyển động | Che nửa vòng, đưa nhiều đường ứng viên vào một đầu dò. Mở che, so năng lượng và hai mốc trên trục thời gian. |
| Tư liệu | Sơ đồ 2D và lớp 2.5D để kiểm soát đại lượng, thứ tự, đường đi và tỉ lệ minh họa. |
| Bảng màu | Đầu dò lam, photon vàng, chất đánh dấu xanh ngọc. |
| Góc máy | Chính diện, giữ điểm neo. Mặt cắt ngang vòng máy, cận mô rồi về bản đồ. |
| Bố cục | Nền chuyển sắc → vật chính → đường dẫn → nhãn → phụ đề. Nhấn vào “Cùng cửa sổ thời gian”. |
| Phép tính | — Giữ hai vế và đơn vị đến sau lời kết quả. |
| Nhạc và giọng | kham_pha, duck −13 dB, giọng bản B, phát âm C. Để lời dẫn rõ, không chồng hiệu ứng. |
| Hiệu ứng | Giữ khoảng cho lời, không thêm cue. |
| Kiểm tra | Mốc 15%, 45%, 75%, 97% và hai phía điểm chuyển. Xem build/preview và kết quả sau AAC. Kiểm khoảng cách với nhãn, đồng bộ đại lượng và từ chuyên môn. |

## Từ đường đến vùng

Nối hai điểm vừa sáng bằng một đường thẳng. Vị trí hủy cặp nhiều khả năng nằm đâu đó gần đường ấy. Chỉ biết hai đèn nào sáng thì chưa thể chốt một điểm. Một số máy còn so xem bên nào nhận trước để thu hẹp vùng tìm kiếm. Giờ cho chạy tiếp hàng nghìn sự kiện. Vùng có nhiều đường đi qua theo những góc khác nhau bắt đầu gợi ra nơi có nhiều chất đánh dấu. Thuật toán còn phải xử lí cả tín hiệu tán xạ và những cặp ghép nhầm.

| Hạng mục | Quyết định |
|---|---|
| Hiểu khi tắt tiếng | Nhiều góc cùng góp thông tin. Đối chiếu nguồn 1, 2. Xem bảng nguồn script.txt. |
| Chủ thể và chuyển động | Nối hai đầu dò. Trường hợp có thời gian bay chỉ thu hẹp dải. Tích lũy nhiều cặp rồi tái tạo ảnh minh họa, tách nhiễu. |
| Tư liệu | Sơ đồ 2D và lớp 2.5D để kiểm soát đại lượng, thứ tự, đường đi và tỉ lệ minh họa. |
| Bảng màu | Đầu dò lam, photon vàng, chất đánh dấu xanh ngọc. |
| Góc máy | Cận kết quả. Mặt cắt ngang vòng máy, cận mô rồi về bản đồ. |
| Bố cục | Nền chuyển sắc → vật chính → đường dẫn → nhãn → phụ đề. Nhấn vào “Nhiều góc cùng góp thông tin”. |
| Phép tính | — Giữ hai vế và đơn vị đến sau lời kết quả. |
| Nhạc và giọng | kham_pha, duck −13 dB, giọng bản B, phát âm C. Một nhịp xác nhận kết quả. |
| Hiệu ứng | glass_ping -40 dB, đỉnh tại lần chuyển ý hình đầu tiên. Khớp với mốc lời thật. |
| Kiểm tra | Mốc 15%, 45%, 75%, 97% và hai phía điểm chuyển. Xem build/preview và kết quả sau AAC. Kiểm khoảng cách với nhãn, đồng bộ đại lượng và từ chuyên môn. |

## Đọc ảnh

Bức ảnh cuối cùng cho biết chất đánh dấu tập trung ở đâu. Mô hoạt động bình thường cũng có thể sáng lên, nên bác sĩ cần thêm bối cảnh để đọc ảnh. Quay lại hai đèn ban đầu. Một cặp cho ta một đường. Rất nhiều cặp ở đủ góc mới giúp ta dựng hình.

| Hạng mục | Quyết định |
|---|---|
| Hiểu khi tắt tiếng | Phân bố chất đánh dấu. Đối chiếu nguồn 3. Xem bảng nguồn script.txt. |
| Chủ thể và chuyển động | So vòng máy với lát cắt giả lập. Nhấn một vùng sáng và chú thích nhiều khả năng. Trở lại câu đố hai đèn. |
| Tư liệu | Sơ đồ 2D và lớp 2.5D để kiểm soát đại lượng, thứ tự, đường đi và tỉ lệ minh họa. |
| Bảng màu | Đầu dò lam, photon vàng, chất đánh dấu xanh ngọc. |
| Góc máy | Trở lại bố cục mở đầu. Mặt cắt ngang vòng máy, cận mô rồi về bản đồ. |
| Bố cục | Nền chuyển sắc → vật chính → đường dẫn → nhãn → phụ đề. Nhấn vào “Phân bố chất đánh dấu”. |
| Phép tính | — Giữ hai vế và đơn vị đến sau lời kết quả. |
| Nhạc và giọng | nhe_nhang, duck −13 dB, giọng bản B, phát âm C. Hạ nền sau câu chốt. |
| Hiệu ứng | Giữ khoảng cho lời, không thêm cue. |
| Kiểm tra | Mốc 15%, 45%, 75%, 97% và hai phía điểm chuyển. Xem build/preview và kết quả sau AAC. Kiểm khoảng cách với nhãn, đồng bộ đại lượng và từ chuyên môn. |
