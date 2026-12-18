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


SIZES = {'Hãy hình dung\nchiều hôm qua,': 53, '[bãi cỏ] này phẳng\nđến mức bạn có thể': 53, 'đặt một chiếc bàn\nở bất cứ đâu.': 53, 'Sáng nay, giữa [bãi cỏ]\nxuất hiện một hố': 53, 'sâu gần tròn,\nthành dựng đứng.': 53, 'Nếu chỉ xem hai bức ảnh,\nbạn sẽ tưởng cả khối đất': 47, 'vừa bị ai mang đi trong đêm.': 43, 'Thật ra phần đầu\ncủa câu chuyện': 53, 'có thể dài hơn đời người.': 49, 'Hãy cắt dọc [bãi cỏ]\nvà lùi thời gian.': 53, 'Bên dưới lớp đất là [đá vôi],': 45, 'trong đá có sẵn\nnhững [khe nứt] nhỏ.': 53, '[Nước mưa] đi qua không khí': 45, 'rồi thấm vào đất, nơi rễ cây': 43, 'và sinh vật trong đất\ngiải phóng [carbon dioxide].': 45, 'Một phần khí\n[hòa tan] trong nước,': 53, 'tạo thành [dung dịch]\ncó tính acid yếu.': 53, 'Đặt thêm một ống kính\ntí hon ngay ở đáy lớp đất,': 45, 'bạn sẽ thấy mỗi lần mưa\nlại có những giọt nước mới': 45, 'đi qua đúng lối cũ.': 53, 'Dòng nước ấy\nlen vào khe đá.': 53, 'Mỗi lần đi qua,': 53, 'nó có thể mang theo\nmột lượng rất nhỏ': 53, 'vật chất [hòa tan] từ đá vôi.': 43, 'Điều đáng chú ý\nlà nước lại thích': 53, 'đi theo những đường đã dễ đi.': 42, 'Khe rộng thêm\ncho phép nước chảy': 53, 'qua nhiều hơn,\nvà qua thời gian': 53, 'một mạng lỗ rỗng': 53, 'có thể phát triển\ndưới chân ta.': 53, 'Nhưng nếu bên dưới\nđã có [khoảng trống],': 53, 'vì sao [bãi cỏ] cứ nằm yên?': 49, 'Hãy nhìn [lớp đất phủ].': 53, 'Ở nơi đất có độ kết dính,': 49, 'nó có thể tạm bắc thành': 49, 'một cái vòm.': 53, 'Các hạt đất ở mặt dưới\ndần rơi xuống lỗ trong đá': 45, 'và bị nước mang đi,': 53, 'khiến khoảng rỗng\nbò ngược lên phía mặt đất.': 45, 'Có lúc [mái vòm]\ncòn lại quá mỏng': 53, 'để chịu tải phía trên.': 53, 'Một đợt mưa làm thay đổi\nlượng nước trong đất': 47, 'hoặc sự thay đổi\ncủa mực [nước ngầm]': 53, 'có thể góp phần\nđẩy hệ qua giới hạn.': 53, 'Phần đất còn treo\nphía trên đổ xuống.': 53, 'Đến đây người đứng\nngoài vườn mới': 53, 'thấy mặt đất\nđột ngột [sụp xuống].': 53, 'Đổi [lớp đất phủ]\nthành cát tơi,': 53, 'vật liệu có thể': 53, 'lọt xuống từ từ\nkhiến mặt đất võng dần': 51, 'thay vì đột ngột\nthủng một lỗ lớn.': 53, 'Và một hố\ntrên phố còn có thể': 53, 'do đường ống hỏng\ncuốn trôi đất.': 53, 'Hai bức ảnh đầu chỉ cho biết\nlúc bề mặt thay đổi.': 43, 'Muốn truy nguyên nhân,': 49, 'phải nhìn vào\ncả những lớp nằm': 53, 'sâu bên dưới.': 53}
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
