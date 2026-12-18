# Thứ gì thực sự quay turbine trong nhà máy điện hạt nhân?

Bản lời đã duyệt. Hai sơ đồ che nguồn nhiệt. Phân hạch → nhiệt → hơi nước → turbine → máy phát. Ba tuyến nước tách biệt trong sơ đồ lò nước áp lực.

Không nối nước sơ cấp thẳng vào turbine. Không diễn giải sơ đồ thành chỉ dẫn thao tác thiết bị. 

Cỡ dọc 1080 × 1920. Vùng tiêu đề và nhãn y = 246–395, vật thể ở 430–1030, phép tính ở 1080–1220, phụ đề quanh 1356. Không in số bài. Thời gian thực, mốc đổi trạng thái và SHA-256 từng WAV ghi tại build/timeline.json sau căn.

## Che nguồn nhiệt

Mình che phần bên trái của hai sơ đồ nhà máy điện. Một bên dùng than, bên kia dùng năng lượng hạt nhân. Bạn thử đoán xem đâu là nhà máy nào. Cả hai đều có ống dẫn hơi, những dãy cánh turbine và một máy phát ở cuối trục. Muốn tìm điểm khác biệt, ta phải lần ngược đường đi của hơi nước.

| Hạng mục | Quyết định |
|---|---|
| Hiểu khi tắt tiếng | Nhìn turbine đoán nhà máy. Đối chiếu nguồn 1. Xem bảng nguồn script.txt. |
| Chủ thể và chuyển động | Hai sơ đồ cùng góc nhìn. Che phần cấp nhiệt, tô chung đường hơi, cánh quay và máy phát. Đi ngược đường hơi. |
| Tư liệu | Sơ đồ 2D và lớp 2.5D để kiểm soát đại lượng, thứ tự, đường đi và tỉ lệ minh họa. |
| Bảng màu | Sơ cấp cam, thứ cấp xanh, giải nhiệt xanh ngọc. |
| Góc máy | Toàn cảnh mở câu hỏi. Bám đường ống ngược tới nguồn nhiệt rồi theo chiều năng lượng ra trục. |
| Bố cục | Nền chuyển sắc → vật chính → đường dẫn → nhãn → phụ đề. Nhấn vào “Nhìn turbine đoán nhà máy”. |
| Phép tính | — Giữ hai vế và đơn vị đến sau lời kết quả. |
| Nhạc và giọng | kham_pha, duck −13 dB, giọng bản B, phát âm C. Nhấn nhẹ khi đặt câu hỏi. |
| Hiệu ứng | pop -37 dB, đỉnh tại lần chuyển ý hình đầu tiên. Khớp với mốc lời thật. |
| Kiểm tra | Mốc 15%, 45%, 75%, 97% và hai phía điểm chuyển. Xem build/preview và kết quả sau AAC. Kiểm khoảng cách với nhãn, đồng bộ đại lượng và từ chuyên môn. |

## Hai dòng nước

Ở nhà máy điện hạt nhân kiểu nước áp lực trên hình, hơi đến từ một bộ trao đổi nhiệt rất lớn. Một bên là nước sẽ biến thành hơi chạy sang turbine. Bên kia có một dòng nước khác nóng hơn đang đi qua những ống kim loại. Hai dòng trao đổi năng lượng qua vách ống và trong vận hành bình thường được giữ tách biệt. Mũi tên chỉ nhiệt đi xuyên qua thành ống. Còn nước thì ở lại mỗi bên.

| Hạng mục | Quyết định |
|---|---|
| Hiểu khi tắt tiếng | Truyền nhiệt qua thành ống. Đối chiếu nguồn 1. Xem bảng nguồn script.txt. |
| Chủ thể và chuyển động | Cận thành ống chia hai màu nước. Mũi tên nhiệt băng qua. Dấu dòng chất lỏng không xuyên vách. |
| Tư liệu | Sơ đồ 2D và lớp 2.5D để kiểm soát đại lượng, thứ tự, đường đi và tỉ lệ minh họa. |
| Bảng màu | Sơ cấp cam, thứ cấp xanh, giải nhiệt xanh ngọc. |
| Góc máy | Cận chi tiết đối chiếu. Bám đường ống ngược tới nguồn nhiệt rồi theo chiều năng lượng ra trục. |
| Bố cục | Nền chuyển sắc → vật chính → đường dẫn → nhãn → phụ đề. Nhấn vào “Truyền nhiệt qua thành ống”. |
| Phép tính | — Giữ hai vế và đơn vị đến sau lời kết quả. |
| Nhạc và giọng | kham_pha, duck −13 dB, giọng bản B, phát âm C. Tách nhịp khi đổi trạng thái. |
| Hiệu ứng | Giữ khoảng cho lời, không thêm cue. |
| Kiểm tra | Mốc 15%, 45%, 75%, 97% và hai phía điểm chuyển. Xem build/preview và kết quả sau AAC. Kiểm khoảng cách với nhãn, đồng bộ đại lượng và từ chuyên môn. |

## Tách hạt nhân

Hãy theo dòng nóng hơn trở lại lõi lò phản ứng. Ở đó, khi một hạt nhân nặng thích hợp hấp thụ neutron, nó có thể phân chia thành những hạt nhân nhẹ hơn, đồng thời phát thêm neutron và giải phóng năng lượng. Một phần lớn năng lượng ban đầu nằm trong chuyển động rất nhanh của hai mảnh phân hạch.

| Hạng mục | Quyết định |
|---|---|
| Hiểu khi tắt tiếng | Năng lượng chuyển động. Đối chiếu nguồn 1, 2. Xem bảng nguồn script.txt. |
| Chủ thể và chuyển động | Từ đường nước sơ cấp chuyển tới sơ đồ một phân hạch. Cho hai mảnh chuyển động ngược hướng, cân đối động lượng định tính. |
| Tư liệu | Sơ đồ 2D và lớp 2.5D để kiểm soát đại lượng, thứ tự, đường đi và tỉ lệ minh họa. |
| Bảng màu | Sơ cấp cam, thứ cấp xanh, giải nhiệt xanh ngọc. |
| Góc máy | Cắt vào mô hình. Bám đường ống ngược tới nguồn nhiệt rồi theo chiều năng lượng ra trục. |
| Bố cục | Nền chuyển sắc → vật chính → đường dẫn → nhãn → phụ đề. Nhấn vào “Năng lượng chuyển động”. |
| Phép tính | — Giữ hai vế và đơn vị đến sau lời kết quả. |
| Nhạc và giọng | kham_pha, duck −13 dB, giọng bản B, phát âm C. Giảm nhạc dưới phần giải thích. |
| Hiệu ứng | tick -36 dB, đỉnh tại lần chuyển ý hình đầu tiên. Khớp với mốc lời thật. |
| Kiểm tra | Mốc 15%, 45%, 75%, 97% và hai phía điểm chuyển. Xem build/preview và kết quả sau AAC. Kiểm khoảng cách với nhãn, đồng bộ đại lượng và từ chuyên môn. |

## Nhiệt từ đâu

Các mảnh này tương tác với vật chất xung quanh và chậm lại trên quãng đường rất ngắn. Năng lượng chuyển động được phân tán vào vật liệu, làm nhiên liệu nóng lên. Nước chạy qua nhận nhiệt và mang nó tới bộ trao đổi. Ở vòng này, áp suất cao giúp nước vẫn ở dạng lỏng dù nhiệt độ vượt xa điểm sôi của nước trong căn bếp.

| Hạng mục | Quyết định |
|---|---|
| Hiểu khi tắt tiếng | Nước áp lực cao vẫn lỏng. Đối chiếu nguồn 1, 2. Xem bảng nguồn script.txt. |
| Chủ thể và chuyển động | Mảnh giảm tốc còn chuyển động nhiệt tăng. Trở về hình cắt vòng sơ cấp với nước nóng, không vẽ bọt hơi ở vòng này. |
| Tư liệu | Sơ đồ 2D và lớp 2.5D để kiểm soát đại lượng, thứ tự, đường đi và tỉ lệ minh họa. |
| Bảng màu | Sơ cấp cam, thứ cấp xanh, giải nhiệt xanh ngọc. |
| Góc máy | Chính diện, giữ điểm neo. Bám đường ống ngược tới nguồn nhiệt rồi theo chiều năng lượng ra trục. |
| Bố cục | Nền chuyển sắc → vật chính → đường dẫn → nhãn → phụ đề. Nhấn vào “Nước áp lực cao vẫn lỏng”. |
| Phép tính | — Giữ hai vế và đơn vị đến sau lời kết quả. |
| Nhạc và giọng | kham_pha, duck −13 dB, giọng bản B, phát âm C. Để lời dẫn rõ, không chồng hiệu ứng. |
| Hiệu ứng | Giữ khoảng cho lời, không thêm cue. |
| Kiểm tra | Mốc 15%, 45%, 75%, 97% và hai phía điểm chuyển. Xem build/preview và kết quả sau AAC. Kiểm khoảng cách với nhãn, đồng bộ đại lượng và từ chuyên môn. |

## Cánh quay

Quay về vòng thứ hai, hơi nước giãn nở qua các dãy cánh, làm trục turbine quay. Máy phát chuyển một phần cơ năng thành điện năng nhờ cảm ứng điện từ. Ra khỏi turbine, hơi được làm lạnh, ngưng tụ thành nước rồi quay lại. Một hệ thống giải nhiệt khác mang phần năng lượng còn lại ra môi trường.

| Hạng mục | Quyết định |
|---|---|
| Hiểu khi tắt tiếng | Hơi sinh công. Đối chiếu nguồn 1. Xem bảng nguồn script.txt. |
| Chủ thể và chuyển động | Bám một vòng hơi thứ cấp qua turbine, máy phát và bình ngưng. Đổi màu khi trở lại thành nước. Vòng giải nhiệt tách riêng. |
| Tư liệu | Cánh turbine hơi • Tetris L. Ghép ảnh và mô hình giải thích, ghi nguồn bên dưới, hồ sơ ở assets/CREDIT.txt. |
| Bảng màu | Sơ cấp cam, thứ cấp xanh, giải nhiệt xanh ngọc. |
| Góc máy | Cận kết quả. Bám đường ống ngược tới nguồn nhiệt rồi theo chiều năng lượng ra trục. |
| Bố cục | Nền chuyển sắc → vật chính → đường dẫn → nhãn → phụ đề. Nhấn vào “Hơi sinh công”. |
| Phép tính | — Giữ hai vế và đơn vị đến sau lời kết quả. |
| Nhạc và giọng | kham_pha, duck −13 dB, giọng bản B, phát âm C. Một nhịp xác nhận kết quả. |
| Hiệu ứng | glass_ping -40 dB, đỉnh tại lần chuyển ý hình đầu tiên. Khớp với mốc lời thật. |
| Kiểm tra | Mốc 15%, 45%, 75%, 97% và hai phía điểm chuyển. Xem build/preview và kết quả sau AAC. Kiểm khoảng cách với nhãn, đồng bộ đại lượng và từ chuyên môn. |

## Mở tấm che

Giờ mình bỏ tấm che. Bên này, nhiệt đến từ việc đốt than. Bên kia, nhiệt đến từ phân hạch. Từ chỗ tạo ra hơi nước, hai sơ đồ đã rất giống nhau. Trong một vòng quay của trục máy, ta gặp cả ba chương vật lí. Hạt nhân giải thích nguồn nhiệt, nhiệt học giải thích cách hơi nước sinh công, còn cảm ứng điện từ giải thích cách trục quay làm máy phát tạo ra điện.

| Hạng mục | Quyết định |
|---|---|
| Hiểu khi tắt tiếng | Cùng dùng hơi, khác nguồn nhiệt. Đối chiếu nguồn 1. Xem bảng nguồn script.txt. |
| Chủ thể và chuyển động | Mở hai tấm che, một phía than, một phía phân hạch. Lần theo đường năng lượng từ nhiệt đến trục rồi điện. |
| Tư liệu | Sơ đồ 2D và lớp 2.5D để kiểm soát đại lượng, thứ tự, đường đi và tỉ lệ minh họa. |
| Bảng màu | Sơ cấp cam, thứ cấp xanh, giải nhiệt xanh ngọc. |
| Góc máy | Trở lại bố cục mở đầu. Bám đường ống ngược tới nguồn nhiệt rồi theo chiều năng lượng ra trục. |
| Bố cục | Nền chuyển sắc → vật chính → đường dẫn → nhãn → phụ đề. Nhấn vào “Cùng dùng hơi, khác nguồn nhiệt”. |
| Phép tính | — Giữ hai vế và đơn vị đến sau lời kết quả. |
| Nhạc và giọng | nhe_nhang, duck −13 dB, giọng bản B, phát âm C. Hạ nền sau câu chốt. |
| Hiệu ứng | Giữ khoảng cho lời, không thêm cue. |
| Kiểm tra | Mốc 15%, 45%, 75%, 97% và hai phía điểm chuyển. Xem build/preview và kết quả sau AAC. Kiểm khoảng cách với nhãn, đồng bộ đại lượng và từ chuyên môn. |
