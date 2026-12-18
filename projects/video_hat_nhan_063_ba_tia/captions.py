"""Mỗi cụm phụ đề bắt đầu tại một mốc tin cậy và được kiểm lại trên WAV gốc."""
from functools import lru_cache, wraps
from pathlib import Path
from bisect import bisect_right
import json
import math
import warnings
import wave
from PIL import Image
from core import the_chu as tc
from core.engine import FPS, size_of
from tools import loi_doc as ld
from tools.dem_tieng import dem

ROOT = Path(__file__).resolve().parent
VOICE = ROOT / 'voice'


def read(name):
    return json.loads((ROOT / name).read_text(encoding='utf-8-sig'))


def align(k, captions, voice, reference, records, timing):
    key = f'{k:02d}'
    wav = VOICE / ('khung_' + key + '.wav')
    sizes = [max(1, dem(c['loi'])) for c in captions]
    edges = [sum(sizes[:j]) for j in range(len(sizes)+1)]
    if not wav.exists():
        return reference, [reference*v/edges[-1] for v in edges], 'du_kien'
    with wave.open(str(wav)) as stream:
        seconds = stream.getnframes()/stream.getframerate()
    duration = math.ceil((seconds+.35)*FPS-1e-9)/FPS
    meta = records.get(key)
    if meta and any(meta[v] != voice[v] for v in ('tts', 'hien_thi', 'cum')):
        raise ValueError(f'Khung {k} đã đổi lời, cần kiểm tra lại giọng và căn chữ.')
    row = timing.get(key)
    if not row:
        warnings.warn(f'Khung {k} chưa có mốc v2, chỉ dùng ước lượng để soạn thảo.')
        return duration, [duration*v/edges[-1] for v in edges], 'chua_can'
    if not meta or row['wav'] != ld.bam(wav) or row['wav'] != meta.get('wav'):
        raise ValueError(f'Mốc khung {k} không khớp bản thu.')
    if row['tts'] != voice['tts'] or row['cum'] != voice['cum']:
        raise ValueError('Chữ và mốc không còn cùng phiên bản.')
    groups = meta['nhom']
    weak = set(row['thap'])
    sure = [i for i in range(len(groups)) if i not in weak]
    stamps = row['hien_thi']
    if len(sure) != len(stamps):
        raise ValueError('Thiếu mốc đã căn, cần kiểm tra voice/moc_loi.json')
    # Các số dùng cách viết gọn khi hiển thị. Căn bằng chữ gốc, không căn bằng số.
    idx = 0
    loc = []
    for token, _ in groups:
        loc.append(idx)
        idx += len(ld.tokens(token))
    anchors = {0: 0., idx: seconds}
    last = 0.
    for i, (text, start, stop) in zip(sure, stamps):
        if text != groups[i][0] or not last <= start < stop <= seconds + .001:
            raise ValueError(f'Mốc không tăng ở khung {k}')
        if loc[i] > 0:
            anchors[loc[i]] = start
        anchors.setdefault(loc[i]+len(ld.tokens(text)), stop)
        last = stop
    # Sau hai chữ “bản” liên tiếp. Điểm vào đã nghe và đo cuối khoảng lặng −42 dB.
    if k == 2 and row['wav'] == '4e083e152121c1d8eed0ebe947cfe0ade2d753ee95101b98f7cbbaa1705f4759':
        anchors[8] = 3.2166
    starts = [c['t'] for c in captions]
    if any(t not in {round(v,4) for v in anchors.values()} for t in starts):
        raise ValueError('Mốc phụ đề phải khớp điểm neo có độ tin cậy cao')
    starts.append(duration)
    if any(b <= a for a,b in zip(starts, starts[1:])):
        raise ValueError('Khoảng thời gian phụ đề sai')
    return duration, starts, 'co_tu_can_nghe' if weak else 'da_can'
    
def prepare(scenes):
    voice = ld.doc_kich_ban(ROOT / 'script.txt')
    rules = ld.tu_dien(ROOT.parents[1]/'pronunciation.txt', ROOT/'pronunciation.txt')
    cards = read('phu_de.json')
    cuts = read('nhip_hinh.json')
    if len(cards) != len(cuts) or len(cuts) != len(scenes):
        raise ValueError('Thiếu khung hình')
    records = read('voice/loi_doc.json')['khung'] if (VOICE/'loi_doc.json').is_file() else {}
    timing = read('voice/moc_loi.json')['khung'] if (VOICE/'moc_loi.json').is_file() else {}
    result, beats, status, track = [], {}, {}, {}
    for k, title, fn, D, fade, end in scenes:
        cs, plan = cards[k-1], cuts[k-1]
        line = ' '.join(c['loi'] for c in cs)
        if line != voice[k]:
            raise ValueError(f'Khung {k} đã đổi lời. So lại phu_de.json và nhip_hinh.json.')
        parsed = ld.tach(line, rules)
        D, starts, status[k] = align(k, cs, parsed, D, records, timing)
        track[k] = [(c['loi'], starts[j], starts[j+1]) for j,c in enumerate(cs)]
        beats[k] = plan
        if plan[0][0]!=0 or any(a[0]>=b[0] for a,b in zip(plan,plan[1:])) or plan[-1][0]>=D:
            raise ValueError('Kiểm tra lại nhịp hình')
        result.append((k,title,bind(fn, beats[k], cs, starts),D,fade,end))
    return result, track, beats, status


FOCUS = ('điện tích','lá vàng','hạt nhân','phân rã','chu kì bán rã','nguyên tử','đồng vị','proton','neutron','electron','photon','khối lượng','năng lượng','hấp thụ','tín hiệu','vòng gỗ','tỉ lệ','nguồn','điện trường','nhiệt','turbine','Mặt Trời','đầu dò','xúc xắc','chiếu xạ','hạt alpha','positron','đường thẳng','carbon','điện dương','bức xạ','hoạt độ','một nửa','một phần tư','độ hụt khối','liên kết','xuyên hầm','gamma','ngẫu nhiên','phân hạch','che chắn','đại lượng','cơ thể','nguyên tố','lớp vỏ','quay đầu','đếm','đổi dấu')

def highlight(s):
    import re
    found = re.search(r'\b(?:carbon|nitrogen|helium)-[0-9]+',s,re.I) or re.search(r'(?<!\w)(?:'+'|'.join(map(re.escape, FOCUS))+r')(?!\w)',s,re.I)
    if not found:
        found = re.search(r'\d[\d ,×²³¹⁰]*\s*(?:MeV|keV|kg|Gy|Sv|Bq|J|%)?',s)
    if found:
        a,b = found.span()
        b = a + len(s[a:b].rstrip())
        return s[:a]+'['+s[a:b]+']'+s[b:]
    return s


@lru_cache(120)
def card(text, size):
    import re
    lines = text.splitlines()
    if not 1 <= len(lines) <= 2 or any(not line.strip() for line in lines):
        raise ValueError(text)
    images = []
    for line in lines:
        # Các đơn vị SI có chữ thường giữ đúng kiểu chữ.
        display = ''.join(w if w in ('MeV','keV','kg','Gy','Sv','Bq') else w.upper()
                          for w in re.split(r'(\b(?:MeV|keV|kg|Gy|Sv|Bq)\b)',highlight(line)))
        images.append(tc.phu_de(display, size=size, width=1600, upper=False))
    if len(images)==1:
        img = images[0]
    else:
        a,b=images
        dy=a.height-(2*24+14)*tc.RS
        img=Image.new('RGBA',(max(a.width,b.width),dy+b.height))
        img.alpha_composite(a,((img.width-a.width)//2,0))
        img.alpha_composite(b,((img.width-b.width)//2,dy))
        img.info['scale']=tc.RS
    w,h=size_of(img)
    if w>806 or h>239:
        raise ValueError(f'Chữ vượt khung {w} × {h}: {text}')
    return img


def bind(fn, beats, cs, starts):
    @wraps(fn)
    def draw(img, add, u, D):
        shake = fn(img,add,u,D,beats)
        j=bisect_right(starts,u)-1
        if 0<=j<len(cs):
            c=cs[j]
            tc.phu_de_in(img,card(c['chu'],c['co']),540,1356,u,starts[j],starts[j+1],dur=.15)
        return shake
    return draw
