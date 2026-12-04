# loader.py - Public Auto Loader for 3.10 to 3.14
import sys
import importlib.util
from pathlib import Path

def load():
    ver = f"{sys.version_info.major}{sys.version_info.minor}" # 310, 311...
    ver_dot = f"{sys.version_info.major}.{sys.version_info.minor}" # 3.11

    files_to_try = [
        f"ZZZZ.cpython-{ver}.so",
        f"ZZZZ.cpython-{ver}-x86_64-linux-gnu.so",
        f"ZZZZ.cpython-{ver}.pyd",
        f"ZZZZ.cp{ver}-win_amd64.pyd",
        f"ZZZZ-{ver}.so",
    ]

    for name in files_to_try:
        p = Path(name)
        if p.exists():
            try:
                spec = importlib.util.spec_from_file_location("ZZZZ", str(p))
                mod = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(mod)
                return mod
            except Exception as e:
                print(f"[!] {name} load fail: {e}")
                continue
    
    print(f"[X] Python {ver_dot} ke liye file nahi mili!")
    print(f"    Chahiye: ZZZZ.cpython-{ver}.so")
    sys.exit(1)

# Auto load hote hi module mil jayega
ZZZZ = load()
