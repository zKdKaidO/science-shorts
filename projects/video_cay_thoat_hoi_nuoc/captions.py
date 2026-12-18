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


SIZES = {'Một chiếc túi nhựa trong\nhoàn toàn khô': 47, 'được trùm quanh [cành cây]\nvẫn còn gắn với thân.': 45, 'Chỉ một lúc sau,': 53, 'trên thành túi xuất hiện\nnhững hạt nước li ti.': 49, 'Chúng lớn dần,': 53, 'nhập vào nhau\nrồi chảy xuống đáy.': 53, 'Trời chẳng mưa,': 53, 'cũng không có ai\ncầm bình tưới.': 53, 'Nước đã đi vào túi\ntừ ngả nào?': 53, 'Có người đoán [hơi ẩm]\ntrong không khí': 53, 'vốn đã bị nhốt sẵn\ntừ lúc buộc túi.': 53, 'Để kiểm tra,': 53, 'mình treo bên cạnh\nmột túi giống hệt,': 53, 'chứa không khí\nmà không có cành lá.': 53, 'Hai túi ở cùng\nchỗ sáng dịu,': 53, 'lá khô từ đầu,': 53, 'miệng túi cách xa đất ướt.': 45, 'Chờ đủ lâu\ntrong điều kiện thích hợp,': 47, 'túi có lá thường đọng\nnhiều nước hơn hẳn.': 53, 'Chuyển sang góc nhìn\ntừ dưới một chiếc lá.': 53, 'Xen giữa các [tế bào]\nbề mặt là những khe nhỏ': 49, 'có thể mở và khép,\ngọi là [khí khổng].': 53, 'Khi các khe mở,': 53, 'khí [carbon dioxide]\ntừ ngoài có đường đi': 53, 'vào bên trong lá,\nnơi cây cần nó': 53, 'để tạo chất hữu cơ\nnhờ ánh sáng.': 53, 'Hãy để ý hai [tế bào] có hình': 45, 'hơi giống hạt đậu\nbao quanh khe.': 53, 'Chúng thay đổi hình dạng,': 47, 'điều chỉnh độ rộng\ncủa lối đi chung': 53, 'giữa bên trong lá\nvà khí trời.': 53, 'Cũng qua những khe ấy,': 51, '[hơi nước] có đường\nthoát ra ngoài.': 53, 'Nước ở các bề mặt ẩm': 53, 'bên trong lá [bay hơi] vào\nnhững khoảng chứa khí.': 47, 'Khi bên ngoài khô hơn,\nhơi nước [khuếch tán] ra.': 51, 'Bình thường gió\nđưa lượng hơi này đi mất': 49, 'nên bạn có đứng sát tán cây\ncũng khó nhìn thấy.': 42, 'Trong túi thì khác.': 53, 'Hơi tích lại,\n[độ ẩm] tăng lên.': 53, 'Ở chỗ thành túi đủ mát,\nmột phần hơi [ngưng tụ]': 51, 'thành những giọt\nmà bạn nhìn thấy lúc đầu.': 47, 'Nước lỏng bạn thấy\ntrên nhựa đã trải qua': 53, 'một đoạn đường\ndưới dạng hơi vô hình.': 53, 'Trước đó, phần lớn nước\nđược rễ lấy từ đất': 49, 'và đưa lên qua [mạch gỗ].': 49, 'Đừng lấy lượng nước\nhứng được trong vài phút': 47, 'rồi nhân thẳng lên': 53, 'để đoán cả ngày\ncây mất bao nhiêu.': 53, 'Chính chiếc túi\nđã làm thay đổi': 53, '[độ ẩm], nhiệt độ\nvà luồng gió quanh lá.': 53, 'Mình tháo túi ra\nkhi quan sát xong.': 53, 'Chỉ cần nhìn vài giọt nhỏ': 49, 'cũng đủ thấy\ngiữa luống đất dưới chân': 47, 'và đám mây trên đầu\ncó một con đường': 53, 'chạy xuyên qua\ncả thân cây.': 53}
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
