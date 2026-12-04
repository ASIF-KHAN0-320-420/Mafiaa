#!/usr/bin/env python3
# FIXED LOADER for GitHub Mafiaa - Debug ke saath
# File: Omy_yes.py me ye code daal

import sys
from pathlib import Path
import importlib.machinery
import importlib.util

NAME = "ZZZZ"
VER = f"{sys.version_info.major}{sys.version_info.minor}"
FILE = f"{NAME}.cpython-{VER}.so"

print(f"[+] Python version: {sys.version_info.major}.{sys.version_info.minor} -> Looking for {FILE}")
print(f"[+] Current dir: {Path.cwd()}")
print(f"[+] Files here: {list(Path.cwd().glob('*.so'))}")

p = Path(FILE)
if not p.exists():
    p = Path(__file__).parent / FILE
    print(f"[+] Trying parent: {p}")

if p.exists():
    print(f"[+] Found: {p} ({p.stat().st_size} bytes)")
    try:
        l = importlib.machinery.ExtensionFileLoader(NAME, str(p))
        s = importlib.machinery.ModuleSpec(NAME, l, origin=str(p))
        m = importlib.util.module_from_spec(s)
        sys.modules[NAME] = m
        l.exec_module(m)
        globals().update(m.__dict__)
        print(f"[+] Loaded {NAME} successfully!")
        print(f"[+] Module functions: {[x for x in dir(m) if not x.startswith('_')][:20]}")
        
        # Yahan apna function call kar
        # Example: agar ZZZZ me main() ya hello() hai to
        # try:
        #     m.main()
        # except:
        #     pass
        
    except Exception as e:
        print(f"[!] Load failed: {e}")
        import traceback
        traceback.print_exc()
else:
    print(f"[!] File not found: {FILE}")
    print(f"[!] Make sure ZZZZ.cpython-{VER}.so is in {Path.cwd()}")
