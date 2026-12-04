#!/usr/bin/env python3
import os, sys, urllib.request, importlib.util
from pathlib import Path
import sysconfig

print("GitHub se login kar raha hu...")

# Python version nikalo, usi hisab se file download karo
py_ver = f"{sys.version_info.major}{sys.version_info.minor}" # 311
ext_suffix = sysconfig.get_config_var('EXT_SUFFIX') # .cpython-311.so
print(f"Current Python: {sys.version} -> {ext_suffix}")

# GitHub pe sahi file ka naam
GITHUB_SO_URL = f"https://raw.githubusercontent.com/ASIF-KHAN0-320-420/Mafiaa/main/ZZZZ.cpython-311.so"
# Agar teri repo me alag versions hai to ye use kar:
# GITHUB_SO_URL = f"https://raw.githubusercontent.com/ASIF-KHAN0-320-420/Mafiaa/main/ZZZZ{ext_suffix}"

CACHE_DIR = Path.home() / ".cache" / "AS1F_GITHUB"
CACHE_DIR.mkdir(parents=True, exist_ok=True)
SO_PATH = CACHE_DIR / f"ZZZZ{ext_suffix}"

print(f"Downloading from GitHub: {GITHUB_SO_URL}")
try:
    urllib.request.urlretrieve(GITHUB_SO_URL, SO_PATH)
    os.chmod(SO_PATH, 0o755)
    print(f"Downloaded: {SO_PATH} ({SO_PATH.stat().st_size} bytes)")
except Exception as e:
    print(f"Download fail: {e}")
    sys.exit(1)

sys.path.insert(0, str(CACHE_DIR))

print(f"Loading ZZZZ from: {SO_PATH}")
try:
    spec = importlib.util.spec_from_file_location("ZZZZ", str(SO_PATH))
    ZZZZ = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ZZZZ)
    print("ZZZZ loaded from GitHub!")
    if hasattr(ZZZZ, 'login'):
        ZZZZ.login()
    elif hasattr(ZZZZ, 'main'):
        ZZZZ.main()
except ImportError as e:
    print(f"ImportError Fix: {e}")
    print("Lagta hai file Python 3.11 ke liye bani hai aur tu Python", py_ver, "use kar raha hai")
    print(f"Solution: python3.11 se run kar -> python3.11 main.py")
    print(f"Ya builder se python{sys.version_info.major}.{sys.version_info.minor} ke liye dobara build kar")
