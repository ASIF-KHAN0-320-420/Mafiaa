#!/usr/bin/env python3
# ULTRA CLEAN LOADER - Sirf file ke naam se, koi link nahi, koi AS1F-MAFIA nahi
# GitHub se file download karke same folder me rakho, ye naam se load karega

import sys
from pathlib import Path
import importlib.machinery
import importlib.util

# ========= SIRF YAHAN NAAM LIKH =========
NAME = "ZZZZ"  # ZZZZ.cpython-310.so ke liye ZZZZ
# ========================================

VER = f"{sys.version_info.major}{sys.version_info.minor}"  # 310-314 auto
FILE = f"{NAME}.cpython-{VER}.so"

# Sirf file naam se - current folder me
p = Path(FILE)
if not p.exists():
    p = Path(__file__).parent / FILE

if p.exists():
    l = importlib.machinery.ExtensionFileLoader(NAME, str(p))
    s = importlib.machinery.ModuleSpec(NAME, l, origin=str(p))
    m = importlib.util.module_from_spec(s)
    sys.modules[NAME] = m
    l.exec_module(m)
    globals().update(m.__dict__)
