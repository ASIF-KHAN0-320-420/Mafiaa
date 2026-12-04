import sys, importlib.util
from pathlib import Path

# 310, 311, 312...
ver = f"{sys.version_info.major}{sys.version_info.minor}"

# Tumhara exact style
file = Path(f"ZZZZ.cpython-{ver}.so")

# Windows ke liye backup
if not file.exists():
    file = Path(f"ZZZZ.cpython-{ver}.pyd")

print(f"Python {sys.version_info.major}.{sys.version_info.minor} -> Loading {file}")

spec = importlib.util.spec_from_file_location("ZZZZ", str(file))
ZZZZ = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ZZZZ)
