# 069 • Động cơ điện vượt qua nửa vòng khó nhất ra sao?
Bố cục dọc. Tiêu đề cảnh trên, thí nghiệm mô phỏng và phép đo ở giữa, kết luận hoặc công thức dưới, giữ vùng phụ đề. Hình tự dựng bằng code, số liệu minh họa theo kịch bản. Mốc lấy theo WAV thật.
Hình dự kiến trong bản lời: Mô hình động cơ một chiều với khung một vòng và cổ góp hai nửa. Dừng trước và sau vị trí mômen bằng không. So khi nối cố định và khi đảo dòng.

## 01 • Quay rồi dừng
Một đoạn dây có dòng điện đặt trong từ trường có thể bị đẩy sang bên. Gấp dây thành một cái khung, ta còn có thể khiến nó quay. Nhưng hãy thử lắp một động cơ đơn giản tới đúng bước ấy rồi bật điện. Khung quay được một đoạn, lắc lư vài cái và dừng. Vì sao nó chẳng chịu quay mãi như cánh quạt trên bàn?
Lớp hình  push1 (0.00s) Dây bị đẩy sang bên → stall (7.59s) Quay rồi dừng

## 02 • Nhìn dọc trục
Hãy nhìn từ phía đầu trục. Hai cạnh đối diện của khung nằm trong từ trường giữa hai cực nam châm. Dòng điện chạy dọc cạnh bên trái theo một chiều rồi trở về ở cạnh bên phải theo chiều ngược lại. Vì vậy hai cạnh chịu hai lực ngược hướng nhau, một bên bị đẩy lên, bên còn lại bị đẩy xuống.
Lớp hình  axial (0.00s) Nhìn dọc trục → forces (12.41s) Hai lực ngược hướng

## 03 • Như xoay vô lăng
Hai lực tác dụng ở hai chỗ khác nhau, giống như hai tay bạn đang xoay vô lăng. Khung bắt đầu quay. Nhưng khi xoay đi, khoảng cách vuông góc từ trục đến đường tác dụng của mỗi lực cũng thay đổi.
Lớp hình  wheel (0.00s) Như xoay vô lăng → lever (4.61s) Cánh tay đòn

## 04 • Vị trí chết
Có một vị trí mà cả hai đường lực đi qua trục. Lúc ấy tác dụng làm quay bằng không. Nhìn từ đầu trục, bạn có thể tự kiểm tra bằng cách kéo dài hai mũi tên lực cho tới khi chúng chạm tâm quay.
Lớp hình  dead (0.00s) Vị trí chết → extend (5.81s) Kéo dài đường lực

## 05 • Vượt qua rồi bị kéo về
Nhờ quán tính, khung đang có tốc độ có thể vượt qua vị trí đó. Rắc rối xuất hiện ngay sau khi vượt qua. Nếu dòng điện trong khung vẫn giữ chiều cũ, hai lực giờ lại có xu hướng kéo khung quay trở về. Ta cần một cách đổi chiều dòng đúng lúc mà người đứng ngoài chẳng phải liên tục đảo hai cực pin.
Lớp hình  overshoot (0.00s) Vượt qua rồi bị kéo về

## 06 • Cổ góp
Nhìn xuống trục, có một vòng kim loại bị chia thành hai nửa cách điện với nhau. Mỗi nửa nối với một đầu dây và cùng quay theo khung. Hai chổi tiếp xúc với nguồn thì đứng yên. Sau mỗi nửa vòng, hai nửa kim loại đổi chổi tiếp xúc, thế là dòng trong khung đảo chiều, còn chiều quay mong muốn được duy trì.
Lớp hình  commutator (0.00s) Cổ góp → flip (12.15s) Đảo dòng sau nửa vòng

## 07 • Nhiều cuộn lệch góc
Nếu khung đơn đứng yên ngay đúng điểm khó khởi động thì sao? Nhiều động cơ thực tế dùng nhiều cuộn đặt lệch góc để khi cuộn này ít tạo mômen, cuộn khác vẫn có thể góp sức. Bộ phận nhỏ trên trục tên là cổ góp đã biến nguồn điện một chiều bên ngoài thành những lần đổi chiều vừa đúng nhịp ở bên trong.
Lớp hình  deadq (0.00s) Đứng yên ở điểm chết? → twocoil (3.57s) Nhiều cuộn lệch góc → end (11.91s) Cổ góp

Ghi chú số liệu: Vị trí mômen bằng không: Mặt khung vuông góc đường sức. 
Nhạc bí ẩn ở câu hỏi mở, khám phá ở giải thích, nhẹ nhàng ở kết. Âm điểm nhỏ khi đổi lớp hình. Quyền tư liệu: assets/CREDIT.txt.
