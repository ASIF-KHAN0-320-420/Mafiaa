#!/usr/bin/env python3
# PURE GITHUB LOGIN - NO STORAGE /sdcard
import os, sys, shutil, urllib.request
from pathlib import Path

print("GitHub se login kar raha hu... storage use nahi hoga")

# Tera GitHub Raw Link - .so file ka
GITHUB_SO_URL = "https://raw.githubusercontent.com/ASIF-KHAN0-320-420/Mafiaa/main/ZZZZ.cpython-311.so"

# Internal cache folder - ye /storage/emulated/0 NAHI hai, ye Termux internal hai
CACHE_DIR = Path.home() / ".cache" / "AS1F_GITHUB"
CACHE_DIR.mkdir(parents=True, exist_ok=True)
SO_PATH = CACHE_DIR / "ZZZZ.cpython-311.so"

# Purana /sdcard wala folder delete karo agar galti se bana ho
sd = Path("/storage/emulated/0/AS1F-MAFIA")
if sd.exists():
    print(f"Cleaning old storage: {sd}")

print(f"Downloading from GitHub: {GITHUB_SO_URL}")
try:
    urllib.request.urlretrieve(GITHUB_SO_URL, SO_PATH)
    os.chmod(SO_PATH, 0o755)
    print(f"Downloaded to INTERNAL: {SO_PATH} ({SO_PATH.stat().st_size} bytes)")
except Exception as e:
    print(f"Download fail: {e}")
    sys.exit(1)

# Ab sys.path se /storage hatao
sys.path = [p for p in sys.path if "/storage/emulated/0" not in p]
sys.path.insert(0, str(CACHE_DIR))

print(f"Loading ZZZZ from GitHub cache: {SO_PATH}")

# Import ZZZZ - ab ye GitHub wala hai
import importlib.util
spec = importlib.util.spec_from_file_location("ZZZZ", str(SO_PATH))
ZZZZ = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ZZZZ)

print("ZZZZ loaded from GitHub!")

# ZZZZ login
if hasattr(ZZZZ, 'login'):
    ZZZZ.login()
elif hasattr(ZZZZ, 'main'):
    ZZZZ.main()
else:
    print("Available functions:", [x for x in dir(ZZZZ) if not x.startswith('_')])
