import ctypes
import os
import sys
from importlib.util import find_spec
from pathlib import Path


_torch_dll_directory = None
_c10_library = None


def preload_torch_runtime() -> None:
    global _torch_dll_directory, _c10_library

    if sys.platform != 'win32' or _c10_library is not None:
        return

    torch_spec = find_spec('torch')
    if torch_spec is None or torch_spec.origin is None:
        return

    torch_lib_directory = Path(torch_spec.origin).resolve().parent / 'lib'
    c10_path = torch_lib_directory / 'c10.dll'
    if not c10_path.is_file():
        return

    if hasattr(os, 'add_dll_directory'):
        _torch_dll_directory = os.add_dll_directory(str(torch_lib_directory))

    try:
        _c10_library = ctypes.WinDLL(str(c10_path))
    except OSError:
        _c10_library = None
