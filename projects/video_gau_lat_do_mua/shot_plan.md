# Thiết kế thành phẩm · Cứ đầy là tự đổ, làm sao máy vẫn đo được cả trận mưa?

- Điều cần thấy — Mỗi lần gàu lật là một phần mưa bằng nhau, nên chỉ cần đếm số lần lật.
- Mốc xuyên bài — Vòi phễu ở giữa, gàu vàng bên trái, gàu xanh bên phải, cùng một trục quay suốt bài.
- Chất liệu và ánh sáng — Gàu vàng và xanh, vỏ xám than, nước trong, màn số hổ phách. Trời đêm mưa chuyển sang sáng.
- Quan hệ chữ và hình — Lời ở vùng trời tối phía trên, hiện từng tiếng theo WAV. Máy ở giữa, băng ghi và thước nằm thấp.

Hai gàu gắn cứng trên một đòn nên góc của chúng luôn đi cùng nhau. Mặt nước trong gàu luôn nằm ngang và chiều cao theo căn bậc hai của phần đầy. Một lần lật ứng với 0,2 mm, năm lần ứng với 1 mm. Khi đếm, máy bắt đầu ở phía gàu xanh nên sau năm lần gàu vàng đang hứng. Hai dải giấy cuối bài chỉ so khoảng cách giữa các dấu, độ dài hai dải không cùng thang và được ghi 1 phút, 1 giờ.

## Khung 01 · Cơn mưa đi đâu · 15.58 s

- Chủ thể — Máy đo mưa vỏ kín, màn số hổ phách, đất dưới chân máy.
- Hình đầu — Mưa rơi trên máy, con số tăng.
- Cụm lời đổi hình — mở nắp
- Chuyển động — Trời sáng, mưa tạnh, vỏ trước trượt đi, vài giọt cuối thấm xuống đất. Máy mờ đi, phễu và cốc hiện ra.
- Hình chốt — Phễu treo trên một cốc trống.
- Bố cục — Máy đứng giữa hình.
- Tư liệu — Đồ họa tự dựng bằng code, vì cần cắt đôi máy và giữ đúng một giọt qua hai khung.
- Kiểm tra — Trong máy gần như trống mà màn số vẫn giữ.

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Mưa cả đêm. Sáng ra, mình chạy tới cái máy đo mưa, mở nắp xem hứng được bao nhiêu nước. Ủa, nước chảy hết xuống đất rồi. Thế mà máy vẫn ghi được đêm qua mưa bao nhiêu. Thử làm lại cái máy này nhé. Bắt đầu bằng một cái phễu và một cái cốc thật nhỏ. |
| Ý khoa học | Nước hứng được có thể chuyển thành số đếm rồi xả đi. [1,2]. |
| Nhịp chữ | Đổi hình đúng lúc nghe “mở nắp”, mốc lấy từ WAV bằng hàm T trong ve.py. |

## Khung 02 · Miệng phễu · 18.48 s

- Chủ thể — Hai phễu có diện tích miệng một và hai.
- Hình đầu — Hai phễu hạ xuống dưới cùng màn mưa.
- Cụm lời đổi hình — gấp đôi về diện tích
- Chuyển động — Cốc phải lên cao gấp đôi cốc trái. Xả xuống hai khay rộng bằng miệng phễu, góc nhìn hạ về ngang tầm.
- Hình chốt — Hai lớp nước ngang nhau trên một đường gạch.
- Bố cục — Hai cột thẳng hàng, phễu, cốc, khay.
- Tư liệu — Đồ họa tự dựng bằng code, vì cần cắt đôi máy và giữ đúng một giọt qua hai khung.
- Kiểm tra — Bán kính lệch nhau 1,41 lần nên diện tích gấp đôi.

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Đầu tiên, tại sao người ta lại đo mưa bằng mi li mét? Mình đặt hai cái phễu cạnh nhau. Phễu có miệng rộng gấp đôi về diện tích thì hứng được khoảng gấp đôi nước. Bây giờ đổ nước của mỗi phễu ra một cái khay phẳng, rộng đúng bằng miệng phễu đó. Nhìn ngang xem. Hai lớp nước cao gần như nhau. |
| Ý khoa học | Cùng trận mưa, lượng nước hứng được tỉ lệ với diện tích hứng ngang. [1,2]. |
| Nhịp chữ | Đổi hình đúng lúc nghe “gấp đôi về diện tích”, mốc lấy từ WAV bằng hàm T trong ve.py. |

## Khung 03 · Cốc tràn · 17.03 s

- Chủ thể — Một phễu, một cốc có vạch đỏ, tờ ghi.
- Hình đầu — Mưa nhỏ vào cốc.
- Cụm lời đổi hình — không phẩy hai
- Chuyển động — Vạch hiện trên cốc, lớp nước mỏng nằm phủ miệng phễu. Kẻ một nét lên giấy, nước dâng quá vạch rồi tràn.
- Hình chốt — Nước tràn hai bên, tờ giấy vẫn chỉ có một nét.
- Bố cục — Phễu trên, cốc dưới, giấy bên phải.
- Tư liệu — Đồ họa tự dựng bằng code, vì cần cắt đôi máy và giữ đúng một giọt qua hai khung.
- Kiểm tra — Chỉ có một nét ghi dù nước vượt vạch.

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Mình chọn một cái phễu thôi. Chỉnh sao cho mỗi lần cốc hứng tới vạch, lượng nước đó đủ phủ lên diện tích miệng phễu một lớp dày không phẩy hai mi li mét. Rồi, đến vạch rồi. Ghi một lần. Khoan, mưa vẫn rơi mà cốc bắt đầu tràn. Ai sẽ đứng đây suốt đêm để đổ nước đi? |
| Ý khoa học | Thể tích gàu và diện tích hứng quy định lượng mưa tương ứng một lần lật. [1,2]. |
| Nhịp chữ | Đổi hình đúng lúc nghe “không phẩy hai”, mốc lấy từ WAV bằng hàm T trong ve.py. |

## Khung 04 · Chiếc bập bênh · 17.47 s

- Chủ thể — Gàu vàng một bên trục và quả cân nhỏ bên kia.
- Hình đầu — Cốc nằm trên thanh có trục.
- Cụm lời đổi hình — làm cả gàu lật
- Chuyển động — Cốc trượt lệch, đổi thành gàu. Nước dâng, mũi tên chỉ xuống, gàu lật và nước trượt qua mép.
- Hình chốt — Giọt kế tiếp lơ lửng trên miệng phễu, gàu còn cúi.
- Bố cục — Cận nhẹ vào máy rồi lùi lại.
- Tư liệu — Đồ họa tự dựng bằng code, vì cần cắt đôi máy và giữ đúng một giọt qua hai khung.
- Kiểm tra — Nước chỉ thoát khi sàn gàu dốc ra ngoài.

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Mình gắn cốc lên một cái trục, lệch sang một bên, rồi biến nó thành cái gàu nhỏ. Khi đủ nước, sức nặng bên này làm cả gàu lật xuống. Nước đổ ra ngoài. Được rồi, chẳng cần ai đổ hộ nữa. Nhưng bạn nhìn cái giọt đang lơ lửng ngay trên miệng phễu ấy. Bây giờ nó rơi vào đâu? |
| Ý khoa học | Nước tích dần làm thay đổi mô men quanh trục. [1,2]. |
| Nhịp chữ | Đổi hình đúng lúc nghe “làm cả gàu lật”, mốc lấy từ WAV bằng hàm T trong ve.py. |

## Khung 05 · Hai bên đổi việc · 17.82 s

- Chủ thể — Gàu xanh gắn đối diện gàu vàng.
- Hình đầu — Giọt cũ vẫn ở chỗ cũ, gàu xanh trượt vào.
- Cụm lời đổi hình — lọt vào gàu xanh
- Chuyển động — Giọt rơi qua phễu, qua vòi vào gàu xanh. Gàu xanh đầy, lật, gàu vàng trở về, rồi hai bên thay nhau.
- Hình chốt — Hai gàu đổi chỗ nhiều lần trong mưa.
- Bố cục — Cùng góc với cuối khung 4.
- Tư liệu — Đồ họa tự dựng bằng code, vì cần cắt đôi máy và giữ đúng một giọt qua hai khung.
- Kiểm tra — Đúng một giọt đi suốt từ khung 4. Hai gàu quay cùng một góc.

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Mình nối thêm một cái gàu giống hệt vào phía bên kia. Thế là có một chiếc bập bênh. Gàu vàng vừa cúi xuống đổ nước thì gàu xanh đã ngẩng lên, nằm ngay dưới vòi. Giọt ban nãy lọt vào gàu xanh. Đến lượt bên xanh đầy, bên vàng lại trở về. Cứ thế, hai đứa thay phiên nhau trực đêm. |
| Ý khoa học | Hai gàu gắn cùng đòn quay luân phiên vào vị trí hứng. [1,2]. |
| Nhịp chữ | Đổi hình đúng lúc nghe “lọt vào gàu xanh”, mốc lấy từ WAV bằng hàm T trong ve.py. |

## Khung 06 · Ai đếm hộ · 18.02 s

- Chủ thể — Nam châm ở tay đòn, công tắc hai lá trong ống thủy tinh.
- Hình đầu — Trời sáng, hai gàu gần trống.
- Cụm lời đổi hình — hai lá chạm
- Chuyển động — Lại gần tay đòn, gắn nam châm, đặt công tắc giữa quãng quét. Nam châm qua giữa thì hai lá chạm rồi rời.
- Hình chốt — Màn đếm tăng thêm một cho mỗi lượt.
- Bố cục — Cận trục quay rồi lùi ra.
- Tư liệu — Đồ họa tự dựng bằng code, vì cần cắt đôi máy và giữ đúng một giọt qua hai khung.
- Kiểm tra — Hai lá chỉ chạm khi nam châm ở giữa, không chạm khi dừng ở hai đầu.

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Sáng ra, cả hai bên đều gần trống. Mình vẫn chưa biết chúng vừa đổi chỗ bao nhiêu lần. Thêm một viên nam châm nhỏ vào tay đòn. Ngay giữa đường nó đi qua, đặt một công tắc có hai lá kim loại mảnh. Mỗi lượt nam châm lướt qua, hai lá chạm nhau trong chốc lát. Mình nối công tắc với bộ đếm. |
| Ý khoa học | Nam châm qua công tắc lưỡi gà tạo một xung điện mỗi lượt. [1,2]. |
| Nhịp chữ | Đổi hình đúng lúc nghe “hai lá chạm”, mốc lấy từ WAV bằng hàm T trong ve.py. |

## Khung 07 · Đếm cùng nhau · 16.93 s

- Chủ thể — Máy đủ bộ, thước một milimét chia năm phần.
- Hình đầu — Bộ đếm về không, gàu xanh đang hứng.
- Cụm lời đổi hình — Con số
- Chuyển động — Đếm năm lần lật, năm phần thước đầy dần. Ba giọt rơi thêm, số giữ nguyên. Lại gần lòng gàu vàng.
- Hình chốt — Vũng nước nhỏ dưới vạch đỏ trong gàu vàng.
- Bố cục — Máy ở giữa, thước ở nền đất, sau đó cận gàu.
- Tư liệu — Đồ họa tự dựng bằng code, vì cần cắt đôi máy và giữ đúng một giọt qua hai khung.
- Kiểm tra — Số đếm là 5 trước và sau ba giọt lẻ.

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Đếm cùng mình thử nhé. Một, hai, ba, bốn, năm. Mỗi lần là không phẩy hai mi li mét. Năm lần vừa tròn một mi li mét mưa. Giờ cho thêm ba giọt nữa. Con số chẳng nhúc nhích. Ba giọt ấy có bị mất không? Nhìn vào lòng gàu vàng kìa. Chúng vẫn ở đó, chỉ chưa đủ làm gàu lật. |
| Ý khoa học | Năm lần lật ở độ phân giải 0,2 mm ứng với 1 mm đã ghi. [1,2]. |
| Nhịp chữ | Đổi hình đúng lúc nghe “Con số”, mốc lấy từ WAV bằng hàm T trong ve.py. |

## Khung 08 · Dấu vết còn lại · 18.45 s

- Chủ thể — Máy đo trong mưa to rồi vỏ khép lại, hai băng ghi.
- Hình đầu — Dòng nước lớn chảy vào gàu vàng.
- Cụm lời đổi hình — hụt nước
- Chuyển động — Lật chậm, vài giọt văng ra lúc hai gàu đổi chỗ. Vỏ khép, hai dải năm dấu hiện ra, một dải dồn và một dải thưa.
- Hình chốt — Một dải dấu thưa nằm dưới máy trong nắng sáng.
- Bố cục — Trở lại góc khung 1.
- Tư liệu — Đồ họa tự dựng bằng code, vì cần cắt đôi máy và giữ đúng một giọt qua hai khung.
- Kiểm tra — Hai dải đều có năm dấu và màn số cùng là 1,0.

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Nếu mưa quá to, lúc hai gàu đổi chỗ vẫn có thể hụt nước. Còn có một chuyện cái máy này kể được rất hay. Cùng năm lần lật, dồn trong một phút hay rải suốt cả giờ, bạn thấy trận nào mưa gấp hơn? Hóa ra nước đã chảy đi hết, mà nhìn khoảng cách giữa những lần lật, mình vẫn nghe được nhịp mưa đêm qua. |
| Ý khoa học | Thiết bị có giới hạn độ phân giải và có thể sai số lúc chuyển gàu trong mưa lớn. [1,2]. |
| Nhịp chữ | Đổi hình đúng lúc nghe “hụt nước”, mốc lấy từ WAV bằng hàm T trong ve.py. |

## Soát hình aab51fbb2afebe5730fc
- 01 @ 2.40 s — Máy đo và số 12,4 hiện ngay từ hình đầu. Mặt cắt cho thấy nước thoát hai lỗ đáy, số vẫn giữ.
- 02 @ 15.00 s — Hai phễu khác miệng, hai lớp nước cùng độ cao, đường gióng ngang trùng nhau.
- 04 @ 11.00 s — Gàu vàng tựa chốt trái, giọt đang rơi được khoanh và giữ lại cho khung sau.
- 05 @ 8.00 s — Gàu xanh gắn cùng trục, giọt cũ rơi đúng vào ngăn xanh. Không có hai ngăn cùng hứng.
- 07 @ 6.00 s — Năm lần lật lấp đủ năm vạch 0,2, bộ đếm dừng ở 5. Ba giọt thêm không làm số tăng.
- 08 @ 10.00 s — Hai chuỗi cùng năm vạch, một chuỗi dồn trong một phút, một chuỗi rải trong một giờ. Chữ không đè hình.
