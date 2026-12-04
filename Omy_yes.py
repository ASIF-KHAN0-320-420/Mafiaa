#!/usr/bin/env python3
# FINAL RUNNER - ZZZZ ko load karke auto-run karega

import sys
from pathlib import Path
import importlib.machinery
import importlib.util

NAME = "ZZZZ"
VER = f"{sys.version_info.major}{sys.version_info.minor}"
FILE = f"{NAME}.cpython-{VER}.so"

p = Path(FILE)
if not p.exists():
    p = Path(__file__).parent / FILE

if not p.exists():
    print(f"[!] {FILE} not found")
    sys.exit(1)

l = importlib.machinery.ExtensionFileLoader(NAME, str(p))
s = importlib.machinery.ModuleSpec(NAME, l, origin=str(p))
m = importlib.util.module_from_spec(s)
sys.modules[NAME] = m
l.exec_module(m)
globals().update(m.__dict__)

print(f"[+] Loaded {NAME} ({p.stat().st_size} bytes)")

# Auto-run - jo function mile usko chalao
# ZZZZ ke andar main entry points dhundo
tried = False
for func_name in ['main', 'run', 'start', 'Mafiaa', 'begin', 'banner', 'MasterDecoder', 'auto_extract_payload']:
    if hasattr(m, func_name):
        try:
            fn = getattr(m, func_name)
            if callable(fn):
                print(f"[+] Calling {NAME}.{func_name}()...")
                fn()
                tried = True
                break
        except Exception as e:
            print(f"[!] {func_name}() failed: {e}")
            import traceback
            traceback.print_exc()

if not tried:
    print(f"[+] Module loaded. Available functions:")
    funcs = [x for x in dir(m) if not x.startswith('_') and callable(getattr(m, x))]
    for f in funcs[:30]:
        print(f"  - {f}")
    print(f"\n[!] Auto-run nahi mila. Manual call karo: ZZZZ.main() jaise")
    # Agar banner hai to banner to dikhao
    if hasattr(m, 'banner'):
        try:
            m.banner()
        except:
            pass
