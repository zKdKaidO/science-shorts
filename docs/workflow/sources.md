# Nguồn phát hiện và kiểm chứng khoa học

Science Shorts giải thích khoa học phổ thông bằng tiếng Việt. Chọn một hiện tượng dễ quan sát hoặc một phát hiện giúp người xem hiểu thêm. Phạm vi gồm vật lý, hóa học, sinh học, sinh lý người, thiên văn, Trái Đất, vật liệu, đời sống và nguyên lý kỹ thuật. Tin tức giúp tìm câu hỏi. Không có hạn ngạch Việt Nam, không ưu tiên độ nóng.

## Phát hiện

[Danh sách RSS](../../references/feeds.yaml) được thử ngày 17/12/2026 bằng cách tải và phân tích item thật. NASA, ESA và MIT cung cấp tư liệu từ tổ chức nghiên cứu. Physics World, Phys.org, ScienceDaily và hai chuyên mục khoa học Việt Nam cung cấp đầu mối. Nhánh Earth của ScienceDaily bổ sung địa khoa học. Từng nguồn có thể gián đoạn. Đã bỏ Trends, báo thời sự, mục Xe và Sức khỏe tổng hợp. Chỉ thêm feed sau khi kiểm tra HTTP, tiêu đề, liên kết, ngày và một số bài thực tế.

Task ScienceShorts-ThuThapTin chạy sau đăng nhập một phút và lúc 07:00. Lệnh cũ qua `cong_cu/thu_thap.py` gọi `tools/thu_thap.py --neu-chua-chay --mo`. Giữ JSONL đầu vào trong `data/news/` tối đa 14 ngày khi có dữ liệu thay thế, trừ ngày còn trong hàng đợi. `da_thay.json` chống lặp URL trong 21 ngày. Tin thiếu ngày không được coi là vừa công bố. Không dùng thời điểm quét để ghi ngày xuất bản.

Tầng đầu loại tin sai chuyên mục, trùng URL và tiêu đề gần nhau. Danh sách xoay vòng giữa nguồn và kiểu tiêu đề, giữ cả bài không khớp từ khóa. Tối đa 16 ứng viên, không phải điểm chất lượng. Bước AI tiếp tục gộp cùng sự kiện dù báo dùng từ khác. Nếu hôm nay thiếu, mở rộng trong cửa sổ 14 ngày hoặc chọn hiện tượng đời sống có nền tảng vững. Không biến giả thuyết thành phát hiện đã xác nhận.

## Kiểm chứng trước khi đề xuất

- Vũ trụ dùng [NASA Science](https://science.nasa.gov/) và [ESA](https://www.esa.int/). Địa chất và thời tiết dùng [USGS](https://www.usgs.gov/), [NOAA](https://www.noaa.gov/), [WMO](https://wmo.int/) và [Trung tâm Dự báo KTTV quốc gia](https://nchmf.gov.vn/).
- Vật lý, hóa học và vật liệu dùng công bố gốc, [NIST](https://physics.nist.gov/), [IUPAC](https://goldbook.iupac.org/) và [PubChem](https://pubchem.ncbi.nlm.nih.gov/).
- Sinh học, sinh lý và đời sống dùng nghiên cứu gốc qua [PubMed](https://pubmed.ncbi.nlm.nih.gov/), tổng quan hệ thống, [WHO](https://www.who.int/) hoặc cơ quan chuyên ngành. Không đưa lời khuyên y tế cá nhân.
- Đọc đúng tài liệu hỗ trợ cơ chế. Kiểm tra tác giả, ngày công bố, đối tượng, điều kiện, giới hạn. Dẫn URL cụ thể. Nguồn tổng hợp hoặc trang chủ không đủ. Với tin mỏng, mở bài gốc. Nếu không kiểm chứng được thì loại. Với sự kiện đang điều tra chỉ giải thích nguyên lý độc lập, không quy kết nguyên nhân.

Xem [tiêu chí chấm](ranking.md) và [quy trình sản xuất](production.md).
