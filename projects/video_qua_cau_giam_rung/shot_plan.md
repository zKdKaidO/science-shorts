# Thiết kế thành phẩm · Treo một quả nặng cho nó lắc, sao cả tòa nhà lại bớt lắc?

- Điều cần thấy — Quả nặng treo gần đúng nhịp của tháp sẽ đu thay cho tháp, còn dầu lấy bớt năng lượng.
- Mốc xuyên bài — Tháp đứng giữa, chấm đỏ ở đỉnh là dấu đo suốt bài. Quả nặng luôn ở phòng trên cùng.
- Chất liệu và ánh sáng — Thép xanh trên nền đêm, chấm son, khối vàng, dây bạc, vạch nhớ màu kem.
- Quan hệ chữ và hình — Lời ở vùng trời tối phía trên, hiện từng tiếng theo WAV. Băng nhịp và biểu đồ nằm thấp.

Hệ hai bậc tự do có cản, giải theo thời gian. Nhịp riêng của tháp 0,62 lượt mỗi giây, cản 3%, quả nặng bằng 10% khối lượng tháp quy về mái, dây chỉnh ở 0,93 nhịp tháp, cản ống dầu 16,8%. Đế luôn đi 8 điểm ảnh mỗi bên. Ở nhịp riêng, mái quét 134 khi trống, 69 khi bắt chặt, 24 khi treo. Ở nhịp 0,47, ba trường hợp là 19, 22 và 25, nên hiệu quả phụ thuộc nhịp. Độ lắc trong mẫu được phóng to và không dùng để suy ra số liệu Taipei 101. Trang chính thức của Taipei 101 ghi quả cầu 660 tấn, tám dây cáp, đặt trong khoảng tầng 87 đến 92, bên dưới có tám ống dầu đặt chéo.

## Khung 01 · Chấm son trên mái · 16.75 s

- Chủ thể — Tháp thép có phòng đỉnh cắt mở, chấm đèn đỏ, đế có bánh.
- Hình đầu — Tháp đứng giữa, đèn đỏ sáng ở nóc.
- Cụm lời đổi hình — Nhìn lên
- Chuyển động — Đế chỉ nhích nhẹ mà đèn đỏ quét rộng, vệt đỏ hiện hai đầu. Tháp lùi lên, hai cách lắp quả nặng hiện ra.
- Hình chốt — Quả nặng treo đang đung đưa trong ô bên phải.
- Bố cục — Toàn tháp rồi lùi nhẹ.
- Tư liệu — Đồ họa tự dựng bằng code, vì cần cùng một nhịp đế và chuyển động tính được.
- Kiểm tra — Đế và mái cùng lấy từ một lời giải, tỉ lệ biên độ khoảng 17 lần.

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Mình đặt một chấm đèn đỏ lên nóc tòa tháp này. Bên dưới, mình chỉ đẩy cái đế qua lại một chút thôi. Nhìn lên mái kìa. Chấm đỏ cứ quét từ bên này sang bên kia. Bây giờ mình có một quả nặng. Muốn mái bớt lắc, bạn sẽ bắt vít nó thật chặt, hay treo cho nó đung đưa? |
| Ý khoa học | Chuyển động đỉnh so với một mốc cố định cho biết độ lắc. [1,2]. |
| Nhịp chữ | Đổi hình đúng lúc nghe “Nhìn lên”, mốc lấy từ WAV bằng hàm T trong ve.py. |

## Khung 02 · Nhịp của tháp · 17.45 s

- Chủ thể — Tháp trống, bàn tay, băng ghi có vạch lượt.
- Hình đầu — Ngón tay kéo mái sang phải.
- Cụm lời đổi hình — buông tay
- Chuyển động — Tháp lắc tắt dần, mỗi lần trở về phía phải thêm một vạch. Đế bắt đầu đẩy đúng nhịp, vệt đỏ dài dần ra.
- Hình chốt — Vệt đỏ vượt xa hai vạch nhớ.
- Bố cục — Giữ nguyên toàn tháp.
- Tư liệu — Đồ họa tự dựng bằng code, vì cần cùng một nhịp đế và chuyển động tính được.
- Kiểm tra — Các vạch cách đều nhau khi tháp lắc tự do.

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Trước khi lắp, mình kéo nhẹ ngọn tháp sang bên rồi buông tay. Đếm xem bao lâu nó lại quay về phía này. Đấy là nhịp lắc tự nhiên của nó. Bây giờ đẩy cái đế cho khớp với nhịp ấy. Giống như đẩy xích đu, mỗi lần chỉ thêm một chút thôi, vậy mà sau vài lượt, chấm đỏ đi xa hẳn. |
| Ý khoa học | Lực kích thích lặp gần nhịp riêng làm biên độ tăng. [1,2]. |
| Nhịp chữ | Đổi hình đúng lúc nghe “buông tay”, mốc lấy từ WAV bằng hàm T trong ve.py. |

## Khung 03 · Bắt vít · 18.02 s

- Chủ thể — Quả nặng bắt vít vào sàn, hai vạch nhớ độ quét cũ.
- Hình đầu — Vít xoay xuống, bệ kẹp chặt.
- Cụm lời đổi hình — thử đổi
- Chuyển động — Vệt đỏ ngắn hơn hai vạch nhớ. Nhịp chậm lại, vệt đỏ dài ra. Đường cong dời đỉnh sang nhịp chậm.
- Hình chốt — Hai con vít xoay ra khỏi bệ.
- Bố cục — Toàn tháp, biểu đồ ở dưới.
- Tư liệu — Đồ họa tự dựng bằng code, vì cần cùng một nhịp đế và chuyển động tính được.
- Kiểm tra — Cùng biên độ đế, đỉnh đường cong dời chứ không mất đi.

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Mình bắt chặt quả nặng vào sàn trên cùng. Đẩy lại như cũ. À, có vẻ khá hơn rồi. Nhưng thử đổi nhịp chậm đi một chút xem. Chấm đỏ lại có thể quét một đoạn dài. Thêm cân nặng làm cái tháp đổi nhịp riêng. Mình vừa dời cái nhịp gây rắc rối sang chỗ khác. Thử tháo mấy con vít ra nào. |
| Ý khoa học | Khối lượng gắn cứng làm thay đổi tần số riêng của hệ. [1,2]. |
| Nhịp chữ | Đổi hình đúng lúc nghe “thử đổi”, mốc lấy từ WAV bằng hàm T trong ve.py. |

## Khung 04 · Treo cùng quả nặng · 17.35 s

- Chủ thể — Phòng đỉnh cận cảnh, quả nặng treo bằng dây.
- Hình đầu — Dây hiện ra, tâm quả nặng được đánh dấu.
- Cụm lời đổi hình — quả nặng chưa
- Chuyển động — Mái sang phải, quả nặng tụt lại, dây nghiêng. Vòng khoanh chỗ buộc, mũi tên kéo về bên trái.
- Hình chốt — Mũi tên ngược chiều mái đang đi.
- Bố cục — Cận phòng đỉnh, đi chậm.
- Tư liệu — Đồ họa tự dựng bằng code, vì cần cùng một nhịp đế và chuyển động tính được.
- Kiểm tra — Lực đặt ở chỗ buộc và hướng về phía quả nặng.

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Vẫn quả nặng đó, mình treo lên bằng dây. Khi mái tháp bất ngờ chạy sang phải, quả nặng chưa kịp chạy theo. Dây treo nghiêng đi. Bây giờ bạn nhìn vào đầu trên của sợi dây, ngay chỗ buộc vào tháp ấy. Quả nặng đang kéo chỗ đó về bên trái. Mình vừa có thêm một lực kéo ngược lại. |
| Ý khoa học | Quán tính dẫn đến dịch chuyển tương đối giữa khối treo và khung đỡ. [1,2]. |
| Nhịp chữ | Đổi hình đúng lúc nghe “quả nặng chưa”, mốc lấy từ WAV bằng hàm T trong ve.py. |

## Khung 05 · Kéo đúng lúc · 18.37 s

- Chủ thể — Dây ngắn và dài, hai hàng vạch lượt, hai chấm.
- Hình đầu — Quả nặng vượt sang phải, mũi tên đổi chiều.
- Cụm lời đổi hình — Dây ngắn
- Chuyển động — Dây rút ngắn, vạch vàng dày. Thả dài, vạch thưa. Chỉnh cho hai hàng vạch cách gần bằng nhau, rồi chạy cả tháp.
- Hình chốt — Hai đường cong của mái và quả nặng.
- Bố cục — Cận phòng rồi lùi toàn tháp.
- Tư liệu — Đồ họa tự dựng bằng code, vì cần cùng một nhịp đế và chuyển động tính được.
- Kiểm tra — Quãng cách vạch theo căn bậc hai chiều dài dây.

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Nhưng lát nữa quả nặng cũng đu sang phải. Nếu nó kéo sai lúc thì sao? Mình thử thay chiều dài dây. Dây ngắn, quả nặng đu nhanh. Thả dây dài hơn, nó đu chậm lại. Mình chỉnh cho nhịp riêng của quả nặng gần với nhịp lắc đang làm khổ cái tháp. Bây giờ hãy theo dõi cùng lúc hai chấm này. |
| Ý khoa học | Điều chỉnh độ dài dây để khối phụ đáp ứng trong vùng tần số cần giảm rung. [1,2]. |
| Nhịp chữ | Đổi hình đúng lúc nghe “Dây ngắn”, mốc lấy từ WAV bằng hàm T trong ve.py. |

## Khung 06 · Năng lượng đi đâu · 18.93 s

- Chủ thể — Ống dầu có pít tông nối sàn với quả nặng.
- Hình đầu — Vệt đỏ ngắn nằm giữa hai vạch nhớ.
- Cụm lời đổi hình — Mỗi lần
- Chuyển động — Mũi tên đo quãng lệch với sàn. Hai ống dầu gắn vào. Cận mặt cắt, pít tông quét qua, hạt dầu lách khe, vỏ ống ấm dần.
- Hình chốt — Hơi nóng tỏa trên vỏ ống.
- Bố cục — Tiến gần rồi cắt vào trong ống.
- Tư liệu — Đồ họa tự dựng bằng code, vì cần cùng một nhịp đế và chuyển động tính được.
- Kiểm tra — Cần đẩy đi đúng theo quãng lệch giữa quả nặng và sàn trong lời giải.

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Chấm đỏ trên mái bớt đi xa, còn quả nặng lại đu rất rõ so với sàn. Mình tận dụng chính khoảng di chuyển ấy. Nối giữa quả nặng và sàn một ống có dầu. Mỗi lần hai bên xê dịch so với nhau, một cái pít tông ép dầu đi qua khe hẹp. Dầu cản chuyển động, biến một phần năng lượng dao động thành nhiệt. |
| Ý khoa học | Bộ cản thủy lực tiêu tán năng lượng khi hai đầu chuyển động tương đối. [1,2]. |
| Nhịp chữ | Đổi hình đúng lúc nghe “Mỗi lần”, mốc lấy từ WAV bằng hàm T trong ve.py. |

## Khung 07 · Cùng một phép thử · 18.12 s

- Chủ thể — Ba tháp trên một mặt bàn rung.
- Hình đầu — Ba tháp bắt đầu lắc cùng lúc.
- Cụm lời đổi hình — so hai
- Chuyển động — Chờ ổn định, ba thước đỏ hiện cùng thang. Tháp có quả nặng treo ngắn nhất. Đổi nhịp, ba thước gần bằng nhau.
- Hình chốt — Ba thước ngắn gần ngang nhau ở nhịp chậm.
- Bố cục — Nhìn thẳng cả ba tháp.
- Tư liệu — Đồ họa tự dựng bằng code, vì cần cùng một nhịp đế và chuyển động tính được.
- Kiểm tra — Một mặt bàn duy nhất nên cùng nhịp và cùng biên độ đế.

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Đặt ba lần thử cạnh nhau nhé. Cùng một nhịp đẩy, đế đi xa như nhau, chờ cho chuyển động ổn định rồi mới so hai đầu vệt đỏ. Ở nhịp mình vừa chỉnh, quả nặng được phép đung đưa lại giúp mái lắc ít hơn. Đổi sang nhịp khác, mức chênh có thể nhỏ đi. Thế ngoài đời, quả nặng này to cỡ nào? |
| Ý khoa học | So đáp ứng ổn định tại cùng tần số và biên độ kích thích. [1,2]. |
| Nhịp chữ | Đổi hình đúng lúc nghe “so hai”, mốc lấy từ WAV bằng hàm T trong ve.py. |

## Khung 08 · Quả cầu vàng · 20.78 s

- Chủ thể — Taipei 101, quả cầu vàng thật, ống dầu, khách tham quan.
- Hình đầu — Tháp nhiều đốt giữa nền đêm, vị trí quả cầu sáng lên.
- Cụm lời đổi hình — treo hẳn
- Chuyển động — Ảnh quả cầu thật. Cắt vào phòng, tám ống dầu ở dưới, gió nổi, quả cầu đu trong khi khách gần như đứng yên.
- Hình chốt — Tháp trong gió, quả cầu nhỏ đu ở gần đỉnh.
- Bố cục — Tháp, ảnh thật, phòng trong, trở lại tháp.
- Tư liệu — Ảnh Taipei 101 Tuned Mass Damper 2010 của Armand du Plessis, CC BY 3.0, để thấy quả cầu và ống dầu thật. Phần còn lại tự dựng bằng code.
- Kiểm tra — Quả cầu nằm ở đốt trên cùng, đúng khoảng tầng 87 đến 92.

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Trong tòa tháp một trăm lẻ một tầng ở Đài Bắc, người ta treo hẳn một quả cầu thép màu vàng, nặng sáu trăm sáu mươi tấn. Bên dưới là những bộ cản dùng dầu. Hôm nào gió lớn, khách tham quan có thể thấy quả cầu đang đu. Điều thú vị là người ta cho nó lắc nhiều như thế, để những người đứng quanh nó đỡ cảm thấy mình đang lắc. |
| Ý khoa học | Taipei 101 dùng khối lượng 660 tấn treo bằng cáp và các bộ cản nhớt để hạn chế rung do gió. [1,2]. |
| Nhịp chữ | Đổi hình đúng lúc nghe “treo hẳn”, mốc lấy từ WAV bằng hàm T trong ve.py. |

## Soát hình e112ca7a22415e1ead96
- 01 @ 7.30 s — Đế nhích nhẹ, vệt đỏ trên mái dài hơn nhiều lần. Đèn không chạm vùng chữ.
- 02 @ 16.40 s — Vệt đỏ vượt xa hai vạch nhớ sau vài lượt đẩy khớp nhịp, các vạch lượt cách đều.
- 03 @ 5.00 s — Vệt đỏ nằm trong hai vạch nhớ khi quả nặng bắt chặt. Đỉnh đường cong sau đó dời sang nhịp chậm.
- 04 @ 14.00 s — Mái lệch phải, quả nặng tụt lại, mũi tên ở chỗ buộc chỉ sang trái.
- 05 @ 3.40 s — Quả nặng đã vượt sang phải và mũi tên đổi chiều, không giữ ngược pha cố định.
- 06 @ 14.00 s — Pít tông và cần đi theo quả nặng, hạt dầu lách qua hai khe, ống đứng yên theo sàn.
- 07 @ 9.00 s — Ba tháp chung một mặt bàn. Ba thước cùng thang, thước của quả nặng treo ngắn nhất. Ở nhịp khác ba thước gần nhau.
- 08 @ 7.50 s — Chữ đọc rõ trên ảnh quả cầu thật, ghi công hiện suốt đoạn ảnh. Quả cầu vẽ nằm ở đốt trên cùng của tháp.
