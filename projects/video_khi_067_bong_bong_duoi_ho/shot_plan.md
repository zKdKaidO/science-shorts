# Bong bóng dưới hồ nở thêm bao nhiêu trên đường lên?

**Bản nháp chờ duyệt lời.** Sáu khung đã có mã. Mốc tương đối trong từng khung tính theo 3,453 tiếng/giây. Chưa thu âm, chưa dựng hoặc kiểm tra video.

## Ý khoa học

Bọt giữ nguyên lượng khí, gần cân bằng, bỏ qua sức căng bề mặt. Ở 10 m, p ≈ 100 + 100 = 200 kPa. Từ 290 K đến 300 K, thể tích 1 mL thành 2,07 mL. Nếu chỉ tăng gấp đôi thể tích thì đường kính tăng khoảng 26%. Khi thể tích tăng 2,07 lần, đường kính tăng khoảng 27%.

- [Áp suất trong chất lỏng, OpenStax](https://openstax.org/books/university-physics-volume-1/pages/14-1-fluids-density-and-pressure)
- [Phương trình trạng thái và đơn vị, OpenStax](https://openstax.org/books/chemistry-2e/pages/9-2-relating-pressure-volume-amount-and-temperature-the-ideal-gas-law)

## Phương án hình và chữ

Mô phỏng cắt dọc hồ và thước kẹp. Clip bọt tự nhiên có trao đổi khí, biến dạng và thay đổi khoảng cách camera, khó giữ cố định lượng khí và tỉ lệ.

Vàng là khí quyển, xanh là phần do cột nước. Bọt tròn so sánh ở cùng độ phóng đại. Thước sâu dùng cho tâm biểu tượng, bọt được phóng đại.

Khung dọc 1080 × 1920. Nền tối, tiêu đề phía trên, mô hình ở giữa, công thức ở y = 1128, cụm chữ ở y = 1356. Dấu mốc tiến độ không chứa mã đề. Tối đa hai dòng một cụm. Khi thu, mỗi lần đổi hình bám theo cụm mở đầu tương ứng.

Nguồn hình và quyền sử dụng ở [CREDIT.txt](assets/CREDIT.txt). Lời gốc trong [script.txt](script.txt), chữ chia theo nghĩa ở [phu_de.json](phu_de.json), các bước hiển thị ở [nhip_hinh.json](nhip_hinh.json). Chỉ số cụm trong JSON tính từ 0, bảng dưới đếm từ 1.

## 0:00 – 0:20 · Bọt khí đang lớn lên

**Lời chờ duyệt**

Một bọt khí nổi lên từ đáy hồ. Càng gần mặt nước, bọt càng phình to. Có phải nó vừa nuốt thêm không khí trên đường đi? Mình sẽ đánh dấu đúng một bọt, giả sử từ đầu đến cuối chẳng có phân tử khí nào đi vào hay thoát ra. Để xem chỉ riêng việc nổi lên gần mặt nước đã khiến nó lớn thêm bao nhiêu nhé.

Theo bọt từ dưới lên. Giữ nguyên số phân tử.

| Giây trong khung | Cụm đầu | Hình và thao tác | Bảng giải |
|---|---:|---|---|
| 0.0 – 7.8 | 1 | Bong bóng phình ra · `rise` | Áp suất giảm khi lên cao |
| 7.8 – 20.0 | 5 | Giữ nguyên số phân tử · `lock` | Theo dõi cùng một bọt khí |

Âm dự kiến · bi_an • pop tại 7.8 s khi chuyển sang “Giữ nguyên số phân tử”.

Khi kiểm hình, xem hai phía mốc đảo cảnh và giữ trọn câu “Mình sẽ đánh dấu đúng một bọt,” cùng hình kết.

## 0:20 – 0:40 · Hai phần áp suất

**Lời chờ duyệt**

Hãy nhìn thước đo bên cạnh bọt khí. Ở độ sâu mười mét trong nước ngọt, có hai phần sức ép cộng lại với nhau. Phần màu vàng là áp suất khí quyển, gần một trăm kilopascal. Phần màu xanh do cột nước phía trên, cũng gần một trăm kilopascal. Bỏ qua sức căng bề mặt, áp suất tuyệt đối trong bọt lúc này xấp xỉ hai trăm kilopascal.

Cố định thước và hai phần áp suất. Cộng hai phần áp suất.

| Giây trong khung | Cụm đầu | Hình và thao tác | Bảng giải |
|---|---:|---|---|
| 0.0 – 7.2 | 1 | Ở độ sâu 10 m · `depth` | Nước ngọt • Số liệu làm tròn |
| 7.2 – 10.7 | 4 | Sức ép của không khí · `air` | Khí quyển ≈ 100 kPa |
| 10.7 – 14.5 | 6 | Thêm cột nước 10 m · `water` | $\rho gh\approx100\ \mathrm{kPa}$ |
| 14.5 – 20.0 | 8 | Cộng hai phần áp suất · `sum` | 100 + 100 ≈ 200 kPa |

Âm dự kiến · bi_an • không thêm hiệu ứng điểm.

Khi kiểm hình, xem hai phía mốc đảo cảnh và giữ trọn câu “Bỏ qua sức căng bề mặt,” cùng hình kết.

## 0:40 – 0:59 · Từ đáy lên mặt hồ

**Lời chờ duyệt**

Bây giờ cho bọt nổi lên. Cột nước phía trên ngắn dần đi. Nhìn phần màu xanh đang co lại kìa. Ngay sát mặt hồ, phần ấy gần như biến mất. Còn phần màu vàng vẫn nguyên như cũ. Áp suất quanh bọt giảm từ hai trăm xuống còn một trăm kilopascal. Nói cách khác, sức ép của môi trường chỉ còn khoảng một nửa.

Cột xanh ngắn dần theo độ sâu. Áp suất giảm một nửa.

| Giây trong khung | Cụm đầu | Hình và thao tác | Bảng giải |
|---|---:|---|---|
| 0.0 – 6.1 | 1 | Cột nước ngắn dần · `climb` | Vạch xanh co lại theo độ sâu |
| 6.1 – 11.3 | 4 | Ngay dưới mặt hồ · `top` | 100 + 0 ≈ 100 kPa |
| 11.3 – 18.8 | 7 | Áp suất giảm một nửa · `half` | 100 ÷ 200 = 0,5 |

Âm dự kiến · kham_pha • tick tại 6.1 s khi chuyển sang “Ngay dưới mặt hồ”.

Khi kiểm hình, xem hai phía mốc đảo cảnh và giữ trọn câu “Áp suất quanh bọt giảm từ hai trăm” cùng hình kết.

## 0:59 – 1:21 · Thêm nhiệt độ

**Lời chờ duyệt**

Nếu nhiệt độ giữ nguyên, áp suất giảm một nửa thì thể tích tăng gấp đôi. Một bọt khí một mililít sẽ thành hai mililít. Nhưng giả sử nước sát đáy mát hơn nước trên mặt. Khí trong bọt kịp ấm lên từ hai trăm chín mươi đến ba trăm kelvin. Ta lấy hai mililít vừa rồi, nhân thêm với ba trăm chia cho hai trăm chín mươi. Kết quả xấp xỉ hai phẩy không bảy mililít.

Đặt hai bọt cùng thang đo. Thêm hệ số nhiệt độ.

| Giây trong khung | Cụm đầu | Hình và thao tác | Bảng giải |
|---|---:|---|---|
| 0.0 – 4.6 | 1 | Nếu nhiệt độ không đổi · `boyle` | $p_1V_1=p_2V_2$ |
| 4.6 – 7.2 | 3 | Thể tích tăng gấp đôi · `double` | $V_2=1\times\frac{200}{100}=2\ \mathrm{mL}$ |
| 7.2 – 14.8 | 4 | Nếu bọt ấm lên · `warm` | $\frac{p_1V_1}{T_1}=\frac{p_2V_2}{T_2}$ |
| 14.8 – 22.3 | 7 | Thêm hệ số nhiệt độ · `adjust` | $V_2=2\times\frac{300}{290}\approx2{,}07\ \mathrm{mL}$ |

Âm dự kiến · kham_pha • không thêm hiệu ứng điểm.

Khi kiểm hình, xem hai phía mốc đảo cảnh và giữ trọn câu “Ta lấy hai mililít vừa rồi,” cùng hình kết.

## 1:21 – 1:40 · Đo đường kính

**Lời chờ duyệt**

Khoan, nếu đo trên phim, bạn có thấy bọt rộng ra gấp đôi đâu? Thứ chiếc thước đo được là đường kính. Thể tích hình cầu tỉ lệ với lập phương đường kính. Thử lấy trường hợp thể tích tăng đúng gấp đôi. Lấy căn bậc ba của hai, ta được khoảng một phẩy hai sáu. Đường kính chỉ tăng khoảng hai mươi sáu phần trăm.

Đường kính qua tâm, đối chiếu thể tích. Tăng bao nhiêu phần trăm?.

| Giây trong khung | Cụm đầu | Hình và thao tác | Bảng giải |
|---|---:|---|---|
| 0.0 – 6.4 | 1 | Thước đang đo gì? · `diameter` | Đường kính khác thể tích |
| 6.4 – 12.5 | 4 | Quan hệ của hình cầu · `cube` | $V=\frac{\pi d^3}{6}$ |
| 12.5 – 16.2 | 6 | Thể tích gấp đúng hai lần · `root` | $\frac{d_2}{d_1}=\sqrt[3]{2}\approx1{,}26$ |
| 16.2 – 19.1 | 8 | Tăng bao nhiêu phần trăm? · `percent` | (1,26 − 1) × 100 % = 26 % |

Âm dự kiến · kham_pha • glass_ping tại 6.4 s khi chuyển sang “Quan hệ của hình cầu”.

Khi kiểm hình, xem hai phía mốc đảo cảnh và giữ trọn câu “Đường kính chỉ tăng khoảng hai mươi sáu phần trăm.” cùng hình kết.

## 1:40 – 2:01 · Bọt thật khác gì?

**Lời chờ duyệt**

Với bọt vừa nổi lên vừa ấm thêm lúc nãy, đường kính tăng khoảng hai mươi bảy phần trăm. Ngoài hồ, bọt thật có thể méo đi, nhập với bọt khác hoặc trao đổi khí với nước. Mình đã tạm bỏ qua những chuyện ấy. Vậy lần sau thấy một bọt khí lớn dần, hãy nhớ chiếc thước chỉ đo được một chiều, còn khí đang nở ra theo cả ba chiều.

Hai bọt nhập lại, trở về mô hình. Thước chỉ đo một chiều.

| Giây trong khung | Cụm đầu | Hình và thao tác | Bảng giải |
|---|---:|---|---|
| 0.0 – 5.5 | 1 | Với thể tích gấp 2,07 lần · `real` | $\sqrt[3]{2{,}07}\approx1{,}27$ |
| 5.5 – 13.0 | 3 | Bọt thực có thể nhập lại · `merge` | Lúc này lượng khí có thể thay đổi |
| 13.0 – 20.9 | 6 | Thước chỉ đo một chiều · `diameter` | Thể tích phụ thuộc cả ba chiều |

Âm dự kiến · nhe_nhang • không thêm hiệu ứng điểm.

Khi kiểm hình, xem hai phía mốc đảo cảnh và giữ trọn câu “Vậy lần sau thấy một bọt khí lớn dần,” cùng hình kết.

## Trước khi xuất bản

- Chờ duyệt lời. Giữ tên gốc theo phương pháp C, joule đọc “jun” và viết J. Dùng thiết lập xử lý âm v2 trong video.py. Chưa có audio thực để đo.
- Khi được phép thu, căn lại từng mốc lời v2. Phải nghe các cụm nội suy và mốc yếu. So chân âm tiết với nhịp hình và bước thay số.
- Xem dọc trên màn nhỏ, kiểm tra chính tả, dòng chữ, công thức, vị trí nhãn, ghi công, mức nhạc và hiệu ứng dưới giọng. Chạy preflight và kiểm định bản xuất sau khi có giọng và hình.
