import sys, importlib.util
from pathlib import Path

def load_module(name):
    ver = f"{sys.version_info.major}{sys.version_info.minor}"
    candidates = [
        f"{name}.cpython-{ver}.so",
        f"{name}.cpython-{ver}-x86_64-linux-gnu.so",
        f"{name}.cpython-{ver}-i386-linux-gnu.so",
        f"{name}.cpython-{ver}-i686-linux-gnu.so",
        f"{name}.cpython-{ver}.pyd",
        f"{name}.cp{ver}-win_amd64.pyd",
        f"{name}.cp{ver}-win32.pyd",
        f"{name}.cp{ver}-win_arm64.pyd",
    ]
    for f in candidates:
        p = Path(f)
        if p.exists():
            spec = importlib.util.spec_from_file_location(name, str(p))
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            return mod
    sys.exit(1)

ZZZZ = load_module("ZZZZ")
ZZZZ.main()
