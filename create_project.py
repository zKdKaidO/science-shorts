"""Tạo video mới từ template: python create_project.py con_lac_lo_xo."""
import argparse
from pathlib import Path
import shutil

from tools import project_lifecycle

ROOT=Path(__file__).resolve().parent

def create(name):
    if not name or not name.replace('_','').isalnum():raise ValueError('Tên chỉ gồm chữ, số, dấu gạch dưới')
    target=ROOT/"projects"/('video_'+name)
    if target.exists():raise FileExistsError('Thư mục đã tồn tại: {}'.format(target))
    if target.name.casefold() in {k.casefold() for k in project_lifecycle.history(ROOT)}:
        raise FileExistsError("ID đã có trong lịch sử: " + target.name)
    shutil.copytree(ROOT/"projects"/'template',target,ignore=shutil.ignore_patterns('build','voice','__pycache__','*.pyc','*.mp4','.cache_voice.json'))
    v=target/'video.py'
    s=v.read_text(encoding='utf-8').replace('TÊN VIDEO MẪU',name.replace('_',' ').capitalize())
    v.write_text(s,encoding='utf-8')
    (target / "voice").mkdir()
    project_lifecycle.update(ROOT, target.name, status="in_progress", new=True)
    return target

if __name__=='__main__':
    import sys;sys.stdout.reconfigure(encoding='utf-8')
    p=argparse.ArgumentParser();p.add_argument('name');a=p.parse_args()
    print('Đã tạo:',create(a.name))
