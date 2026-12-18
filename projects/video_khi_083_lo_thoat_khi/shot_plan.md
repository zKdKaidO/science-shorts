# Rò qua một lỗ tí hon, bình nào mất nhiều khí hơn?

**Bản nháp chờ duyệt lời.** Sáu khung đã có mã. Mốc tương đối trong từng khung tính theo 3,453 tiếng/giây. Chưa thu âm, chưa dựng hoặc kiểm tra video.

## Ý khoa học

So lúc đầu qua lỗ nhỏ hơn nhiều quãng đường tự do trung bình, cùng p, T. Cùng tiết diện lỗ mỏng, phía nhận là chân không. He ra nhiều hạt hơn khoảng √(40/4) ≈ 3,16 lần. Ar mất khối lượng nhanh hơn khoảng 10/3,16 ≈ 3,16 lần.

- [Định luật Graham, OpenStax](https://openstax.org/books/chemistry-2e/pages/9-4-effusion-and-diffusion-of-gases)
- [Áp suất và chuyển động phân tử, OpenStax](https://openstax.org/books/university-physics-volume-2/pages/2-2-pressure-temperature-and-rms-speed)

## Phương án hình và chữ

Lỗ có kích thước rất nhỏ so với quãng đường tự do trung bình. Dùng sơ đồ vì lỗ thật và thông lượng hạt không thể phân biệt trên ảnh thông thường.

Helium xanh, argon cam. Phóng đại lỗ và kích cỡ hạt. So tốc độ đầu tại cùng tiết diện, không suy ra thời gian xả cạn.

Khung dọc 1080 × 1920. Nền tối, tiêu đề phía trên, mô hình ở giữa, công thức ở y = 1128, cụm chữ ở y = 1356. Dấu mốc tiến độ không chứa mã đề. Tối đa hai dòng một cụm. Khi thu, mỗi lần đổi hình bám theo cụm mở đầu tương ứng.

Nguồn hình và quyền sử dụng ở [CREDIT.txt](assets/CREDIT.txt). Lời gốc trong [script.txt](script.txt), chữ chia theo nghĩa ở [phu_de.json](phu_de.json), các bước hiển thị ở [nhip_hinh.json](nhip_hinh.json). Chỉ số cụm trong JSON tính từ 0, bảng dưới đếm từ 1.

## 0:00 – 0:20 · Hai bình cùng áp suất

**Lời chờ duyệt**

Hai bình khí đang đặt trên hai chiếc cân. Bên trái là helium, bên phải là argon. Cả hai bình cùng thể tích, cùng áp suất và cùng nhiệt độ. Trên mỗi bình có một lỗ cực nhỏ như nhau, dẫn ra vùng chân không. Khi mở hai lỗ cùng lúc, bình nào sẽ mất khí nhanh hơn nhỉ? Câu trả lời còn tùy bạn đang nhìn vào đâu.

Toàn cảnh hai kênh thoát. Bình nào mất khí nhanh hơn?.

| Giây trong khung | Cụm đầu | Hình và thao tác | Bảng giải |
|---|---:|---|---|
| 0.0 – 8.7 | 1 | Cùng điều kiện ban đầu · `both` | Cùng áp suất, thể tích và nhiệt độ |
| 8.7 – 14.8 | 5 | Mở hai lỗ như nhau · `gates` | Cùng thông sang chân không |
| 14.8 – 20.0 | 8 | Bình nào mất khí nhanh hơn? · `race` | Đếm hạt hay đo khối lượng? |

Âm dự kiến · bi_an • pop tại 8.7 s khi chuyển sang “Mở hai lỗ như nhau”.

Khi kiểm hình, xem hai phía mốc đảo cảnh và giữ trọn câu “bình nào sẽ mất khí nhanh hơn nhỉ?” cùng hình kết.

## 0:20 – 0:40 · Lỗ nhỏ đến đâu?

**Lời chờ duyệt**

Hãy phóng to một lỗ. Trước khi đụng hạt khác, một hạt khí bay được một quãng đường nào đó. Quãng đường ấy lúc dài, lúc ngắn. Đo nhiều lần rồi lấy trung bình, ta gọi đó là quãng đường tự do trung bình. Lỗ đang xét nhỏ hơn rất nhiều so với quãng đó. Vách lại rất mỏng. Một hạt bay trúng cửa có thể đi thẳng ra ngoài.

Đường gấp khúc, phóng to lỗ. Lỗ nhỏ trên vách mỏng.

| Giây trong khung | Cụm đầu | Hình và thao tác | Bảng giải |
|---|---:|---|---|
| 0.0 – 7.8 | 1 | Giữa hai lần va chạm · `track` | Mỗi đoạn là một lần bay tự do |
| 7.8 – 12.7 | 5 | Quãng đường tự do trung bình · `free` | Lấy trung bình nhiều đoạn |
| 12.7 – 20.3 | 7 | Lỗ nhỏ trên vách mỏng · `gate` | Lỗ rất nhỏ so với quãng bay tự do |

Âm dự kiến · bi_an • không thêm hiệu ứng điểm.

Khi kiểm hình, xem hai phía mốc đảo cảnh và giữ trọn câu “Lỗ đang xét nhỏ hơn rất nhiều so với quãng đó.” cùng hình kết.

## 0:40 – 1:00 · Gác bên cửa

**Lời chờ duyệt**

Bây giờ hãy tưởng tượng bạn đang đứng gác bên cửa. Những hạt khí trong phòng bay tứ phía, chạm vào tường rồi bật trở lại. Thỉnh thoảng mới có một hạt trúng lỗ. Muốn biết trong một giây có bao nhiêu hạt đi qua, ta cần biết trong phòng có bao nhiêu hạt trên mỗi đơn vị thể tích, và chúng di chuyển nhanh đến mức nào.

Nhìn dọc vách tới chân không. Hai yếu tố.

| Giây trong khung | Cụm đầu | Hình và thao tác | Bảng giải |
|---|---:|---|---|
| 0.0 – 7.5 | 1 | Quan sát từ cửa · `gate` | Mỗi lần qua cửa tính một hạt |
| 7.5 – 13.0 | 4 | Chỉ một số hạt lọt qua · `escape` | Hạt bay đúng hướng sẽ thoát ra |
| 13.0 – 19.7 | 6 | Hai yếu tố · `race` | Mật độ hạt và tốc độ trung bình |

Âm dự kiến · kham_pha • tick tại 7.5 s khi chuyển sang “Chỉ một số hạt lọt qua”.

Khi kiểm hình, xem hai phía mốc đảo cảnh và giữ trọn câu “ta cần biết trong phòng có bao nhiêu hạt” cùng hình kết.

## 1:00 – 1:18 · Hạt nào nhanh hơn?

**Lời chờ duyệt**

Lúc đầu, hai khí lí tưởng cùng áp suất và nhiệt độ, nên trong mỗi mét khối đều có cùng số hạt. Nhưng một nguyên tử argon nặng gần gấp mười lần một nguyên tử helium. Ở cùng nhiệt độ, tốc độ trung bình của helium lớn hơn. Vì thế, mỗi giây, chúng có nhiều cơ hội hơn để gặp đúng cái lỗ.

So mật độ và vận tốc. Cùng nhiệt độ.

| Giây trong khung | Cụm đầu | Hình và thao tác | Bảng giải |
|---|---:|---|---|
| 0.0 – 6.4 | 1 | Số hạt trên mỗi mét khối · `same` | $\frac{N}{V}=\frac{p}{k_B T}$ |
| 6.4 – 10.4 | 3 | Hai nguyên tử khác nhau · `mass` | Ar nặng gần gấp 10 lần He |
| 10.4 – 18.2 | 5 | Cùng nhiệt độ · `speed` | Hạt He bay nhanh hơn về trung bình |

Âm dự kiến · kham_pha • không thêm hiệu ứng điểm.

Khi kiểm hình, xem hai phía mốc đảo cảnh và giữ trọn câu “Ở cùng nhiệt độ,” cùng hình kết.

## 1:18 – 1:39 · Đếm hạt mỗi giây

**Lời chờ duyệt**

Định luật Graham cho ta con số cụ thể. Lấy khối lượng mol của argon là bốn mươi, chia cho của helium là bốn, được mười. Lấy căn bậc hai của mười, ta được khoảng ba phẩy mười sáu. Vậy nếu bên argon có một trăm hạt đi qua, thì trong cùng khoảng thời gian ban đầu ấy, bên helium có khoảng ba trăm mười sáu hạt, tính theo trung bình.

Hai thanh theo số hạt. So số hạt thoát lúc đầu.

| Giây trong khung | Cụm đầu | Hình và thao tác | Bảng giải |
|---|---:|---|---|
| 0.0 – 5.2 | 1 | Định luật Graham · `graham` | $\frac{r_{\mathrm{He}}}{r_{\mathrm{Ar}}}=\sqrt{\frac{M_{\mathrm{Ar}}}{M_{\mathrm{He}}}}$ |
| 5.2 – 7.5 | 3 | So khối lượng mol · `ratio` | 40 ÷ 4 ≈ 10 |
| 7.5 – 11.3 | 4 | Căn bậc hai của tỉ số · `root` | $\sqrt{10}\approx3{,}16$ |
| 11.3 – 20.6 | 6 | So số hạt thoát lúc đầu · `units` | 100 × 3,16 ≈ 316 hạt He |

Âm dự kiến · kham_pha • glass_ping tại 5.2 s khi chuyển sang “So khối lượng mol”.

Khi kiểm hình, xem hai phía mốc đảo cảnh và giữ trọn câu “Vậy nếu bên argon có một trăm hạt đi qua,” cùng hình kết.

## 1:39 – 2:00 · Đổi sang cân khối lượng

**Lời chờ duyệt**

Nhưng giờ nhìn xuống cân. Mỗi hạt argon nặng gấp mười, nên một trăm hạt argon nặng bằng khoảng một nghìn hạt helium. So một nghìn với ba trăm mười sáu, bên argon lại mất khối lượng nhanh hơn khoảng ba phẩy hai lần. Kết quả này chỉ áp dụng cho giai đoạn đầu với lỗ thoát cực nhỏ. Đếm hạt thì helium thắng. Đặt lên cân, argon mới là bên nhẹ đi nhanh hơn.

Chuyển sang cùng đơn vị khối lượng. Đếm và cân.

| Giây trong khung | Cụm đầu | Hình và thao tác | Bảng giải |
|---|---:|---|---|
| 0.0 – 3.2 | 1 | Đổi sang đơn vị khối lượng · `mass` | 1 hạt Ar ≈ 10 hạt He về khối lượng |
| 3.2 – 6.7 | 3 | Quy về cùng một đơn vị · `convert` | 100 × 10 = 1 000 |
| 6.7 – 12.7 | 5 | So khối lượng mất đi · `loss` | 1 000 ÷ 316 ≈ 3,2 |
| 12.7 – 17.1 | 8 | Điều kiện áp dụng · `gates` | Thời điểm đầu • Lỗ cực nhỏ |
| 17.1 – 21.7 | 10 | Đếm và cân · `verdict` | He thoát nhiều hạt • Ar mất nhiều gam |

Âm dự kiến · nhe_nhang • không thêm hiệu ứng điểm.

Khi kiểm hình, xem hai phía mốc đảo cảnh và giữ trọn câu “Đếm hạt thì helium thắng.” cùng hình kết.

## Trước khi xuất bản

- Chờ duyệt lời. Giữ tên gốc theo phương pháp C, joule đọc “jun” và viết J. Dùng thiết lập xử lý âm v2 trong video.py. Chưa có audio thực để đo.
- Khi được phép thu, căn lại từng mốc lời v2. Phải nghe các cụm nội suy và mốc yếu. So chân âm tiết với nhịp hình và bước thay số.
- Xem dọc trên màn nhỏ, kiểm tra chính tả, dòng chữ, công thức, vị trí nhãn, ghi công, mức nhạc và hiệu ứng dưới giọng. Chạy preflight và kiểm định bản xuất sau khi có giọng và hình.
