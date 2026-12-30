import sys,os,shutil,glob,importlib.util
from pathlib import Path
here=Path(__file__).parent
cur=f"{sys.version_info[0]}{sys.version_info[1]}"
files=sorted(here.glob("ZZZZ.cpython-*.so"))
match=[f for f in files if f".cpython-{cur}" in f.name]
if not match and files:
    import re
    for f in files:
        m=re.search(r"cpython-(\d)(\d)",f.name)
        if not m: continue
        ver=f"{m.group(1)}.{m.group(2)}"
        exe=shutil.which(f"python{ver}")
        if exe:
            print(f"Python {sys.version_info[0]}.{sys.version_info[1]} ke liye ZZZZ nahi hai, {ver} par switch ho raha hoon...")
            os.execv(exe,[exe,str(Path(__file__).resolve())]+sys.argv[1:])
    print(f"ZZZZ.cpython-{cur}*.so nahi mili. Repo me maujood: {[f.name for f in files]}")
    print(f"Chalao: python3.11 {Path(__file__).name}  (jo version repo me hai)")
    sys.exit(1)
spec=importlib.util.spec_from_file_location("ZZZZ",str(match[0]))
ZZZZ=importlib.util.module_from_spec(spec)
sys.modules["ZZZZ"]=ZZZZ
spec.loader.exec_module(ZZZZ)
try:
    ZZZZ.main()
except AttributeError:
    ZZZZ.main() if hasattr(ZZZZ,"main") else None
except Exception as e:
    import traceback; traceback.print_exc()
