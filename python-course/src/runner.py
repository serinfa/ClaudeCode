# -*- coding: utf-8 -*-
"""Execute course code snippets and capture their output (with mocked input()).

- 코드는 빈 임시 폴더에서 실행한다 (파일을 만드는 예제가 저장소를 어지럽히지 않게).
- tkinter 창을 띄우는 코드는 실행하지 않는다. 화면은 gui_shots.py가 미리 찍어 둔
  images/gui/<키>.png를 쓰고, 출력(print·알림창)은 images/gui/index.json에서 가져온다.
"""
import builtins
import contextlib
import hashlib
import io
import json
import os
import shutil
import sys
import tempfile
import traceback

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GUI_DIR = os.path.join(ROOT, "images", "gui")
_GUI_INDEX = None


def is_gui(code):
    return "import tkinter" in code or "from tkinter" in code


def gui_key(code):
    return hashlib.sha1(code.encode("utf-8")).hexdigest()[:12]


def gui_info(code):
    """{'png': 경로, 'out': 출력, 'w': 폭, 'h': 높이} 또는 None (아직 찍지 않음)."""
    global _GUI_INDEX
    if _GUI_INDEX is None:
        p = os.path.join(GUI_DIR, "index.json")
        _GUI_INDEX = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}
    info = _GUI_INDEX.get(gui_key(code))
    if not info:
        return None
    return dict(info, png=os.path.join(GUI_DIR, gui_key(code) + ".png"), key=gui_key(code))


@contextlib.contextmanager
def sandbox():
    """빈 임시 폴더로 옮겨 실행하고, 그 폴더에서 불러온 모듈은 실행 뒤 지운다."""
    tmp = tempfile.mkdtemp(prefix="pyc_")
    old_cwd = os.getcwd()
    before = set(sys.modules)
    os.chdir(tmp)
    sys.path.insert(0, tmp)
    try:
        yield tmp
    finally:
        os.chdir(old_cwd)
        if tmp in sys.path:
            sys.path.remove(tmp)
        for name in set(sys.modules) - before:
            f = getattr(sys.modules[name], "__file__", None) or ""
            if f.startswith(tmp) or name in ("geo", "grade", "mytool", "calc", "hello2") or name.startswith("mypkg"):
                del sys.modules[name]
        shutil.rmtree(tmp, ignore_errors=True)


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
    if is_gui(code):
        info = gui_info(code)
        if info is None:
            return "(창 화면이 아직 없습니다: gui_shots.py를 실행하세요)", False
        return info.get("out", ""), not info.get("error")
    buf = io.StringIO()
    ns = {"__name__": "__main__"}
    old_input = builtins.input
    builtins.input = _Inputs(inputs, buf)
    err = None
    try:
        with sandbox(), contextlib.redirect_stdout(buf):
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
