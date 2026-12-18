# 011 • Quả bóng co trong ngăn lạnh có bị mất khí?
Bố cục dọc. Tiêu đề cảnh trên, thí nghiệm mô phỏng và phép đo ở giữa, kết luận hoặc công thức dưới, giữ vùng phụ đề. Hổ phách là nóng, lam là lạnh. Hình tự dựng bằng code, số liệu minh họa theo kịch bản. Mốc lấy theo WAV thật.
Hình dự kiến trong bản lời: Minh họa xilanh nằm ngang với piston chuyển động nhẹ, bể nước đổi nhiệt độ. Đồ thị V theo °C rồi K.

## 01 • Quả bóng nhăn lại
Một quả bóng được buộc chặt trông căng tròn lúc ở trong phòng. Đem nó vào chỗ lạnh, bề mặt bỗng nhăn lại như vừa bị xì hơi. Điều lạ là khi đặt lại trên bàn một lúc, nó tự căng lên dù chẳng ai bơm thêm chút khí nào. Có cách nào dự đoán nó co bao nhiêu không?
Lớp hình  balloon_room (0.00s) Quả bóng trong phòng → balloon_cold (3.43s) Vào chỗ lạnh → balloon_back (7.75s) Tự căng trở lại

## 02 • Xilanh nằm ngang
Vỏ bóng cao su lúc căng, lúc chùng, nên áp suất bên trong cũng có thể thay đổi. Muốn nhìn rõ riêng tác dụng của nhiệt độ, mình chuyển sang một dụng cụ dễ kiểm soát hơn. Đây là một xilanh kín đặt ngang, với piston rất nhẹ có thể trượt gần như không ma sát. Mặt ngoài piston chịu áp suất khí quyển.
Lớp hình  balloon_skin (0.00s) Vỏ cao su thay đổi → hcyl (10.37s) Xilanh đặt ngang

## 03 • Đợi piston đứng yên
Đặt phần chứa khí vào một bể nước và chờ nhiệt độ cân bằng. Ta ghi lại vị trí piston. Khi nước ấm dần, piston dịch ra ngoài. Đừng đọc vội ngay lúc nó đang chạy. Ở mỗi mức nhiệt độ, mình đều đợi piston đứng yên để áp suất khí bên trong gần bằng áp suất ngoài như lần đầu.
Lớp hình  bath (0.00s) Bể nước ổn nhiệt → bath_warm (5.35s) Piston dịch ra → bath_wait (10.39s) Đợi piston đứng yên

## 04 • Câu hỏi bẫy
Giờ là câu hỏi dễ mắc bẫy nhất. Từ hai mươi độ C lên bốn mươi độ C, số chỉ nhiệt kế tăng gấp đôi. Thể tích khí có tăng gấp đôi không? Nhìn vạch chia trên ống, nó chỉ tăng chưa đến một phần mười.
Lớp hình  trap (0.00s) 20 °C → 40 °C → trap_small (8.91s) Chưa tới một phần mười

## 05 • Mốc của thang đo
Bí quyết nằm ở chỗ ta chọn điểm bắt đầu để đếm nhiệt độ. Thử nghĩ xem, chỉ cần đổi cách đặt mốc trên nhiệt kế, ta đã có thể làm tỉ số của hai số đo thay đổi dù chiếc xilanh vẫn vậy.
Lớp hình  zero (0.00s) Mốc của thang đo

## 06 • Đổi sang kelvin
Hai mươi độ C tương ứng khoảng hai trăm chín mươi ba kelvin. Bốn mươi độ C là khoảng ba trăm mười ba kelvin. Với lượng khí cố định ở áp suất không đổi, thể tích tỉ lệ với nhiệt độ tuyệt đối. Thử lấy ba trăm mười ba chia cho hai trăm chín mươi ba, kết quả chỉ nhỉnh hơn một khoảng bảy phần trăm.
Lớp hình  kelvin (0.00s) Đổi sang kelvin → ratio (7.33s) Thể tích theo T

## 07 • Định luật Charles
Đó là định luật Charles. Nếu vẽ thể tích theo nhiệt độ Celsius, đường thẳng sẽ cắt trục đứng ở phía trên số không. Đổi sang kelvin, đường kéo dài mới hướng về gốc tọa độ.
Lớp hình  charles_c (0.00s) Thể tích theo °C → charles_k (7.53s) Thể tích theo K

## 08 • Quay lại quả bóng
Còn quả bóng ban đầu? Vỏ của nó khiến việc tính chính xác phức tạp hơn, nhưng chỉ riêng việc hạ nhiệt độ đã đủ khiến khí chiếm ít chỗ hơn, ngay cả khi vẫn giữ nguyên từng phân tử bên trong.
Lớp hình  balloon_end (0.00s) Quay lại quả bóng

Ghi chú số liệu: 20 °C ≈ 293 K, 40 °C ≈ 313 K, 313/293 ≈ 1,07. Quả bóng thật có vỏ đàn hồi nên áp suất bên trong có thể thay đổi.
Nhạc bí ẩn ở câu hỏi mở, khám phá ở giải thích, nhẹ nhàng ở kết. Âm điểm nhỏ khi đổi lớp hình. Quyền tư liệu: assets/CREDIT.txt.
