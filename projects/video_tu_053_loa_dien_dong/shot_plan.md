# 053 • Chiếc loa biến dòng điện thành giọng người bằng cách nào?
Bố cục dọc. Tiêu đề cảnh trên, thí nghiệm mô phỏng và phép đo ở giữa, kết luận hoặc công thức dưới, giữ vùng phụ đề. Hình tự dựng bằng code, số liệu minh họa theo kịch bản. Mốc lấy theo WAV thật.
Hình dự kiến trong bản lời: Cắt dọc loa điện động, cố định nam châm và làm nổi cuộn dây gắn màng. Đồng bộ tín hiệu, độ dịch chuyển và các vùng không khí nén giãn, ghi rõ không cùng đơn vị.

## 01 • Câu nói qua sợi dây
Câu nói bạn đang nghe vừa đi qua một sợi dây dưới dạng dòng điện. Trong dây chẳng có không khí mang tiếng nói chạy đến tai bạn. Vậy ở đúng khoảnh khắc âm thanh rời chiếc loa, bộ phận nào đã lấy tín hiệu điện và dựng lại từng tiếng trong câu?
Lớp hình  signal (0.00s) Câu nói qua sợi dây → speaker0 (8.59s) Chiếc loa

## 02 • Bên trong chiếc loa
Bóc lớp lưới bảo vệ, bạn sẽ thấy một màng nhẹ, có thể chuyển động tới lui. Gắn phía sau màng là một cuộn dây rất nhỏ. Cuộn nằm trong khe hẹp của hệ nam châm, nơi từ trường được bố trí sao cho những đoạn dây quanh vòng cùng góp lực theo hướng trục của loa.
Lớp hình  cut (0.00s) Bên trong chiếc loa → gap (8.43s) Khe nam châm

## 03 • Đẩy tới, kéo lui
Để dễ nhìn, ta bắt đầu với một tín hiệu thay đổi rất chậm trong mô phỏng. Cho dòng chạy theo chiều thứ nhất, cuộn dây bị đẩy về phía trước và kéo theo màng. Đổi chiều dòng điện, lực từ cũng đổi chiều, màng bị kéo về phía sau. Vành treo mềm giữ cho cụm chuyển động gần vị trí giữa và giúp nó trở lại khi lực mất đi.
Lớp hình  push (0.00s) Đẩy tới, kéo lui → spider (14.43s) Vành treo

## 04 • Nén và giãn
Nhìn nghiêng, lúc màng tiến ra, nó đẩy những phân tử không khí phía trước lại gần nhau hơn một chút. Khi màng lùi vào, một vùng áp suất thấp hơn hình thành. Những vùng nén và giãn lần lượt truyền đi.
Lớp hình  air (0.00s) Nén và giãn

## 05 • Phân tử đứng gần chỗ cũ
Nếu tô màu một phân tử sát loa, nó chỉ dao động quanh chỗ cũ chứ chẳng lao thẳng tới tai bạn. Bạn có thể kiểm tra ngay trên hình bằng cách đếm xem bao nhiêu vùng nén đi qua một vị trí trong một giây.
Lớp hình  molecule (0.00s) Phân tử đứng gần chỗ cũ → count (6.07s) Đếm vùng nén

## 06 • Nốt La và chữ a
Tăng tần số tín hiệu lên bốn trăm bốn mươi chu kì mỗi giây, ta có thể nghe một nốt La. Nhưng hãy thử phát âm chữ a bằng giọng người với cùng độ cao ấy. Màng loa bây giờ thực hiện một chuyển động phức tạp hơn vì trong giọng nói còn có nhiều thành phần tần số khác cùng tồn tại và biến đổi.
Lớp hình  note (0.00s) Nốt La → vowel (5.17s) Chữ a cùng độ cao

## 07 • Nặng quá, đi xa quá
Cuối cùng, nếu màng quá nặng hoặc bị yêu cầu đi xa hơn giới hạn cơ học, nó khó bám theo chính xác tín hiệu. Âm nghe có thể méo dù bản ghi vẫn sạch. Vì vậy một chiếc loa hay phải giải đồng thời hai việc trái ngược nhau. Màng phải đủ sức đẩy không khí để bạn nghe rõ, lại phải đủ nhẹ và linh hoạt để kịp đổi hướng ngay giữa hai âm tiết của câu vừa rồi.
Lớp hình  heavy (0.00s) Nặng quá, đi xa quá → balance (10.35s) Khỏe mà nhẹ

Ghi chú số liệu: Nốt La: 440 Hz. 
Nhạc bí ẩn ở câu hỏi mở, khám phá ở giải thích, nhẹ nhàng ở kết. Âm điểm nhỏ khi đổi lớp hình. Quyền tư liệu: assets/CREDIT.txt.
