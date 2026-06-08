"""Shared helpers for executing JavaScript via ``PyExecJS``.

Consolidates the repeated open-file → compile → call pattern.
"""

import execjs


def compile_js(js_code):
    """Compile *js_code* (string) and return an ExecJS context."""
    return execjs.compile(js_code)


def run_js_file(file_path, func_name, *args, encoding="utf-8", extra_js=""):
    """Read a JS file, compile it (with optional *extra_js*), and call *func_name*.

    Returns the result of ``ctx.call(func_name, *args)``.
    """
    with open(file_path, "r", encoding=encoding) as fh:
        js_code = fh.read()
    ctx = execjs.compile(js_code + extra_js)
    return ctx.call(func_name, *args)
