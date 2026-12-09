"""Kiểm tra CPU của mọi video_* và thử GPU nếu có. Chạy: python kiem_tra.py."""
import importlib.util
import shutil
import subprocess
import sys
import time
from pathlib import Path
import numpy as np
from core.engine import Layer
from render import projects,load_project
from am_thanh import am_thanh


def bao(message,ok=True):
    print(('✔ ' if ok else '✘ ')+message)


def main():
    failed=[]
    if sys.version_info[:2]!=(3,9):
        bao('Đang dùng Python {}, khuyên dùng 3.9.x'.format(sys.version.split()[0]),False)
    else:bao('Python 3.9')
    for name in ('ffmpeg','ffprobe'):
        if shutil.which(name):bao('Có '+name)
        else:bao('Thiếu '+name,False)
    if shutil.which('ffmpeg'):
        p=subprocess.run(['ffmpeg','-hide_banner','-encoders'],capture_output=True,text=True)
        bao('FFmpeg NVENC '+('khả dụng' if 'h264_nvenc' in p.stdout else 'không khả dụng'),
            'h264_nvenc' in p.stdout)
    bao('46 tên âm thanh',len(am_thanh.NAMES)==46)
    for folder in projects():
        try:
            config,directory=load_project(folder.name)
            from core import pipeline
            pipeline.configure(config,directory)
            rows=pipeline.plan()
            worst=0.;total=0.;count=0
            for row in rows:
                for u in np.linspace(0,row['reference'],61):
                    img,add=Layer(),Layer()
                    begin=time.perf_counter()
                    row['fn'](img,add,float(u),row['reference'])
                    elapsed=(time.perf_counter()-begin)*1000
                    worst=max(worst,elapsed);total+=elapsed;count+=1
                    for layer in (img,add):
                        for source,records in layer.groups:
                            a=np.asarray(records)
                            if a.size and not np.isfinite(a).all():
                                raise ValueError('Bản ghi vẽ có NaN ở cảnh {}'.format(row['k']))
                        for job in layer.mesh_jobs:
                            if not np.isfinite(job.mesh.vertices).all():raise ValueError('Mesh NaN')
            bao('{}: {} cảnh × 61 mốc, CPU TB {:.2f} ms, max {:.2f} ms'.format(
                folder.name,len(rows),total/max(count,1),worst))
        except Exception as exc:
            failed.append(folder.name)
            bao('{}: {}'.format(folder.name,exc),False)
    if importlib.util.find_spec('moderngl') and importlib.util.find_spec('glfw'):
        try:
            from core.gpu_renderer import Renderer
            with Renderer(motion_samples=0) as r:
                bao('GPU render: {}'.format(r.device))
        except Exception as exc:
            bao('GPU không chạy ở môi trường hiện tại: {}'.format(exc),False)
    else:
        bao('Bỏ qua GPU: thiếu moderngl/glfw; cần test trên Windows NVIDIA')
    return 1 if failed else 0

if __name__=='__main__':sys.exit(main())
