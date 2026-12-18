# 019 • Vì sao lốp xe vừa chạy xa lại báo áp suất cao hơn?
Bố cục dọc. Tiêu đề cảnh trên, thí nghiệm mô phỏng và phép đo ở giữa, kết luận hoặc công thức dưới, giữ vùng phụ đề. Hổ phách là nóng, lam là lạnh. Hình tự dựng bằng code, số liệu minh họa theo kịch bản. Mốc lấy theo WAV thật.
Hình dự kiến trong bản lời: Mô phỏng bình khí cứng với đầu dò nhiệt và áp kế. Song song hiện áp suất dư và tuyệt đối.

## 01 • Bốn lốp đều tăng
Buổi sáng, màn hình xe báo áp suất bốn lốp khá đều nhau. Sau một chặng đường dài, cả bốn con số đều tăng. Chẳng có chiếc máy bơm nào chạy theo xe cả. Vậy bằng cách nào đám khí cũ lại có thể đẩy lên thành lốp mạnh hơn lúc xe còn nằm trong gara?
Lớp hình  tires (0.00s) Áp suất bốn lốp → tires_up (3.51s) Sau chặng dài

## 02 • Một bình cứng
Ta thay lốp xe bằng một bình cứng có thể tích cố định và giữ kín cùng một lượng không khí. Một đầu dò ghi nhiệt độ, một cảm biến ghi áp suất. Trong mô phỏng, mình cho bình đi qua các bể nước ấm dần. Mỗi lần đợi đủ lâu, ta có một cặp số mới để đưa lên đồ thị.
Lớp hình  rigid (0.00s) Bình cứng kín → rigid_bath (9.15s) Qua các bể ấm dần → ptchart (12.27s) Từng cặp số

## 03 • Phân tử va vào thành
Hãy theo dõi một phân tử khí đang bay qua bình. Khi va vào thành rồi bật ngược lại, nó truyền cho thành một xung lượng. Khí nóng hơn, các phân tử chuyển động nhanh hơn về trung bình. Chúng vừa có thể va vào thành thường xuyên hơn vừa truyền nhiều xung lượng hơn trong mỗi lần va chạm. Áp suất vì thế tăng lên.
Lớp hình  onehit (0.00s) Một phân tử va thành → hothits (7.27s) Nhanh hơn, va mạnh hơn

## 04 • Dự báo một con số
Bây giờ thử dự báo một con số. Buổi sáng nhiệt độ khí là hai mươi bảy độ C, tương ứng khoảng ba trăm kelvin. Sau đó tăng lên năm mươi bảy độ C, tức khoảng ba trăm ba mươi kelvin.
Lớp hình  temps (0.00s) 300 K → 330 K

## 05 • Mười phần trăm
Trong mô hình đẳng tích, nhiệt độ tuyệt đối tăng mười phần trăm thì áp suất tuyệt đối cũng tăng mười phần trăm. Thử che số cuối trên áp kế và dùng riêng tỉ số hai nhiệt độ này để điền vào chỗ trống.
Lớp hình  iso (0.00s) Mô hình đẳng tích → hidden (5.97s) Che số cuối

## 06 • Cái bẫy trên màn hình
Có một cái bẫy ngay trên màn hình xe. Giả sử áp kế báo hai bar so với không khí ngoài trời, còn áp suất khí quyển xấp xỉ một bar. Bên trong lốp khi đó là ba bar tuyệt đối. Tăng mười phần trăm ta được ba phẩy ba. Trừ đi một bar bên ngoài, màn hình có thể hiện hai phẩy ba.
Lớp hình  gauge2 (0.00s) Áp suất dư → abs (8.57s) Áp suất tuyệt đối → back2 (13.89s) Màn hình hiện 2,3

## 07 • Phép nhân sai
Nếu lấy ngay hai bar ban đầu nhân với một phẩy một thì mình đã đoán sai. Lốp thật còn biến dạng khi lăn, và chính quá trình biến dạng lặp đi lặp lại cũng làm nó ấm lên.
Lớp hình  wrong (0.00s) Phép nhân sai → flex (4.07s) Lốp biến dạng khi lăn

## 08 • Vạch số không
Những con số trên đây chỉ minh họa cho một bình gần như giữ nguyên thể tích. Khi so hai lần đo, bạn hãy để ý cả nhiệt độ của khí và vạch số không mà chiếc đồng hồ đã chọn.
Lớp hình  zeroline (0.00s) Vạch số không

Ghi chú số liệu: Ví dụ minh họa: 300 K lên 330 K, áp suất dư 2 bar, khí quyển xấp xỉ 1 bar. 3 bar × 1,1 = 3,3 bar tuyệt đối, tức 2,3 bar dư. Lốp thật không giữ đúng thể tích.
Nhạc bí ẩn ở câu hỏi mở, khám phá ở giải thích, nhẹ nhàng ở kết. Âm điểm nhỏ khi đổi lớp hình. Quyền tư liệu: assets/CREDIT.txt.
