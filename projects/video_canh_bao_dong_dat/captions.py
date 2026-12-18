"""Dùng cùng lời hiển thị cho CUES và lớp phụ đề. Không lấy chữ từ bản chép ASR."""
import re
from functools import wraps
from tools import loi_doc as ld
from core import the_chu
from core.engine import size_of


def phu_de_theo_khung(goc, canh, chia_cum):
    voices = ld.doc_kich_ban(goc / "script.txt")
    bang = ld.tu_dien(goc.parents[1] / "pronunciation.txt", goc / "pronunciation.txt")
    meta = goc / "voice" / "loi_doc.json"
    old = ld.doc(meta)["khung"] if meta.is_file() else {}
    out = {}
    for k, _, _, D, *_ in canh:
        if k not in voices:  # Cảnh không lời
            out[k] = []
            continue
        loi = ld.tach(voices[k], bang)
        row = old.get(f"{k:02d}")
        if row and any(row[key] != loi[key] for key in ("hien_thi", "tts", "cum")):
            raise ValueError(f"Khung {k} đã đổi lời. Cập nhật voice và căn lại trước khi dựng.")
        if k in chia_cum:
            ds = chia_cum[k]
        else:
            chunks = re.split(r"(?<=[.!?…,;])\s+", loi["hien_thi"])
            count = sum(len(c.split()) for c in chunks)
            ds, i = [], 0
            for c in chunks:
                j = i + len(c.split())
                ds.append((c, D*i/count, D*j/count))
                i = j
        text = " ".join(t for t, _, _ in ds)
        ld.kiem_chu(text, loi)
        if ld.tokens(text) != ld.tokens(loi["hien_thi"]):
            raise ValueError(f"Khung {k} có chữ khác kịch bản")
        last = 0
        for _, a, b in ds:
            if not last <= a < b <= D:
                raise ValueError(f"Sai thứ tự cụm khung {k}")
            last = b
        out[k] = ds
    return out


SIZES = {'[Điện thoại] của bạn\nrung lên báo có động đất.': 45, 'Chiếc đèn trần\nvẫn đứng yên.': 53, 'Vài giây sau,': 53, 'nó mới bắt đầu đung đưa.': 47, 'Nếu [điện thoại]\nđã biết sớm như vậy,': 53, 'tại sao người ta\nchẳng báo từ tối hôm trước': 43, 'để mọi người\ncó cả đêm chuẩn bị?': 53, 'Cùng tua ngược\nvề khoảnh khắc đầu tiên.': 47, 'Ở một đoạn [đứt gãy]\ncách thành phố khá xa,': 51, 'hai khối đá\nđã bắt đầu trượt.': 53, 'Năng lượng lan ra theo\nnhiều kiểu sóng khác nhau.': 45, 'Lúc chiếc đèn nhà bạn\ncòn bất động,': 53, 'ở gần nơi phát sinh\ntrận [động đất],': 53, 'mặt đất đã rung rồi.': 53, 'Đây là một lò xo dài.': 53, 'Đẩy một đầu\ndọc theo thân lò xo,': 53, 'bạn tạo ra những vùng\nnén và giãn chạy đi.': 53, 'Sóng đầu tiên\nmà máy địa chấn': 53, 'thường ghi được có kiểu\nchuyển động như vậy,': 49, 'gọi là [sóng P].': 53, 'Lắc đầu lò xo sang bên,': 51, 'bạn sẽ thấy\nmột kiểu dao động ngang,': 47, 'gợi hình dung\nvề [sóng S] đi chậm hơn.': 53, '[Địa chấn kế]\nghi lại các rung động': 53, 'ấy thành những\nđường ngoằn ngoèo.': 53, 'Ghép thời điểm sóng đến\nở nhiều trạm khác nhau,': 49, 'hệ thống có thêm manh mối\nđể khoanh vùng': 45, 'nơi phát sinh sự kiện\nvà ước tính quy mô của nó.': 45, 'Những trạm gần nguồn': 53, 'có thể ghi nhận\nđợt sóng đầu,': 53, 'chuyển dữ liệu\ncho hệ thống xử lí': 53, 'và gửi [cảnh báo] tới vùng\ncó khả năng rung mạnh.': 49, 'Thông tin điện tử': 53, 'truyền đi nhanh hơn\nsóng địa chấn rất nhiều.': 49, 'Khoảng thời gian\nbạn nhận được': 53, 'là phần còn dư\ntrong cuộc đua ấy.': 53, 'Thử một ví dụ giả định.': 53, 'Nếu đợt rung mạnh\ncần [hai mươi giây]': 53, 'để tới một địa điểm,': 53, 'còn việc phát hiện,\ntính toán và chuyển tin': 51, 'mất [tám giây],': 53, 'người ở đó có thể\nđược báo trước': 53, 'khoảng [mười hai giây].': 53, 'Chuyển căn nhà\nlại gần nguồn': 53, 'đến mức sóng\nchỉ mất [năm giây],': 53, 'chính hệ thống ấy\ncó thể [báo muộn].': 53, 'Và đây là lí do các kĩ sư\ncân nhắc từng giây.': 51, 'Chờ thêm dữ liệu có thể giúp\nước tính tốt hơn,': 43, 'nhưng cũng làm mất\nthời gian phản ứng.': 53, 'Có thể tận dụng\nmột thông điệp sớm': 53, 'để tự động giảm tốc tàu\nhay tạm dừng máy móc.': 49, 'Chiếc [điện thoại]\nđã thắng cuộc đua': 53, 'với một đợt sóng\nđang trên đường tới.': 53, 'Còn trận [động đất]\nthì đã bắt đầu từ trước đó.': 43}
from functools import lru_cache
from PIL import Image

@lru_cache(maxsize=120)
def balanced_card(text):
    size=SIZES[text]
    # Hai dòng được chia theo nghĩa và độ rộng chữ Be Vietnam Pro.
    lines=text.splitlines()
    assert 1<=len(lines)<=2 and (min(len(t.split()) for t in lines)>=3 or text=='Khoan đã.' or text=='Ngày [19.04.2021],')
    for size in range(size,39,-1):
        ims=[the_chu.phu_de(t,size=size,width=1600) for t in lines]
        if max(size_of(im)[0] for im in ims)<=802:break
    if len(ims)==1:return ims[0]
    a,b=ims
    scale=the_chu.RS
    # Giữ bóng ngoài, dùng cùng đường cơ sở và khoảng cách dòng của core.
    dy=a.height-(2*24+14)*scale
    out=Image.new("RGBA",(max(a.width,b.width),dy+b.height))
    out.alpha_composite(a,((out.width-a.width)//2,0))
    out.alpha_composite(b,((out.width-b.width)//2,dy))
    out.info["scale"]=scale
    return out





def co_phu_de(fn, ds):
    @wraps(fn)
    def ve(img, add, u, D):
        shake=fn(img,add,u,D)
        for text,a,b in ds:
            if a<=u<b:
                card=balanced_card(text)
                w,h=size_of(card)
                if w>806 or h>239:raise ValueError(text)
                the_chu.phu_de_in(img,card,540,1350,u,a,b)
                break
        return shake
    return ve
