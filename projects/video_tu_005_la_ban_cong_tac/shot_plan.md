# 005 • Kim la bàn chỉ về đâu khi bật công tắc?
Bố cục dọc. Tiêu đề cảnh trên, thí nghiệm mô phỏng và phép đo ở giữa, kết luận hoặc công thức dưới, giữ vùng phụ đề. Hình tự dựng bằng code, số liệu minh họa theo kịch bản. Mốc lấy theo WAV thật.
Hình dự kiến trong bản lời: Nhìn từ trên xuống. Dây thẳng song song trục Bắc Nam, cao hơn la bàn. Mô phỏng nguồn giới hạn dòng, đảo chiều và rải các kim quanh dây thẳng đứng.

## 01 • Kim vừa quay đi
Đặt một chiếc la bàn lên bàn gỗ và xoay tờ giấy bên dưới cho chữ Bắc trùng với đầu kim. Từ giờ đến cuối thí nghiệm, cả bàn, tờ giấy lẫn chiếc la bàn đều đứng yên. Mình chỉ cần bấm một công tắc ở đầu bàn bên kia. Bạn nhìn thấy đầu kim vừa quay đi chứ?
Lớp hình  desk (0.00s) Kim la bàn trên bàn → press (10.69s) Bấm công tắc

## 02 • Thủ phạm phía trên
Thủ phạm là đoạn dây đồng căng phía trên la bàn, chạy dọc theo hướng ban đầu của kim. Lúc công tắc mở, sợi dây đã có mặt ở đó mà chẳng gây ra thay đổi rõ rệt. Khi đóng mạch, trong dây có dòng điện. Một từ trường xuất hiện trong không gian quanh dây.
Lớp hình  wire_off (0.00s) Thủ phạm phía trên → wire_on (10.77s) Dòng điện tạo từ trường

## 03 • Đổi chiều dòng điện
Thử đoán xem nếu đổi hai đầu nối của nguồn điện một chiều, kim sẽ quay tiếp theo hướng cũ hay quay ngược lại? Mình ngắt điện, đợi kim trở về, rồi mới đổi chiều dòng điện. Lần này đầu kim lệch sang phía đối diện.
Lớp hình  guess (0.00s) Quay tiếp hay ngược? → reverse (6.61s) Đổi chiều dòng điện

## 04 • Loại trừ rung tay
Như vậy ngay cả hướng của tác động cũng phụ thuộc vào chiều dòng điện. Để loại trừ khả năng tay bấm làm rung bàn, mình thử lại một lần với công tắc đã tách khỏi nguồn. Tiếng tách vẫn vang lên rất rõ. Còn đầu kim thì vẫn nằm sát vạch mực trên giấy như cũ.
Lớp hình  rev_hold (0.00s) Hướng theo chiều dòng → nocurrent (4.33s) Loại trừ rung tay

## 05 • Vòng la bàn quanh dây
Ta dựng đứng đoạn dây, cho nó xuyên qua tâm một tấm bìa nằm ngang. Trên bìa có một vòng những la bàn tí hon. Nếu từ trường do dây đủ mạnh so với từ trường nền, các kim gần như nối đuôi nhau quanh dây. Di chuyển một chiếc ra xa hơn, ảnh hưởng của Trái Đất dần lộ rõ.
Lớp hình  ring8 (0.00s) La bàn quanh dây đứng → far (13.33s) Ra xa dây

## 06 • Quy tắc nắm tay phải
Để nhớ chiều của vòng đó, hãy tưởng tượng tay phải đang nắm dây. Ngón cái duỗi theo chiều dòng điện quy ước. Các ngón còn lại khum theo chiều đường sức từ. Thử áp dụng ngay cho hai chiếc la bàn ở hai phía đối diện của dây. Cùng một dòng điện nhưng hướng trường tại hai chỗ lại ngược nhau.
Lớp hình  righthand (0.00s) Quy tắc nắm tay phải → two (10.87s) Hai phía của dây

## 07 • Tổng hai từ trường
Vậy tại sao ở đầu video, kim chỉ lệch một góc rồi dừng, thay vì quay hẳn một góc vuông? Trái Đất vẫn ở đó. Kim la bàn lựa theo tổng tác dụng của các từ trường tại chỗ. Nếu bạn muốn biết riêng sợi dây đóng góp bao nhiêu, chính góc lệch so với vạch Bắc lúc đầu lại trở thành một số đo hữu ích.
Lớp hình  why (0.00s) Lệch một góc rồi dừng → sum (5.61s) Tổng hai từ trường → angle (11.35s) Góc lệch là phép đo

Ghi chú số liệu: Góc lệch của kim: Không nêu số; kim lệch một góc nhỏ hơn 90°. 
Nhạc bí ẩn ở câu hỏi mở, khám phá ở giải thích, nhẹ nhàng ở kết. Âm điểm nhỏ khi đổi lớp hình. Quyền tư liệu: assets/CREDIT.txt.
