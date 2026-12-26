# Thiết kế thành phẩm · Làm sao máy đếm tự nhớ một chục khi số chín về số không?

- Điều cần thấy — Một răng truyền duy nhất ăn khớp một lần mỗi vòng làm bánh mười nấc kế bên tiến đúng một số.
- Mốc xuyên bài — Lắp từng phần trên cùng mẫu vật, giữ mốc rõ qua mỗi lần thử. nắp chai và ô số bìa. Tách lớp bánh hiển thị, tầng truyền và chốt định vị, dùng răng có khe hở đủ để nhả.
- Chất liệu và ánh sáng — Chiếu xiên trên trái, rìa bắt sáng để tách phần thêm mới. Vàng nhấn điểm đang theo dõi, lam dành cho đối chứng. nắp chai và ô số bìa. Tách lớp bánh hiển thị, tầng truyền và chốt định vị, dùng răng có khe hở đủ để nhả.
- Quan hệ chữ và hình — Giữ lời đọc ở vùng tối phía trên, lời hiện theo mốc tiếng, dành khoảng rộng ở giữa cho bàn lắp và thao tác.

Lời bản 1 chủ kênh duyệt trong phiên 26/12/2026. Kiểm chứng nội dung ở https://www.cs.cmu.edu/~dst/Pascaline/pascaline-slides.pdf#page=19

## Khung 01 · Thả nắp chai qua cửa và xoay bánh số

- Chủ thể — Thả nắp chai qua cửa và xoay bánh số. Giữ một nhịp trước khi hé đáp án. Trên cùng mẫu vật, giữ mốc ổn định để người xem nhìn ra thay đổi.
- Hình đầu — Toàn sang cận. Thêm một nắp chai, mình xoay một nấc.
- Cụm lời đổi hình — nặng trĩu mà máy bảo chẳng
- Chuyển động — Thả nắp chai qua cửa và xoay bánh số. Giữ một nhịp trước khi hé đáp án. Đến cái nắp thứ mười thì ô cửa lại hiện số không.
- Hình chốt — Hết một vòng đơn vị. [1] Mình muốn giữ đúng chiếc bánh này, chỉ thêm một cách để nó báo cho hàng bên cạnh biết vừa đủ một chục.
- Bố cục — Toàn sang cận. Tách nền, chi tiết đang lắp và đường chỉ hướng. Dành vùng trống phía trên khi thả nắp chai qua cửa và xoay bánh số.
- Tư liệu — Tự dựng từng chi tiết để giữ góc nhìn và điều khiển nhịp khi thả nắp chai qua cửa và xoay bánh số. Đối chiếu nguồn trong kịch bản.
- Kiểm tra — Xem 15%, 45%, 75%, 97% và hai phía của “nặng trĩu mà máy bảo chẳng”. Đối chiếu Hết một vòng đơn vị. [1]

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Thêm một nắp chai, mình xoay một nấc. Bảy, tám, chín. Đến cái nắp thứ mười thì ô cửa lại hiện số không. Hộp nặng trĩu mà máy bảo chẳng có gì. Mình muốn giữ đúng chiếc bánh này, chỉ thêm một cách để nó báo cho hàng bên cạnh biết vừa đủ một chục. |
| Nhịp chữ | Hiện theo câu từ WAV, giữ liền cụm nghĩa quanh “nặng trĩu mà máy bảo chẳng”. |
| Âm thanh | Giọng mẫu G-OmniVoice D, ưu tiên lời và ngắt khi đổi góc. Chỉ thêm âm gắn với sự kiện hình. |

## Khung 02 · Lắp cửa số hàng chục bên trái

- Chủ thể — Lắp cửa số hàng chục bên trái. Giữ các chi tiết đã lắp, cho thấy điểm tiếp xúc trước khi thử. Trên cùng mẫu vật, giữ mốc ổn định để người xem nhìn ra thay đổi.
- Hình đầu — Cận chi tiết. Mình đặt thêm một bánh giống hệt bên trái.
- Cụm lời đổi hình — ăn thẳng vào nhau nhé. Xoay
- Chuyển động — Lắp cửa số hàng chục bên trái. Giữ các chi tiết đã lắp, cho thấy điểm tiếp xúc trước khi thử. Xoay hàng đơn vị lên một nấc.
- Hình chốt — Ghép răng liên tục sai nhịp. [1] Mới một nắp mà đã nhảy cả chục.
- Bố cục — Cận chi tiết. Tách nền, chi tiết đang lắp và đường chỉ hướng. Dành vùng trống phía trên khi lắp cửa số hàng chục bên trái.
- Tư liệu — Tự dựng từng chi tiết để giữ góc nhìn và điều khiển nhịp khi lắp cửa số hàng chục bên trái. Đối chiếu nguồn trong kịch bản.
- Kiểm tra — Xem 15%, 45%, 75%, 97% và hai phía của “ăn thẳng vào nhau nhé. Xoay”. Đối chiếu Ghép răng liên tục sai nhịp. [1]

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Mình đặt thêm một bánh giống hệt bên trái. Mỗi bánh ghi từ không tới chín, mỗi số có một răng ở phía sau. Cho hai vành răng ăn thẳng vào nhau nhé. Xoay hàng đơn vị lên một nấc. Ôi, hàng chục bên kia cũng chạy một nấc theo, còn chạy ngược chiều nữa. Mới một nắp mà đã nhảy cả chục. |
| Nhịp chữ | Hiện theo câu từ WAV, giữ liền cụm nghĩa quanh “ăn thẳng vào nhau nhé. Xoay”. |
| Âm thanh | Giọng mẫu G-OmniVoice D, ưu tiên lời và ngắt khi đổi góc. Chỉ thêm âm gắn với sự kiện hình. |

## Khung 03 · Tách hai tầng bánh số và tầng truyền

- Chủ thể — Tách hai tầng bánh số và tầng truyền. Giữ các chi tiết đã lắp, cho thấy điểm tiếp xúc trước khi thử. Trên cùng mẫu vật, giữ mốc ổn định để người xem nhìn ra thay đổi.
- Hình đầu — Bám theo chuyển động. Gỡ hai vành ra xa một chút.
- Cụm lời đổi hình — cần chạm vào hàng chục không
- Chuyển động — Tách hai tầng bánh số và tầng truyền. Giữ các chi tiết đã lắp, cho thấy điểm tiếp xúc trước khi thử. Hoàn toàn không.
- Hình chốt — Yêu cầu truyền gián đoạn. [1] Có đúng một đoạn ngắn trong cả vòng quay cần truyền chuyển động sang bên kia thôi.
- Bố cục — Bám theo chuyển động. Tách nền, chi tiết đang lắp và đường chỉ hướng. Dành vùng trống phía trên khi tách hai tầng bánh số và tầng truyền.
- Tư liệu — Tự dựng từng chi tiết để giữ góc nhìn và điều khiển nhịp khi tách hai tầng bánh số và tầng truyền. Đối chiếu nguồn trong kịch bản.
- Kiểm tra — Xem 15%, 45%, 75%, 97% và hai phía của “cần chạm vào hàng chục không”. Đối chiếu Yêu cầu truyền gián đoạn. [1]

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Gỡ hai vành ra xa một chút. Bạn nhìn đúng lúc hàng đơn vị chuyển từ không lên một, rồi từ một lên hai. Mình có cần chạm vào hàng chục không? Hoàn toàn không. Từ tám sang chín cũng vậy. Có đúng một đoạn ngắn trong cả vòng quay cần truyền chuyển động sang bên kia thôi. |
| Nhịp chữ | Hiện theo câu từ WAV, giữ liền cụm nghĩa quanh “cần chạm vào hàng chục không”. |
| Âm thanh | Giọng mẫu G-OmniVoice D, ưu tiên lời và ngắt khi đổi góc. Chỉ thêm âm gắn với sự kiện hình. |

## Khung 04 · Đặt đĩa một răng sau số chín

- Chủ thể — Đặt đĩa một răng sau số chín. Giữ các chi tiết đã lắp, cho thấy điểm tiếp xúc trước khi thử. Trên cùng mẫu vật, giữ mốc ổn định để người xem nhìn ra thay đổi.
- Hình đầu — Đặc tả. Mình đặt sau bánh đơn vị một cái đĩa quay cùng trục.
- Cụm lời đổi hình — số chín vừa hiện trong cửa
- Chuyển động — Đặt đĩa một răng sau số chín. Giữ các chi tiết đã lắp, cho thấy điểm tiếp xúc trước khi thử. Căn sao cho lúc số chín vừa hiện trong cửa, chiếc răng ấy vừa tới sát khe trên bánh hàng chục.
- Hình chốt — Căn pha răng nhớ. [1] Đặt các số ở bánh bên trái theo chiều ngược lại vì hai bánh sẽ quay ngược nhau.
- Bố cục — Đặc tả. Tách nền, chi tiết đang lắp và đường chỉ hướng. Dành vùng trống phía trên khi đặt đĩa một răng sau số chín.
- Tư liệu — Tự dựng từng chi tiết để giữ góc nhìn và điều khiển nhịp khi đặt đĩa một răng sau số chín. Đối chiếu nguồn trong kịch bản.
- Kiểm tra — Xem 15%, 45%, 75%, 97% và hai phía của “số chín vừa hiện trong cửa”. Đối chiếu Căn pha răng nhớ. [1]

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Mình đặt sau bánh đơn vị một cái đĩa quay cùng trục. Trên vành đĩa, xóa hết răng đi, chừa đúng một chiếc màu vàng. Căn sao cho lúc số chín vừa hiện trong cửa, chiếc răng ấy vừa tới sát khe trên bánh hàng chục. Đặt các số ở bánh bên trái theo chiều ngược lại vì hai bánh sẽ quay ngược nhau. |
| Nhịp chữ | Hiện theo câu từ WAV, giữ liền cụm nghĩa quanh “số chín vừa hiện trong cửa”. |
| Âm thanh | Giọng mẫu G-OmniVoice D, ưu tiên lời và ngắt khi đổi góc. Chỉ thêm âm gắn với sự kiện hình. |

## Khung 05 · Quay chậm từ 08 qua 09 tới 10

- Chủ thể — Quay chậm từ 08 qua 09 tới 10. Giữ các chi tiết đã lắp, cho thấy điểm tiếp xúc trước khi thử. Trên cùng mẫu vật, giữ mốc ổn định để người xem nhìn ra thay đổi.
- Hình đầu — Đổi góc để lộ cơ chế. Tám.
- Cụm lời đổi hình — về số không. Đúng lúc ấy
- Chuyển động — Quay chậm từ 08 qua 09 tới 10. Giữ các chi tiết đã lắp, cho thấy điểm tiếp xúc trước khi thử. Thả cái nắp thứ mười, bánh bên phải đi thêm một nấc về số không.
- Hình chốt — Chuyển từ chín sang mười. [1] Được mười rồi.
- Bố cục — Đổi góc để lộ cơ chế. Tách nền, chi tiết đang lắp và đường chỉ hướng. Dành vùng trống phía trên khi quay chậm từ 08 qua 09 tới 10.
- Tư liệu — Tự dựng từng chi tiết để giữ góc nhìn và điều khiển nhịp khi quay chậm từ 08 qua 09 tới 10. Đối chiếu nguồn trong kịch bản.
- Kiểm tra — Xem 15%, 45%, 75%, 97% và hai phía của “về số không. Đúng lúc ấy”. Đối chiếu Chuyển từ chín sang mười. [1]

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Tám. Răng vàng còn cách một đoạn. Chín. Đầu răng vừa tới miệng khe. Thả cái nắp thứ mười, bánh bên phải đi thêm một nấc về số không. Đúng lúc ấy, răng vàng quét qua khe, đẩy bánh bên trái đi vừa một răng rồi rời ra. Ghép hai ô cửa lại xem. Một, không. Được mười rồi. |
| Nhịp chữ | Hiện theo câu từ WAV, giữ liền cụm nghĩa quanh “về số không. Đúng lúc ấy”. |
| Âm thanh | Giọng mẫu G-OmniVoice D, ưu tiên lời và ngắt khi đổi góc. Chỉ thêm âm gắn với sự kiện hình. |

## Khung 06 · Ấn lá lò xo vào từng hõm định vị

- Chủ thể — Ấn lá lò xo vào từng hõm định vị. Giữ các chi tiết đã lắp, cho thấy điểm tiếp xúc trước khi thử. Trên cùng mẫu vật, giữ mốc ổn định để người xem nhìn ra thay đổi.
- Hình đầu — Bám điểm đánh dấu. Khoan, lúc chiếc răng vàng đã đi khỏi, cái gì ngăn bánh hàng chục lắc qua lắc lại khi mình bê hộp?
- Cụm lời đổi hình — quanh mặt bên và tì một
- Chuyển động — Ấn lá lò xo vào từng hõm định vị. Giữ các chi tiết đã lắp, cho thấy điểm tiếp xúc trước khi thử. Mỗi lần đổi số, đầu tròn leo qua gờ rồi rơi xuống hõm kế.
- Hình chốt — Chốt định vị số. [1] Chữ số đứng ngay giữa cửa.
- Bố cục — Bám điểm đánh dấu. Tách nền, chi tiết đang lắp và đường chỉ hướng. Dành vùng trống phía trên khi ấn lá lò xo vào từng hõm định vị.
- Tư liệu — Tự dựng từng chi tiết để giữ góc nhìn và điều khiển nhịp khi ấn lá lò xo vào từng hõm định vị. Đối chiếu nguồn trong kịch bản.
- Kiểm tra — Xem 15%, 45%, 75%, 97% và hai phía của “quanh mặt bên và tì một”. Đối chiếu Chốt định vị số. [1]

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Khoan, lúc chiếc răng vàng đã đi khỏi, cái gì ngăn bánh hàng chục lắc qua lắc lại khi mình bê hộp? Mình khoét mười hõm đều nhau quanh mặt bên và tì một lá lò xo có đầu tròn vào đó. Mỗi lần đổi số, đầu tròn leo qua gờ rồi rơi xuống hõm kế. Chữ số đứng ngay giữa cửa. |
| Nhịp chữ | Hiện theo câu từ WAV, giữ liền cụm nghĩa quanh “quanh mặt bên và tì một”. |
| Âm thanh | Giọng mẫu G-OmniVoice D, ưu tiên lời và ngắt khi đổi góc. Chỉ thêm âm gắn với sự kiện hình. |

## Khung 07 · Lắp tầng truyền trăm sau hàng chục

- Chủ thể — Lắp tầng truyền trăm sau hàng chục. Giữ các chi tiết đã lắp, cho thấy điểm tiếp xúc trước khi thử. Trên cùng mẫu vật, giữ mốc ổn định để người xem nhìn ra thay đổi.
- Hình đầu — So cạnh nhau. Bây giờ mình muốn đếm đến một trăm.
- Cụm lời đổi hình — này với tới bánh hàng trăm
- Chuyển động — Lắp tầng truyền trăm sau hàng chục. Giữ các chi tiết đã lắp, cho thấy điểm tiếp xúc trước khi thử. Đưa hai ô đầu về chín mươi chín.
- Hình chốt — Lặp tầng truyền. [1] Bạn theo chiếc răng vàng đầu tiên, mình theo chiếc thứ hai nhé.
- Bố cục — So cạnh nhau. Tách nền, chi tiết đang lắp và đường chỉ hướng. Dành vùng trống phía trên khi lắp tầng truyền trăm sau hàng chục.
- Tư liệu — Tự dựng từng chi tiết để giữ góc nhìn và điều khiển nhịp khi lắp tầng truyền trăm sau hàng chục. Đối chiếu nguồn trong kịch bản.
- Kiểm tra — Xem 15%, 45%, 75%, 97% và hai phía của “này với tới bánh hàng trăm”. Đối chiếu Lặp tầng truyền. [1]

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Bây giờ mình muốn đếm đến một trăm. Sau hàng chục lại gắn một đĩa có đúng một răng, lần này với tới bánh hàng trăm. Đưa hai ô đầu về chín mươi chín. Bạn theo chiếc răng vàng đầu tiên, mình theo chiếc thứ hai nhé. |
| Nhịp chữ | Hiện theo câu từ WAV, giữ liền cụm nghĩa quanh “này với tới bánh hàng trăm”. |
| Âm thanh | Giọng mẫu G-OmniVoice D, ưu tiên lời và ngắt khi đổi góc. Chỉ thêm âm gắn với sự kiện hình. |

## Khung 08 · Thả chiếc nắp thứ một trăm

- Chủ thể — Thả chiếc nắp thứ một trăm. Khớp bố cục đầu, dừng trên bằng chứng. Trên cùng mẫu vật, giữ mốc ổn định để người xem nhìn ra thay đổi.
- Hình đầu — Trở về góc mở. Cạch.
- Cụm lời đổi hình — lượt dù mình chỉ xoay một
- Chuyển động — Thả chiếc nắp thứ một trăm. Khớp bố cục đầu, dừng trên bằng chứng. Chính bước đó lại kéo hàng trăm từ không lên một.
- Hình chốt — Nhớ qua hai hàng. [1] Để đếm cả trăm nắp chai, mỗi bánh ở đây thật ra chỉ cần biết đếm tới chín, rồi nhờ cái răng duy nhất báo sang bên.
- Bố cục — Trở về góc mở. Tách nền, chi tiết đang lắp và đường chỉ hướng. Dành vùng trống phía trên khi thả chiếc nắp thứ một trăm.
- Tư liệu — Tự dựng từng chi tiết để giữ góc nhìn và điều khiển nhịp khi thả chiếc nắp thứ một trăm. Đối chiếu nguồn trong kịch bản.
- Kiểm tra — Xem 15%, 45%, 75%, 97% và hai phía của “lượt dù mình chỉ xoay một”. Đối chiếu Nhớ qua hai hàng. [1]

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Cạch. Đơn vị về không, kéo hàng chục từ chín về không. Chính bước đó lại kéo hàng trăm từ không lên một. Ba cửa số đổi cùng một lượt dù mình chỉ xoay một nấc bên phải. Để đếm cả trăm nắp chai, mỗi bánh ở đây thật ra chỉ cần biết đếm tới chín, rồi nhờ cái răng duy nhất báo sang bên. |
| Nhịp chữ | Hiện theo câu từ WAV, giữ liền cụm nghĩa quanh “lượt dù mình chỉ xoay một”. |
| Âm thanh | Giọng mẫu G-OmniVoice D, ưu tiên lời và ngắt khi đổi góc. Chỉ thêm âm gắn với sự kiện hình. |


## Soát hình 607c8b46c25552bfe8c5

- 01 @ 2.30 s — Ô số hiện bảy trên bánh xanh, bên dưới có bảy nắp đỏ. Tại giây 6.90 đủ mười nắp nhưng ô chỉ không.
- 02 @ 13.24 s — Vành răng khớp trực tiếp khiến cả hai bánh xoay ngược chiều. Bánh trái còn nguyên cách đánh số cũ, lùi về chín.
- 04 @ 13.59 s — Bánh đơn vị chỉ còn răng vàng nằm cạnh khe. Đến cuối cảnh dãy số trên bánh hàng chục đổi chiều.
- 05 @ 7.55 s — Hai cửa chuyển từ 09 sang 10, đầu răng vàng đã ra ở phía trên. Đã chỉnh hình cận cảnh phía dưới để cả hai mũi tên cùng hướng lên và răng nằm trọn trong khung.
- 06 @ 16.28 s — Viên tròn tì vào hõm. Hình bên dưới cho thấy nó vừa lăn xuống sau khi qua gờ.
- 07 @ 13.24 s — Hai mũi tên chỉ hai răng vàng của bộ truyền ba hàng ở số 099. Hàng chục có đĩa truyền riêng ở lớp khác.
- 08 @ 2.67 s — Ba cửa hiện 100. Hình phóng to lần lượt cho thấy hai lần ăn khớp theo hướng đối nhau. Kiểm tra chuỗi ảnh cách 0,2 giây lúc đổi số cho thấy cả ba cửa đổi cùng một lượt.

Đã xem 32 ảnh, các chi tiết chốt, răng và hai lượt truyền, đối chiếu với cả tám WAV rồi kiểm tra dải ảnh từ bản nháp. Nghe riêng mười giây đầu và đoạn 68–78 giây. Tiếng gõ nhỏ bám các nấc đếm, nghe rõ lời ở cả chuỗi bảy, tám, chín và đoạn răng tới miệng khe. Giữ ba tiếng gõ liên tiếp và tiếng kết khi bánh về không vì gắn với bốn nắp cuối trong khay.
