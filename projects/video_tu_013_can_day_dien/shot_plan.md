# 013 • Cân điện tử đo được lực lên sợi dây lơ lửng thế nào?
Bố cục dọc. Tiêu đề cảnh trên, thí nghiệm mô phỏng và phép đo ở giữa, kết luận hoặc công thức dưới, giữ vùng phụ đề. Hình tự dựng bằng code, số liệu minh họa theo kịch bản. Mốc lấy theo WAV thật.
Hình dự kiến trong bản lời: Mô phỏng cân dòng điện, nam châm đặt trên cân, dây do giá ngoài giữ. Đổi chiều dòng rồi thay chiều dài hữu hiệu. Hiện F = BIL sin α, F = |Δm|g.

## 01 • Cân nhảy số
Một khối nam châm nằm im trên mặt cân điện tử. Phía trên có một đoạn dây đồng luồn qua khe giữa hai cực, cách đều hai bên và hoàn toàn không chạm vào cân. Mình bật dòng điện. Số chỉ trên cân tăng lên. Đảo chiều dòng, số chỉ còn thấp hơn cả ban đầu. Bằng cách nào một sợi dây treo ngoài cân lại làm được chuyện ấy?
Lớp hình  scale0 (0.00s) Nam châm trên cân → scale_on (10.11s) Bật dòng điện → scale_rev (13.79s) Đảo chiều dòng

## 02 • Nhìn từ cạnh bàn
Nhìn từ cạnh bàn sẽ rõ hơn. Sợi dây được giữ bởi một giá riêng. Phần nằm trong khe nam châm đặt vuông góc với hướng từ trường. Khi cho dòng điện chạy qua, từ trường tác dụng lên đoạn dây một lực thẳng đứng.
Lớp hình  side (0.00s) Nhìn từ cạnh bàn → side_force (8.57s) Lực thẳng đứng

## 03 • Quy tắc bàn tay trái
Trong lần bật đầu tiên, lực ấy hướng lên trên. Ta có thể kiểm tra hướng này bằng bàn tay trái, đặt sao cho đường sức đi vào lòng bàn tay và các ngón duỗi theo chiều dòng điện. Ngón cái choãi ra chỉ chiều lực.
Lớp hình  side_up (0.00s) Lực hướng lên → lefthand (2.45s) Quy tắc bàn tay trái

## 04 • Lực ngược lên nam châm
Nhưng nam châm cũng chịu một lực có độ lớn bằng như vậy, hướng xuống dưới. Sợi dây có giá đỡ riêng nên tác dụng lên giá. Còn nam châm lại ép xuống đĩa cân mạnh hơn. Chiếc cân hiển thị bằng gam, khiến ta có cảm giác khối nam châm vừa nhận thêm một chút vật chất.
Lớp hình  reaction (0.00s) Lực lên nam châm → grams (11.25s) Cân ghi gam

## 05 • Từ gam ra newton
Giả sử độ chênh là hai gam. Đổi thành hai phần nghìn kilôgam rồi nhân với gia tốc trọng trường, ta được lực xấp xỉ hai phần trăm newton. Chỉ cần đo thêm cường độ dòng điện và chiều dài phần dây nằm trong từ trường đều, ta còn tính ngược được độ lớn cảm ứng từ trong khe.
Lớp hình  convert (0.00s) Từ gam ra newton → needIL (9.41s) Đo thêm I và L

## 06 • Tính cảm ứng từ
Chẳng hạn dòng điện là hai ampere, chiều dài hữu hiệu năm centimét. Chia lực vừa tìm cho tích của hai số ấy, nhớ đổi chiều dài sang mét, kết quả xấp xỉ hai phần mười tesla. Bây giờ ta thử giảm dòng điện một nửa. Nếu bố trí vẫn giữ nguyên, độ lệch trên cân cũng phải giảm còn khoảng một gam.
Lớp hình  calcB (0.00s) Tính cảm ứng từ → half (11.21s) Giảm dòng một nửa

## 07 • Xoay dây song song
Còn đây là phép thử cuối cùng. Mình tắt nguồn rồi chỉnh giá để dây gần như song song với từ trường, sau đó bật lại. Lần này độ lệch gần biến mất dù ampe kế vẫn chỉ có dòng điện. Góc đặt dây đã tham gia vào kết quả. Vậy là chỉ một chiếc cân, với ba lần thay đổi nhỏ, có thể cho ta biết cả hướng lực, độ lớn lực và cách bố trí làm lực từ mạnh nhất.
Lớp hình  rotate (0.00s) Xoay dây song song → sinA (11.51s) Góc đặt dây → three (14.21s) Ba lần thay đổi

Ghi chú số liệu: Độ chênh trên cân: 2 g; Lực từ: 0,002 kg × 9,8 m/s² ≈ 0,02 N; Dòng điện, chiều dài: 2 A, 5 cm = 0,05 m; Cảm ứng từ: 0,0196 / (2 × 0,05) ≈ 0,2 T; Giảm dòng một nửa: Độ chênh ≈ 1 g. 
Nhạc bí ẩn ở câu hỏi mở, khám phá ở giải thích, nhẹ nhàng ở kết. Âm điểm nhỏ khi đổi lớp hình. Quyền tư liệu: assets/CREDIT.txt.
