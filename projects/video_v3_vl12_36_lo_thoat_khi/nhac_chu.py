"""Dàn cụm lời theo dấu câu, từ khóa và biên của mốc đã căn."""
import re
from functools import lru_cache

def rows(words,marks,phrases,emphasis,band):
    parts=words.split()
    def clean(s):return re.sub(r'[^\w\s]','',s).casefold()
    compact=[clean(w) for w in parts]
    protect=set()
    ids=set()
    def occurrences(phrase):
        a=clean(phrase).split()
        for i in range(len(parts)-len(a)+1):
            if compact[i:i+len(a)]==a:yield i,i+len(a)
    for x in phrases+emphasis:
        for i,j in occurrences(x):
            protect.update(range(i+1,j))
            if x in emphasis:ids.add((i,j))
    base=0
    beats=set()
    for term,a,b in marks:
        base+=len(term.split())
        beats.add(base)
    if base!=len(parts):raise ValueError('Lệch mốc văn bản')
    def penalty(j):
        if j==len(parts):return -3
        if parts[j-1][-1] in '.!?':return -2
        if parts[j-1][-1] in ',:':return -.45
        if compact[j-1] in ('của','với','một','cái','những','đang','hay','từng','được','muốn','sẽ','đã','trên','nhưng','là','vì','đến','lại','từ','và','để','vào','mà','có','khi','giữa','còn','tới','ở','hai','thì','tại','đều','ngay','trong','điều','chiếc','gọi','về','bằng','như','lúc','thấy','rồi','mấy','rất','cả','theo','bị','mỗi','để','vẫn','càng','cho','làm','chỉ','quá','cũng','cần','qua','ít','sao','thử','tận','nếu'):return 4.
        if compact[j] in ('thì','và','bạn','mình','mà','sẽ','còn','cũng','vẫn','là','nhưng','để','khi','đang','cứ','hay','có','như'):return .25
        return 1.0
    @lru_cache(None)
    def plan(i):
        if i==len(parts):return 0,[]
        best=1e8,[]
        for j in range(i+1,min(i+10,len(parts))+1):
            if j in protect:continue
            s=' '.join(parts[i:j])
            if len(s)>24:break
            mid=any(x[-1] in '?!.' for x in parts[i:j-1])
            strong=(i,j) in ids
            cost=(len(s)-19)**2*.018+penalty(j)+1.9+(j-i==1)*6+(mid*6)+(j not in beats)*21-(9.5 if strong else 0)
            p,r=plan(j)
            if p+cost<best[0]:
                best=(p+cost,[(s,j,strong)]+r)
        return best
    lines=plan(0)[1]
    if not lines:raise ValueError('Chia cụm '+words)
    rows=[]
    while lines:
        s,j,h=lines.pop(0)
        row=('*' if h else '')+s
        if lines and j in beats and not (h and lines[0][2]) and (s[-1] not in '.?!' or len(s)<14 or len(lines)==1) and lines[0][1] in beats:
            a,j,u=lines.pop(0)
            row+='|'+('*' if u and not h else '')+a
            h=h or u
        while lines and j not in beats:
            a,j,strong=lines.pop(0)
            row+='|'+a
        color='FFDA72' if h or len(rows)%2 else '7CFAF1'
        rows.append([band,'word',color,row]+([[524,410]] if band=='tc' else []))
    return rows
