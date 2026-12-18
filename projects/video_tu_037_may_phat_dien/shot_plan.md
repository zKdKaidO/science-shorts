# 037 • Máy phát điện quay đến vị trí nào thì điện áp lớn nhất?
Bố cục dọc. Tiêu đề cảnh trên, thí nghiệm mô phỏng và phép đo ở giữa, kết luận hoặc công thức dưới, giữ vùng phụ đề. Hình tự dựng bằng code, số liệu minh họa theo kịch bản. Mốc lấy theo WAV thật.
Hình dự kiến trong bản lời: Khung dây quay đều giữa hai cực. Chấm đỏ trên trục góc, hai đồ thị Φ và e có chung trục thời gian. Khoanh bốn vị trí cách nhau một phần tư vòng.

## 01 • Bấm chụp lúc nào
Mình có một khung dây đang quay đều giữa hai cực nam châm. Bạn được quyền bấm nút chụp đúng lúc điện áp giữa hai đầu dây có độ lớn cao nhất. Một bạn chọn khi khung mở rộng hết cỡ, đón được nhiều đường sức từ nhất. Kết quả chiếc đồng hồ trên bức ảnh lại hiện gần bằng không. Tại sao?
Lớp hình  gen (0.00s) Khung dây quay đều → snap (8.57s) Bấm chụp lúc nào?

## 02 • Sơn mặt cam
Đầu tiên, ta sơn một mặt khung màu cam để nhận biết nó đang quay về phía nào. Dọc theo hướng từ trường, đặt thêm một camera nhìn thẳng vào khung. Lúc đầu bạn nhìn thấy toàn bộ hình chữ nhật.
Lớp hình  paint (0.00s) Sơn mặt cam → camview (5.37s) Camera dọc đường sức

## 03 • Thu thành một vạch
Khi khung quay được một phần tư vòng, hình chữ nhật thu thành một vạch. Quay thêm chút nữa, mặt sau bắt đầu hiện ra. Ta còn gắn một mũi tên vuông góc với khung để không bị lẫn hai thời điểm cùng thấy hình chữ nhật lớn nhất.
Lớp hình  quarter (0.00s) Thu thành một vạch → normal (7.29s) Mũi tên pháp tuyến

## 04 • Đường sóng từ thông
Diện tích mà camera nhìn thấy gợi cho ta cách theo dõi từ thông. Trong một từ trường đều, từ thông qua khung phụ thuộc vào diện tích hình chiếu vuông góc với đường sức. Mặt trước và mặt sau tương ứng hai dấu ngược nhau. Vẽ theo thời gian, ta có một đường sóng trơn, đi từ đỉnh dương xuống đáy âm rồi trở lên.
Lớp hình  area (0.00s) Diện tích nhìn thấy → phiplot (14.15s) Đường sóng từ thông

## 05 • Phẳng ở đỉnh, dốc ở số 0
Hãy chia vòng quay thành nhiều khoảng thời gian bằng nhau và nhìn độ cao thay đổi giữa hai chấm liên tiếp. Ngay sát đỉnh, đường biểu diễn khá phẳng. Từ thông lớn thật đấy, nhưng trong một khoảnh khắc ngắn nó thay đổi rất ít. Còn khi đường sóng cắt ngang vạch số không, nó lại đang dốc nhất.
Lớp hình  slices (0.00s) Chia vòng quay → steep (14.21s) Dốc nhất ở số 0

## 06 • Đồ thị điện áp
Theo định luật cảm ứng điện từ, độ lớn của suất điện động phụ thuộc vào tốc độ biến thiên từ thông. Đó là lí do đồ thị điện áp hở mạch đạt cực đại về độ lớn lúc camera chỉ nhìn thấy cạnh khung. Thêm nửa vòng nữa, ta lại có một đỉnh lớn tương tự nhưng ngược dấu.
Lớp hình  eplot (0.00s) Đồ thị điện áp → eplot2 (12.53s) Đỉnh ngược dấu

## 07 • Quay gấp đôi
Bây giờ cho khung quay nhanh gấp đôi mà vẫn giữ nguyên số vòng dây và nam châm. Trong mỗi giây, đồng hồ ghi được gấp đôi số chu kì, đồng thời các đỉnh điện áp cũng cao gấp đôi trong mô hình lí tưởng. Nếu được chụp lại, bạn cứ nhắm khoảnh khắc khung gần như biến mất. Đó chính là lúc đường biểu diễn từ thông đang lao nhanh nhất qua số không.
Lớp hình  double (0.00s) Quay gấp đôi → final (12.79s) Lúc nên bấm chụp

Ghi chú số liệu: Quay nhanh gấp đôi: Tần số × 2, biên độ suất điện động × 2. 
Nhạc bí ẩn ở câu hỏi mở, khám phá ở giải thích, nhẹ nhàng ở kết. Âm điểm nhỏ khi đổi lớp hình. Quyền tư liệu: assets/CREDIT.txt.
