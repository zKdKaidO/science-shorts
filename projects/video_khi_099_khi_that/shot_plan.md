# Nén khí đến đâu thì công thức trong sách bắt đầu lệch?

**Bản nháp chờ duyệt lời.** Sáu khung đã có mã. Mốc tương đối trong từng khung tính theo 3,453 tiếng/giây. Chưa thu âm, chưa dựng hoặc kiểm tra video.

## Ý khoa học

Đường Z theo p ở nhiệt độ cố định mang tính định tính. Z = pV/(nRT). Vạch 1 ứng với khí lí tưởng. Dải 0,98–1,02 là ví dụ ngưỡng sai lệch 2% tính theo giá trị lí tưởng, không phải giới hạn cho mọi khí.

- [Hệ số nén của khí thực, OpenStax](https://openstax.org/books/chemistry-2e/pages/9-6-non-ideal-gas-behavior)
- [Phương trình trạng thái và đơn vị, OpenStax](https://openstax.org/books/chemistry-2e/pages/9-2-relating-pressure-volume-amount-and-temperature-the-ideal-gas-law)

## Phương án hình và chữ

Ví dụ định tính không gán số đo giả định cho một thí nghiệm thật. Dùng piston, mô hình tương tác và đồ thị cùng quy ước.

Đường vàng là Z = 1, dải xanh là ngưỡng tự chọn. Áp suất tăng về bên phải. Phóng đại trục tung khi xét sai lệch nhỏ.

Khung dọc 1080 × 1920. Nền tối, tiêu đề phía trên, mô hình ở giữa, công thức ở y = 1128, cụm chữ ở y = 1356. Dấu mốc tiến độ không chứa mã đề. Tối đa hai dòng một cụm. Khi thu, mỗi lần đổi hình bám theo cụm mở đầu tương ứng.

Nguồn hình và quyền sử dụng ở [CREDIT.txt](assets/CREDIT.txt). Lời gốc trong [script.txt](script.txt), chữ chia theo nghĩa ở [phu_de.json](phu_de.json), các bước hiển thị ở [nhip_hinh.json](nhip_hinh.json). Chỉ số cụm trong JSON tính từ 0, bảng dưới đếm từ 1.

## 0:00 – 0:18 · Đồng hồ và máy tính

**Lời chờ duyệt**

Trong phòng thí nghiệm, bạn nén một bình khí. Đồng hồ báo một con số, còn công thức vừa học lại cho một con số khác. Bạn kiểm tra nhiệt kế, đọc lại thể tích, thử cả đồng hồ áp suất. Tất cả vẫn hoạt động tốt. Vậy nén đến mức nào thì mô hình khí lí tưởng bắt đầu sai đáng kể?

Piston cạnh hai kết quả. Giới hạn của mô hình.

| Giây trong khung | Cụm đầu | Hình và thao tác | Bảng giải |
|---|---:|---|---|
| 0.0 – 7.5 | 1 | Hai kết quả khác nhau · `discrepancy` | Đồng hồ đo và phép tính lí tưởng |
| 7.5 – 13.6 | 4 | Sai ở đâu? · `check` | Kiểm tra nhiệt độ, thể tích và áp suất |
| 13.6 – 18.2 | 7 | Giới hạn của mô hình · `model` | $p_{\mathrm{lt}}=\frac{nRT}{V}$ |

Âm dự kiến · bi_an • pop tại 7.5 s khi chuyển sang “Sai ở đâu?”.

Khi kiểm hình, xem hai phía mốc đảo cảnh và giữ trọn câu “Vậy nén đến mức nào” cùng hình kết.

## 0:18 – 0:40 · Mô hình hạt điểm

**Lời chờ duyệt**

Hãy nhìn hai hạt khí trên màn hình. Mình vẽ chúng như hai chấm nhỏ. Khi chúng ở rất xa nhau, kích thước của mỗi hạt nhỏ đến mức ta có thể bỏ qua khi so với khoảng cách giữa hai hạt. Ta cũng tạm bỏ qua lực hút và lực đẩy giữa những lần va chạm. Đó là hai cách đơn giản hóa giúp công thức khí lí tưởng trở nên gọn như vậy.

Phóng to kích thước hạt. Giữa hai lần va chạm.

| Giây trong khung | Cụm đầu | Hình và thao tác | Bảng giải |
|---|---:|---|---|
| 0.0 – 8.4 | 1 | Những hạt cách xa nhau · `sparse` | Kích thước nhỏ so với khoảng cách |
| 8.4 – 12.2 | 5 | Bỏ qua thể tích riêng · `point` | Xem mỗi hạt như một điểm |
| 12.2 – 21.7 | 7 | Giữa hai lần va chạm · `ideal` | Bỏ qua lực tương tác |

Âm dự kiến · bi_an • không thêm hiệu ứng điểm.

Khi kiểm hình, xem hai phía mốc đảo cảnh và giữ trọn câu “Ta cũng tạm bỏ qua lực hút và lực đẩy” cùng hình kết.

## 0:40 – 1:01 · Vạch chuẩn bằng một

**Lời chờ duyệt**

Bây giờ giữ nguyên lượng khí và nhiệt độ, rồi nén thật chậm. Tại mỗi vị trí piston, mình so áp suất đo được với áp suất lí tưởng tính cho cùng thể tích ấy. Lấy số đo chia cho kết quả tính toán, ta được một tỉ số gọi là hệ số nén. Nếu hai bên khớp nhau, tỉ số bằng một. Mình kẻ một đường ngang ngay tại vạch này.

Piston nén rồi chuyển sang trục Z. Vạch chuẩn lí tưởng.

| Giây trong khung | Cụm đầu | Hình và thao tác | Bảng giải |
|---|---:|---|---|
| 0.0 – 3.8 | 1 | Nén chậm, giữ nhiệt độ · `compress` | Cùng lượng khí và nhiệt độ |
| 3.8 – 10.1 | 3 | So tại cùng thể tích · `compare` | $p_{\mathrm{lt}}=\frac{nRT}{V}$ |
| 10.1 – 15.6 | 6 | Hệ số nén · `z` | $Z=\frac{p}{p_{\mathrm{lt}}}=\frac{pV}{nRT}$ |
| 15.6 – 20.9 | 8 | Vạch chuẩn lí tưởng · `line` | Nếu p đo bằng p tính, Z = 1 |

Âm dự kiến · kham_pha • tick tại 3.8 s khi chuyển sang “So tại cùng thể tích”.

Khi kiểm hình, xem hai phía mốc đảo cảnh và giữ trọn câu “Nếu hai bên khớp nhau,” cùng hình kết.

## 1:01 – 1:21 · Khi lực hút chiếm ưu thế

**Lời chờ duyệt**

Với một số khí ở nhiệt độ phù hợp, khi các phân tử xích lại gần nhau, lực hút bắt đầu thể hiện rõ. Hãy nhìn hạt sắp đập vào thành bình. Những hạt phía trong có thể kéo nó lại, khiến lực ép lên thành nhỏ hơn dự đoán. Áp suất đo được thấp hơn áp suất lí tưởng. Thế là đường cong võng xuống dưới vạch một.

Từ vách tới phần lõm. Đường cong võng xuống.

| Giây trong khung | Cụm đầu | Hình và thao tác | Bảng giải |
|---|---:|---|---|
| 0.0 – 7.0 | 1 | Khi lực hút đáng kể · `attract` | Ví dụ ở một nhiệt độ nhất định |
| 7.0 – 14.5 | 4 | Hạt chuẩn bị chạm thành · `wall` | Những hạt phía sau kéo lại |
| 14.5 – 20.0 | 7 | Đường cong võng xuống · `dip` | Áp suất thấp hơn dự đoán • Z < 1 |

Âm dự kiến · kham_pha • không thêm hiệu ứng điểm.

Khi kiểm hình, xem hai phía mốc đảo cảnh và giữ trọn câu “Áp suất đo được thấp hơn áp suất lí tưởng.” cùng hình kết.

## 1:21 – 1:40 · Khi các hạt quá gần

**Lời chờ duyệt**

Tiếp tục nén, các hạt đã sát nhau. Lúc này thử thay những chấm nhỏ ban đầu bằng các quả cầu có kích thước rõ ràng. Tâm của một hạt đâu thể tùy ý chui vào giữa một hạt khác. Ép chúng quá gần, lực đẩy tăng rất mạnh. Áp suất có thể tăng nhanh hơn công thức dự đoán, và đường cong vượt lên trên vạch một.

Từ hai hạt gần tới nhánh đi lên. Đường cong vượt vạch một.

| Giây trong khung | Cụm đầu | Hình và thao tác | Bảng giải |
|---|---:|---|---|
| 0.0 – 7.5 | 1 | Khi khoảng cách thu hẹp · `crowd` | Các hạt có kích thước hữu hạn |
| 7.5 – 14.2 | 4 | Không gian bị giới hạn · `repel` | Tương tác đẩy tăng mạnh ở gần |
| 14.2 – 19.7 | 7 | Đường cong vượt vạch một · `high` | Áp suất cao hơn dự đoán • Z > 1 |

Âm dự kiến · kham_pha • glass_ping tại 7.5 s khi chuyển sang “Không gian bị giới hạn”.

Khi kiểm hình, xem hai phía mốc đảo cảnh và giữ trọn câu “Áp suất có thể tăng nhanh hơn công thức dự đoán,” cùng hình kết.

## 1:40 – 2:06 · Chọn mức sai lệch

**Lời chờ duyệt**

Vậy công thức dùng được đến áp suất nào? Thử chấp nhận sai lệch tối đa hai phần trăm so với dự đoán lí tưởng. Nếu tính ra một trăm mà đo được chín mươi chín, ta mới lệch một phần trăm. Đo được chín mươi bảy, ta đã lệch ba phần trăm, vượt mức vừa chọn. Đổi loại khí hay nhiệt độ, đường cong cũng đổi. Có khi khí còn hóa lỏng. Vì vậy chẳng có một mốc áp suất chung cho tất cả các khí.

Thu hẹp thang Z, so hai số đo và chuyển pha. Không có một mốc chung.

| Giây trong khung | Cụm đầu | Hình và thao tác | Bảng giải |
|---|---:|---|---|
| 0.0 – 7.2 | 1 | Dải sai lệch cho phép · `band` | 1 − 0,02 ≤ Z ≤ 1 + 0,02 |
| 7.2 – 12.2 | 4 | Nằm trong dải · `ok` | 99 ÷ 100 = 0,99 • Lệch 1 % |
| 12.2 – 16.5 | 6 | Vượt giới hạn đã chọn · `no` | 97 ÷ 100 = 0,97 • Lệch 3 % |
| 16.5 – 21.1 | 8 | Đổi điều kiện · `phase` | Có thể gặp chuyển pha |
| 21.1 – 25.2 | 10 | Không có một mốc chung · `varied` | Cần biết loại khí, nhiệt độ và sai số |

Âm dự kiến · nhe_nhang • không thêm hiệu ứng điểm.

Khi kiểm hình, xem hai phía mốc đảo cảnh và giữ trọn câu “Vì vậy chẳng có một mốc áp suất chung” cùng hình kết.

## Trước khi xuất bản

- Chờ duyệt lời. Giữ tên gốc theo phương pháp C, joule đọc “jun” và viết J. Dùng thiết lập xử lý âm v2 trong video.py. Chưa có audio thực để đo.
- Khi được phép thu, căn lại từng mốc lời v2. Phải nghe các cụm nội suy và mốc yếu. So chân âm tiết với nhịp hình và bước thay số.
- Xem dọc trên màn nhỏ, kiểm tra chính tả, dòng chữ, công thức, vị trí nhãn, ghi công, mức nhạc và hiệu ứng dưới giọng. Chạy preflight và kiểm định bản xuất sau khi có giọng và hình.
