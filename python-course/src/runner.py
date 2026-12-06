# -*- coding: utf-8 -*-
"""Execute course code snippets and capture their output (with mocked input())."""
import builtins
import contextlib
import io
import traceback


class _Inputs:
    def __init__(self, values, buf):
        self.values = list(values or [])
        self.buf = buf

    def __call__(self, prompt=""):
        if not self.values:
            raise RuntimeError("mock input exhausted")
        v = self.values.pop(0)
        self.buf.write(f"{prompt}{v}\n")  # echo like a terminal
        return v


def run(code, inputs=None, expect_error=False):
    """Return (output_text, ok). ok is False when behaviour differs from expectation."""
    buf = io.StringIO()
    ns = {"__name__": "__main__"}
    old_input = builtins.input
    builtins.input = _Inputs(inputs, buf)
    err = None
    try:
        with contextlib.redirect_stdout(buf):
            exec(compile(code, "<cell>", "exec"), ns)
    except Exception as e:  # noqa: BLE001
        err = e
    finally:
        builtins.input = old_input
    out = buf.getvalue()
    if err is not None:
        tb = traceback.format_exception_only(type(err), err)[-1].strip()
        out += tb + "\n"
        return out.rstrip("\n"), expect_error
    return out.rstrip("\n"), not expect_error
