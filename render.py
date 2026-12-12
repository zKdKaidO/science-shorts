"""Lệnh duy nhất dựng các video_*: python render.py video_demo --preview."""
from pathlib import Path
import importlib.util
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
DU_AN = ROOT / 'du_an'            # mỗi video một thư mục nguồn
THANH_PHAM = ROOT / 'thanh_pham'  # mp4 hoàn chỉnh của mọi video


def projects():
    return sorted(p for p in DU_AN.iterdir() if p.is_dir() and p.name.startswith('video_') and (p/'video.py').is_file())


def load_project(name):
    directory = DU_AN / name
    if name not in [p.name for p in projects()]:
        raise ValueError('Không tìm thấy video {}. Chạy: python render.py --list'.format(name))
    if str(directory) not in sys.path:
        sys.path.insert(1,str(directory))
    # Scene modules have names canh_a.py shared between folders; isolate cached imports.
    for old in list(sys.modules):
        if old in ('canh_a', 'canh_b', 'the_gioi'):
            del sys.modules[old]
    spec=importlib.util.spec_from_file_location('shorts_project_'+name,directory/'video.py')
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    from core import CORE_VERSION
    minimum=getattr(module,'CORE_MIN',(1,0,0))
    if minimum>CORE_VERSION:
        raise RuntimeError('Video này cần core ≥ {}.{}.{}; hãy cập nhật core'.format(*minimum))
    for attr in ('TEN','KHUNG'):
        if not hasattr(module,attr):raise ValueError('video.py thiếu {}'.format(attr))
    if not module.KHUNG:raise ValueError('KHUNG không được rỗng')
    return module,directory


def main(args=None):
    args=list(sys.argv[1:] if args is None else args)
    if not args or args==['--list']:
        print('Các project hiện có:')
        for p in projects():
            voices=list((p/'voice').glob('khung_*')) if (p/'voice').exists() else []
            ready=(THANH_PHAM/(p.name+'.mp4')).exists()
            print('  {} | {} file giọng | {}'.format(p.name,len(voices),'đã dựng' if ready else 'chưa dựng'))
        return 0
    name=args.pop(0)
    if '--draft' in args:
        from core import engine
        engine.FPS = 30
        engine.RS = 1
    try:
        module,directory=load_project(name)
        from core import pipeline
        pipeline.configure(module,directory)
        pipeline.main(args)
        return 0
    except (RuntimeError,ValueError,ImportError,PermissionError,OSError) as exc:
        print('LỖI: {}'.format(exc),file=sys.stderr)
        if isinstance(exc,PermissionError):print('Đóng MP4 trong Camtasia/trình phát rồi thử lại.',file=sys.stderr)
        return 1

if __name__=='__main__':sys.exit(main())
