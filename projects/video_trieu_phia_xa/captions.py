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


SIZES = {'Nếu [Mặt Trăng] kéo nước biển': 42, 'về phía nó,\nvùng biển ngay bên dưới': 51, 'có [triều cao]\nnghe rất hợp lí.': 53, 'Nhưng trong hình vẽ\nquen thuộc ở trường,': 53, 'phía bên kia [Trái Đất]\ncũng có một chỗ phình ra.': 45, 'Chẳng lẽ ở bên ấy,': 53, 'lực hút của [Mặt Trăng]\nbỗng biến thành lực đẩy?': 47, 'Muốn gỡ nút thắt này,\nhãy tạm bỏ hết các lục địa': 45, 'và phủ lên Trái Đất\nmột lớp [đại dương] đều.': 53, 'Đánh dấu ba điểm': 53, 'nằm trên một đường thẳng\nhướng về [Mặt Trăng].': 45, '[Chấm xanh] ở\nmặt biển gần nhất,': 53, '[chấm trắng] tại\ntâm Trái Đất': 53, 'và [chấm cam]\nở mặt biển xa nhất.': 53, 'Bây giờ bật ba [mũi tên]': 53, 'thể hiện gia tốc\ndo [Mặt Trăng] gây ra.': 53, 'Cả ba đều chỉ về một phía.': 47, 'Nhưng vì khoảng cách\nkhác nhau, [mũi tên] xanh': 49, 'dài nhất, [mũi tên] trắng\nngắn hơn một chút,': 51, 'còn [mũi tên] cam ngắn nhất.': 43, 'Hãy nhớ thật kĩ chi tiết này\ntrước khi đổi góc máy.': 43, 'Camera của chúng ta sẽ\nđi cùng tâm [Trái Đất].': 49, 'Để biết mỗi điểm\nchuyển động ra sao': 53, 'so với camera,\nmình lấy [gia tốc]': 53, 'ở từng điểm trừ đi gia tốc\nở tâm [Trái Đất].': 47, '[Chấm xanh] còn dư': 53, 'một đoạn hướng\nvề [Mặt Trăng].': 53, 'Ở tâm, kết quả [bằng không].': 43, '[Chấm cam] lại\nthiếu một đoạn.': 53, 'Trên màn hình,': 53, '[mũi tên] còn lại\ncủa nó giờ hướng ra xa.': 51, 'Nếu thấy khó hình dung,': 51, 'hãy nhớ cảm giác\nngồi trên xe đang tăng tốc,': 43, 'nhìn chiếc xe bên cạnh\nlùi dần trong cửa kính.': 51, 'Cả hai vẫn\nđang chạy về phía trước,': 47, 'chỉ có chiếc xe của bạn\ntăng tốc nhanh hơn.': 53, 'Đó là tác dụng tạo triều': 49, 'của sự chênh lệch\n[lực hấp dẫn]': 53, 'trên một vật thể\nkích thước lớn.': 53, 'Ở hai bên sườn,\ntác dụng tương đối': 53, 'còn hướng nước\nvề các vùng phình.': 53, 'Cả lớp [đại dương]\nlí tưởng có xu hướng': 53, 'bị kéo dài theo đường nối\nTrái Đất với [Mặt Trăng].': 49, 'Ra đến cảng cá thật,': 53, 'bạn sẽ gặp một\ncâu chuyện phức tạp hơn.': 47, 'Mặt Trời cũng tạo triều.': 49, 'Độ sâu, hình dạng vịnh': 53, 'và chuyển động quay\ncủa [Trái Đất]': 53, 'đều ảnh hưởng tới\ncách nước dao động.': 53, 'Có nơi hai lần\nnước lớn rất khác nhau,': 49, 'có nơi nổi bật\nmột lần trong ngày.': 53, 'Bức hình hai chỗ phình': 53, 'giải thích được\nnguồn gốc của lực.': 53, 'Muốn biết mấy giờ': 53, 'tàu vào cảng, ta vẫn cần\n[bảng triều] địa phương.': 47}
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
