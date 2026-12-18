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


SIZES = {'Bạn đứng cách thớt\ncả một cánh tay,': 53, 'con dao rõ ràng\nchỉ chạm vào [củ hành].': 53, 'Vậy mà nơi\nphản ứng dữ dội nhất': 53, 'lại là đôi mắt.': 53, 'Nếu cầm nguyên [củ hành]': 49, 'chưa bóc và đưa\nđi ngang qua bếp,': 53, 'thường chẳng có chuyện gì.': 43, '[Nhát cắt] đầu tiên': 53, 'đã thay đổi thứ gì\nnhanh đến vậy?': 53, 'Hãy phóng lớn một lát hành': 43, 'cho tới khi\nnhững ô trong suốt': 53, 'xếp cạnh nhau hiện ra.': 53, 'Mỗi ô là một [tế bào].': 53, 'Bên trong mô hành\ncó những [hợp chất]': 53, 'chứa [lưu huỳnh]\nvà các enzyme': 53, 'có thể biến đổi chúng.': 53, 'Khi cấu trúc\n[tế bào] còn nguyên,': 53, 'một phần các thành phần ấy': 42, 'được giữ ở những\nkhu vực tách biệt.': 53, 'Mỗi nhát dao xé rách\nvách và màng': 53, 'của hàng loạt\n[tế bào] cùng lúc.': 53, 'Dịch bên trong tràn ra,\nnhững chất trước đó': 51, 'ít gặp nhau\ngiờ được trộn lại.': 53, 'Một enzyme bắt đầu\nbiến đổi các [hợp chất]': 53, 'chứa [lưu huỳnh], tạo ra\nnhững chất trung gian': 51, 'tồn tại rất ngắn.': 53, 'Từ đây có nhiều\ncon đường phản ứng.': 53, 'Trên nhánh mà ta\nđang theo dõi,': 53, 'một [enzyme] khác giúp tạo ra\nmột chất dễ bay hơi': 42, 'có khả năng\nkích thích mắt.': 53, 'Các [phân tử]\nrời khỏi mặt cắt ướt,': 53, 'đi cùng luồng\nkhông khí trong bếp.': 53, 'Vì vậy bạn đâu cần\nchạm tay dính hành': 53, 'vào mắt mới thấy cay.': 53, 'Vị trí mắt\ncòn cách [củ hành] khá xa,': 47, 'nhưng khoảng trống\ngiữa hai nơi lại liên tục có': 45, 'không khí chuyển động.': 51, 'Ở mặt trước\ncủa mắt có những': 53, 'đầu dây thần kinh\ncảm giác nhạy': 53, 'với chất kích thích.': 53, 'Khi tín hiệu được truyền đi,': 45, 'một phản xạ khiến [tuyến lệ]\ntiết thêm nước mắt.': 45, 'Lớp nước ấy\ngiúp pha loãng và cuốn bớt': 43, 'chất gây kích thích\ntrên bề mặt.': 53, 'Cảm giác đang buồn\nđến phát khóc': 53, 'và chuyện vừa xảy ra\ntrên thớt đi tới': 53, 'cùng một kết quả bằng\nnhững con đường khác nhau.': 42, 'Thử theo dõi\nnhững mũi tên không khí': 51, 'trong hai căn bếp.': 53, 'Ở một bên,': 53, '[luồng khí] mang hơi hành\nđi khỏi chỗ người đứng.': 49, 'Ở bên kia,': 53, 'nó lại đưa hơi ấy\nthẳng lên mặt.': 53, 'Cùng một [củ hành],\nhai người đứng hai bên bàn': 45, 'có thể trải nghiệm\nrất khác nhau.': 53, 'Thứ nối nhát dao trên thớt\nvới giọt [nước mắt] của bạn': 43, 'chính là [luồng khí]\nmang những phân tử': 53, 'vô hình ấy.': 53}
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
