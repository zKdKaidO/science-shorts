"""Local Lab fixtures. Supply an optional original archive for full MP4 pixel comparisons."""
from pathlib import Path
import argparse
import json
import subprocess
import numpy as np
from PIL import Image
from core import pipeline, design_tokens
from core.gpu_renderer import Renderer
from core.visual import vector_layer, display_space
from . import fish, car, engine

LOCAL = Path(__file__).resolve().parents[2] / "tests/fixtures/visual"
CASES = {
    'fish': (fish,5,'L02/previews/B.mp4',{72:'L02/previews/finalB0.png',216:'L02/previews/finalB1.png'}),
    'car': (car,5,'L03/videos/B_CAR.mp4',{42:'L03/previews/finalB.png'}),
    'piston': (engine,8,'L03/videos/D_PISTON_ENGINE.mp4',{66:'L03/previews/finalD.png'}),
}


def scene(module):
    def draw(img,add,t,duration):
        display_space(img)
        if module is fish:
            fish.draw(img,t)
        else:
            with vector_layer(img,(540,960)) as pen:
                module.draw(pen,t)
    return draw


def decode(file,index):
    rgb=subprocess.check_output(['ffmpeg','-loglevel','error','-i',str(file),'-vf',
                                 'select=eq(n\\,%d)'%index,'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'])
    return np.frombuffer(rgb,np.uint8).reshape(1920,1080,3)


def compare(ref,rgb):
    delta=np.abs(rgb.astype('f4')-ref)
    return dict(mae=float(delta.mean()),p99=float(np.percentile(delta,99)),
                peak=int(delta.max()),bias=delta.mean((0,1)).tolist())


def run(base,out,video):
    out.mkdir(parents=True,exist_ok=True)
    results={}
    design_tokens.GRAIN=0
    with Renderer(motion_samples=1) as renderer:
        for k,(name,(module,d,path,stills)) in enumerate(CASES.items(),1):
            row=dict(k=k,D=d,frames=d*60,voice=None,fin=False,fout=False,
                     fn=scene(module),signature='03A-'+name,xfade=0.)
            for i,file in stills.items():
                ref=np.asarray(Image.open(base/file).convert('RGB'))
                rgb=np.frombuffer(renderer.frame(row,i),np.uint8).reshape(1920,1080,4)[:,:,:3].copy()
                results[name+str(i)]=compare(ref,rgb)
                print(name,i,results[name+str(i)],flush=True)
                Image.fromarray(rgb).save(out/f'{name}{i}.png')
                delta=np.clip(np.abs(rgb.astype(int)-ref)*6,0,255).astype('u1')
                Image.fromarray(np.hstack([ref,rgb,delta])).save(out/f'{name}{i}-compare.png')
            if video:
                pipeline.render_clip(renderer,row,out)
                samples=sorted(set([0,30,90,165,171,240,d*60-1,*stills]))
                for i in samples:
                    key = name + '-mp4-' + str(i)
                    rgb = decode(pipeline.clip_path(out,row),i)
                    if base == LOCAL:
                        with np.load(LOCAL / "samples.npz") as refs:
                            # So trung bình RGB theo ô 8 × 8 với mẫu video gốc.
                            results[key + "-8x8"] = compare(refs[key] / 64, rgb.reshape(240,8,135,8,3).mean((1,3)))
                    else:
                        results[key] = compare(decode(base/path,i),rgb)
        gpu=renderer._visual
        assert renderer.ctx.error=='GL_NO_ERROR'
    assert not gpu.cache and renderer.ctx is None
    (out/'metrics.json').write_text(json.dumps(results,indent=2))


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('handoff',type=Path,nargs='?')
    ap.add_argument('out',type=Path)
    ap.add_argument('--video',action='store_true')
    args=ap.parse_args()
    run(args.handoff/'labs' if args.handoff else LOCAL,args.out,args.video)
