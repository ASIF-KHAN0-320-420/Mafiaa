import sys
import importlib.util
from pathlib import Path

BASE_NAME = "ZZZZ"

ver = f"{sys.version_info.major}{sys.version_info.minor}" # 310, 311...
ver_dot = f"{sys.version_info.major}.{sys.version_info.minor}" # 3.11

file_name = f"{BASE_NAME}.cpython-{ver}.so"
path = Path(__file__).parent / file_name

print(f"[+] Python Version: {ver_dot}")
print(f"[+] Loading: {file_name}")

if not path.exists():
    print(f"[✗] File nahi mili: {file_name}")
    sys.exit()

spec = importlib.util.spec_from_file_location(BASE_NAME, str(path))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

print(f"[✓] Loaded: {file_name}")

# auto run
if hasattr(mod, 'main'):
    mod.main()
