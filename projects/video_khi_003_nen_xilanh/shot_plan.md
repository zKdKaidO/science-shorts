# 003 • Ép nửa ống khí, áp suất tăng mấy lần?
Bố cục dọc. Tiêu đề cảnh trên, thí nghiệm mô phỏng và phép đo ở giữa, kết luận hoặc công thức dưới, giữ vùng phụ đề. Hổ phách là nóng, lam là lạnh. Hình tự dựng bằng code, số liệu minh họa theo kịch bản. Mốc lấy theo WAV thật.
Hình dự kiến trong bản lời: Mô phỏng bộ xilanh kín có cảm biến áp suất tuyệt đối. Dừng ở 40, 30, 20 mL, vẽ p theo V rồi theo 1/V.

## 01 • Ép nửa ống khí
Trong chiếc xilanh này có bốn mươi mililít không khí. Mình nối đầu ống với một cảm biến, rồi đẩy piston vào đúng nửa quãng đường.
Lớp hình  syr40 (0.00s) 40 mL không khí → push (2.71s) Đẩy vào nửa quãng

## 02 • Hai dự đoán
Một bạn đoán áp suất tăng gấp đôi. Bạn khác nhìn màn hình và bảo, khoan đã, con số vừa nhảy cao hơn gấp đôi cơ mà. Hai bạn có thể cùng quan sát đúng không?
Lớp hình  guess (0.00s) Gấp đôi hay hơn?

## 03 • Xem quay chậm
Hãy xem lại đoạn quay chậm. Ngay sau cú đẩy nhanh, cảm biến vọt lên, sau đó cứ từ từ hạ xuống dù tay vẫn giữ piston ở nguyên vị trí. Chiếc ống có thể bị hở. Nhưng trước khi kết luận, ta còn một đại lượng cần theo dõi. Đó là nhiệt độ của khí trong ống.
Lớp hình  spike (0.00s) Xem quay chậm → leak (9.71s) Ống bị hở? → thermo3 (14.63s) Còn nhiệt độ

## 04 • Nén nhanh, khí nóng lên
Khi nén nhanh, ta thực hiện công lên khối khí. Trong thời gian rất ngắn ấy, khí chưa kịp truyền nhiều năng lượng ra ngoài nên nóng lên. Giữ nguyên thể tích, chờ khí nguội về nhiệt độ phòng, số đo áp suất mới ổn định. Bây giờ ta mới có thể so sánh hai trạng thái ở cùng nhiệt độ.
Lớp hình  hotgas (0.00s) Nén nhanh, khí nóng lên → cooling (8.75s) Chờ khí nguội

## 05 • Bộ số liệu lí tưởng
Đây là một bộ số liệu lí tưởng để bạn tính nhẩm. Lúc đầu, bốn mươi mililít khí có áp suất tuyệt đối một trăm kilopascal. Khi thể tích còn hai mươi mililít, áp suất là hai trăm. Nếu chỉ ép xuống ba mươi mililít thì sao? Lấy bốn nghìn chia cho ba mươi, ta được khoảng một trăm ba mươi ba.
Lớp hình  table (0.00s) Số liệu lí tưởng → table30 (11.93s) Ép còn 30 mL

## 06 • Định luật Boyle
Hãy nhân từng cặp số trên bảng. Tích của áp suất và thể tích gần như giữ nguyên. Đó là định luật Boyle với một lượng khí xác định ở nhiệt độ không đổi. Vẽ áp suất theo thể tích, bạn được đường cong. Thay trục ngang bằng nghịch đảo của thể tích, các điểm lại xếp thành một đường thẳng.
Lớp hình  pv (0.00s) Tích p × V → curve (10.35s) p theo V → line (13.75s) p theo 1/V

## 07 • Đoán điểm bị che
Bạn còn có thể thử giấu đi một điểm đo. Nối các điểm còn lại trên đồ thị thứ hai rồi đọc giá trị bị che. Nếu dự đoán trúng, mối quan hệ này đã giúp mình làm được nhiều hơn việc mô tả một lần nén.
Lớp hình  hide (0.00s) Giấu một điểm → predict (6.97s) Dự đoán trúng

## 08 • Khí trốn trong ống nối
Giờ nhìn xuống đầu xilanh. Giữa vạch số không và cảm biến còn một đoạn ống nối cũng chứa khí. Nếu bỏ quên phần thể tích này, bạn có thể nén đúng nửa số ghi trên vạch mà vẫn chưa giảm một nửa thể tích thật. Một đường cong tưởng đơn giản hóa ra còn giúp mình tìm ra cả những chỗ chứa khí mà mắt thường dễ bỏ qua.
Lớp hình  deadvol (0.00s) Đoạn ống nối → deadhalf (6.09s) Thể tích thật → curve2 (13.45s) Khí bị bỏ quên

Ghi chú số liệu: Bộ số 40 mL, 100 kPa, 20 mL, 200 kPa và 30 mL, khoảng 133 kPa là số liệu lí tưởng để tính nhẩm (pV = 4000 kPa·mL).
Nhạc bí ẩn ở câu hỏi mở, khám phá ở giải thích, nhẹ nhàng ở kết. Âm điểm nhỏ khi đổi lớp hình. Quyền tư liệu: assets/CREDIT.txt.
