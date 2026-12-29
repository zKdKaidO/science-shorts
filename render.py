"""Lệnh duy nhất dựng các video_*: python render.py demo --preview."""
from pathlib import Path
from core.projects import load_video, viewing_path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
DU_AN = ROOT / "projects"            # mỗi video một thư mục nguồn
THANH_PHAM = ROOT / 'outputs'  # mp4 hoàn chỉnh của mọi video


def projects():
    return sorted(p for p in DU_AN.iterdir() if p.is_dir() and (p/'video.py').is_file())


def load_project(name):
    directory = DU_AN / name
    if name not in [p.name for p in projects()]:
        raise ValueError('Không tìm thấy video {}. Chạy: python render.py --list'.format(name))
    module = load_video(directory)
    from core import CORE_VERSION
    minimum=getattr(module,'CORE_MIN',(1,0,0))
    if minimum>CORE_VERSION:
        raise RuntimeError('Video này cần core ≥ {}.{}.{}; hãy cập nhật core'.format(*minimum))
    for attr in ('TEN','KHUNG'):
        if not hasattr(module,attr):raise ValueError('video.py thiếu {}'.format(attr))
    if not module.KHUNG:raise ValueError('KHUNG không được rỗng')
    return module,directory


def preflight_render(directory, args):
    """--preflight (Phase 02C): kiểm định ĐÚNG phạm vi lần render này, trong cùng tiến trình, trước khi pipeline
    khởi tạo renderer/encoder. Trả None = được dựng tiếp; số = exit code phải dừng (1 lỗi kiểm định, 2 tham số
    preflight không hiểu, 3 preflight lỗi thực thi). Phạm vi chép từ core/pipeline.py:main (không suy đoán):
      --preview          -> PNG các khung chọn, không cần NVENC
      N... --only        -> chỉ clip các khung chọn, không ghép
      A-B (có '-')       -> clip + ghép đoạn vào build/video_khung_A-B.mp4
      N (không '-') / () -> ghép CẢ video: outputs/<video>.mp4, hoặc build/<video>.mp4 khi --draft/--output-root"""
    import argparse
    from core import pipeline
    from validation import preflight
    ap=argparse.ArgumentParser(add_help=False)
    ap.add_argument('scenes',nargs='*')
    for flag in ('--preview','--only','--draft','--profile','--no-sfx'):
        ap.add_argument(flag,action='store_true')
    ap.add_argument('--mb',type=int,default=3,choices=range(0,9))
    ap.add_argument('--output-root',type=Path,default=None)
    try:
        ns,unknown=ap.parse_known_args(args)
    except SystemExit:
        unknown=['(tham số sai)']
    if unknown:
        print('LỖI: --preflight không hiểu tham số {}; không dựng.'.format(' '.join(unknown)),file=sys.stderr)
        return 2
    try:
        ids=pipeline.parse_ids(ns.scenes)
    except ValueError:
        return None          # tham số cảnh sai: pipeline.main báo lỗi argparse (exit 2) trước khi dựng gì
    rows=[k for k,*_ in pipeline.KHUNG]
    root=(ns.output_root or directory).resolve()
    out=root/"build"
    if ns.preview:
        mode,pham_vi,dich,ban_giao='preview',set(ids),None,False
    elif ns.only:
        mode,pham_vi,dich,ban_giao='production',set(ids),None,False
    elif any('-' in a for a in ns.scenes):
        mode,pham_vi,dich,ban_giao='production',set(ids),out/'video_khung_{}-{}.mp4'.format(ids[0],ids[-1]),False
    else:
        ban_giao=not ns.draft and root==pipeline.ROOT.resolve()
        dich=pipeline.THANH_PHAM/(directory.name+'.mp4') if ban_giao else out/(directory.name+'.mp4')
        mode,pham_vi='production',set(rows)
    out_dirs=[out]+([pipeline.THANH_PHAM] if ban_giao else [])
    try:
        kq=preflight.chay(str(directory),mode,output_root=None,pham_vi=pham_vi,dich=dich,out_dirs=out_dirs,
                          ban_giao=ban_giao,dung_sfx=not (ns.no_sfx or ns.preview))   # preview không gọi prepare_audio
    except Exception:
        import traceback
        traceback.print_exc()
        print('LỖI: preflight gặp lỗi thực thi — dừng, không dựng.',file=sys.stderr)
        return 3
    preflight.in_nguoi_doc(kq)
    if kq.status==preflight.ERROR:
        print('LỖI: preflight không đạt — chưa khởi tạo renderer/encoder, không ghi video nào.',file=sys.stderr)
        return 1
    return None


def main(args=None):
    args=list(sys.argv[1:] if args is None else args)
    if not args or args==['--list']:
        print('Các project hiện có:')
        for p in projects():
            voices=list((p/'voice').glob('khung_*')) if (p/'voice').exists() else []
            ready=viewing_path(THANH_PHAM/(p.name+'.mp4')).is_file()
            print('  {} | {} file giọng | {}'.format(p.name,len(voices),'đã dựng' if ready else 'chưa dựng'))
        return 0
    name=args.pop(0)
    kiem=('--preflight' in args)
    args=[a for a in args if a!='--preflight']
    if '--draft' in args:
        from core import engine
        engine.FPS = 30
        engine.RS = 1
    try:
        module,directory=load_project(name)
        from core import pipeline
        pipeline.configure(module,directory)
        if kiem or (pipeline.VISUAL_PROJECT is not None and name != "template" and "--help" not in args and "-h" not in args):
            dung=preflight_render(directory,args)
            if dung is not None:
                return dung
            pipeline.configure(module,directory)     # preflight nạp bản video.py riêng: đặt lại cấu hình của lần dựng này
        pipeline.main(args)
        return 0
    except (RuntimeError,ValueError,ImportError,PermissionError,OSError) as exc:
        print('LỖI: {}'.format(exc),file=sys.stderr)
        if isinstance(exc,PermissionError):print('Đóng MP4 trong Camtasia/trình phát rồi thử lại.',file=sys.stderr)
        return 1

def utf8_cli_streams():
    """Chỉ gọi ở CLI. Khi stdout/stderr bị chuyển hướng (file, pipe, Task Scheduler), Python 3.9 trên Windows
    dùng mã trang ANSI (cp1252) -> chữ tiếng Việt làm print() lỗi UnicodeEncodeError. Đổi sang UTF-8;
    ký tự vẫn không mã hoá được thì ghi dạng \\uXXXX thay vì bỏ đi. Luồng đã là UTF-8 (cửa sổ console)
    hoặc không có reconfigure (pythonw: None, test harness thay luồng) thì để nguyên."""
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, 'reconfigure', None)
        if reconfigure is None:
            continue
        if (getattr(stream, 'encoding', None) or '').lower().replace('-', '').replace('_', '') == 'utf8':
            continue
        try:
            reconfigure(encoding='utf-8', errors='backslashreplace')
        except (ValueError, OSError):
            pass


if __name__=='__main__':
    utf8_cli_streams()
    if len(sys.argv) <= 1 or '--list' in sys.argv:
        sys.exit(main())
    from tools.gpu_lock import exclusive
    with exclusive():
        sys.exit(main())
