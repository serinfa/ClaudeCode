# -*- coding: utf-8 -*-
"""tkinter 예제의 실행 화면을 실제로 창을 띄워 찍는다.

usage: xvfb-run -a -s "-screen 0 1280x900x24" python3.12 gui_shots.py [--force]
  (tkinter가 설치된 파이썬과 가상 화면 Xvfb, ImageMagick의 import 명령이 필요하다)

- 심화과정에서 tkinter를 쓰는 개념 코드 · 예제 · 문제 답을 모두 찾는다.
- 코드마다 따로 프로세스를 띄워 실행하고, mainloop()을 부르는 순간 demo(입력 흉내)를 실행한 뒤 창을 찍는다.
- 결과: images/gui/<키>.png (2배 크기, 제목 줄 포함), images/gui/index.json (키 → 출력·크기)
"""
import json
import os
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content_adv  # noqa: E402
from runner import GUI_DIR, gui_key, is_gui  # noqa: E402

FONT = "/usr/share/fonts/truetype/nanum/NanumGothic.ttf"
SCALE = 2

CHILD = r'''
import contextlib, io, json, os, subprocess, sys, time, traceback
import tkinter as tk
import tkinter.messagebox as mb

job = json.load(open(sys.argv[1], encoding="utf-8"))
os.chdir(job["cwd"])
out = io.StringIO()

_init = tk.Tk.__init__
def _tk_init(self, *a, **k):
    _init(self, *a, **k)
    self.option_add("*Font", "NanumGothic 11")
tk.Tk.__init__ = _tk_init

def _alert(title=None, message=None, **k):
    print(f"[알림창] {title}: {message}")
    return "ok"
mb.showinfo = mb.showwarning = mb.showerror = _alert
mb.askyesno = lambda *a, **k: True

ns = {"__name__": "__main__"}

def _shoot(self=None, n=0):
    root = tk._default_root
    root.update()
    if job["demo"]:
        exec(compile(job["demo"], "<demo>", "exec"), ns)
    for _ in range(4):
        root.update()
        time.sleep(0.05)
    x, y = root.winfo_rootx(), root.winfo_rooty()
    w, h = root.winfo_width(), root.winfo_height()
    subprocess.run(["import", "-window", "root", "-crop", f"{w}x{h}+{x}+{y}", job["png"]], check=True)
    res = {"out": out.getvalue().rstrip("\n"), "title": root.title(), "w": w, "h": h}
    json.dump(res, open(job["res"], "w", encoding="utf-8"), ensure_ascii=False)
    sys.stdout.flush()
    os._exit(0)

tk.Misc.mainloop = _shoot
try:
    with contextlib.redirect_stdout(out):
        exec(compile(job["code"], "<cell>", "exec"), ns)
    print("mainloop()이 없습니다", file=sys.stderr)
except Exception:
    traceback.print_exc()
os._exit(1)
'''


def items():
    for s in content_adv.S:
        for c in s["concepts"]:
            if c.get("code") and is_gui(c["code"]):
                yield s["no"], c["title"], c["code"], c.get("demo", "")
        for e in s["examples"]:
            if is_gui(e["code"]):
                yield s["no"], e["title"], e["code"], e.get("demo", "")
        for i, p in enumerate(s["problems"], 1):
            if is_gui(p["sol"]):
                yield s["no"], f"문제 {i}", p["sol"], p.get("demo", "")


def frame(raw_png, title, dst):
    """창 그림을 2배로 키우고 윈도우 모양 제목 줄과 테두리를 그린다."""
    im = Image.open(raw_png).convert("RGB")
    im = im.resize((im.width * SCALE, im.height * SCALE), Image.LANCZOS)
    bar = 30 * SCALE
    W, H = im.width + 2 * SCALE, im.height + bar + SCALE
    out = Image.new("RGB", (W, H), "#8E8E93")
    d = ImageDraw.Draw(out)
    d.rectangle([SCALE, SCALE, W - SCALE - 1, bar], fill="#E9E9EE")
    f = ImageFont.truetype(FONT, 13 * SCALE)
    d.text((10 * SCALE, bar // 2 + SCALE // 2), title, font=f, fill="#1C1C1E", anchor="lm")
    # 오른쪽 위 단추: ─ □ ✕
    cy = bar // 2 + SCALE // 2
    for k, sym in enumerate(["min", "max", "close"]):
        cx = W - (16 + 30 * (2 - k)) * SCALE
        s = 5 * SCALE
        if sym == "min":
            d.line([cx - s, cy, cx + s, cy], fill="#3A3A3C", width=SCALE)
        elif sym == "max":
            d.rectangle([cx - s, cy - s, cx + s, cy + s], outline="#3A3A3C", width=SCALE)
        else:
            d.line([cx - s, cy - s, cx + s, cy + s], fill="#3A3A3C", width=SCALE)
            d.line([cx - s, cy + s, cx + s, cy - s], fill="#3A3A3C", width=SCALE)
    out.paste(im, (SCALE, bar))
    out.save(dst, optimize=True)
    return out.size


def main():
    force = "--force" in sys.argv
    os.makedirs(GUI_DIR, exist_ok=True)
    idx_path = os.path.join(GUI_DIR, "index.json")
    index = json.load(open(idx_path, encoding="utf-8")) if os.path.exists(idx_path) and not force else {}
    keep, bad = set(), 0
    for no, label, code, demo in items():
        key = gui_key(code)
        keep.add(key)
        png = os.path.join(GUI_DIR, key + ".png")
        if key in index and os.path.exists(png) and not index[key].get("error"):
            continue
        with tempfile.TemporaryDirectory() as tmp:
            job = dict(code=code, demo=demo, cwd=tmp, png=os.path.join(tmp, "raw.png"),
                       res=os.path.join(tmp, "res.json"))
            jp = os.path.join(tmp, "job.json")
            json.dump(job, open(jp, "w", encoding="utf-8"), ensure_ascii=False)
            cp = subprocess.run([sys.executable, "-c", CHILD, jp], capture_output=True, text=True, timeout=60)
            if cp.returncode != 0 or not os.path.exists(job["res"]):
                bad += 1
                index[key] = {"error": (cp.stderr or cp.stdout)[-800:], "where": f"{no}차시 {label}"}
                print(f"!! {no}차시 {label}\n{cp.stderr[-800:]}")
                continue
            res = json.load(open(job["res"], encoding="utf-8"))
            w, h = frame(job["png"], res["title"], png)
            index[key] = {"out": res["out"], "w": w, "h": h, "where": f"{no}차시 {label}"}
            print(f"ok {no}차시 {label}: {w}x{h}")
    for k in list(index):
        if k not in keep:
            index.pop(k)
            p = os.path.join(GUI_DIR, k + ".png")
            if os.path.exists(p):
                os.remove(p)
    json.dump(index, open(idx_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1, sort_keys=True)
    print("shots:", len(keep), "errors:", bad)


if __name__ == "__main__":
    main()
