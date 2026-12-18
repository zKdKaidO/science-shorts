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


SIZES = {'Hai tấm ảnh này đều do\nkính thiên văn [Hubble] chụp,': 43, 'chỉ cách nhau\nchưa đầy sáu tháng.': 53, 'Trong tấm đầu,\nbạn nhận ra ngay [Sao Thổ].': 45, 'Còn ở tấm sau,': 53, 'phần vành rộng hai bên\ngần như biến mất.': 51, 'Kính vẫn hoạt động tốt.': 49, 'Vậy cả một [vành đai]\nkhổng lồ vừa đi đâu?': 53, 'Mình đặt một chiếc đĩa tròn\ntrước ống kính.': 43, 'Nhìn thẳng từ trên xuống,\nnó che gần hết màn hình.': 45, 'Nghiêng dần, hình tròn\nbiến thành một hình bầu dục.': 42, 'Đến lúc mép đĩa\nnằm ngang tầm mắt,': 53, 'thứ duy nhất còn hiện ra\nlà một vạch cực mảnh.': 49, 'Chiếc đĩa vẫn ở đó\nvà kích thước': 53, 'chẳng thay đổi chút nào.': 47, 'Vành [Sao Thổ] cũng gặp trò\nđánh lừa thị giác tương tự.': 43, 'Nó gồm vô số\nmảnh vật chất,': 53, 'chủ yếu là [băng nước],': 53, 'bay quanh hành tinh\ntheo những [quỹ đạo] riêng.': 45, 'Cả đám trải ra rất rộng\ntheo chiều ngang': 49, 'nhưng phần vành chính\nlại mỏng đến khó tin': 53, 'nếu so với bề rộng ấy.': 53, 'Vấn đề là trong phòng,\nmình vừa xoay chiếc đĩa.': 49, 'Ngoài vũ trụ,\nai xoay [vành đai]?': 53, 'Hãy nhìn từ xa.': 53, '[Mặt phẳng vành] nghiêng': 49, 'so với mặt phẳng\n[quỹ đạo] Sao Thổ.': 53, 'Khi hành tinh\nđi quanh [Mặt Trời],': 53, 'có lúc từ [Trái Đất]\nta thấy một mặt vành,': 53, 'về sau lại nhìn thấy\nmặt bên kia.': 53, 'Sao Thổ mất\ngần ba mươi năm [Trái Đất]': 47, 'để đi hết một vòng\nquanh [Mặt Trời].': 53, 'Cứ khoảng [mười lăm năm],': 47, 'ta lại có dịp\nnhìn vành từ cạnh.': 53, 'Bởi thế, để thu được': 53, 'cả bộ ảnh\ncho thấy vành mở rộng': 51, 'rồi khép lại,\nngười quan sát': 53, 'có khi phải đợi\ntừ lúc đi học': 53, 'tới khi đã đi làm.': 53, 'Ở giữa hai lần ấy,\nđường ngắm của ta': 53, 'đi ngang qua\n[mặt phẳng vành].': 53, 'Diện tích hứng\nvào khung hình': 53, 'co lại đến mức\nánh sáng từ vành': 53, 'dễ chìm trong ánh sáng\ncủa hành tinh.': 51, '[Trái Đất] cũng\nđang di chuyển,': 53, 'nên trong một đợt như thế\ncó thể có nhiều lần': 45, 'đường ngắm cắt\nqua mặt phẳng này.': 53, 'Thử nhìn kỹ tấm ảnh cuối.': 47, 'Khi dải băng\nsáng lóa mờ đi,': 53, 'vài chấm nhỏ sát hành tinh\nbỗng dễ nhận ra hơn.': 45, 'Hai chấm sáng ấy': 53, 'chính là hai [mặt trăng]\nbăng giá của Sao Thổ.': 53, 'Với người săn ảnh,': 53, 'cảnh [Sao Thổ] thiếu vành\ncó vẻ hơi hụt hẫng.': 49, 'Với người đang tìm\nmột [mặt trăng] tí hon,': 53, 'chính lúc ấy\nlại là cơ hội.': 53}
from functools import lru_cache
from PIL import Image

@lru_cache(maxsize=120)
def balanced_card(text):
    size=SIZES[text]
    # Hai dòng được chia theo nghĩa và độ rộng chữ Be Vietnam Pro.
    lines=text.splitlines()
    assert 1<=len(lines)<=2 and (min(len(t.split()) for t in lines)>=3 or text=='Khoan đã.' or text=='Ngày [19.04.2021],')
    for size in (size,):
        ims=[the_chu.phu_de(t,size=size,width=1600) for t in lines]
        if max(size_of(im)[0] for im in ims)<=806:break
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
