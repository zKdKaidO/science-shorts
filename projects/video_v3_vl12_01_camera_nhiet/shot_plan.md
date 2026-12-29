# Hai lon trên bàn quang học

Cả bài chỉ một phép thử. Nhìn hai thân lon, tìm lon có nước nóng và giữ nguyên lựa chọn sau khi xoay đế. Đế gỗ có một chấm bên trái và hai chấm bên phải. Lon phải nóng. Vệt dán bị xé xéo là dấu mốc. Phòng xanh đậm, vân gỗ hắt ấm, sáng từ trái. Giữ cùng độ phóng đại khi đổi nhiệt ảnh. Chuyển sang một lon ở cảnh 3 để không lẫn hướng trong tư liệu hãng.

Đối chiếu [1] đến [5] của script. Ảnh đo FLIR và hình trong bài học không công bố quyền dùng lại cho kênh. Tự dựng toàn bộ bằng hình khối vector và shader. Không nhận là footage. Dùng hai số hãng công bố và ghi FLIR ở cận cảnh. Thang màu cố định trên màn ảnh nhiệt, vàng nóng hơn xanh. Hạ tay về phía tường phải làm mất hình bàn tay, đầu dò không chạy theo phản xạ. Chữ phủ sau cùng. Cụm đọc sáng theo từ, giữ nguyên vị trí, ngắt theo ngữ nghĩa, trên hoặc dưới tránh dải giữa. Ánh nhấn vàng và lam theo vật. Kiểm riêng vệt xé, duy trì vị trí khi cắt. Lời mẫu G-OmniVoice trên GPU, preset B, tắt nhạc, âm đưa máy / xoay rất nhẹ, không dùng tiếng bấm báo chữ. Dùng mốc lời căn trực tiếp theo giây trong từng WAV. Mục tiêu -14 LUFS, trần PCM -2 dBTP.

- Điều cần thấy — Cùng một lon nóng, trên camera đổi điểm đo thì số báo thay đổi.
- Mốc xuyên bài — Một chấm trái, hai chấm phải, miếng dán xé góc.
- Chất liệu và ánh sáng — Kim loại xước hắt sáng chéo trên bàn gỗ, xanh mát, vàng nóng.
- Quan hệ chữ và hình — Phụ đề trên hoặc dưới theo bố cục. Chỉ ghi số liệu tại chỗ đo. Không tên bài, logo hay gạch chuyển khung.

## Khung 01 · Tìm lon nước nóng

- Lời đã duyệt — Bạn cầm hộ mình chiếc camera nhiệt nhé. Trong hai lon này có một lon đựng nước nóng. Đừng chạm tay vào. Bạn tìm được lon nào không? Soi bên trái thử xem. Xanh lè. Bên phải. Cũng xanh lè. À, mình còn một cuộn băng dính. Hay là mình dùng cái này nhỉ?
- Chủ thể — Cặp lon thép đánh bóng trên đế chấm
- Hình đầu — Hai lon cùng màu kim loại
- Cụm lời đổi hình — Soi bên trái
- Chuyển động — Mở bằng hai lon kim loại có cùng kích thước. Đặt một chấm tròn và hai chấm trên hai đế gỗ. Đưa máy qua trái rồi sang phải, giữ thang màu. Chỉ thấy thân lon. Cuộn băng lăn vào, khựng lại.
- Hình chốt — Tâm ngắm sang phải mà vẫn thấy xanh, cuộn băng lăn tới
- Bố cục — Cặp lon thép đánh bóng trên đế chấm ở dải giữa, lời ở trên.
- Tư liệu — Tự dựng trên GPU để tách tín hiệu phát và phản xạ, hình học nhất quán.
- Kiểm tra — Bài toán phỏng theo phép so hai lon của FLIR [1]. Hạn chế tầm nhìn ở phần thành kim loại bóng đang phản chiếu cùng một bức tường mát.

## Khung 02 · Vệt sáng bị xé mất một góc

- Lời đã duyệt — Thật ra trước khi rót nước, mình đã dán một mẩu vào lưng mỗi lon rồi. Bạn cứ giữ máy ở đấy. Mình xoay cái đế một chút nhé. Ơ, có một vệt sáng rực lên kìa. Nhìn kỹ xem. Vệt ấy có cả cái góc bị xé xéo, y hệt miếng băng dính.
- Chủ thể — Hai đế quay giữ nguyên thứ tự
- Hình đầu — Lưng lon hiện vùng dán
- Cụm lời đổi hình — xoay cái đế
- Chuyển động — Tua ngắn về lúc hai lon rỗng. Dán hai mẩu có cùng vết xé rồi trở lại. Chỉ xoay đế bằng tay quay, lon hai chấm bên phải lộ vệt vàng, bên trái lộ mẩu gần màu nền. Trở về ánh sáng thường để khớp vết xé.
- Hình chốt — Góc xé trùng vùng sáng bên phải
- Bố cục — Hai đế quay giữ nguyên thứ tự ở dải giữa, lời ở dưới.
- Tư liệu — Tự dựng trên GPU để tách tín hiệu phát và phản xạ, hình học nhất quán.
- Kiểm tra — Chi tiết vết xé dùng để nhận diện vùng dán. Miếng dán phù hợp được dán trước khi làm nóng, chờ cân bằng. [1]

## Khung 03 · Chênh gần năm chục độ

- Lời đã duyệt — Đây là số đo thật của một hãng camera nhiệt. Trên miếng băng dính, gần bảy mươi ba độ. Dịch sang phần kim loại ngay bên cạnh, chỉ còn khoảng hai mươi tư độ. Thế thì lạ thật. Miếng băng dính lấy đâu ra nhiệt mà nóng hơn cả cái lon đang làm nóng nó?
- Chủ thể — Cận miếng dán trên lon nóng
- Hình đầu — Vệt vàng trên nền xanh
- Cụm lời đổi hình — Dịch sang
- Chuyển động — Vẽ lại phép đo, ghi FLIR nhỏ bên cạnh số liệu. Một tâm ngắm di chuyển giữa hai vùng đủ rộng, đóng băng hình khi hai số cùng xuất hiện. Giữ nguyên thang màu.
- Hình chốt — Tâm rời miếng dán, giữ đồng thời hai số
- Bố cục — Cận miếng dán trên lon nóng ở dải giữa, lời ở trên.
- Tư liệu — Tự dựng trên GPU để tách tín hiệu phát và phản xạ, hình học nhất quán.
- Kiểm tra — Số đo biểu kiến của FLIR trên cùng một lon nóng, lần lượt 72,8 °C và 23,5 °C [1]. Câu hỏi thử giả thuyết, chưa kết luận về chênh lệch nhiệt độ thật.

## Khung 04 · Mượn một cái hộp

- Lời đã duyệt — Mình thử bỏ hẳn băng dính đi nhé. Đây là khối Leslie. Cứ hình dung một cái lon vuông, mỗi mặt được làm một kiểu. Mình đổ nước nóng vào. Hai đầu đo áp sát mặt sơn đen và mặt kim loại bóng báo nóng gần như nhau. Còn trên camera của bạn thì sao? Lại một bên vàng, một bên xanh.
- Chủ thể — Hộp vuông có cổ rót
- Hình đầu — Hai mặt lộ sơn và kim loại
- Cụm lời đổi hình — Hai đầu đo
- Chuyển động — Cắt khớp từ miếng băng sang mặt sơn đen của chiếc hộp. Dùng hai đầu dò có sẵn từ đầu, cột nhiệt gần ngang. Mở màn hình máy. Để lại hai lon trên bàn.
- Hình chốt — Cặp đầu dò ngang nhau mà hai mảng màu khác nhau
- Bố cục — Hộp vuông có cổ rót ở dải giữa, lời ở trên.
- Tư liệu — Tự dựng trên GPU để tách tín hiệu phát và phản xạ, hình học nhất quán.
- Kiểm tra — Khối nước nóng [2], so bề mặt ở gần cùng nhiệt độ [3,4]. Hai đầu đo tiếp xúc là phép đối chứng minh họa riêng. Giữ cài đặt độ phát xạ cao và cố định thang màu.

## Khung 05 · Một bàn tay trong hộp

- Lời đã duyệt — Giữ nguyên máy nhé. Mình đứng lệch sang một bên, giơ tay lên. Bạn thấy mấy ngón tay ở trên mặt xanh không? Mình gập một ngón. Nó cũng gập theo. Khoan đã. Tay mình còn cách cái hộp cả một đoạn. Bạn gặp chuyện này mỗi sáng, lúc đứng đánh răng trước cái gì nhỉ?
- Chủ thể — Phản chiếu một bàn tay
- Hình đầu — Mặt hộp chưa có ngón tay
- Cụm lời đổi hình — gập một ngón
- Chuyển động — Cùng góc nhìn, một ô nhỏ cho thấy tay thật, máy và hộp cách nhau. Tay phản chiếu ấm hơn tường, lạnh hơn mặt sơn. Cho khán giả tự nhận ra trước khi lộ gương.
- Hình chốt — Ngón bên phải gập đồng thời với ngón bên trái
- Bố cục — Phản chiếu một bàn tay ở dải giữa, lời ở dưới.
- Tư liệu — Tự dựng trên GPU để tách tín hiệu phát và phản xạ, hình học nhất quán.
- Kiểm tra — Phản xạ hồng ngoại trên kim loại nhẵn bóng [4,5]. Tay ấm hơn tường, nằm ngoài đường nhìn thẳng tới hộp.

## Khung 06 · Gương soi được cả hồng ngoại

- Lời đã duyệt — Đúng rồi, cái gương. Bàn tay, bức tường, rồi cả cái hộp nóng đều phát ra một thứ ánh sáng mắt mình không thấy được, gọi là tia hồng ngoại. Bạn nhìn đường đi từ bàn tay nhé. Gặp mặt bóng, tia ấy phản xạ vào ống kính. Mình hạ tay xuống. Giờ cái gì đang soi gương? Bức tường mát phía sau mình.
- Chủ thể — Đường phản xạ trên một mặt bóng
- Hình đầu — Ngón tay mở ra
- Cụm lời đổi hình — hạ tay xuống
- Chuyển động — Gương phòng tắm lóe lên và đổi thành mặt bóng tại đúng vị trí. Nhìn từ trên xuống. Giữ vị trí thấu kính, vẽ đúng góc tới và góc phản xạ. Hạ tay để lộ đường từ tường.
- Hình chốt — Tường chiếm chỗ tay và tia quay vào máy
- Bố cục — Đường phản xạ trên một mặt bóng ở dải giữa, lời ở trên.
- Tư liệu — Tự dựng trên GPU để tách tín hiệu phát và phản xạ, hình học nhất quán.
- Kiểm tra — Máy nhận tín hiệu do vật tự phát và tín hiệu từ môi trường phản xạ [4,5]. Phần này lần theo đường phản xạ.

## Khung 07 · Hộp nóng đâu rồi

- Lời đã duyệt — Thế còn tia hồng ngoại do chính mặt kim loại nóng phát ra đâu? Vẫn có đấy. Nhưng ở cùng nhiệt độ, mặt bóng này tự phát ra ít hơn mặt sơn rất nhiều. Mình gọi đó là độ phát xạ thấp. Máy đang được chỉnh để đo mặt sơn. Gặp mặt bóng, nó thu chủ yếu là tia từ bức tường mát phản chiếu tới. Thế là nó báo thấp hẳn đi.
- Chủ thể — Mặt sơn và kim loại trong cùng hình cắt
- Hình đầu — Giữ máy thu bên phải
- Cụm lời đổi hình — mặt bóng này
- Chuyển động — Tách đường cam mảnh xuất phát ở kim loại khỏi đường xanh từ tường. Đổi qua mặt sơn, phần tự phát nổi rõ. Chuyển qua mặt sơn trắng, duy trì góc đo.
- Hình chốt — Hai nguồn cùng gửi bức xạ tới vùng nhìn
- Bố cục — Mặt sơn và kim loại trong cùng hình cắt ở dải giữa, lời ở dưới.
- Tư liệu — Tự dựng trên GPU để tách tín hiệu phát và phản xạ, hình học nhất quán.
- Kiểm tra — Khác biệt trong dải hồng ngoại máy thu. Máy đặt cho bề mặt phát xạ cao sẽ đánh giá thấp nhiệt độ mặt bóng trong cảnh này [3,4].

## Khung 08 · Xoay đế lại lần nữa

- Lời đã duyệt — Thử mặt sơn trắng xem. Vẫn sáng gần như mặt sơn đen. Hóa ra nhìn màu sơn thôi thì chưa đoán được. Giờ bạn biết mình cần miếng băng dính để làm gì rồi đấy. Loại này phát hồng ngoại rất tốt. Dán sát, đợi nó nóng bằng thành lon, rồi chỉnh máy cho đúng với miếng dán. Nào, bạn chọn lon nào?
- Chủ thể — Mặt sơn trắng và lưng hai lon
- Hình đầu — Mặt trắng dưới ánh sáng thường
- Cụm lời đổi hình — mặt sơn trắng
- Chuyển động — Giữ khung hai mặt sơn. Cắt khớp về miếng dán. Máy đã đặt cho độ phát xạ cao của băng. Chớp nhẹ tâm ngắm giữa hai miếng, chưa báo đáp án.
- Hình chốt — Hai mẩu dán khác màu
- Bố cục — Mặt sơn trắng và lưng hai lon ở dải giữa, lời ở trên.
- Tư liệu — Tự dựng trên GPU để tách tín hiệu phát và phản xạ, hình học nhất quán.
- Kiểm tra — So sánh hai loại sơn cụ thể [3]. Chờ cân bằng với thành lon, băng phù hợp dải đo và nhiệt độ, đủ rộng cho điểm đo và cài máy phù hợp [1,4].

## Khung 09 · Trả camera

- Lời đã duyệt — Lon bên phải, đúng rồi. Giờ mình xoay miếng dán ra đằng sau nhé. Vệt nóng biến mất rồi. Nước đã kịp nguội chưa? Thế bạn có đổi đáp án không?
- Chủ thể — Đế hai chấm
- Hình đầu — Chọn lon có vệt vàng
- Cụm lời đổi hình — ra đằng sau
- Chuyển động — Đế hai chấm xoay đúng nửa vòng về hình đầu. Vệt sáng rời khung theo mép lon, máy lại thấy hai mảng xanh. Giữ một nhịp, chấm chọn còn nguyên dưới lon phải.
- Hình chốt — Hai lon cùng xanh như lúc đầu, khoanh vẫn giữ bên phải
- Bố cục — Đế hai chấm ở dải giữa, lời ở trên.
- Tư liệu — Tự dựng trên GPU để tách tín hiệu phát và phản xạ, hình học nhất quán.
- Kiểm tra — Che khuất vùng phát xạ cao chỉ thay đổi tín hiệu trên ảnh, nước chưa kịp nguội đáng kể. [1,4]

## Soát hình c3be51db23190e168d21

- 01 @ 7.24 s — Tâm ngắm ở trái, hai thân lon đều xanh. Đã sửa góc dán vốn lộ sớm. Không có nhãn góc hoặc vạch dưới.
- 02 @ 6.36 s — Trong nháp, thấy miếng dán quét từ mép phải vào giữa, đế chấm đúng thứ tự.
- 03 @ 12.08 s — Vệt vàng đủ rộng, vùng xanh tách khỏi vệt. Hai đường dẫn 72,8 và 23,5 không chạm lời.
- 04 @ 17.24 s — Hai cột cảm biến bằng nhau. Mặt đen đổi vàng, kim loại bóng xanh.
- 05 @ 7.52 s — Xem nháp từng bước gập ngón bên phải, chuyển động trùng giữa hai bàn tay.
- 06 @ 17.62 s — Sau khi tay hạ, đường đi xanh từ tường qua mặt bóng về máy. Nghe đoạn đổi cảnh ở 81,93 s. Tiếng lướt nhẹ ở khoảng nghỉ sau chữ gương, không che lời.
- 07 @ 14.94 s — Tia tự phát bên sơn dày hơn bên kim loại, tia phản xạ khác màu.
- 08 @ 13.50 s — Đã trở lại hai lon có miếng dán. Tâm đang ở bên trái.
- 09 @ 3.95 s — Ảnh và nháp cho thấy vệt vàng rời mặt trước, vòng chọn vẫn ở đế hai chấm. Đã nghe bản đọc mới hai cảnh đầu và các đoạn chứa tên, số, câu kết.
