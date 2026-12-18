# 035 • Helium hay nitrogen có hạt chạy nhanh hơn ở cùng nhiệt độ?
Bố cục dọc. Tiêu đề cảnh trên, thí nghiệm mô phỏng và phép đo ở giữa, kết luận hoặc công thức dưới, giữ vùng phụ đề. Hổ phách là nóng, lam là lạnh. Hình tự dựng bằng code, số liệu minh họa theo kịch bản. Mốc lấy theo WAV thật.
Hình dự kiến trong bản lời: Hai hộp helium và nitrogen ở cùng T. Phân bố tốc độ với thước chung, đánh dấu tốc độ căn quân phương.

## 01 • Cuộc đua hai quả bóng
Trong một quả bóng là helium. Quả còn lại chứa nitrogen. Cả hai nằm cạnh nhau suốt buổi và nhiệt kế báo cùng nhiệt độ. Nếu có thể mở một cuộc đua giữa các hạt khí trong hai quả bóng, đội nào sẽ nhanh hơn? Cẩn thận nhé, câu trả lời còn phụ thuộc vào cách bạn chọn người thi.
Lớp hình  two_balloons (0.00s) Helium và nitrogen → race (7.61s) Cuộc đua

## 02 • Một cặp ngẫu nhiên
Mình rút ngẫu nhiên một nguyên tử helium và một phân tử nitrogen. Nhấn nút chạy chậm, hạt nhẹ hơn đang bay vèo qua màn hình thì bất ngờ đổi hướng sau một cú va chạm. Hạt nặng hơn vừa nhận thêm năng lượng, có lúc lại vượt lên. Từ duy nhất một cặp, ta khó lòng trao cúp cho cả đội.
Lớp hình  pair_slow (0.00s) Một cặp ngẫu nhiên → pair_hint (15.09s) Một cặp chưa đủ

## 03 • Đo cả đám đông
Thay vì theo hai hạt, hãy đo độ lớn vận tốc của rất nhiều hạt tại cùng một thời điểm. Mỗi hạt được xếp vào một ô theo khoảng tốc độ. Khi các cột hiện ra, bạn thấy hai dải rộng chồng lên nhau một phần. Ngay bên trong một bình khí đang cân bằng nhiệt, các hạt cũng không hề chạy cùng tốc độ.
Lớp hình  crowd (0.00s) Đo rất nhiều hạt → hist (9.05s) Hai phân bố tốc độ

## 04 • Nhiệt độ cho biết gì
Mấu chốt nằm ở thứ mà nhiệt độ cho ta biết. Trong mô hình khí lí tưởng, ở cùng nhiệt độ tuyệt đối, động năng tịnh tiến trung bình của một hạt là như nhau cho hai đội.
Lớp hình  ke_equal (0.00s) Nhiệt độ cho biết gì

## 05 • Nhẹ thì phải nhanh
Nhưng động năng tịnh tiến lại phụ thuộc cả khối lượng lẫn bình phương tốc độ. Hạt nhẹ cần chuyển động nhanh hơn về mặt thống kê để đạt cùng giá trị ấy. Nếu khối lượng chỉ còn một phần tư thì tốc độ đặc trưng cần tăng gấp đôi để bù lại.
Lớp hình  ke_mv (0.00s) Nhẹ thì phải nhanh → quarter (9.97s) Một phần tư khối lượng

## 06 • Căn của bảy
Ta dùng một cách tính gọn. Bình phương tốc độ từng hạt, lấy trung bình rồi khai căn. Phân tử nitrogen nặng khoảng gấp bảy lần nguyên tử helium. Vì thế tốc độ tính theo cách vừa rồi của helium lớn gấp căn bậc hai của bảy, tức khoảng hai phẩy sáu lần. Trên biểu đồ, đường của helium vươn xa hơn về bên phải.
Lớp hình  rms (0.00s) Tốc độ căn quân phương → ratio7 (5.29s) Căn bậc hai của 7 → hist_rms (16.61s) Helium vươn xa

## 07 • Nhiệt kế vẫn như nhau
Nếu bây giờ đặt thêm một nhiệt kế vào bình helium, bạn vẫn nhận đúng số đo như bình nitrogen. Chuyển động quay của phân tử nitrogen còn có thể góp vào nội năng, nên ta đã cẩn thận chỉ so phần tịnh tiến.
Lớp hình  thermo_eq (0.00s) Nhiệt kế như nhau → rotate (6.23s) Chỉ so phần tịnh tiến

## 08 • Đội thắng, hạt bất ngờ
Cuộc đua có đội thắng rõ khi xét cả đám đông, còn với hai hạt chọn ngẫu nhiên lúc đầu, một cú vượt bất ngờ vẫn hoàn toàn có thể xảy ra.
Lớp hình  finish (0.00s) Đội thắng, hạt bất ngờ

Ghi chú số liệu: M(N₂)/M(He) = 28/4 = 7; v_rms(He)/v_rms(N₂) = √7 ≈ 2,65. Chỉ so động năng tịnh tiến.
Nhạc bí ẩn ở câu hỏi mở, khám phá ở giải thích, nhẹ nhàng ở kết. Âm điểm nhỏ khi đổi lớp hình. Quyền tư liệu: assets/CREDIT.txt.
