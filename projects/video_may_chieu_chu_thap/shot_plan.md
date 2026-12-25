# Thiết kế thành phẩm · Vì sao máy chiếu phải che đèn đúng lúc phim chạy?

- Điều cần thấy — Phim chỉ dịch khi chùm sáng bị che, và chỉ sáng khi ô phim đứng yên.
- Mốc xuyên bài — Chấm trắng trên quả bóng đỏ, bức tường và cửa chiếu giữ nguyên chỗ từ khung 1 tới khung 8.
- Chất liệu và ánh sáng — Đồng xước, thép xanh, phim hổ phách, rèm nhung đỏ. Đèn vàng từ trái qua phim, ống kính rồi hắt lên tường.
- Quan hệ chữ và hình — Lời ở dải tối phía trên rèm, hiện từng tiếng theo WAV. Phía dưới dành trọn cho tường và máy.

Bánh chữ thập bốn rãnh tính đúng hình học: khoảng cách trục 1, bán kính chốt và bánh √½, góc bánh atan2(b·sinφ, 1−b·cosφ), ăn khớp trong 90° vòng đĩa. Bánh răng 16 răng, một phần tư vòng bằng 4 lỗ, đúng một ô phim 35 mm. Phim đặt ngược đầu và chạy xuống, ống kính lật ảnh nên hình trên tường đi lên. Ở đoạn chạy nhanh giảm nhịp còn khoảng 9 ô/giây để mắt đếm được, phần thấy bóng nảy cuối bài chạy đủ 24 ô/giây. Không vẽ chớp tắt 48 lần/giây lên màn để tránh gây chói.

## Khung 01 · Một chấm trắng · 17.58 s

- Chủ thể — Quả bóng đỏ có chấm trắng vẽ tay trong ô phim 35 mm.
- Hình đầu — Bút chì đang vẽ viền bóng ở cận cảnh ô đầu.
- Cụm lời đổi hình — kéo thật nhanh
- Chuyển động — Vẽ viền, tô, chấm trắng, lùi ra thấy ô thứ hai thấp hơn, cuộn tới lúc chạm đất. Lắp phim vào cửa chiếu rồi kéo.
- Hình chốt — Trên tường chỉ còn vệt đỏ và vệt trắng dọc, khoanh vàng.
- Bố cục — Ô phim lớn giữa hình, sau đó tường ở trên, máy ở dưới.
- Tư liệu — Đồ họa tự dựng bằng code, vì cần nhìn xuyên vỏ máy và làm chậm đúng một bước phim.
- Kiểm tra — Ô hai thấp hơn ô một. Vệt là trung bình ánh sáng của cả quãng trượt.

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Mình vẽ một quả bóng đỏ, chấm lên nó một chấm trắng. Sang ô thứ hai, mình vẽ quả bóng thấp hơn một chút. Cứ thế, cho đến khi nó chạm đất rồi nảy lên. Bây giờ chỉ cần chiếu đèn qua dải phim này, kéo thật nhanh là bóng sẽ nảy trên tường. Bạn nhìn thấy chấm trắng đâu không? |
| Ý khoa học | Mỗi ô ghi một tư thế riêng của quả bóng. [1,2]. |
| Nhịp chữ | Đổi hình đúng lúc nghe “kéo thật nhanh”, mốc lấy từ WAV bằng hàm T trong ve.py. |

## Khung 02 · Bàn tay đứng lại · 16.90 s

- Chủ thể — Dải phim với kẹp đồng kéo tay trước cửa chiếu.
- Hình đầu — Vệt dài còn trên tường.
- Cụm lời đổi hình — Mình dừng tay
- Chuyển động — Phim khựng lại, chấm rõ. Kéo từng ô rồi dừng, tăng nhịp dần tới khi lỡ ô.
- Hình chốt — Phim kẹt giữa hai ô, vòng 24 vạch đã đầy.
- Bố cục — Giữ nguyên góc của khung 1.
- Tư liệu — Đồ họa tự dựng bằng code, vì cần nhìn xuyên vỏ máy và làm chậm đúng một bước phim.
- Kiểm tra — Hình nét khi dừng, nhòe khi kéo.

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Chấm trắng biến thành một vệt dài rồi. Mình dừng tay. Đây, rõ mồn một. Thử kéo đúng một ô, dừng lại, kéo tiếp một ô, lại dừng. Quả bóng bắt đầu rơi từng nấc. Muốn cho nó nảy thật mượt, mỗi giây mình phải làm động tác này tới hai mươi bốn lần. Tay mình chịu thua. |
| Ý khoa học | Ánh sáng qua phim đang trượt kéo dài hình theo hướng chuyển động. [1,2]. |
| Nhịp chữ | Đổi hình đúng lúc nghe “Mình dừng tay”, mốc lấy từ WAV bằng hàm T trong ve.py. |

## Khung 03 · Một chiếc chốt · 15.67 s

- Chủ thể — Động cơ, đĩa thép, chốt đỏ và bánh đồng bốn rãnh.
- Hình đầu — Trục động cơ quay đều.
- Cụm lời đổi hình — Chốt vừa chui vào
- Chuyển động — Đĩa lắp lên trục, chốt gắn gần mép, bánh chữ thập đi vào từ phải. Quay chậm khi chốt tới miệng rãnh.
- Hình chốt — Chốt đỏ nằm trong miệng rãnh.
- Bố cục — Cận chính diện hai trục ngang nhau.
- Tư liệu — Đồ họa tự dựng bằng code, vì cần nhìn xuyên vỏ máy và làm chậm đúng một bước phim.
- Kiểm tra — Chốt vào rãnh theo phương tiếp tuyến, không xuyên thân bánh.

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Mình có một động cơ. Tiếc là trục của nó cứ quay đều, trong khi mình cần lúc đi, lúc nghỉ. Thử gắn một cái chốt gần mép chiếc đĩa đang quay. Bên cạnh, đặt thêm một bánh xe xẻ bốn rãnh như hình chữ thập. Chờ nhé. Chốt vừa chui vào một cái rãnh rồi kìa. |
| Ý khoa học | Chốt truyền chuyển động trong khoảng ăn khớp với rãnh. [1,2]. |
| Nhịp chữ | Đổi hình đúng lúc nghe “Chốt vừa chui vào”, mốc lấy từ WAV bằng hàm T trong ve.py. |

## Khung 04 · Một phần tư vòng · 17.67 s

- Chủ thể — Chốt, rãnh, mặt khóa tròn và hõm trên bánh.
- Hình đầu — Chốt vừa vào rãnh.
- Cụm lời đổi hình — tự trượt ra ngoài
- Chuyển động — Chốt kéo bánh 90° rồi thoát, mặt khóa sáng lên khi tì hõm. Lùi máy, thêm trục răng và phim.
- Hình chốt — Một phần tư vòng bánh răng ứng với một ô trên cửa.
- Bố cục — Từ cận hai trục trượt về đúng chỗ trong thân máy.
- Tư liệu — Đồ họa tự dựng bằng code, vì cần nhìn xuyên vỏ máy và làm chậm đúng một bước phim.
- Kiểm tra — Bánh chỉ quay khi chốt trong rãnh. Phim dịch đúng một bước.

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Chốt đi tiếp, kéo bánh chữ thập quay được một phần tư vòng rồi tự trượt ra ngoài. Trong lúc chốt đi vòng về, mặt tròn của đĩa áp vào một hõm trên bánh, giữ nó đứng yên. Mình nối bánh này với trục có răng vừa khít mấy lỗ bên mép phim. Chỉnh sao cho một bước kéo đúng một ô. |
| Ý khoa học | Đĩa khóa giữ bánh bị dẫn trong pha nghỉ của cơ cấu chữ thập bốn rãnh. [1,2]. |
| Nhịp chữ | Đổi hình đúng lúc nghe “tự trượt ra ngoài”, mốc lấy từ WAV bằng hàm T trong ve.py. |

## Khung 05 · Vẫn còn một vệt · 17.03 s

- Chủ thể — Máy hoàn chỉnh chưa có cánh chắn, tường phía trên.
- Hình đầu — Máy chạy, bóng nảy trên tường.
- Cụm lời đổi hình — Mình quay chậm
- Chuyển động — Khoanh cái đuôi mờ, phanh máy lại giữa lúc chốt đẩy bánh.
- Hình chốt — Tường hiện nửa ô trên, nửa ô dưới, đèn vẫn sáng.
- Bố cục — Cùng góc khung 4.
- Tư liệu — Đồ họa tự dựng bằng code, vì cần nhìn xuyên vỏ máy và làm chậm đúng một bước phim.
- Kiểm tra — Vạch đen giữa hai ô nằm giữa tường khi bánh đi nửa bước.

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Cho máy chạy lại nào. Quả bóng đã nảy lên thật rồi. Nhưng nhìn kỹ phía dưới chấm trắng, vẫn còn một cái đuôi mờ mờ. Mình quay chậm đúng lúc cái chốt đẩy bánh xe. Ô trên chưa ra hết, ô dưới đã vào được một nửa. Và suốt quãng đường ấy, đèn vẫn đang chiếu lên tường. |
| Ý khoa học | Mắt còn nhận ánh sáng trong lúc đổi hình. [1,2]. |
| Nhịp chữ | Đổi hình đúng lúc nghe “Mình quay chậm”, mốc lấy từ WAV bằng hàm T trong ve.py. |

## Khung 06 · Một khoảnh khắc tối · 17.27 s

- Chủ thể — Bàn tay rồi cánh chắn quay ở đầu ống kính.
- Hình đầu — Tay đưa vào từ mép phải.
- Cụm lời đổi hình — tối sầm
- Chuyển động — Tay che đúng lúc phim chạy. Đổi sang cánh quay lắp lệch, sáng khi trượt và tối khi đứng. Xoay cánh nửa vòng.
- Hình chốt — Tường tối đúng lúc chốt kéo.
- Bố cục — Phóng nhẹ về phía cánh chắn, tường giữ nguyên.
- Tư liệu — Đồ họa tự dựng bằng code, vì cần nhìn xuyên vỏ máy và làm chậm đúng một bước phim.
- Kiểm tra — Pha cánh lệch nửa vòng trước khi chỉnh, về 0 sau “Xoay cánh”.

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Mỗi lần đổi hình, nếu mình lấy tay che đèn đi thì sao? Bức tường tối sầm một lát, nhưng cái đuôi cũng biến mất. Mình thay bàn tay bằng một cánh chắn quay cùng máy. Khoan, lắp lệch rồi. Nó che mất lúc hình đang đẹp nhất, còn lúc phim trượt thì lại mở. Xoay cánh đi một chút. |
| Ý khoa học | Độ lệch pha của cánh chắn làm lộ phần phim đang di chuyển. [1,2]. |
| Nhịp chữ | Đổi hình đúng lúc nghe “tối sầm”, mốc lấy từ WAV bằng hàm T trong ve.py. |

## Khung 07 · Hai lần sáng · 18.27 s

- Chủ thể — Cánh kép nối dây đai với đĩa chốt.
- Hình đầu — Chốt vào rãnh, cánh che kín.
- Cụm lời đổi hình — dùng thêm một cánh
- Chuyển động — Mở sáng khi phim đứng, thêm cánh thứ hai ngắt sáng giữa pha nghỉ, đếm hai đốm đèn.
- Hình chốt — Hai đốm đèn sáng, bóng vẫn ở cùng một chỗ.
- Bố cục — Hai đốm đếm ở khoảng trống bên phải phim.
- Tư liệu — Đồ họa tự dựng bằng code, vì cần nhìn xuyên vỏ máy và làm chậm đúng một bước phim.
- Kiểm tra — Đếm hai lần sáng với cùng một ô, không có bước phim ở giữa.

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Bây giờ, chốt vào rãnh thì cánh vừa che kín. Phim nằm yên, ánh sáng mới lọt qua. Còn một chuyện nữa. Cứ sáng rồi tối như thế, màn ảnh dễ nhấp nháy. Có loại máy dùng thêm một cánh, ngắt sáng thêm một lần ngay khi hình vẫn đang đứng yên. Vậy là cùng một hình được chiếu sáng hai lần. |
| Ý khoa học | Cánh kép có thể chiếu cùng một hình hai lần để bớt nhấp nháy. [1,2]. |
| Nhịp chữ | Đổi hình đúng lúc nghe “dùng thêm một cánh”, mốc lấy từ WAV bằng hàm T trong ve.py. |

## Khung 08 · Đường nảy · 19.42 s

- Chủ thể — Bóng có chấm trắng nảy trên tường và năm ô phim quanh nó.
- Hình đầu — Hai hàng dấu 24 hình và 48 lần sáng.
- Cụm lời đổi hình — Giờ bạn thử tìm
- Chuyển động — Phóng tường, chấm trắng đi hết một lần nảy. Máy trở lại, chậm dần, phóng vào cửa chiếu.
- Hình chốt — Bóng rõ trên tường, ô phim trong cửa đứng yên.
- Bố cục — Tường lớn khi tìm chấm, cửa chiếu lớn khi chốt.
- Tư liệu — Đồ họa tự dựng bằng code, vì cần nhìn xuyên vỏ máy và làm chậm đúng một bước phim.
- Kiểm tra — Khung cuối phải sáng và phim đứng yên.

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Một giây vẫn chỉ có hai mươi bốn hình khác nhau, nhưng có tới bốn mươi tám lần sáng. Giờ bạn thử tìm chấm trắng lúc đầu xem. Nó đi xuống, chạm đất, rồi bật lên cùng quả bóng. Ở trong máy chiếu, cuộn phim vẫn chạy. Còn ở cái ô nhỏ trước đèn, cứ mỗi lần bạn thấy rõ quả bóng, tấm phim lại đang đứng yên. |
| Ý khoa học | Số lần chiếu sáng và số tư thế khác nhau là hai đại lượng riêng. [1,2]. |
| Nhịp chữ | Đổi hình đúng lúc nghe “Giờ bạn thử tìm”, mốc lấy từ WAV bằng hàm T trong ve.py. |

## Soát hình e83b139523032b6d140c
- 01 @ 2.64 s — Ô phim lớn, bóng đỏ và chấm trắng đọc được ngay khi lời gọi tới.
- 01 @ 17.05 s — Tường chỉ còn dải đỏ dọc, vòng vàng khoanh đúng chỗ chấm trắng vừa mất.
- 03 @ 15.20 s — Chốt nằm trong miệng rãnh, không cắt qua thân bánh.
- 04 @ 17.14 s — Một phần tư vòng ứng với đúng một ô trên dải phim.
- 05 @ 12.77 s — Vạch đen giữa hai ô đi qua giữa tường khi chốt còn trong rãnh, đèn vẫn sáng.
- 06 @ 12.95 s — Cánh lắp lệch che tường đúng câu “Nó che mất lúc hình đang đẹp nhất”.
- 07 @ 17.72 s — Hai đốm sáng đếm trên cùng một ô phim đứng yên.
- 08 @ 8.74 s — Mỗi hình chỉ có một quả bóng, vệt chấm nhỏ theo đúng chấm trắng.
- 08 @ 18.84 s — Bóng rõ trên tường, ô trong cửa chiếu đứng yên.
