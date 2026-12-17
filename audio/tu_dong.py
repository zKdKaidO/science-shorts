"""Thu thập thời điểm hiệu ứng chữ rồi sinh SFX, không cần GPU."""
from collections import defaultdict
import numpy as np
from core.engine import Layer
from core import the_chu

MAPPING={'pop_in':'pop','slam':'stamp','slide':'swish','wipe':'swish','float_in':'card_flip',
         'equation':'click','count':'count_up','callout':'blip'}


def collect(rows,manual=None,enabled=True):
    if not enabled:return {}
    manual=manual or {}
    collected={}
    try:
        for row in rows:
            the_chu.AUTO_EVENTS=[]
            for u in np.linspace(0,row['reference'],31):
                img,add=Layer(),Layer()
                row['fn'](img,add,float(u),row['reference'])
            recorded=sorted(set((round(float(t),3),name) for t,name in the_chu.AUTO_EVENTS))
            accepted=[]
            bins=defaultdict(int)
            fixed_times=[ev[0] for ev in manual.get(row['k'],[])]
            for t,name in recorded:
                if t<0 or name not in MAPPING:continue
                if any(abs(t-ref)<.12 for ref in fixed_times):continue
                sec=int(t)
                if bins[sec]>=4:continue
                bins[sec]+=1
                accepted.append((t,MAPPING[name]))
            collected[row['k']]=accepted
    finally:
        the_chu.AUTO_EVENTS=None
    return collected
