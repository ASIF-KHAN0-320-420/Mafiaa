# Omy.py - Final Public Version
import sys
import importlib.util
from pathlib import Path

ver = f"{sys.version_info.major}{sys.version_info.minor}"
ver_dot = f"{sys.version_info.major}.{sys.version_info.minor}"

print(f"[*] Checking Python {ver_dot}")

# Tumhari 5 files me se sahi wali dhoondo
candidates = [
    f"ZZZZ.cpython-{ver}.so",
    f"ZZZZ.cpython-{ver}-x86_64-linux-gnu.so",
    f"ZZZZ.cpython-{ver}.pyd",
]

found = None
for name in candidates:
    p = Path(name)
    print(f" -> Checking {name} : {'FOUND' if p.exists() else 'Not found'}")
    if p.exists():
        found = p
        break

if not found:
    print(f"[X] File nahi mili! ZZZZ.cpython-{ver}.so isi folder me rakho.")
    sys.exit(1)

# Load karo
try:
    print(f"[+] Loading {found} ...")
    spec = importlib.util.spec_from_file_location("ZZZZ", str(found))
    ZZZZ = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ZZZZ)
    print("[+] Loaded Successfully!")
    print(f"[*] Isme ye functions hain: {dir(ZZZZ)}")
except Exception as e:
    print(f"[X] Load error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# --- Auto Login / Auto Run ---
# Yahan se login auto hoga
try:
    if hasattr(ZZZZ, 'main'):
        print("[*] Running ZZZZ.main() ...")
        ZZZZ.main()
    elif hasattr(ZZZZ, 'login'):
        print("[*] Running ZZZZ.login() ...")
        ZZZZ.login()
    elif hasattr(ZZZZ, 'run'):
        print("[*] Running ZZZZ.run() ...")
        ZZZZ.run()
    elif hasattr(ZZZZ, 'start'):
        ZZZZ.start()
    else:
        print("[!] Koi main/login/run function nahi mila. Upar wali list me se naam check karo.")
except Exception as e:
    print(f"[X] Function chalte hue error: {e}")
    import traceback
    traceback.print_exc()
