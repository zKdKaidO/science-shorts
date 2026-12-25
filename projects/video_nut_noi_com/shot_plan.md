# Thiết kế thành phẩm · Nồi cơm sôi từ lâu, sao bây giờ mới nhảy nút?

- Điều cần thấy — Nút chỉ bật khi đáy nồi nóng vượt ngưỡng, và đáy chỉ nóng nhanh sau khi nước sát đáy gần cạn.
- Mốc xuyên bài — Hai nồi giống nhau đặt cạnh nhau, một bữa sáng một người và một bữa chiều sáu người. Nút cam ở mép phải.
- Chất liệu và ánh sáng — Nồi vỏ kem, lòng nhôm, cần cam, gạo trắng, nước lam, lò xo thép. Tường gạch lục đậm, bàn gỗ.
- Quan hệ chữ và hình — Lời ở dải tường tối phía trên, hiện từng tiếng theo WAV. Nồi ở giữa, bảng nhiệt nằm trên mặt bàn.

Đường nhiệt ở đáy là một đường liên tục: lên tới mức sôi, gần như đi ngang khi còn nước tự do, rồi ngoặt lên. Vạch lam là mức sôi, vạch cam là ngưỡng nhả. Cần là một thanh cứng xoay quanh một trục, nên nút xuống thì nam châm lên và tiếp điểm đóng cùng lúc. Lò xo nén đẩy nam châm rời phần cảm. Không ghi số độ hay số phút vì mỗi nồi mỗi khác. Mặt cắt chỉ để giải thích, không có thao tác mở nồi.

## Khung 01 · Nồi cơm biết đếm · 16.23 s

- Chủ thể — Hai nồi cắt dọc với lượng gạo khác nhau, bát cơm trên bàn.
- Hình đầu — Một nồi, một bát, nắng sáng ngoài cửa sổ.
- Cụm lời đổi hình — thêm năm người
- Chuyển động — Lùi máy, nồi thứ hai trượt vào, năm bát hiện thêm. Hai ngón tay gạt hai nút giống nhau.
- Hình chốt — Bóng nút ở vị trí bật hiện lên phía trên hai nút.
- Bố cục — Một nồi giữa hình, sau đó hai nồi cân hai bên.
- Tư liệu — Đồ họa tự dựng bằng code, vì cần cắt đôi nồi và nhìn được khe nước dưới đáy.
- Kiểm tra — Hai nồi giống hệt nhau, chỉ khác gạo và nước.

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Sáng nay nhà có một người ăn. Chiều nay có thêm năm người. Mình vẫn dùng cái nồi này, vẫn gạt đúng một cái nút xuống. Chẳng ai nói với nồi là hôm nay nấu mấy bát gạo. Vậy mà lát nữa, nó sẽ tự bật lên. Thử làm cho mình một cái nút biết chọn đúng lúc như thế nhé. |
| Ý khoa học | Điều kiện ban đầu ảnh hưởng đến thời gian nấu. [1,2]. |
| Nhịp chữ | Đổi hình đúng lúc nghe “thêm năm người”, mốc lấy từ WAV bằng hàm T trong ve.py. |

## Khung 02 · Báo thức quá sớm · 17.05 s

- Chủ thể — Hai đồng hồ hẹn giờ nối dây xuống nút.
- Hình đầu — Đồng hồ hạ xuống thay cửa sổ.
- Cụm lời đổi hình — đổ nhiều nước hơn
- Chuyển động — Kim chạy tới vạch đỏ, nút trái bật khi cơm vừa cạn. Rót thêm nước lạnh vào nồi phải rồi đun lại cả hai.
- Hình chốt — Hai nút bật cùng lúc, nồi phải còn đầy nước.
- Bố cục — Đồng hồ trên, nồi dưới, thẳng cột.
- Tư liệu — Đồ họa tự dựng bằng code, vì cần cắt đôi nồi và nhìn được khe nước dưới đáy.
- Kiểm tra — Hai kim quay như nhau, hai mâm sáng như nhau, chỉ lượng và độ lạnh của nước khác.

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Cách dễ nhất là gắn một cái đồng hồ. Nấu thử một mẻ, thấy ngon thì ghi lại số phút. Lần sau cứ thế mà ngắt. Nhưng lần sau mình đổ nhiều nước hơn, nước lại lạnh hơn. Vẫn cái mâm nhiệt ấy, riêng chuyện đun cho nước sôi đã mất thêm một lúc. Đồng hồ vẫn cứ đếm như cũ. |
| Ý khoa học | Cùng công suất, lượng nước và nhiệt độ đầu làm thay đổi thời gian gia nhiệt. [1,2]. |
| Nhịp chữ | Đổi hình đúng lúc nghe “đổ nhiều nước hơn”, mốc lấy từ WAV bằng hàm T trong ve.py. |

## Khung 03 · Vừa thấy sôi · 16.02 s

- Chủ thể — Một nồi lớn, đầu đo màu ngọc áp đáy, bảng nhiệt.
- Hình đầu — Đồng hồ trượt ra khỏi bàn.
- Cụm lời đổi hình — cho nút nhảy lên
- Chuyển động — Đường nhiệt lên tới mức sôi, bọt tách ra, nút bật. Mở nắp, lại gần mặt gạo rồi đậy và đun tiếp.
- Hình chốt — Đường nhiệt nằm ngang có dải sáng đi kèm.
- Bố cục — Nồi ở trên, bảng nhiệt ở dưới.
- Tư liệu — Đồ họa tự dựng bằng code, vì cần cắt đôi nồi và nhìn được khe nước dưới đáy.
- Kiểm tra — Nút bật đúng lúc bọt đầu tiên, gạo còn ngập.

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Bỏ đồng hồ đi. Mình áp một đầu đo nhiệt độ vào đáy nồi. Khi nước vừa sôi, cho nút nhảy lên. Thử mở nắp xem nào. Ơ, gạo vẫn còn ngập nước. Nếu phải đợi thêm, thì thêm bao lâu? Nhìn cái đầu đo này nhé. Có một đoạn nó gần như đứng im, dù mâm nhiệt vẫn đang nóng. |
| Ý khoa học | Sự sôi bắt đầu khi trong nồi còn nước tự do. [1,2]. |
| Nhịp chữ | Đổi hình đúng lúc nghe “cho nút nhảy lên”, mốc lấy từ WAV bằng hàm T trong ve.py. |

## Khung 04 · Nước đi đâu · 17.48 s

- Chủ thể — Hạt gạo lớn trong nước sôi sát đáy.
- Hình đầu — Bọt đi lên qua các hạt còn nhỏ.
- Cụm lời đổi hình — nở ra
- Chuyển động — Giọt nước đi vào hạt, hạt lớn dần. Mặt nước hạ, hơi bốc lên, cột đo đứng ở vạch sôi. Máy hạ xuống khe đáy.
- Hình chốt — Khe giữa hai hạt dưới cùng còn một lớp nước.
- Bố cục — Cắt ngang lòng nồi, mâm nhiệt ở dưới.
- Tư liệu — Đồ họa tự dựng bằng code, vì cần cắt đôi nồi và nhìn được khe nước dưới đáy.
- Kiểm tra — Hạt nở trong lúc nước hạ. Cột đo không tăng khi còn nước.

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Trong lúc sôi, một phần nước chui vào hạt gạo, làm hạt gạo nở ra. Một phần khác đi lên thành hơi. Để biến nước thành hơi cũng cần rất nhiều năng lượng. Chừng nào quanh đáy vẫn còn nước lỏng đang sôi, nhiệt độ ở đó khó tăng nhanh. Giờ nhìn xuống khe giữa mấy hạt gạo dưới cùng. |
| Ý khoa học | Hóa hơi cần năng lượng và gạo hút nước khi nấu. [1,2]. |
| Nhịp chữ | Đổi hình đúng lúc nghe “nở ra”, mốc lấy từ WAV bằng hàm T trong ve.py. |

## Khung 05 · Khúc ngoặt ở đáy · 16.17 s

- Chủ thể — Màng nước ở khe đáy, đáy nhôm, bảng nhiệt.
- Hình đầu — Lớp nước còn ngang nửa hạt dưới cùng.
- Cụm lời đổi hình — nóng lên nhanh
- Chuyển động — Nước rút thành màng cong rồi hết, đáy đỏ dần, đường nhiệt ngoặt lên. Gạt sang mặt cắt chân nồi.
- Hình chốt — Dãy chấm vàng nối phần dưới đáy với nút.
- Bố cục — Cận khe, sau đó cả phần chân nồi.
- Tư liệu — Đồ họa tự dựng bằng code, vì cần cắt đôi nồi và nhìn được khe nước dưới đáy.
- Kiểm tra — Đường nhiệt chỉ ngoặt sau khi màng nước gần hết.

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Nước tự do ở đây đã gần cạn. Mâm nhiệt vẫn truyền nhiệt, nhưng giờ đáy nồi nóng lên nhanh hơn hẳn. Đúng cái khúc ngoặt này là dấu hiệu mình cần. Chỉ còn một việc. Làm thế nào để một miếng kim loại nóng lên ở dưới đáy có thể đẩy được cái nút tận phía ngoài kia? |
| Ý khoa học | Sau khi nước tự do sát đáy giảm đủ, nhiệt độ đáy tăng nhanh. [1,2]. |
| Nhịp chữ | Đổi hình đúng lúc nghe “nóng lên nhanh”, mốc lấy từ WAV bằng hàm T trong ve.py. |

## Khung 06 · Trò kéo co · 16.95 s

- Chủ thể — Cần cam, lò xo, nam châm đỏ và miếng cảm nhiệt.
- Hình đầu — Cần trượt vào từ nút.
- Cụm lời đổi hình — cứ thả tay
- Chuyển động — Lò xo hiện và đẩy nút lên. Ấn rồi thả, nút nảy lại. Lắp nam châm và miếng cảm nhiệt, ấn lần nữa thì dính.
- Hình chốt — Nút ở dưới dù tay đã rời, hai mũi tên lực ngược chiều.
- Bố cục — Cùng góc với cuối khung 5.
- Tư liệu — Đồ họa tự dựng bằng code, vì cần cắt đôi nồi và nhìn được khe nước dưới đáy.
- Kiểm tra — Nút xuống thì nam châm lên. Mũi tên hút dài hơn mũi tên lò xo.

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Mình nối nút với một cái cần. Gắn lò xo để cứ thả tay là nút bật lên. Muốn giữ nút ở dưới, mình dùng một viên nam châm. Khi bạn ấn nút, nam châm áp sát vào một miếng vật liệu đặc biệt tì ngay dưới đáy nồi. Lúc còn nguội, hai bên hút nhau đủ mạnh để giữ được lò xo. |
| Ý khoa học | Lực hút từ giữ chốt thắng lực lò xo lúc bộ cảm còn nguội. [1,2]. |
| Nhịp chữ | Đổi hình đúng lúc nghe “cứ thả tay”, mốc lấy từ WAV bằng hàm T trong ve.py. |

## Khung 07 · Ai nhả tay · 17.35 s

- Chủ thể — Cơ cấu đủ, mâm nhiệt và bảng nhiệt.
- Hình đầu — Nồi đang đun, nam châm dính.
- Cụm lời đổi hình — hút yếu
- Chuyển động — Nước cạn, đường nhiệt chạm ngưỡng, miếng cảm nhiệt đỏ lên, vòng hút mờ, lò xo đẩy nam châm rời ra.
- Hình chốt — Tiếp điểm hở, mâm tắt, nút ở trên.
- Bố cục — Cận cơ cấu rồi lùi ra cả nồi.
- Tư liệu — Đồ họa tự dựng bằng code, vì cần cắt đôi nồi và nhìn được khe nước dưới đáy.
- Kiểm tra — Lực hút yếu trước, sau đó cần mới bật. Mâm tắt sau khi tiếp điểm hở.

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Cho nồi nóng dần lên. Nước sôi rồi, nam châm vẫn giữ. Đợi đến khi nước tự do sát đáy gần cạn, nhiệt độ đáy vượt qua một ngưỡng đã chọn. Lúc này, chính miếng vật liệu kia bị nam châm hút yếu hẳn đi. Lò xo thắng. Tạch! Cần bật về, ngắt đường cấp điện cho chế độ nấu mạnh. |
| Ý khoa học | Vật liệu nhạy nhiệt suy giảm tính sắt từ gần ngưỡng thiết kế. [1,2]. |
| Nhịp chữ | Đổi hình đúng lúc nghe “hút yếu”, mốc lấy từ WAV bằng hàm T trong ve.py. |

## Khung 08 · Hai bữa cơm · 18.13 s

- Chủ thể — Hai nồi đầu bài và bảng nhiệt hai đường.
- Hình đầu — Hai nồi đang sôi.
- Cụm lời đổi hình — hai thời điểm
- Chuyển động — Hai nút bật ở hai lúc. Lại gần nồi quá ít nước, nút vẫn bật khi hạt còn lõi đục. Trở về, ca nước rót tới vạch.
- Hình chốt — Ca dừng đúng vạch nước do người chọn.
- Bố cục — Trở lại góc khung 1.
- Tư liệu — Đồ họa tự dựng bằng code, vì cần cắt đôi nồi và nhìn được khe nước dưới đáy.
- Kiểm tra — Hai đường chạm cùng một ngưỡng ở hai giờ khác nhau.

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Quay lại hai bữa cơm nhé. Nồi ít và nồi nhiều có thể bật nút ở hai thời điểm khác nhau. Giờ bạn cũng đoán được vì sao lỡ cho quá ít nước, nồi vẫn nhảy dù cơm còn sượng. Cái nồi cơ này có một cách rất khéo để biết chuyện gì đang xảy ra ở đáy. Còn cho bao nhiêu nước thì nó vẫn trông vào mình. |
| Ý khoa học | Nồi cơ dùng nhiệt độ đáy suy ra thời điểm chuyển chế độ, không trực tiếp đo độ chín. [1,2]. |
| Nhịp chữ | Đổi hình đúng lúc nghe “hai thời điểm”, mốc lấy từ WAV bằng hàm T trong ve.py. |

## Soát hình abba88299c9aad94573f
- 01 @ 7.30 s — Hai nồi giống nhau, một bát và sáu bát, hai nút vừa được gạt cùng lúc.
- 02 @ 16.54 s — Hai kim cùng tới vạch, hai nút bật, nồi phải còn đầy nước.
- 03 @ 7.21 s — Nắp mở, gạo còn chìm dưới mặt nước, đường nhiệt mới chạm mức sôi.
- 04 @ 13.11 s — Cột đo đứng ở vạch lam trong khi mặt nước đã hạ qua nhiều lớp hạt.
- 05 @ 7.28 s — Màng nước hết, đáy đỏ lên, vòng vàng khoanh đúng khúc ngoặt.
- 06 @ 16.44 s — Tay đã rời, nút vẫn ở dưới, mũi tên hút dài hơn mũi tên lò xo.
- 07 @ 13.01 s — Vòng hút gần tắt, nam châm còn sát phần cảm ngay trước tiếng “Tạch”.
- 07 @ 16.83 s — Tiếp điểm hở, mâm tắt, cần ở vị trí bật.
- 08 @ 2.72 s — Hai đường chạm cùng một ngưỡng ở hai thời điểm.
- 08 @ 17.59 s — Ca nước dừng ở vạch vàng, trở lại góc của khung 1.
