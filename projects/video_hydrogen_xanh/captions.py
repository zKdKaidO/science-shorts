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


SIZES = {'Có hai bình [hydrogen]\nđặt cạnh nhau.': 53, 'Một bình được\ngiới thiệu là xanh,': 53, 'bình kia thì không.': 53, 'Bạn mang hai mẫu\nkhí tinh khiết': 53, 'vào phòng thí nghiệm,': 53, 'đo khối lượng phân tử\nvà quan sát phổ.': 53, 'Mọi dấu hiệu cơ bản\nđều giống nhau.': 53, 'Vậy cái màu xanh': 53, 'mà người ta sẵn lòng\ntrả thêm tiền để mua': 53, 'nằm ở đâu?': 53, 'Hãy theo đường ống\nvề chỗ sản xuất.': 53, 'Ở một [nhà máy điện] phân,\nnước đi vào, dòng điện chạy': 43, 'qua hệ thống,\nhai dòng khí ra riêng rẽ.': 49, 'Nếu đếm phân tử\ntheo phản ứng tổng cộng,': 45, 'cứ hai phân tử nước\nđược tách ra,': 53, 'ta thu được\nhai phân tử [hydrogen]': 53, 'và một phân tử [oxygen].': 51, 'Carbon chẳng xuất hiện\ntrong phép tính này.': 49, 'Nhìn vào loại máy\ncó [màng trao đổi proton].': 45, 'Ở một phía của màng,': 53, 'nước nhường [electron]\nvà tạo ra oxygen': 51, 'cùng các hạt\nmang điện dương.': 53, 'Những hạt này\nđi qua màng.': 53, '[Electron] đi theo\nđường mạch điện bên ngoài.': 43, 'Khi chúng gặp nhau': 53, 'ở phía bên kia, các phân tử\n[hydrogen] hình thành.': 45, 'Màng còn giúp giữ\nhai dòng sản phẩm tách biệt.': 42, 'Nhờ vậy ta có thể\nthu riêng [hydrogen]': 53, 'để đưa tới nơi\ncần dùng làm nguyên liệu': 47, 'hay nhiên liệu.': 53, 'Bây giờ ta\nchỉ đổi [nguồn điện].': 53, 'Ở cảnh thứ nhất,': 53, 'máy nhận điện\ntừ một trang trại gió.': 53, 'Ở cảnh thứ hai,': 53, 'lượng điện đó được cung cấp\nchủ yếu bằng cách đốt than.': 42, 'Đứng ngay sau máy,': 53, 'bạn vẫn chỉ thấy những\nbọt khí giống hệt nhau.': 51, 'Lùi máy quay\nvề phía [nhà máy điện],': 53, 'bức tranh [phát thải]\nmới bắt đầu khác.': 53, 'Thử một phép tính giả định.': 45, 'Hai cơ sở dùng': 53, 'lượng điện bằng nhau\ncho mỗi kilôgam [hydrogen].': 43, 'Nếu mỗi kilowatt giờ': 53, 'bên này gắn với\nlượng [khí nhà kính]': 53, 'cao [gấp năm] lần bên kia,': 49, 'phần [phát thải] do điện\ncũng cao gấp năm.': 53, 'Sau đó còn phải tính\nkhâu xử lí nước,': 53, 'nén khí, lưu trữ\nvà vận chuyển.': 53, 'Nếu trong tương lai\nmột khu công nghiệp': 53, 'muốn thay nguồn\n[hydrogen] đang dùng,': 53, 'câu hỏi đáng tiền sẽ là\nđiện bổ sung đến từ đâu': 51, 'vào đúng những\ngiờ máy chạy.': 53, 'Một hợp đồng\nghi tổng điện [tái tạo]': 53, 'cả năm chưa kể hết\nchuyện xảy ra từng giờ.': 49, 'Hai bình khí nhìn giống nhau': 43, 'đến tận cấp độ phân tử\nvẫn có thể mang theo': 53, 'hai lịch sử\nsản xuất rất khác.': 53}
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
