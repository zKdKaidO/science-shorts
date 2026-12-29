"""Detect isolated, high-frequency double-band ticks in synthesized narration, 48 kHz."""
import numpy as np


def candidates(x):
    """Return sample bounds and peak RMS. Do not alter a source file or touch adjacent speech."""
    n = len(x) // 240
    if n < 10:
        return []
    blocks = np.asarray(x[:n*240], dtype=np.float64).reshape(n,240)
    rms = 10*np.log10(1.e-14 + (blocks**2).mean(axis=1))
    hf = 10*np.log10(1.e-14 + np.diff(blocks, 2, axis=1).var(axis=1))
    idx = np.flatnonzero((rms > -50) & (hf > -54) & (hf-rms > -11))
    if not len(idx):
        return []
    spec = np.abs(np.fft.rfft(blocks[idx]*np.hanning(240), axis=1)[:,:60])**2
    bands = np.sqrt(spec.reshape(len(idx),12,5).sum(2))
    bands /= bands.sum(1,keepdims=True)+1e-10
    peaks = idx[(bands[:,3] > .159) & (bands[:,7:9].sum(1) > .18) & (bands[:,:2].sum(1) < .26)]
    if not len(peaks):
        return []
    found = []
    for cluster in np.split(peaks, np.flatnonzero(np.diff(peaks)>14)+1):
        a,b=int(cluster[0]),int(cluster[-1])+1
        lo,hi=a,b
        while lo>0 and rms[lo-1]>-52 and a-lo<10: lo-=1
        while hi<n and rms[hi]>-52 and hi-b<13: hi+=1
        before = rms[max(0,lo-5):lo]
        after = rms[hi:hi+6]
        margin=max(np.max(before,initial=-100.),np.max(after,initial=-100.))
        found.append((lo*240,hi*240,round(float(rms[lo:hi].max()),1),round(float(margin),1),len(cluster)))
    return found


def clean(x):
    """Mute only confirmed clusters with silence on both sides. Keep the sample clock."""
    mono = x if x.ndim == 1 else x.mean(axis=1)
    edits = []
    y = x
    hits = candidates(mono)
    for a,b,db,margin,count in hits:
        cluster = 2 <= count and 480 <= b-a <= 6240 and -40 < db < -19 and margin <= -46 and db-margin >= 15
        # A brief switch can fit a single spectral window. Demand a larger
        # contrast, a 25 ms pause on both sides and room for both fades.
        isolated = (count == 1 and 480 <= b-a <= 960 and a >= 1200 and b+1440 <= len(mono)
                    and -46 < db < -23 and margin <= -49 and db-margin >= 20)
        if not (cluster or isolated):
            continue
        if not edits:
            y = x.copy()
        # Fade entirely within the silent margins, leaving sibilants and stops intact.
        start,end = max(0,a-480),min(len(x),b+480)
        # A quieter switch release may follow the main tick. Only extend into
        # a pause if every following 5 ms window remains below -43 dBFS.
        extra = mono[end:end+3840]
        if cluster and len(extra)==3840 and np.max(np.mean(extra.reshape(-1,240)**2,axis=1))<10**(-4.3):
            end += len(extra)
        fade = min(start,len(y)-end,240)
        if fade:
            gain = np.linspace(1.,0.,fade,dtype=y.dtype)
            gain = gain if y.ndim == 1 else gain[:,None]
            y[start-fade:start] *= gain
            y[end:end+fade] *= gain[::-1]
        y[start:end] = 0
        edits.append((start/48000.,end/48000.))
    if edits and hits:
        # A second, faint switch sound at an edge of a contaminated take.
        # Require the same spectral signature, a quiet edge and a 10 ms
        # valley on the speech side. Never gate normal starts/word endings.
        for a,b,db,margin,count in (hits[0],hits[-1]):
            if not (-50 < db < -42 and b-a <= 1440 and count == 1):
                continue
            if a == 0 and b <= 720 and edits[0][0] < .20:
                edge = round(edits[0][0]*48000)
                if edge >= b+480 and _quiet(mono[:edge],-43) and _quiet(mono[b:b+480],-54):
                    y[:edge] = 0
                    edits[0] = (0.,edits[0][1])
            elif len(mono)-b < 4800 and a >= 960 and edits[-1][1] < a/48000.:
                # Search back at most 20 ms before this hit, never into speech.
                for start in range(a-480,a-961,-240):
                    if _quiet(mono[start:start+480],-59) and _quiet(mono[start:],-42):
                        gain = np.linspace(1.,0.,240,dtype=y.dtype)
                        y[start:start+240] *= gain if y.ndim == 1 else gain[:,None]
                        y[start+240:] = 0
                        edits.append((start/48000.,len(y)/48000.))
                        break
    # Dry mouth/switch pops can lack the double-band signature. Restrict
    # these cuts to tiny, isolated impulses in digitally quiet pauses.
    mono = y if y.ndim == 1 else y.mean(axis=1)
    n = len(mono)//240
    if n >= 21:
        rms = 10*np.log10(1.e-14 + np.mean(mono[:240*n].reshape(n,240)**2,axis=1))
        ix = np.flatnonzero(rms > -66)
        for g in np.split(ix,np.flatnonzero(np.diff(ix)>4)+1):
            if not len(g) or g[0]<10 or g[-1]+11>n or g[-1]-g[0]>=6:
                continue
            lo,hi = int(g[0]),int(g[-1]+1)
            level = rms[g].max()
            # Include a quieter click release only if the impulse has a high
            # crest factor and lasts at most two blocks inside a clean pause.
            faint = (-60 < level <= -51 and hi-lo <= 2
                     and np.max(np.abs(mono[lo*240:hi*240])) > 3.5 * 10**(level/20))
            if not (-51 < level < -30 or faint):
                continue
            if max(rms[lo-10:lo].max(),rms[hi:hi+10].max()) > -66:
                continue
            if not edits:
                y = x.copy()
            a,b=(lo-2)*240,(hi+6)*240
            gain=np.linspace(1.,0.,240,dtype=y.dtype)
            if y.ndim==2:
                gain=gain[:,None]
            y[a-240:a] *= gain
            y[a:b] = 0
            y[b:b+240] *= gain[::-1]
            edits.append((a/48000.,b/48000.))
    return y,sorted(edits)


def _quiet(x, threshold):
    """All 5 ms blocks below threshold, including any partial last block."""
    return all(np.mean(block**2) < 10**(threshold/10)
               for block in (x[i:i+240] for i in range(0,len(x),240)))
