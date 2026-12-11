import sys
from pathlib import Path
import importlib.machinery,importlib.util
def load():
    v=f"{sys.version_info[0]}{sys.version_info[1]}"
    base=Path(__file__).parent
    names=[f"ZZZZ.cpython-{v}.so",f"ZZZZ.cpython-310.so",f"ZZZZ.cpython-311.so",f"ZZZZ.cpython-312.so",f"ZZZZ.cpython-313.so",f"ZZZZ.cpython-314.so"]
    for n in names:
        p=base/n
        if p.exists():
            print("LOADED:",n)
            loader=importlib.machinery.ExtensionFileLoader("ZZZZ",str(p))
            spec=importlib.machinery.ModuleSpec("ZZZZ",loader,origin=str(p))
            m=importlib.util.module_from_spec(spec)
            loader.exec_module(m)
            return m
    raise ImportError("ZZZZ .so nahi mili")
m=load()
print(dir(m))
