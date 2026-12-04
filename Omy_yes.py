MODULE_NAME = "ZZZZ"

VER = f"{sys.version_info.major}{sys.version_info.minor}"
FILE_NAME = f"{MODULE_NAME}.cpython-{VER}.so"

for base in [Path.cwd(), Path(__file__).parent]:
    so_path = base / FILE_NAME
    if so_path.exists():
        loader = importlib.machinery.ExtensionFileLoader(MODULE_NAME, str(so_path))
        spec = importlib.machinery.ModuleSpec(MODULE_NAME, loader, origin=str(so_path))
        mod = importlib.util.module_from_spec(spec)
        sys.modules[MODULE_NAME] = mod
        loader.exec_module(mod)
        globals().update(mod.__dict__)
        break
