"""From repo root: python -B -m examples.visual03b.verify PATH [--video]."""
import argparse
from pathlib import Path
from PIL import Image
from core import pipeline
from core.gpu_renderer import Renderer
from core.engine import W,H,FPS
from .binary import scene, photo, proof


def run(out,video):
    out.mkdir(parents=True,exist_ok=False)
    with Renderer(motion_samples=1) as r:
        for key,fn in [('binary',scene),('light',proof(True)),('dark',proof(False)),('photo',photo)]:
            row=dict(k=1,fn=fn,D=6.,frames=6*FPS,fin=False,fout=False,xfade=0.,
                     signature='03B-demo',voice=None)
            frames=[0,54,90,162,180,270,349,359] if key=='binary' else [0]
            for i in frames:
                rgba=bytes(r.frame(row,i))
                Image.frombytes('RGBA',(W,H),rgba).convert('RGB').save(out/f'{key}-{i}.png')
            if key=='binary' and video:
                pipeline.render_clip(r,row,out)
                pipeline.clip_path(out,row).rename(out/'binary.mp4')
    assert r.ctx is None


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('out',type=Path)
    ap.add_argument('--video',action='store_true')
    args=ap.parse_args()
    run(args.out,args.video)
