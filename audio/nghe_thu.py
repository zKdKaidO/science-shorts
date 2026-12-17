"""Xuất 46 file âm thanh và bản nghe liên tiếp: python -m audio.nghe_thu."""
from pathlib import Path
import numpy as np
if not __package__:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from audio import am_thanh as a


def main():
    root=Path(__file__).resolve().parent/'build'
    root.mkdir(parents=True,exist_ok=True)
    pieces=[]
    pause=np.zeros((int(.6*a.SR),2),np.float32)
    for name in a.NAMES:
        wave=a.sound(name)
        a.write_wav(root/(name+'.wav'),wave)
        pieces.extend((wave,pause))
    a.write_wav(root/'tat_ca.wav',np.concatenate(pieces))
    print('Đã tạo {} file âm riêng và tat_ca.wav ở {}'.format(len(a.NAMES),root))

if __name__=='__main__':main()
