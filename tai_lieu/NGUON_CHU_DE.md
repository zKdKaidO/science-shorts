# Nguồn chủ đề và kiểm chứng — kênh science-shorts (khoa học dễ hiểu)

Mục tiêu: chọn chủ đề **gắn với chuyện đang xảy ra**, thuộc bất kỳ lĩnh vực khoa học nào (vật lí, hoá, sinh, địa, thiên văn, công nghệ, an toàn đời sống), giải thích bằng **kiến thức khoa học đã được công nhận**, rõ ràng và dễ hiểu, có ích cho người xem. Đi từ chuyện ở Việt Nam trước, rồi mở rộng ra thế giới.

Nguyên tắc cốt lõi: **tin tức chỉ là cái móc (hook), không phải nguồn kiến thức.**
Báo cho biết *chuyện gì đang xảy ra*. Còn *vì sao nó xảy ra* (cơ chế, số liệu) phải lấy từ nguồn khoa học hoặc cơ quan chuyên môn ở tầng 2–3 bên dưới.
Luật kênh trong CLAUDE.md vẫn giữ nguyên: không chính trị, không tranh cãi, không lời khuyên y tế cá nhân.

---

## Tầng 1 — Phát hiện chủ đề (cái gì đang được quan tâm)

### Báo Việt Nam (RSS, đã kiểm tra lấy được ngày 08/12/2026)
| Nguồn | RSS | Dùng cho |
|---|---|---|
| VnExpress — Thời sự | https://vnexpress.net/rss/thoi-su.rss | cháy nổ, thiên tai, sự cố, chính sách năng lượng |
| VnExpress — Khoa học | https://vnexpress.net/rss/khoa-hoc.rss | công nghệ, phát hiện khoa học |
| VnExpress — Xe | https://vnexpress.net/rss/oto-xe-may.rss | nhiên liệu, pin xe điện, lốp, phanh |
| VnExpress — Sức khoẻ | https://vnexpress.net/rss/suc-khoe.rss | chỉ lấy phần vật lí/hoá (bức xạ, nhiệt, ngộ độc khí CO…) |
| Tuổi Trẻ — Thời sự | https://tuoitre.vn/rss/thoi-su.rss | đối chiếu chéo với VnExpress |
| Thanh Niên — Thời sự | https://thanhnien.vn/rss/thoi-su.rss | đối chiếu chéo |
| Dân trí — Khoa học | https://dantri.com.vn/rss/khoa-hoc.rss | khoa học phổ thông |
| Báo Chính phủ | https://baochinhphu.vn | văn bản, lộ trình chính thức (như mốc E10) |

### Xu hướng tìm kiếm
| Nguồn | Địa chỉ | Ghi chú |
|---|---|---|
| Google Trends VN | https://trends.google.com/trending/rss?geo=VN | phần lớn là xổ số, bóng đá; chỉ lọc ra từ khoá có góc khoa học ("thiên tai", "động đất", "nắng nóng"…) |
| Google Trends toàn cầu | https://trends.google.com/trending/rss?geo=US (đổi mã nước) | khi đẩy ra kênh worldwide |
| Reddit r/askscience, r/explainlikeimfive | https://www.reddit.com/r/askscience/top/.rss?t=week | câu hỏi thật người xem hay thắc mắc |

### Sự kiện tự nhiên (dữ liệu gốc, cập nhật theo phút)
| Nguồn | Địa chỉ |
|---|---|
| USGS — động đất đáng chú ý trong tuần | https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/significant_week.geojson |
| Trung tâm Dự báo KTTV quốc gia (bão, lũ, nắng nóng VN) | https://nchmf.gov.vn |
| Viện Vật lí Địa cầu (động đất VN) | http://igp-vast.vn |
| NASA — tin mới | https://www.nasa.gov/news-release/feed/ |
| NOAA — thời tiết vũ trụ (bão Mặt Trời, cực quang) | https://www.swpc.noaa.gov |

---

## Tầng 2 — Cơ quan chuyên môn (khuyến cáo an toàn và số liệu chính thức)

| Lĩnh vực | Việt Nam | Quốc tế |
|---|---|---|
| Cháy nổ, gas, PCCC | Cục Cảnh sát PCCC & CNCH — https://canhsatpccc.gov.vn | NFPA — https://www.nfpa.org · US CSB (điều tra tai nạn hoá chất, có video mô phỏng) — https://www.csb.gov/investigations/ · UK HSE (an toàn LPG) — https://www.hse.gov.uk/gas/lpg/ |
| Năng lượng, nhiên liệu | Bộ Công Thương — https://moit.gov.vn | US DOE AFDC (bảng tính chất nhiên liệu) — https://afdc.energy.gov/fuels/properties · IEA — https://www.iea.org |
| Thời tiết, khí hậu | KTTV quốc gia (như trên) | NOAA — https://www.noaa.gov · WMO — https://wmo.int |
| Bức xạ, hạt nhân | Cục An toàn bức xạ hạt nhân — https://varans.vn | IAEA — https://www.iaea.org |
| Sức khoẻ (chỉ phần vật lí/hoá) | Bộ Y tế — https://moh.gov.vn | WHO — https://www.who.int · CDC (ngộ độc CO) — https://www.cdc.gov/co/ |
| Thực phẩm, hoá chất gia dụng | Cục An toàn thực phẩm — https://vfa.gov.vn | US EPA — https://www.epa.gov |

---

## Tầng 3 — Kiến thức và số liệu gốc (dùng để viết kịch bản)

| Loại | Nguồn |
|---|---|
| Hằng số, đơn vị | NIST/CODATA — https://physics.nist.gov/cuu/Constants/ · BIPM (SI) |
| Tính chất chất (khối lượng riêng, nhiệt cháy, giới hạn cháy nổ) | NIST Chemistry WebBook — https://webbook.nist.gov · PubChem — https://pubchem.ncbi.nlm.nih.gov · CRC Handbook |
| Danh pháp, định nghĩa hoá học | IUPAC Gold Book — https://goldbook.iupac.org |
| Bách khoa đáng tin | Britannica — https://www.britannica.com · Wikipedia chỉ dùng để **tìm nguồn gốc** ở phần chú thích, không trích trực tiếp |
| Tin khoa học đã qua biên tập | Phys.org (RSS https://phys.org/rss-feed/) · ScienceDaily (RSS https://www.sciencedaily.com/rss/top/science.xml) · Nature News · Physics World · The Conversation |
| Số liệu thống kê, biểu đồ | Our World in Data — https://ourworldindata.org |
| Đối chiếu chương trình học | SGK Vật lí / Hoá học 10–12 (chương trình 2018) |

**Quy tắc kiểm chứng (đã dùng cho video E10):** mỗi số liệu trong kịch bản cần ít nhất 1 nguồn tầng 3 (hoặc tầng 2 với số liệu chính thức). Tin báo chỉ dùng cho mốc thời gian/sự kiện, và nên có ≥ 2 báo khớp nhau. Bảng "Số liệu dùng trong kịch bản" ghi trạng thái `chắc` hoặc `cần kiểm`.

---

## Ví dụ: chuỗi "nổ bình gas"
1. **Móc (tầng 1):** VnExpress/Tuổi Trẻ đưa tin nhiều vụ nổ bình gas → *gas rò rỉ trong bếp nguy hiểm thế nào?*
2. **Cơ chế (tầng 3):** LPG (propan/butan) nặng hơn không khí khoảng 1,5–2 lần nên **đọng sát sàn**. Chỉ cháy nổ khi nồng độ trong không khí nằm trong một khoảng (cỡ vài phần trăm). Gas vốn không mùi, mùi hôi là chất tạo mùi được pha thêm để người dùng phát hiện. Tia lửa từ công tắc điện có thể làm hỗn hợp bén lửa. *(Mọi con số phải tra lại NIST/PubChem trước khi viết.)*
3. **Khuyến cáo (tầng 2):** lấy đúng theo Cục PCCC / UK HSE (khoá van, mở cửa thông gió, không bật/tắt thiết bị điện), không tự nghĩ ra.
4. **Mở rộng worldwide:** cùng nội dung, đổi móc thành sự cố quốc tế (báo cáo US CSB) và dùng nguồn NFPA/HSE.
5. **Ranh giới:** không nêu tên hay hình nạn nhân, không quy trách nhiệm cho ai, không đoán nguyên nhân của một vụ cụ thể khi cơ quan chức năng chưa kết luận. Chỉ giải thích cơ chế chung.

---

## Quy trình tự động (bước 1 đã chạy; bước 2–3 theo `quy_trinh/`)

```
[1 Thu thập]  →  [2 Lọc + chấm điểm]  →  [3 Gói nghiên cứu]  →  [4 Người dùng duyệt]  →  [5 Quy trình hiện có]
 RSS/API          có góc khoa học?        nguồn tầng 2–3          chọn chủ đề            kịch bản → code →
 tầng 1           né chính trị/tranh cãi   + bảng số liệu          + duyệt kịch bản       voice D → render GPU
 (mỗi ngày)       trùng chủ đề cũ?         trạng thái chắc/cần kiểm
```

1. **Thu thập:** một script đọc danh sách nguồn trong `nguon_chu_de/nguon.yaml` (tầng 1), lưu tiêu đề, link, ngày vào một file theo tuần. Không cần đăng nhập, chỉ RSS/JSON công khai.
2. **Lọc và chấm điểm:** mỗi tin được hỏi: (a) có cơ chế vật lí/hoá/sinh giải thích được không; (b) có đụng chính trị, tôn giáo, chuyện đang tranh cãi không (có thì loại); (c) bao nhiêu nguồn cùng đưa tin (độ nóng); (d) đã làm chủ đề này chưa (so với các thư mục `du_an/video_*`); (e) có ích cho an toàn hay đời sống người xem không.
3. **Gói nghiên cứu:** với 3–5 chủ đề điểm cao nhất, soạn sẵn: câu móc, 3–5 ý cơ chế, bảng số liệu kèm nguồn tầng 2–3, các điểm dễ hiểu sai cần tránh. Đây chính là phần "Ghi chú" và "Số liệu" trong kịch bản E10.
4. **Người dùng duyệt:** giữ đúng luật kênh, người dùng chọn chủ đề và duyệt kịch bản trước khi viết code.
5. **Phần còn lại:** như CLAUDE.md mục 2.

Khi muốn tự động hoá: bước 1–3 có thể chạy định kỳ (mỗi sáng thứ Hai chẳng hạn), kết quả là một file `de_xuat_chu_de_<ngày>.md` để người dùng đọc. Bước 4 luôn là người.
