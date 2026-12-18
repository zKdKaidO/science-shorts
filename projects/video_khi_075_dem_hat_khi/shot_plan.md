# Bình khí nặng gấp bảy có chứa nhiều hạt hơn không?

**Bản nháp chờ duyệt lời.** Sáu khung đã có mã. Mốc tương đối trong từng khung tính theo 3,453 tiếng/giây. Chưa thu âm, chưa dựng hoặc kiểm tra video.

## Ý khoa học

Mỗi bình 1 L ở 100 kPa, 300 K. pV = 100 J. n ≈ 0,040 mol, N ≈ 2,4 × 10²² hạt. Với M làm tròn 4 và 28 g/mol, khối lượng 0,16 và 1,12 g. Phân biệt số hạt với số nguyên tử.

- [Phương trình trạng thái và đơn vị, OpenStax](https://openstax.org/books/chemistry-2e/pages/9-2-relating-pressure-volume-amount-and-temperature-the-ideal-gas-law)
- [Mô hình phân tử, OpenStax](https://openstax.org/books/university-physics-volume-2/pages/2-summary)

## Phương án hình và chữ

Mô hình hai bình giống nhau và màn cân đã trừ bì. Ảnh hai bình thật không cho thấy số hạt hay cấu tạo từng hạt.

Helium xanh, nitrogen cam. Số chấm minh họa theo nhóm, một cặp cùng màu biểu diễn phân tử. Các bước đổi đơn vị giữ nguyên vị trí trên bảng.

Khung dọc 1080 × 1920. Nền tối, tiêu đề phía trên, mô hình ở giữa, công thức ở y = 1128, cụm chữ ở y = 1356. Dấu mốc tiến độ không chứa mã đề. Tối đa hai dòng một cụm. Khi thu, mỗi lần đổi hình bám theo cụm mở đầu tương ứng.

Nguồn hình và quyền sử dụng ở [CREDIT.txt](assets/CREDIT.txt). Lời gốc trong [script.txt](script.txt), chữ chia theo nghĩa ở [phu_de.json](phu_de.json), các bước hiển thị ở [nhip_hinh.json](nhip_hinh.json). Chỉ số cụm trong JSON tính từ 0, bảng dưới đếm từ 1.

## 0:00 – 0:19 · Cân hai bình khí

**Lời chờ duyệt**

Trên bàn có hai bình giống hệt nhau, mỗi bình chứa đúng một lít khí. Mình đã trừ đi khối lượng vỏ bình. Bên trái là helium, bên phải là nitrogen. Số đo bên nitrogen lớn gần gấp bảy lần. Nếu mỗi hạt khí được tính là một, bạn có dám cá bình nặng hơn cũng chứa số hạt nhiều gấp bảy lần không?

Hai bình trên hai cân. Nặng hơn, nhiều hạt hơn?.

| Giây trong khung | Cụm đầu | Hình và thao tác | Bảng giải |
|---|---:|---|---|
| 0.0 – 9.0 | 1 | Hai bình một lít · `weigh` | Đã trừ khối lượng vỏ |
| 9.0 – 18.5 | 6 | Nặng hơn, nhiều hạt hơn? · `heavy` | 1,12 g ÷ 0,16 g ≈ 7 |

Âm dự kiến · bi_an • pop tại 9.0 s khi chuyển sang “Nặng hơn, nhiều hạt hơn?”.

Khi kiểm hình, xem hai phía mốc đảo cảnh và giữ trọn câu “Số đo bên nitrogen lớn gần gấp bảy lần.” cùng hình kết.

## 0:19 – 0:38 · Mở đồng hồ

**Lời chờ duyệt**

Trước khi đếm, mình mở hai chiếc đồng hồ lúc đầu đã che đi. Áp suất tuyệt đối của cả hai bình đều là một trăm kilopascal. Nhiệt độ cùng bằng ba trăm kelvin. Bây giờ ta có đủ ba dữ kiện, áp suất, thể tích và nhiệt độ. Nếu coi hai khí là lí tưởng, chỉ ba con số ấy đã đủ để tính số hạt.

Hiện lần lượt V, p, T. Có thể đếm gián tiếp.

| Giây trong khung | Cụm đầu | Hình và thao tác | Bảng giải |
|---|---:|---|---|
| 0.0 – 4.1 | 1 | Mở đồng hồ · `gauges` | Cùng thể tích 1 L |
| 4.1 – 7.8 | 3 | Áp suất tuyệt đối · `pressure` | Cả hai cùng 100 kPa |
| 7.8 – 14.2 | 5 | Đọc nhiệt kế · `temperature` | Cả hai cùng 300 K |
| 14.2 – 19.4 | 8 | Có thể đếm gián tiếp · `count` | $N=\frac{pV}{k_B T}$ |

Âm dự kiến · bi_an • không thêm hiệu ứng điểm.

Khi kiểm hình, xem hai phía mốc đảo cảnh và giữ trọn câu “Nếu coi hai khí là lí tưởng,” cùng hình kết.

## 0:38 – 1:00 · Từ một lít đến số mol

**Lời chờ duyệt**

Mình sẽ tính số mol trước. Một trăm kilopascal là một trăm nghìn pascal. Một lít bằng một phần nghìn mét khối. Nhân hai số ấy với nhau, ta được một trăm joule. Tiếp theo, lấy hằng số khí xấp xỉ tám phẩy ba một, nhân với nhiệt độ ba trăm kelvin. Lấy một trăm chia cho kết quả vừa tính, ta được khoảng không phẩy không bốn mol. Cả hai bình đều như vậy.

Bảng tính từ pV tới số mol. Cả hai cùng số mol.

| Giây trong khung | Cụm đầu | Hình và thao tác | Bảng giải |
|---|---:|---|---|
| 0.0 – 4.1 | 1 | Đổi đơn vị · `units` | 100 kPa = 100 000 Pa |
| 4.1 – 6.4 | 3 | Đổi thể tích · `litre` | 1 L = 0,001 m³ |
| 6.4 – 9.6 | 4 | Nhân áp suất với thể tích · `pv` | 100 000 × 0,001 = 100 J |
| 9.6 – 15.1 | 6 | Tính tích ở mẫu số · `rt` | 8,31 × 300 = 2 493 J/mol |
| 15.1 – 21.7 | 8 | Cả hai cùng số mol · `mol` | $n=\frac{pV}{RT}=\frac{100}{2493}\approx0{,}040\ \mathrm{mol}$ |

Âm dự kiến · kham_pha • tick tại 4.1 s khi chuyển sang “Đổi thể tích”.

Khi kiểm hình, xem hai phía mốc đảo cảnh và giữ trọn câu “Lấy một trăm chia cho kết quả vừa tính,” cùng hình kết.

## 1:00 – 1:20 · Đếm từng hạt

**Lời chờ duyệt**

Một mol chứa khoảng sáu phẩy không hai nhân mười mũ hai mươi ba hạt. Nhân với số mol vừa tính, mỗi bình có khoảng hai phẩy bốn nhân mười mũ hai mươi hai hạt khí. Bây giờ hãy phóng to từng hạt một. Bên helium, mỗi hạt là một nguyên tử riêng lẻ. Bên nitrogen, mỗi hạt lại là một phân tử gồm hai nguyên tử liên kết với nhau.

Từ số mol tới số hạt, phóng to. Nhìn vào từng hạt.

| Giây trong khung | Cụm đầu | Hình và thao tác | Bảng giải |
|---|---:|---|---|
| 0.0 – 4.3 | 1 | Một mol có bao nhiêu hạt? · `avog` | $N_A\approx6{,}02\times10^{23}\ \mathrm{mol}^{-1}$ |
| 4.3 – 10.4 | 2 | Nhân với số mol · `many` | $0{,}040\times6{,}02\times10^{23}\approx2{,}4\times10^{22}$ |
| 10.4 – 20.6 | 4 | Nhìn vào từng hạt · `zoom` | He là nguyên tử • N₂ là phân tử |

Âm dự kiến · kham_pha • không thêm hiệu ứng điểm.

Khi kiểm hình, xem hai phía mốc đảo cảnh và giữ trọn câu “Bây giờ hãy phóng to từng hạt một.” cùng hình kết.

## 1:20 – 1:40 · Quay lại bàn cân

**Lời chờ duyệt**

Vậy chiếc cân có sai không? Một mol helium nặng khoảng bốn gam. Một mol nitrogen nặng khoảng hai mươi tám gam. Nhân với cùng số mol, bên helium có khoảng không phẩy mười sáu gam, còn bên nitrogen có khoảng một phẩy mười hai gam. Lấy số lớn chia số nhỏ, ta được gần bảy. Hai bên cùng số hạt, nhưng từng hạt bên phải lại nặng hơn.

Trở về số đo đã trừ bì. So lại hai số trên cân.

| Giây trong khung | Cụm đầu | Hình và thao tác | Bảng giải |
|---|---:|---|---|
| 0.0 – 6.4 | 1 | Khối lượng mol · `mass` | He ≈ 4 g/mol • N₂ ≈ 28 g/mol |
| 6.4 – 10.4 | 4 | Nhân với số mol của He · `he` | 0,040 × 4 ≈ 0,16 g |
| 10.4 – 13.3 | 6 | Làm tương tự với N₂ · `n2` | 0,040 × 28 ≈ 1,12 g |
| 13.3 – 20.0 | 7 | So lại hai số trên cân · `heavy` | 1,12 ÷ 0,16 ≈ 7 |

Âm dự kiến · kham_pha • glass_ping tại 6.4 s khi chuyển sang “Nhân với số mol của He”.

Khi kiểm hình, xem hai phía mốc đảo cảnh và giữ trọn câu “Lấy số lớn chia số nhỏ,” cùng hình kết.

## 1:40 – 1:59 · Hạt hay nguyên tử?

**Lời chờ duyệt**

Đó là nguyên lí Avogadro. Cùng thể tích, cùng áp suất và cùng nhiệt độ, hai khí lí tưởng có cùng số hạt. Giờ mình đổi câu hỏi nhé. Nếu đếm từng nguyên tử, bình nào sẽ thắng? Cứ một chấm bên helium, ta thấy một cặp ở bên nitrogen. Bình nặng gần gấp bảy lại chỉ có số nguyên tử gấp đôi bình kia.

Đếm một nguyên tử và cặp nguyên tử. Nếu đếm nguyên tử.

| Giây trong khung | Cụm đầu | Hình và thao tác | Bảng giải |
|---|---:|---|---|
| 0.0 – 6.7 | 1 | Nguyên lí Avogadro · `count` | Cùng p, V, T → cùng số hạt |
| 6.7 – 11.0 | 4 | Đổi cách đếm · `zoom` | Đếm từng nguyên tử trong một hạt |
| 11.0 – 14.5 | 7 | Mỗi hạt gồm mấy nguyên tử? · `atoms` | 1 nguyên tử He • 2 nguyên tử N trong N₂ |
| 14.5 – 18.8 | 9 | Nếu đếm nguyên tử · `atoms` | N₂ có số nguyên tử gấp đôi |

Âm dự kiến · nhe_nhang • không thêm hiệu ứng điểm.

Khi kiểm hình, xem hai phía mốc đảo cảnh và giữ trọn câu “Bình nặng gần gấp bảy lại chỉ có số nguyên tử” cùng hình kết.

## Trước khi xuất bản

- Chờ duyệt lời. Giữ tên gốc theo phương pháp C, joule đọc “jun” và viết J. Dùng thiết lập xử lý âm v2 trong video.py. Chưa có audio thực để đo.
- Khi được phép thu, căn lại từng mốc lời v2. Phải nghe các cụm nội suy và mốc yếu. So chân âm tiết với nhịp hình và bước thay số.
- Xem dọc trên màn nhỏ, kiểm tra chính tả, dòng chữ, công thức, vị trí nhãn, ghi công, mức nhạc và hiệu ứng dưới giọng. Chạy preflight và kiểm định bản xuất sau khi có giọng và hình.
