"""Bố cục và thời gian phụ đề. Dữ liệu dự kiến được thay khi đã căn giọng v2."""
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
        last = stop
    offset = [len(ld.tokens(c['loi'])) for c in captions]
    if sum(offset) != idx:
        raise ValueError('Khác số từ sau chuẩn hóa')
    keys = sorted(anchors)
    starts = [0.]
    review = []
    for j in range(1, len(offset)):
        at = sum(offset[:j])
        if at in anchors:
            t = anchors[at]
        else:
            r = bisect_right(keys, at)
            x, y = keys[r-1:r+1]
            t = anchors[x] + (anchors[y]-anchors[x])*(at-x)/(y-x)
            review.append(j+1)
        starts.append(round(t, 4))
    if review:
        warnings.warn(f'Khung {k}, nghe lại mốc nội suy ở các cụm {review}')
    starts.append(duration)
    if any(b <= a for a,b in zip(starts, starts[1:])):
        raise ValueError(f'Mốc trùng ở khung {k}')
    return duration, starts, 'can_kiem_tra' if weak or review else 'da_can'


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
        order = [r[0] for r in plan]
        if order != sorted(set(order)) or order[0] != 0 or order[-1] >= len(cs):
            raise ValueError('Lỗi chỉ số nhịp hình')
        beats[k] = [(starts[j], kind, heading, eq) for j,kind,heading,eq in plan]
        result.append((k,title,bind(fn, beats[k], cs, starts),D,fade,end))
    return result, track, beats, status


FOCUS = ('chuyển động Brown','phân tử','hạt khói','xung lượng','gấp đôi','gấp bốn',
         'trung bình','thể tích','áp suất','khối lượng riêng','khối lượng','nhiệt độ',
         'đường kính','căn bậc ba','mỗi giây','phần trăm','hệ số nén','đẳng nhiệt',
         'helium','nitrogen','argon','Avogadro','Graham','lực hút','lực đẩy',
         'khí lí tưởng','trọng lượng','chân không','vạch một','điểm giữa','diện tích')


def highlight(s):
    import re
    found = re.search(r'(?<!\w)(?:'+'|'.join(map(re.escape, FOCUS))+r')(?!\w)',s,re.I)
    if not found:
        found = re.search(r'\d[\d ,×²³¹⁰]*\s*(?:kPa|mL|kg|mol|Pa|J|K|g|%)?',s)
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
        display = ''.join(w if w in ('kPa','Pa','mL','mol','kg','m³','g') else w.upper()
                          for w in re.split(r'(\b(?:kPa|Pa|mL|mol|kg|m³|g)\b)',highlight(line)))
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
