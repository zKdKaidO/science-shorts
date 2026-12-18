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


SIZES = {'Tưởng tượng bạn làm đổ': 49, '[lòng trắng trứng]\nlên hai chiếc áo.': 53, 'Một chiếc được giặt\nbằng [nước ấm],': 53, 'chiếc kia dùng [nước mát].': 49, 'Nếu cả hai đều sạch\ngần như nhau,': 53, 'bạn có thể kết luận\nrằng đun nước': 53, 'chỉ tổ tốn điện không?': 53, 'Khoan đã.': 53, 'Trong mẻ [nước mát],\nmình đã bí mật thay': 53, 'một thành phần\ncủa [bột giặt].': 53, 'Muốn biết thành phần ấy\ngiúp được bao nhiêu,': 49, 'hãy lấy bốn miếng vải\ntrắng cùng loại,': 53, 'nhỏ lên mỗi miếng một lượng': 42, '[lòng trắng trứng]\nnhư nhau rồi để khô.': 53, 'Hai miếng được giặt\nở cùng [nhiệt độ] thấp,': 53, 'hai miếng ở [nhiệt độ] cao hơn.': 42, 'Trong mỗi cặp,\ncó một miếng': 53, 'dùng công thức\nđược bổ sung': 53, 'một loại enzyme\nchuyên cắt [protein].': 53, 'Sau khi giặt trong cùng\nkhoảng thời gian,': 51, 'ta để khô rồi chụp lại\ndưới cùng ánh đèn.': 53, 'Như vậy màu tối\ndo vải còn ướt': 53, 'sẽ ít đánh lừa mắt mình hơn.': 43, 'Bây giờ hãy chui\nvào khe giữa hai sợi vải.': 51, 'Một phần [vết trứng]\nlà những phân tử dài': 53, 'cuộn lại và bám vào sợi.': 49, 'Các mắt xích trong chuỗi\nnối với nhau rất chắc.': 47, 'Nếu chỉ nhúng\nvào [nước mát]': 53, 'rồi chờ nước tự cắt\ncác liên kết này,': 53, 'có lẽ bạn sẽ phải đợi rất lâu.': 42, '[Enzyme] có một vùng nhỏ': 49, 'giữ được đoạn\n[phân tử] phù hợp': 53, 'và giúp phản ứng cắt\ndiễn ra nhanh hơn.': 53, 'Khi chuỗi dài vỡ\nthành những mảnh nhỏ,': 51, 'nước và các chất giặt rửa': 45, 'khác có thể cuốn\nchúng đi dễ hơn.': 53, 'Sau mỗi lượt,': 53, 'một [phân tử] enzyme\ncòn hoạt động': 53, 'có thể tiếp tục\nxử lí một đoạn khác.': 53, 'Cái khó của người làm': 53, '[bột giặt] là tìm được\nenzyme vẫn hoạt động tốt': 45, 'trong [nước mát],\nchịu được môi trường': 53, 'của sản phẩm\nvà còn hiệu quả': 53, 'sau nhiều tháng\nnằm trên kệ.': 53, 'Chuyển sang một vết dầu ăn,\nloại chuyên cắt [protein] này': 42, 'có thể chẳng\ngiúp được bao nhiêu.': 53, 'Dầu có cấu trúc\nhóa học khác hẳn.': 53, 'Giờ quay lại chiếc máy giặt.': 43, 'Muốn tăng [nhiệt độ]': 53, '[mười lít nước]\nthêm hai mươi độ,': 53, 'riêng nước đã cần nhận\nhơn [800 000 J].': 51, 'Nếu công thức mới\nlàm sạch tốt': 53, 'ở [nhiệt độ] thấp hơn,': 53, 'máy có thể bỏ qua\nmột phần công đoạn đun ấy.': 43, 'Một phân tử nhỏ xíu\ntrong [bột giặt]': 53, 'hóa ra có thể\nthay đổi cả con số': 53, 'trên đồng hồ điện nhà mình.': 43}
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
