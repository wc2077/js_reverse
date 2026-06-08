"""
Pytest configuration for js_reverse test suite.
Dynamically adds source module directories to sys.path so they can be imported.
"""
import sys
import os

_REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _find_module_dir(filename, subpath_hint=None):
    """Walk the repo tree and return the directory containing `filename`."""
    for dirpath, _, filenames in os.walk(_REPO_ROOT):
        if filename in filenames:
            if subpath_hint is None or subpath_hint in dirpath:
                return dirpath
    return None


# RC4 module directory
_rc4_dir = _find_module_dir("rc4_encrypt.py")
if _rc4_dir:
    sys.path.insert(0, _rc4_dir)

# AES module directory
_aes_dir = _find_module_dir("aes_encrypt.py")
if _aes_dir:
    sys.path.insert(0, _aes_dir)

# Custom Base64 module directory (the one in lesson 15)
_base64_dir = _find_module_dir("my_base64.py", subpath_hint="15")
if _base64_dir:
    sys.path.insert(0, _base64_dir)
