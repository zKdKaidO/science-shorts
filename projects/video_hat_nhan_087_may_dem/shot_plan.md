# Lùi xa gấp đôi, số đếm bức xạ có giảm đúng 4 lần?

Bản lời đã duyệt. Số xung mỗi phút. Tách nền 420 − 20 = 400. Bán kính ×2 làm diện tích mặt cầu ×4. Tín hiệu nguồn 400 ÷ 4 = 100. Cộng lại nền 100 + 20 = 120.

Không áp dụng cho nguồn rộng hoặc môi trường tán xạ mạnh. Không tính khoảng cách an toàn bằng mô phỏng này. 

Cỡ dọc 1080 × 1920. Vùng tiêu đề và nhãn y = 246–395, vật thể ở 430–1030, phép tính ở 1080–1220, phụ đề quanh 1356. Không in số bài. Thời gian thực, mốc đổi trạng thái và SHA-256 từng WAV ghi tại build/timeline.json sau căn.

## Hai dự đoán

Trên màn hình là một nguồn phát bức xạ giả lập và một máy đếm nhỏ. Ở vị trí đầu tiên, máy ghi trung bình bốn trăm hai mươi xung trong một phút. Mình kéo đầu dò ra xa gấp đôi. Có bạn đoán còn hai trăm mười xung. Có bạn chia bốn, ra một trăm lẻ năm. Điều thú vị là cả hai đều chưa trúng.

| Hạng mục | Quyết định |
|---|---|
| Hiểu khi tắt tiếng | 210 hay 105 xung mỗi phút? Đối chiếu nguồn 1. Xem bảng nguồn script.txt. |
| Chủ thể và chuyển động | Đặt nguồn điểm và máy đếm ảo. Mốc r hiển thị 420, kéo tới 2r. So hai thẻ đoán, dấu hỏi ở kết quả. |
| Tư liệu | Sơ đồ 2D và lớp 2.5D để kiểm soát đại lượng, thứ tự, đường đi và tỉ lệ minh họa. |
| Bảng màu | Nền xám, tín hiệu xanh ngọc, mức trung bình vàng. |
| Góc máy | Toàn cảnh mở câu hỏi. Toàn tuyến đo, nghiêng nhìn hai mặt cầu, trở lại mặt máy. |
| Bố cục | Nền chuyển sắc → vật chính → đường dẫn → nhãn → phụ đề. Nhấn vào “210 hay 105 xung mỗi phút?”. |
| Phép tính | 420 ÷ 4 = 105 (dự đoán) Giữ hai vế và đơn vị đến sau lời kết quả. |
| Nhạc và giọng | kham_pha, duck −13 dB, giọng bản B, phát âm C. Nhấn nhẹ khi đặt câu hỏi. |
| Hiệu ứng | pop -37 dB, đỉnh tại lần chuyển ý hình đầu tiên. Khớp với mốc lời thật. |
| Kiểm tra | Mốc 15%, 45%, 75%, 97% và hai phía điểm chuyển. Xem build/preview và kết quả sau AAC. Kiểm khoảng cách với nhãn, đồng bộ đại lượng và từ chuyên môn. |

## Tách nền

Trước tiên, ta bỏ nguồn ra khỏi mô phỏng. Chiếc máy vẫn ghi trung bình hai mươi xung mỗi phút. Trong những phép đo thật, tín hiệu nền có thể đến từ bức xạ tự nhiên và những đóng góp khác của hệ đo. Ta lấy bốn trăm hai mươi trừ hai mươi, còn bốn trăm xung mỗi phút do riêng nguồn này.

| Hạng mục | Quyết định |
|---|---|
| Hiểu khi tắt tiếng | Chỉ còn tín hiệu nguồn. Đối chiếu nguồn 1. Xem bảng nguồn script.txt. |
| Chủ thể và chuyển động | Ẩn nguồn, giữ dải nền xám cao 20. Khôi phục, tách dải xám khỏi cột 420 để lộ cột 400. Mọi số đều tính theo phút. |
| Tư liệu | Sơ đồ 2D và lớp 2.5D để kiểm soát đại lượng, thứ tự, đường đi và tỉ lệ minh họa. |
| Bảng màu | Nền xám, tín hiệu xanh ngọc, mức trung bình vàng. |
| Góc máy | Cận chi tiết đối chiếu. Toàn tuyến đo, nghiêng nhìn hai mặt cầu, trở lại mặt máy. |
| Bố cục | Nền chuyển sắc → vật chính → đường dẫn → nhãn → phụ đề. Nhấn vào “Chỉ còn tín hiệu nguồn”. |
| Phép tính | 420 − 20 = 400 Giữ hai vế và đơn vị đến sau lời kết quả. |
| Nhạc và giọng | kham_pha, duck −13 dB, giọng bản B, phát âm C. Tách nhịp khi đổi trạng thái. |
| Hiệu ứng | Giữ khoảng cho lời, không thêm cue. |
| Kiểm tra | Mốc 15%, 45%, 75%, 97% và hai phía điểm chuyển. Xem build/preview và kết quả sau AAC. Kiểm khoảng cách với nhãn, đồng bộ đại lượng và từ chuyên môn. |

## Hai mặt cầu

Giờ hãy tưởng tượng nguồn này rất nhỏ, phát photon đều theo mọi hướng và môi trường gần như không hấp thụ chúng. Mình vẽ một mặt cầu bao quanh nguồn. Các photon tỏa ra khắp mặt cầu. Đầu dò chỉ hứng được phần lọt vào diện tích nhỏ nó chiếm. Mình giữ nguyên ô vuông đánh dấu diện tích đầu dò trên cả hai mặt cầu để bạn có thể so ngay bằng mắt.

| Hạng mục | Quyết định |
|---|---|
| Hiểu khi tắt tiếng | Đầu dò giữ nguyên diện tích. Đối chiếu nguồn 1. Xem bảng nguồn script.txt. |
| Chủ thể và chuyển động | Nguồn đẳng hướng, môi trường trong. Dùng cùng một ô vuông đặt vuông góc với phương tới, tăng bán kính mặt cầu. |
| Tư liệu | Sơ đồ 2D và lớp 2.5D để kiểm soát đại lượng, thứ tự, đường đi và tỉ lệ minh họa. |
| Bảng màu | Nền xám, tín hiệu xanh ngọc, mức trung bình vàng. |
| Góc máy | Cắt vào mô hình. Toàn tuyến đo, nghiêng nhìn hai mặt cầu, trở lại mặt máy. |
| Bố cục | Nền chuyển sắc → vật chính → đường dẫn → nhãn → phụ đề. Nhấn vào “Đầu dò giữ nguyên diện tích”. |
| Phép tính | S = 4πr² Giữ hai vế và đơn vị đến sau lời kết quả. |
| Nhạc và giọng | kham_pha, duck −13 dB, giọng bản B, phát âm C. Giảm nhạc dưới phần giải thích. |
| Hiệu ứng | tick -36 dB, đỉnh tại lần chuyển ý hình đầu tiên. Khớp với mốc lời thật. |
| Kiểm tra | Mốc 15%, 45%, 75%, 97% và hai phía điểm chuyển. Xem build/preview và kết quả sau AAC. Kiểm khoảng cách với nhãn, đồng bộ đại lượng và từ chuyên môn. |

## Chia bốn

Khi bán kính tăng gấp đôi, diện tích mặt cầu tăng gấp bốn. Cùng số photon giờ trải ra diện tích lớn gấp bốn, nên một đầu dò nhỏ đặt vuông góc với hướng tới sẽ nhận trung bình khoảng một phần tư tín hiệu ban đầu. Bốn trăm chia bốn còn một trăm. Vậy màn hình sẽ hiện một trăm ư? Nhớ cột màu xám lúc đầu nhé.

| Hạng mục | Quyết định |
|---|---|
| Hiểu khi tắt tiếng | Chỉ chia phần do nguồn. Đối chiếu nguồn 1. Xem bảng nguồn script.txt. |
| Chủ thể và chuyển động | Tăng bán kính gấp đôi, chia bề mặt thành bốn phần diện tích tương ứng. Thu cột màu về một phần tư, giữ dải xám riêng. |
| Tư liệu | Sơ đồ 2D và lớp 2.5D để kiểm soát đại lượng, thứ tự, đường đi và tỉ lệ minh họa. |
| Bảng màu | Nền xám, tín hiệu xanh ngọc, mức trung bình vàng. |
| Góc máy | Chính diện, giữ điểm neo. Toàn tuyến đo, nghiêng nhìn hai mặt cầu, trở lại mặt máy. |
| Bố cục | Nền chuyển sắc → vật chính → đường dẫn → nhãn → phụ đề. Nhấn vào “Chỉ chia phần do nguồn”. |
| Phép tính | 400 ÷ 2² = 100 Giữ hai vế và đơn vị đến sau lời kết quả. |
| Nhạc và giọng | kham_pha, duck −13 dB, giọng bản B, phát âm C. Để lời dẫn rõ, không chồng hiệu ứng. |
| Hiệu ứng | Giữ khoảng cho lời, không thêm cue. |
| Kiểm tra | Mốc 15%, 45%, 75%, 97% và hai phía điểm chuyển. Xem build/preview và kết quả sau AAC. Kiểm khoảng cách với nhãn, đồng bộ đại lượng và từ chuyên môn. |

## Thêm lại nền

Cộng hai mươi xung nền vào một trăm, ta dự kiến khoảng một trăm hai mươi xung mỗi phút. Chạy đồng hồ vài lượt, số đếm thực tế lên xuống quanh mức ấy do tính ngẫu nhiên. Nếu nguồn rộng, có tường làm tán xạ hoặc môi trường hấp thụ đáng kể, quy luật đơn giản của mặt cầu còn cần điều chỉnh.

| Hạng mục | Quyết định |
|---|---|
| Hiểu khi tắt tiếng | Trung bình 120 xung mỗi phút. Đối chiếu nguồn 1. Xem bảng nguồn script.txt. |
| Chủ thể và chuyển động | Đặt dải xám dưới cột 100. Tô mức trung bình, cho một vài phép đếm ảo dao động quanh đó và nêu điều kiện áp dụng. |
| Tư liệu | Sơ đồ 2D và lớp 2.5D để kiểm soát đại lượng, thứ tự, đường đi và tỉ lệ minh họa. |
| Bảng màu | Nền xám, tín hiệu xanh ngọc, mức trung bình vàng. |
| Góc máy | Cận kết quả. Toàn tuyến đo, nghiêng nhìn hai mặt cầu, trở lại mặt máy. |
| Bố cục | Nền chuyển sắc → vật chính → đường dẫn → nhãn → phụ đề. Nhấn vào “Trung bình 120 xung mỗi phút”. |
| Phép tính | 100 + 20 = 120 Giữ hai vế và đơn vị đến sau lời kết quả. |
| Nhạc và giọng | kham_pha, duck −13 dB, giọng bản B, phát âm C. Một nhịp xác nhận kết quả. |
| Hiệu ứng | glass_ping -40 dB, đỉnh tại lần chuyển ý hình đầu tiên. Khớp với mốc lời thật. |
| Kiểm tra | Mốc 15%, 45%, 75%, 97% và hai phía điểm chuyển. Xem build/preview và kết quả sau AAC. Kiểm khoảng cách với nhãn, đồng bộ đại lượng và từ chuyên môn. |

## Điều kiện đo

Khoảng cách là một trong ba nguyên tắc giảm chiếu xạ ngoài, bên cạnh rút ngắn thời gian và che chắn phù hợp. Đây là bài mô phỏng để đọc số liệu, không dùng nó để tự quyết định khoảng cách an toàn với vật nghi có phóng xạ. Chi tiết khiến cả hai dự đoán đầu phim trượt đáp án chính là hai mươi tiếng đếm vẫn có mặt ngay cả khi nguồn đã được đưa đi.

| Hạng mục | Quyết định |
|---|---|
| Hiểu khi tắt tiếng | Thời gian, khoảng cách, che chắn. Đối chiếu nguồn 2. Xem bảng nguồn script.txt. |
| Chủ thể và chuyển động | Ba hình nguyên tắc bảo vệ và ghi chú mô phỏng. Trở lại hai dự đoán, đánh dấu đúng 20 xung nền bị bỏ sót. |
| Tư liệu | Sơ đồ 2D và lớp 2.5D để kiểm soát đại lượng, thứ tự, đường đi và tỉ lệ minh họa. |
| Bảng màu | Nền xám, tín hiệu xanh ngọc, mức trung bình vàng. |
| Góc máy | Trở lại bố cục mở đầu. Toàn tuyến đo, nghiêng nhìn hai mặt cầu, trở lại mặt máy. |
| Bố cục | Nền chuyển sắc → vật chính → đường dẫn → nhãn → phụ đề. Nhấn vào “Thời gian, khoảng cách, che chắn”. |
| Phép tính | — Giữ hai vế và đơn vị đến sau lời kết quả. |
| Nhạc và giọng | nhe_nhang, duck −13 dB, giọng bản B, phát âm C. Hạ nền sau câu chốt. |
| Hiệu ứng | Giữ khoảng cho lời, không thêm cue. |
| Kiểm tra | Mốc 15%, 45%, 75%, 97% và hai phía điểm chuyển. Xem build/preview và kết quả sau AAC. Kiểm khoảng cách với nhãn, đồng bộ đại lượng và từ chuyên môn. |
