# 045 • Hai cuộn dây không chạm nhau, vì sao bóng đèn vẫn sáng?
Bố cục dọc. Tiêu đề cảnh trên, thí nghiệm mô phỏng và phép đo ở giữa, kết luận hoặc công thức dưới, giữ vùng phụ đề. Hình tự dựng bằng code, số liệu minh họa theo kịch bản. Mốc lấy theo WAV thật.
Hình dự kiến trong bản lời: Mô hình máy biến áp cách li dùng tín hiệu xoay chiều thấp áp. Đổi cuộn 200 và 100 vòng, đo điện áp hiệu dụng không tải. Hiện U₂/U₁ ≈ N₂/N₁. Mô phỏng riêng bước cấp dòng không đổi.

## 01 • Hai cuộn không chạm
Đi theo sợi dây nối với bóng đèn, bạn sẽ gặp một cuộn dây đồng. Đi từ nguồn điện bên kia, bạn gặp một cuộn khác. Hai cuộn được cách điện cẩn thận, chẳng có một mối nối kim loại nào giữa chúng. Thế nhưng khi bật nguồn xoay chiều, bóng đèn vẫn sáng. Năng lượng vừa qua khoảng cách ấy bằng đường nào?
Lớp hình  hook (0.00s) Hai cuộn không chạm

## 02 • Lõi thép lá
Mình tháo lớp vỏ để bạn thấy hai cuộn cùng quấn quanh một lõi sắt ghép từ nhiều lá mỏng. Dòng điện xoay chiều trong cuộn nối nguồn tạo ra từ trường biến thiên. Lõi giúp dẫn phần lớn từ thông theo một đường đi xuyên qua cả cuộn dây bên kia. Đến đây cuộn thứ hai đã có được thứ nó cần.
Lớp hình  core (0.00s) Lõi thép lá

## 03 • Mỗi vòng góp một phần
Mỗi vòng dây có từ thông biến thiên xuyên qua sẽ xuất hiện suất điện động cảm ứng. Quấn nhiều vòng cùng chiều, những đóng góp nhỏ đó cộng lại. Khi nối với bóng đèn tạo thành đường kín, cuộn thứ hai có thể cấp dòng điện qua đèn.
Lớp hình  turns (0.00s) Mỗi vòng góp một phần

## 04 • Hai đường kín riêng
Electron trong dây bên nguồn vẫn ở mạch bên nguồn. Bây giờ bạn có thể dùng bút vạch hai đường kín riêng biệt trên hình mà không bao giờ phải nhảy từ đường nọ sang đường kia.
Lớp hình  loops (0.00s) Hai đường kín riêng

## 05 • Đo trước khi mắc bóng
Ta thử một phép đo trước khi mắc bóng. Cuộn thứ nhất có hai trăm vòng, được cấp điện áp xoay chiều hiệu dụng sáu volt. Cuộn thứ hai chỉ có một trăm vòng. Nếu phần từ thông xuyên qua mỗi vòng gần như nhau và tổn hao nhỏ, đồng hồ phía ra sẽ báo khoảng ba volt. Đổi sang bốn trăm vòng, kết quả xấp xỉ mười hai.
Lớp hình  measure (0.00s) 200 vòng và 100 vòng → measure4 (16.45s) 400 vòng

## 06 • Không có năng lượng miễn phí
Có phải cứ thêm vòng dây là ta tạo được năng lượng miễn phí? Khi mắc tải, dòng điện bên thứ hai cũng tạo ra từ trường. Nguồn bên thứ nhất phải cung cấp thêm năng lượng. Với máy lí tưởng, nếu tăng điện áp lên gấp đôi thì để truyền cùng công suất cho tải thuần trở, cường độ dòng điện tương ứng giảm một nửa.
Lớp hình  nofree (0.00s) Không có năng lượng miễn phí

## 07 • Thử dòng một chiều
Cuối cùng hãy xem mô phỏng khi dòng điện cuộn đầu được giữ ổn định theo một chiều. Trong lúc thay đổi ban đầu có thể xuất hiện tín hiệu ngắn ở đầu ra. Sau đó từ thông đứng yên và tín hiệu biến mất. Hóa ra hai cuộn dây chỉ cần cùng tham gia vào một từ trường đang thay đổi để chuyển năng lượng qua chỗ mà điện tích chẳng hề đi xuyên qua.
Lớp hình  dc (0.00s) Thử dòng một chiều → end (12.65s) Từ thông biến thiên

Ghi chú số liệu: Sơ cấp: 200 vòng, 6 V hiệu dụng; Thứ cấp 100 vòng: ≈ 3 V; Thứ cấp 400 vòng: ≈ 12 V; Máy lí tưởng: U × 2 thì I ÷ 2 với cùng công suất. 
Nhạc bí ẩn ở câu hỏi mở, khám phá ở giải thích, nhẹ nhàng ở kết. Âm điểm nhỏ khi đổi lớp hình. Quyền tư liệu: assets/CREDIT.txt.
