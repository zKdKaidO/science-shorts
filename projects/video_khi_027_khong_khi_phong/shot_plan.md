# 027 • Một căn phòng trống chứa bao nhiêu kilôgam không khí?
Bố cục dọc. Tiêu đề cảnh trên, thí nghiệm mô phỏng và phép đo ở giữa, kết luận hoặc công thức dưới, giữ vùng phụ đề. Hổ phách là nóng, lam là lạnh. Hình tự dựng bằng code, số liệu minh họa theo kịch bản. Mốc lấy theo WAV thật.
Hình dự kiến trong bản lời: Phòng 4 × 5 × 3 m, tô lớp 1 m³. Dùng pV = nRT và m = nM. Không khí khô, 300 K và 100 kPa.

## 01 • Cân không khí trong phòng
Hãy nhìn căn phòng trống này và đoán xem, nếu có thể gom toàn bộ không khí trong phòng lại lên một chiếc cân, bạn sẽ đọc được vài gam, vài kilôgam, hay khối lượng gần bằng một người trưởng thành? Câu trả lời sẽ khá khó tin nếu bạn vừa đưa tay quơ một vòng mà chẳng cảm thấy vướng gì.
Lớp hình  room (0.00s) Căn phòng trống → guesses (12.71s) Gam, kilôgam hay hơn?

## 02 • Sáu mươi mét khối
Căn phòng rộng bốn mét, dài năm mét, trần cao ba mét. Mình tạm bỏ qua bàn ghế và coi không khí khô, có nhiệt độ khoảng hai mươi bảy độ C, áp suất tuyệt đối một trăm kilopascal. Nhân ba kích thước lại, ta đang tìm khối lượng của sáu mươi mét khối khí.
Lớp hình  dims (0.00s) 4 m × 5 m × 3 m → vol60 (12.01s) 60 m³ khí

## 03 • Cùng thể tích, khác lượng khí
Khó ở chỗ, cùng một thể tích ấy, có thể nhốt vào nhiều hay ít phân tử tùy theo áp suất và nhiệt độ. Ta cần phương trình trạng thái khí lí tưởng.
Lớp hình  dense (0.00s) Cùng thể tích → eqn (6.41s) Phương trình trạng thái

## 04 • Phương trình trạng thái
Trên màn hình, vế trái là áp suất nhân với thể tích. Vế phải cho biết tích ấy liên quan thế nào đến số mol khí và nhiệt độ tuyệt đối. Ta đang dùng số mol vì phép nhân với khối lượng của một mol sẽ cho ra trực tiếp khối lượng cần cân.
Lớp hình  eqn2 (0.00s) pV = nRT → nm (8.41s) Từ số mol ra khối lượng

## 05 • Tính số mol
Đầu tiên đổi áp suất thành một trăm nghìn pascal. Nhân với sáu mươi, được sáu triệu. Lấy con số này chia cho hằng số khí khoảng tám phẩy ba mốt và chia tiếp cho nhiệt độ ba trăm kelvin. Sau khi làm tròn, trong phòng có khoảng hai nghìn bốn trăm mol khí.
Lớp hình  calc1 (0.00s) Tính số mol → calc2 (12.45s) Khoảng 2400 mol

## 06 • Gần bảy mươi kilôgam
Một mol là cách đếm một nhóm cực nhiều phân tử cùng lúc, giống như ta dùng đơn vị tá để đếm trứng. Không khí chủ yếu chứa nitrogen và oxygen, cùng một ít khí khác. Nếu tính theo thành phần thường gặp, trung bình mỗi mol không khí khô có khối lượng khoảng hai mươi chín gam. Giờ nhân lên, ta được gần bảy mươi kilôgam.
Lớp hình  mol (0.00s) Một mol → air (7.19s) Thành phần không khí → kg70 (18.21s) Gần 70 kg

## 07 • Sao không thấy nặng
Vậy tại sao bước vào phòng bạn không cảm thấy mình đang đẩy cả một người lớn ra khỏi đường đi? Cơ thể chỉ chiếm chỗ một phần nhỏ của căn phòng và không khí có thể len quanh người bạn.
Lớp hình  walk (0.00s) Sao không thấy nặng?

## 08 • Một mét khối
Hãy thu vùng màu trên màn hình xuống đúng một mét khối. Phần ấy chỉ nặng hơn một kilôgam một chút. Chính sáu mươi phần nhỏ như thế đã cộng lại thành một khối lượng lớn ngay trước mắt mà ta vẫn quen gọi là phòng trống.
Lớp hình  cube (0.00s) Một mét khối → cubes60 (6.33s) Sáu mươi phần cộng lại

Ghi chú số liệu: n = 100000 × 60 / (8,31 × 300) ≈ 2400 mol; m ≈ 2400 × 29 g ≈ 70 kg. 1 m³ ≈ 1,16 kg. Bỏ qua đồ đạc và hơi nước.
Nhạc bí ẩn ở câu hỏi mở, khám phá ở giải thích, nhẹ nhàng ở kết. Âm điểm nhỏ khi đổi lớp hình. Quyền tư liệu: assets/CREDIT.txt.
