"""Bound GPU use across render, speech and standalone invocations."""
from contextlib import ExitStack, contextmanager
import os
from pathlib import Path
import stat
import time

ROOT = Path(__file__).resolve().parents[1]


@contextmanager
def _slot(root, filename, timeout):
    folder = root
    for part in ("data", "requests", "jobs", filename):
        folder /= part
        try:
            s = folder.lstat()
        except FileNotFoundError:
            continue
        if stat.S_ISLNK(s.st_mode) or getattr(s, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
            raise PermissionError("GPU lock")
    folder.parent.mkdir(parents=True, exist_ok=True)
    with folder.open("a+b") as f:
        if not f.tell():
            f.write(b"0")
            f.flush()
        f.seek(0)
        until = time.monotonic() + timeout
        while True:
            try:
                if os.name == "nt":
                    import msvcrt
                    msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)
                else:
                    import fcntl
                    fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except OSError:
                if time.monotonic() >= until:
                    raise TimeoutError("GPU busy") from None
                time.sleep(1)
        yield


@contextmanager
def exclusive(root=ROOT, timeout=3600):
    # Only production subprocesses inherit a role. Standalone CLI invocations
    # retain exclusive access, including when a child outlives its dispatcher.
    role = os.environ.get("SCIENCE_GPU_ROLE", "")
    slots = ("gpu.lock", "gpu.render2.lock", "gpu.speech.lock")
    deadline = time.monotonic() + timeout
    with ExitStack() as stack:
        if role == "render":
            while True:
                for name in slots[:2]:
                    try:
                        stack.enter_context(_slot(root, name, 0))
                        break
                    except TimeoutError:
                        pass
                else:
                    if time.monotonic() >= deadline:
                        raise TimeoutError("GPU busy")
                    time.sleep(.25)
                    continue
                break
        else:
            for name in slots[2:] if role == "speech" else slots:
                stack.enter_context(_slot(root, name, max(0, deadline-time.monotonic())))
        yield
