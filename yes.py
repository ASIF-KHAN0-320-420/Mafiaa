import sys,importlib.machinery,importlib.util
from pathlib import Path
VER=f"{sys.version_info.major}{sys.version_info.minor}"
DIR=Path(__file__).resolve().parent
files=sorted(DIR.glob(f"ZZZZ.cpython-{VER}*.so"))
if not files:
 print(f"ZZZZ.cpython-{VER} wali file nahi mili");sys.exit(1)
so=files[0]
loader=importlib.machinery.ExtensionFileLoader("ZZZZ",str(so))
spec=importlib.machinery.ModuleSpec("ZZZZ",loader,origin=str(so))
mod=importlib.util.module_from_spec(spec);sys.modules["ZZZZ"]=mod;loader.exec_module(mod)
