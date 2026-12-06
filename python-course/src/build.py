# -*- coding: utf-8 -*-
"""Build slides (Slides artifact files), Colab notebooks and teacher guides from content_*.py.

usage: python3 build.py [out_dir]   (기본값: python-course/ — slides/, notebooks/, guide_*.md 생성)
"""
import html
import io
import json
import keyword
import os
import re
import sys
import tokenize
import unicodedata

import content_adv
import content_basic
from runner import run, is_gui, gui_info
from explain import explain

from lines_basic import L as LINE_READ

ROWS_PER_SLIDE = 10
READ_ROWS = 7        # 한 줄씩 읽기: 슬라이드당 최대 행 수
READ_LINES = 9       # 한 줄씩 읽기: 슬라이드당 최대 코드 줄 수


def explain_rows(code, inputs, seen):
    terms, vars_ = explain(code, inputs, seen)
    return terms + vars_


def line_groups(sid, code):
    """[(코드 줄 목록, 쉬운 말 풀이)] — 기초과정에만 있다."""
    reads = LINE_READ.get(sid)
    if not reads:
        return []
    lines = [l for l in code.split("\n") if l.strip()]
    assert len(lines) == len(reads), (sid, len(lines), len(reads))
    groups = []
    for line, r in zip(lines, reads):
        if r == "" and groups:
            groups[-1][0].append(line)
        else:
            groups.append(([line], r))
    return groups


def _read_pages(groups):
    pages, cur, n = [], [], 0
    for g in groups:
        if cur and (len(cur) >= READ_ROWS or n + len(g[-1]) > READ_LINES):
            pages.append(cur)
            cur, n = [], 0
        cur.append(g)
        n += len(g[-1])
    if cur:
        pages.append(cur)
    return pages


def read_slides(add, sec, sid_base, no, label, title, code, foot):
    groups = line_groups(sid_base, code)
    if not groups:
        return
    # 들여쓰기 유지: 전체를 한 번에 색칠한 뒤 줄 단위로 나눈다
    nonblank = [l for l in code.split("\n") if l.strip()]
    hl = highlight("\n".join(nonblank)).split("<br>")
    k = 0
    hgroups = []
    for lines, r in groups:
        hgroups.append(("<br>".join(hl[k:k + len(lines)]), r, lines))
        k += len(lines)
    pages = _read_pages(hgroups)
    for pi, page in enumerate(pages, 1):
        sid = f"{sid_base}-r{pi}"
        more = f" ({pi}/{len(pages)})" if len(pages) > 1 else ""
        mx = max(len(x) for _, _, ls in page for x in ls)
        fs = 27 if mx <= 40 else 25 if mx <= 50 else 23
        trs = "".join(f'<tr><td class="rc"><p class="code" style="font-size:{fs}px">{h}</p></td><td class="rt">{E(r)}</td></tr>'
                      for h, r, _ in page)
        notes = "한 줄씩 읽기\n" + "\n".join(f"- {' / '.join(x.strip() for x in ls)}  →  {r}" for _, r, ls in page)
        add(sid, sec(sid, "",
            f'<p class="eyebrow">{no:02d}차시 · {label} 한 줄씩 읽기{more}</p><h2>{E(title)}</h2>'
            f'<table class="rd">{trs}</table>', foot, notes))


def explain_slides(add, sec, tag, sid_base, no, label, title, code, inputs, seen, foot, words=True):
    read_slides(add, sec, sid_base, no, label, title, code, foot)
    rows = explain_rows(code, inputs, seen)
    if not rows or not words:
        return
    basic = sid_base in LINE_READ
    name = "새로 나온 말" if basic else "코드 풀이"
    per = 8 if basic else ROWS_PER_SLIDE
    if basic:
        pages = [rows[i:i + per] for i in range(0, len(rows), per)]
    else:  # 심화: 설명 길이로 쪽 나누기 (줄 수 어림)
        pages, cur, used = [], [], 0
        for r in rows:
            h = 18 + 34 * max(-(-w(r[2]) // 76), -(-w(r[0]) // 22), 1)
            if cur and (used + h > 620 or len(cur) >= per):
                pages.append(cur)
                cur, used = [], 0
            cur.append(r)
            used += h
        if cur:
            pages.append(cur)
    for pi, page in enumerate(pages, 1):
        sid = f"{sid_base}-x{pi}"
        more = f" ({pi}/{len(pages)})" if len(pages) > 1 else ""
        trs = "".join(
            f'<tr><td style="color:var(--accent)">{E(a)}</td><td>{E(b)}</td><td>{E(c)}</td></tr>'
            for a, b, c in page)
        notes = name + "\n" + "\n".join(f"- {a} ({b}): {c}" for a, b, c in page)
        add(sid, sec(sid, "",
            f'<p class="eyebrow">{no:02d}차시 · {label} {name}{more}</p><h2>{E(title)}</h2>'
            f'<table class="xp"><tr class="hd"><th style="width:19%;text-align:left">항목</th>'
            f'<th style="width:17%;text-align:left">종류</th><th style="width:64%;text-align:left">쉬운 설명</th></tr>{trs}</table>',
            foot, notes))


import ast as _ast
import math as _math
import grammar_basic as _gb
import grammar_adv as _ga
from fractions import Fraction as _Fraction
from datetime import date as _date, timedelta as _timedelta
TERMS = {**{("b", k): v for k, v in _gb.TERMS.items()}, **{("a", k): v for k, v in content_adv.TERMS.items()}}
GRAM = {**_gb.GRAM, **content_adv.GRAM}

TERM_ROWS = 5
GRAM_ROWS = 5


def ex_text(ex):
    """예시 칸: '!'로 시작하면 그대로, 아니면 실행해 ‘식 → 결과’."""
    if ex.startswith("!"):
        return ex[1:]
    try:
        r = eval(ex, {"math": _math, "Fraction": _Fraction, "date": _date, "timedelta": _timedelta})
        node = _ast.parse(ex, mode="eval").body
        if isinstance(r, tuple) and isinstance(node, _ast.Tuple) and not ex.lstrip().startswith("("):
            shown = ", ".join(repr(x) for x in r)
        else:
            shown = repr(r)
    except Exception as e:  # noqa: BLE001
        shown = type(e).__name__
    return f"{ex} → {shown}"


def term_slides(add, sec, tag, no, title, foot):
    rows = TERMS.get((tag[0], no))
    if not rows:
        return
    pages = [rows[i:i + TERM_ROWS] for i in range(0, len(rows), TERM_ROWS)]
    for pi, page in enumerate(pages, 1):
        sid = f"{tag}-t{pi}"
        more = f" ({pi}/{len(pages)})" if len(pages) > 1 else ""
        trs = "".join(f'<tr><td class="tn">{E(a)}</td><td>{E(b)}</td><td class="tx">{E(ex_text(c))}</td></tr>'
                      for a, b, c in page)
        notes = "용어 정리\n" + "\n".join(f"- {a}: {b} (예: {ex_text(c)})" for a, b, c in page)
        add(sid, sec(sid, "alt",
            f'<p class="eyebrow">{no:02d}차시 · 용어 정리{more}</p><h2>{E(title)}에서 쓰는 말</h2>'
            f'<table class="tg"><tr class="hd"><th style="width:20%">용어</th><th style="width:48%">뜻</th>'
            f'<th style="width:32%">예</th></tr>{trs}</table>', foot, notes))


def gram_slides(add, sec, sid_base, no, label, title, foot):
    g = GRAM.get(sid_base)
    if not g:
        return
    rows = g["rows"]
    pages = [rows[i:i + GRAM_ROWS] for i in range(0, len(rows), GRAM_ROWS)]
    for pi, page in enumerate(pages, 1):
        sid = f"{sid_base}-g{pi}"
        more = f" ({pi}/{len(pages)})" if len(pages) > 1 else ""
        trs = "".join(f'<tr><td class="tf">{E(a)}</td><td>{E(b)}</td><td class="tx">{E(ex_text(c))}</td></tr>'
                      for a, b, c in page)
        warn = ""
        if pi == len(pages) and g.get("warn"):
            warn = ('<div class="warn"><p class="wt">자주 하는 실수</p>' +
                    "".join(f"<p>· {E(w)}</p>" for w in g["warn"]) + "</div>")
        notes = "문법 자세히\n" + "\n".join(f"- {a}: {b} (예: {ex_text(c)})" for a, b, c in page)
        if warn:
            notes += "\n\n자주 하는 실수:\n" + "\n".join(f"- {w}" for w in g["warn"])
        add(sid, sec(sid, "",
            f'<p class="eyebrow">{no:02d}차시 · {label} 문법 자세히{more}</p><h2>{E(title)}</h2>'
            f'<table class="tg"><tr class="hd"><th style="width:27%">형식</th><th style="width:43%">뜻과 규칙</th>'
            f'<th style="width:30%">예 → 결과</th></tr>{trs}</table>{warn}', foot, notes))


def md_terms(pre, no):
    rows = TERMS.get((pre, no))
    if not rows:
        return ""
    esc = lambda t: t.replace("|", "\\|")
    return ("**용어 정리**\n\n| 용어 | 뜻 | 예 |\n|---|---|---|\n" +
            "\n".join(f"| **{esc(a)}** | {esc(b)} | `{esc(ex_text(c))}` |" for a, b, c in rows))


def md_gram(sid):
    g = GRAM.get(sid)
    if not g:
        return ""
    esc = lambda t: t.replace("|", "\\|")
    out = ("**문법 자세히**\n\n| 형식 | 뜻과 규칙 | 예 → 결과 |\n|---|---|---|\n" +
           "\n".join(f"| `{esc(a)}` | {esc(b)} | `{esc(ex_text(c))}` |" for a, b, c in g["rows"]))
    if g.get("warn"):
        out += "\n\n> **자주 하는 실수**\n" + "\n".join(f"> - {esc(w)}" for w in g["warn"])
    return out


def md_explain(code, inputs, seen, sid=None):
    out = []
    groups = line_groups(sid, code) if sid else []
    esc = lambda t: t.replace("|", "\\|")
    if groups:
        out.append("**한 줄씩 읽기**\n\n| 코드 | 무슨 뜻일까? |\n|---|---|\n" + "\n".join(
            f"| {'<br>'.join('`' + esc(l) + '`' for l in ls)} | {esc(r)} |" for ls, r in groups))
    rows = explain_rows(code, inputs, seen)
    if rows:
        title = "새로 나온 말" if groups or (sid and sid in LINE_READ) else "코드 풀이"
        out.append(f"**{title}**\n\n| 항목 | 종류 | 쉬운 설명 |\n|---|---|---|\n" +
                   "\n".join(f"| `{esc(a)}` | {esc(b)} | {esc(c)} |" for a, b, c in rows))
    return "\n\n".join(out)

NOW = "2026-12-06T10:09:28Z"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1] if len(sys.argv) > 1 else ROOT

THEMES = {
    "basic": dict(accent="#B5531A", accent_soft="#F3E3D3", label="기초"),
    "adv": dict(accent="#1F6A72", accent_soft="#D7E9E8", label="심화"),
}
BUILTINS = {"print", "len", "range", "input", "int", "float", "str", "list", "dict", "set", "tuple",
            "sum", "max", "min", "abs", "round", "sorted", "type", "bool", "divmod", "enumerate",
            "zip", "map", "filter", "any", "all", "ord", "chr", "bin", "hex", "pow", "repr", "id",
            "isinstance", "reversed", "help"}


def w(s):
    return sum(2 if unicodedata.east_asian_width(c) in "WF" else 1 for c in s)


def esc_line(s):
    """Escape text and keep indentation / runs of spaces (single spaces stay breakable)."""
    s = html.escape(s, quote=False)
    s = re.sub(r"^ +", lambda m: "&#160;" * len(m.group()), s)
    s = re.sub(r" {2,}", lambda m: "&#160;" * len(m.group()), s)
    return s


# ------------------------------------------------------------------ highlighting
def highlight(code):
    lines = code.split("\n")
    colors = [[None] * len(l) for l in lines]
    try:
        toks = list(tokenize.generate_tokens(io.StringIO(code + "\n").readline))
    except (tokenize.TokenError, IndentationError, SyntaxError):
        toks = []
    for t in toks:
        cls = None
        if t.type == tokenize.COMMENT:
            cls = "cm"
        elif t.type == tokenize.STRING:
            cls = "st"
        elif t.type == tokenize.NUMBER:
            cls = "nu"
        elif t.type == tokenize.NAME and keyword.iskeyword(t.string):
            cls = "kw"
        elif t.type == tokenize.NAME and t.string in BUILTINS:
            cls = "bi"
        if not cls:
            continue
        (sr, sc), (er, ec) = t.start, t.end
        for r in range(sr, er + 1):
            if r - 1 >= len(lines):
                break
            a = sc if r == sr else 0
            b = ec if r == er else len(lines[r - 1])
            for i in range(a, min(b, len(lines[r - 1]))):
                colors[r - 1][i] = cls
    # f-strings in py3.12 tokenize into parts; colour FSTRING_MIDDLE/END too
    for t in toks:
        if tokenize.tok_name.get(t.type, "").startswith("FSTRING"):
            (sr, sc), (er, ec) = t.start, t.end
            if sr == er and sr - 1 < len(lines):
                for i in range(sc, min(ec, len(lines[sr - 1]))):
                    colors[sr - 1][i] = "st"
    out = []
    for line, cl in zip(lines, colors):
        parts, cur, buf = [], None, ""
        for ch, c in zip(line, cl):
            if c != cur:
                if buf:
                    parts.append((cur, buf))
                cur, buf = c, ""
            buf += ch
        if buf:
            parts.append((cur, buf))
        html_line = ""
        lead = True
        for c, txt in parts:
            if lead:
                m = re.match(r"^ +", txt)
                if m:
                    html_line += "&#160;" * len(m.group())
                    txt = txt[len(m.group()):]
                if txt:
                    lead = False
            t = html.escape(txt, quote=False)
            t = re.sub(r" {2,}", lambda m: "&#160;" * len(m.group()), t)
            html_line += f'<span class="{c}">{t}</span>' if c else t
        out.append(html_line or "&#160;")
    return "<br>".join(out)


def out_html(text, max_lines=14):
    lines = text.split("\n") if text else ["(출력 없음)"]
    if len(lines) > max_lines:
        lines = lines[:max_lines - 1] + ["… (이하 생략)"]
    return "<br>".join(esc_line(l) or "&#160;" for l in lines)


def code_block(code, output, inputs=None, wide=False):
    """Return html for code + output, choosing side-by-side or stacked layout."""
    cl = code.split("\n")
    ol = (output or "").split("\n")
    cw = max(w(l) for l in cl)
    ow = max(w(l) for l in ol) if output else 0
    n = max(len(cl), min(len(ol), 14))
    csize = 32 if n <= 6 else 28 if n <= 10 else 26 if n <= 12 else 24
    if cw > 58 or ow > 44:
        csize = min(csize, 28)
    stacked = cw > 58 or ow > 44
    if stacked and (len(cl) + min(len(ol), 14)) > 15:
        stacked = False
    if stacked and len(cl) + min(len(ol), 14) > 11:
        csize = min(csize, 24)
    inp = ""
    if inputs:
        inp = f'<p class="inp">입력 예시: {html.escape(" / ".join(inputs))}</p>'
    lay = "stack" if stacked else "side"
    return (f'<div class="run {lay}">'
            f'<div class="codebox"><p class="lbl">코드</p><p class="code s{csize}">{highlight(code)}</p></div>'
            f'<div class="outbox"><p class="lbl">실행 결과</p><p class="out s{csize}">{out_html(output)}</p>{inp}</div>'
            f"</div>")



# ------------------------------------------------------------------ 창(tkinter) 예제
GUI_NOTE = "창을 띄우는 코드: 코랩에서는 실행되지 않는다. 내 컴퓨터의 IDLE·VS Code에서 실행한다."
_BLOBS = None


def gui_src(info):
    """슬라이드에 쓸 그림 주소: 업로드한 주소(images/gui/blobs.json)가 있으면 그것을 쓴다."""
    global _BLOBS
    if _BLOBS is None:
        p = os.path.join(ROOT, "images", "gui", "blobs.json")
        _BLOBS = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}
    return _BLOBS.get(info["key"], f"../../images/gui/{info['key']}.png")


def gui_img(info, max_w, max_h, grow=1.0):
    k = min(grow, max_w / info["w"], max_h / info["h"])
    w_, h_ = round(info["w"] * k), round(info["h"] * k)
    return (f'<img src="{gui_src(info)}" alt="실행 화면: {E(info.get("where", ""))}" '
            f'style="width:{w_}px;height:{h_}px;object-fit:contain">')


def gui_fits(code):
    cl = code.split("\n")
    return len(cl) <= 16 and max(w(l) for l in cl) <= 58


def split_code(code, per=16):
    """코드를 per줄 이하 쪽으로 나눈다. 가능하면 빈 줄에서 끊는다."""
    lines, pages = code.split("\n"), []
    while len(lines) > per:
        cut = max((i for i in range(per // 2, per + 1) if i < len(lines) and lines[i].strip() == ""), default=per)
        pages.append(lines[:cut])
        lines = lines[cut:]
        while lines and not lines[0].strip():
            lines = lines[1:]
    pages.append(lines)
    return ["\n".join(p) for p in pages]


def gui_slides(add, sid, no, label, title, desc, code, foot, cls="", q=None):
    """창 예제: 짧으면 코드와 실행 화면을 한 장에, 길면 코드 쪽들 + 실행 화면 한 장."""
    info = gui_info(code)
    out = info.get("out", "") if info else ""
    head_desc = (f'<p class="desc" style="color:var(--ink);font-weight:600">{E(q)}</p>' if q
                 else f'<p class="desc">{E(desc)}</p>' if desc else "")
    h2 = f"<h2>{E(title)}</h2>" if title else ""
    notes = (desc or q or "") + "\n\n" + GUI_NOTE + (f"\n\n출력:\n{out}" if out else "")
    if info and gui_fits(code):
        cl = code.split("\n")
        csize = 28 if len(cl) <= 10 else 26 if len(cl) <= 12 else 24
        extra = f'<p class="out s24">{out_html(out, 4)}</p>' if out else ""
        add(sid, sec(sid, cls,
            f'<p class="eyebrow">{no:02d}차시 · {label}</p>{h2}{head_desc}'
            f'<div class="run side gui"><div class="codebox"><p class="lbl">코드</p><p class="code s{csize}">{highlight(code)}</p></div>'
            f'<div class="outbox shot"><p class="lbl">실행 화면</p>{gui_img(info, 636, 560 - 40 * bool(out), 1.25)}{extra}</div></div>',
            foot, notes))
        return
    pages = split_code(code)
    for k, page in enumerate(pages):
        psid = sid if k == 0 else f"{sid}-k{k + 1}"
        more = f" · 코드 {k + 1}/{len(pages)}" if len(pages) > 1 else " · 코드"
        pl = page.split("\n")
        csize = 26 if len(pl) <= 12 and max(w(l) for l in pl) <= 90 else 24
        add(psid, sec(psid, cls,
            f'<p class="eyebrow">{no:02d}차시 · {label}{more}</p>{h2}{head_desc if k == 0 else ""}'
            f'<div class="codebox"><p class="code s{csize}">{highlight(page)}</p></div>',
            foot, notes))
    vsid = f"{sid}-v"
    side = (f'<div class="wcard"><h3>실행 방법</h3><p class="txt">{E(GUI_NOTE)}</p></div>')
    if out:
        side += f'<div class="outbox"><p class="lbl">출력</p><p class="out">{out_html(out, 6)}</p></div>'
    img = gui_img(info, 1040, 640, 1.7) if info else '<p class="desc">(화면 없음)</p>'
    add(vsid, sec(vsid, "alt",
        f'<p class="eyebrow">{no:02d}차시 · {label} · 실행 화면</p>{h2 or head_desc}'
        f'<div class="shotrow"><div class="shotimg">{img}</div><div class="shotside">{side}</div></div>',
        foot, notes))


# ------------------------------------------------------------------ deck css
GUI_CSS = """
/* 창(tkinter) 실행 화면 */
.run.gui .codebox { flex:1.25; }
.run.gui .outbox { flex:1; align-items:center; }
.run.gui .outbox .lbl { align-self:flex-start; }
.shotrow { display:flex; gap:40px; align-items:flex-start; margin-top:8px; }
.shotimg { flex:1.6; display:flex; justify-content:center; }
.shotside { flex:1; display:flex; flex-direction:column; gap:20px; }
"""


def deck_css(t):
    return f"""
:root {{ --ink:#172A3A; --paper:#F7F5EF; --paper2:#EDE9DF; --accent:{t['accent']}; --soft:{t['accent_soft']};
  --body:#45515E; --code:#1B2733; --codeink:#E6EDF3; }}
section {{ padding:104px 128px 150px; background:var(--paper); color:var(--ink);
  font-family:'IBM Plex Sans KR', Arial, sans-serif; display:flex; flex-direction:column; gap:20px; }}
section.dark {{ background:var(--ink); color:#F4F1E8; justify-content:center; }}
section.alt {{ background:var(--paper2); }}
.eyebrow {{ font-size:24px; font-weight:600; color:var(--accent); letter-spacing:2px; }}
section.dark .eyebrow {{ color:#F2B880; }}
h1 {{ font-size:88px; font-weight:700; line-height:1.12; margin:0; }}
h2 {{ font-size:54px; font-weight:700; line-height:1.15; margin:0; }}
h3 {{ font-size:34px; font-weight:600; margin:0; line-height:1.3; }}
p {{ margin:0; }}
.lead {{ font-size:32px; color:var(--body); line-height:1.45; }}
section.dark .lead {{ color:#C9D3DB; }}
.desc {{ font-size:30px; color:var(--body); }}
.foot {{ position:absolute; left:128px; bottom:56px; width:1664px; font-size:24px; color:#7A8590; }}
section.dark .foot {{ color:#9DB0BF; }}
/* code */
.run {{ display:flex; gap:28px; margin-top:8px; }}
.run.side {{ flex-direction:row; align-items:stretch; }}
.run.side .codebox {{ flex:1.35; }}
.run.side .outbox {{ flex:1; }}
.run.stack {{ flex-direction:column; gap:16px; }}
.codebox {{ background:var(--code); border-radius:16px; padding:24px 30px; display:flex; flex-direction:column; gap:10px; }}
.outbox {{ background:#FBFAF6; border:2px solid #CFC8B8; border-radius:16px; padding:24px 30px; display:flex; flex-direction:column; gap:10px; }}
.lbl {{ font-size:24px; font-weight:600; color:#8FA3B5; letter-spacing:1px; }}
.outbox .lbl {{ color:#7A6E58; }}
.code {{ font-family:'IBM Plex Mono','IBM Plex Sans KR',monospace; color:var(--codeink); line-height:1.42; }}
.code.s26 {{ font-size:26px; }}
.code.s24 {{ font-size:24px; }}
.code.s28 {{ font-size:28px; }}
.code.s32 {{ font-size:32px; }}
.out.s32 {{ font-size:30px; }} .out.s28 {{ font-size:26px; }}
.out {{ font-family:'IBM Plex Mono','IBM Plex Sans KR',monospace; font-size:24px; line-height:1.42; color:var(--ink); }}
.inp {{ font-size:24px; color:var(--accent); }}
.kw {{ color:#7DCFFF; }} .st {{ color:#F2C57C; }} .cm {{ color:#8A9BAD; }} .nu {{ color:#C3A6FF; }} .bi {{ color:#9CE5A8; }}
/* concept */
.cols {{ display:flex; gap:48px; align-items:flex-start; }}
.cols .pts {{ flex:1; }}
.cols .side {{ flex:1.15; display:flex; flex-direction:column; gap:16px; }}
ul.pts {{ font-size:30px; line-height:1.45; color:var(--ink); margin:0; padding-left:36px; display:flex; flex-direction:column; gap:14px; }}
.grid4 {{ display:grid; grid-template-columns:1fr 1fr; gap:24px; margin-top:12px; }}
.card {{ background:#FFFFFF; border-left:8px solid var(--accent); border-radius:12px; padding:28px 32px; }}
.card .txt {{ font-size:30px; line-height:1.45; }}
.mini .codebox, .mini .outbox {{ padding:18px 24px; }}
/* divider */
.divrow {{ display:flex; gap:72px; align-items:flex-start; }}
.bignum {{ font-size:220px; font-weight:700; color:var(--accent); line-height:1; }}
section.dark .bignum {{ color:#F2B880; }}
.divmain {{ flex:1; display:flex; flex-direction:column; gap:22px; }}
.book {{ font-size:26px; color:#C9D3DB; }}
ol.goals {{ font-size:30px; line-height:1.45; margin:0; padding-left:40px; color:#F4F1E8; display:flex; flex-direction:column; gap:8px; }}
.chips {{ display:flex; flex-wrap:wrap; gap:12px; margin-top:8px; }}
.chip {{ font-size:24px; background:#24394C; color:#E8EEF2; padding:8px 18px; border-radius:999px; }}
/* problems */
.probs {{ display:flex; flex-direction:column; gap:28px; margin-top:8px; }}
.prob {{ display:flex; gap:28px; align-items:flex-start; background:#FFFFFF; border-radius:14px; padding:30px 32px; }}
.pnum {{ font-size:32px; font-weight:700; color:#FBFBF8; background:var(--accent); border-radius:999px; padding:4px 18px; }}
.ptxt {{ font-size:33px; line-height:1.45; flex:1; }}
.pin {{ font-size:24px; color:var(--accent); }}
/* wrap */
.wrapgrid {{ display:grid; grid-template-columns:1fr 1fr; gap:32px; margin-top:12px; }}
.wcard {{ background:#FFFFFF; border-radius:16px; padding:32px 36px; display:flex; flex-direction:column; gap:14px; }}
.wcard h3 {{ color:var(--accent); }}
.wcard .txt {{ font-size:30px; line-height:1.5; }}
.next {{ font-size:28px; color:var(--body); margin-top:8px; }}
/* tables */
table.xp {{ font-size:27px; width:100%; color:var(--ink); }}
.xp td, .xp th {{ padding:9px 14px; }}
.xp tr.hd {{ background:var(--soft); }}
table.tg {{ width:100%; font-size:25px; color:var(--ink); border-collapse:collapse; }}
.tg th {{ text-align:left; padding:10px 14px; font-size:24px; }}
.tg td {{ padding:10px 14px; vertical-align:top; line-height:1.38; border-bottom:1px solid #DDD6C8; }}
.tg tr.hd {{ background:var(--soft); }}
.tg td.tn {{ font-weight:700; color:var(--accent); }}
.tg td.tf {{ font-family:'IBM Plex Mono','IBM Plex Sans KR',monospace; font-size:23px; color:var(--accent); }}
.tg td.tx {{ font-family:'IBM Plex Mono','IBM Plex Sans KR',monospace; font-size:21px; color:#3B4B5A; }}
.warn {{ background:#FFF4E5; border-left:8px solid #D9822B; border-radius:10px; padding:14px 22px; font-size:24px; line-height:1.4; color:var(--ink); display:flex; flex-direction:column; gap:4px; }}
.warn .wt {{ font-weight:700; color:#B5531A; }}
table.rd {{ width:100%; border-collapse:separate; border-spacing:0 10px; margin-top:-6px; }}
.rd td {{ vertical-align:middle; }}
.rd td.rc {{ width:52%; background:var(--code); border-radius:12px 0 0 12px; padding:12px 22px; }}
.rd td.rc .code {{ font-size:27px; line-height:1.38; }}
.rd td.rt {{ background:#FFFFFF; border-radius:0 12px 12px 0; padding:12px 26px; font-size:29px; line-height:1.4; color:var(--ink); border-left:6px solid var(--accent); }}
table.syl {{ font-size:30px; width:100%; color:var(--ink); }}
.cover-sub {{ font-size:36px; color:#C9D3DB; }}
.cover-meta {{ font-size:26px; color:#9DB0BF; }}
.steps {{ display:flex; gap:24px; margin-top:24px; }}
.step {{ flex:1; background:#FFFFFF; border-radius:16px; padding:32px; display:flex; flex-direction:column; gap:12px; border-top:8px solid var(--accent); }}
.step .n {{ font-size:56px; font-weight:700; color:var(--accent); }}
.step .txt {{ font-size:28px; line-height:1.45; }}
"""


# ------------------------------------------------------------------ slides
def sec(sid, cls, inner, foot, notes=""):
    n = f"<aside>{html.escape(notes[:3900])}</aside>" if notes else ""
    f = f'<p class="foot">{html.escape(foot)}</p>' if foot else ""
    return f'<section id="{sid}" class="{cls}" data-transition="fade">\n{inner}\n{f}\n{n}\n</section>\n'


def E(s):
    return html.escape(s, quote=False)


def build_deck(mod, outdir, part):
    C, S = mod.COURSE, mod.S
    rng = "1–8" if part == 1 else "9–16"
    S_part = [s for s in S if (s["no"] <= 8) == (part == 1)]
    t = THEMES[C["id"]]
    pre = C["id"][0]  # b / a
    slides, order, sections = {}, [], {}
    total_h = C["hours"]

    def add(sid, html_):
        slides[sid] = html_
        order.append(sid)

    # cover
    add("cover", sec("cover", "dark",
        f'<p class="eyebrow">파이썬 {t["label"]}과정 · {E(C.get("source", "『기초 정수론과 파이썬』 1부"))}</p>'
        f'<h1>{E(C["title"])}</h1>'
        f'<p class="cover-sub" style="font-weight:700">{rng}차시</p>'
        f'<p class="cover-sub">{E(C["subtitle"])}</p>'
        f'<p class="cover-meta">교재: 『기초 정수론과 파이썬』(최근배·최은선·박남제, 홍릉) 제1부 파이썬 코딩 기초 · 실습 환경: {E(C.get("env", "구글 코랩"))}</p>',
        "", f"{C['title']} 과정 소개. 대상: {C['audience']}"))
    # overview tables
    for part in range(2):
        rows = "".join(
            f"<tr><td>{s['no']:02d}</td><td>{E(s['title'])}</td><td>{E(s['book'])}</td></tr>"
            for s in S[part * 8:(part + 1) * 8])
        add(f"overview{part + 1}", sec(f"overview{part + 1}", "alt",
            f'<p class="eyebrow">과정 한눈에 보기 ({part + 1}/2)</p>'
            f'<h2>{"1–8" if part == 0 else "9–16"}차시 구성</h2>'
            f'<table class="syl"><tr><th style="width:9%;text-align:left">차시</th><th style="width:41%;text-align:left">주제</th><th style="width:50%;text-align:left">교재 범위</th></tr>{rows}</table>',
            f"{t['label']}과정 · 과정 개요"))
    # method slide
    tp = " · ".join(f"{a} {b}분" for a, b in C["time_plan"])
    add("method", sec("method", "",
        '<p class="eyebrow">수업 방법</p><h2>예제 → 실행 → 문제 → 답 확인</h2>'
        '<div class="steps">'
        '<div class="step"><p class="n">1</p><h3>예제 읽기</h3><p class="txt">코드를 보고 실행 결과를 먼저 예측한다. 한 줄씩 읽기로 뜻을 확인한다</p></div>'
        '<div class="step"><p class="n">2</p><h3>코랩 실행</h3><p class="txt">구글 코랩 새 노트에 직접 입력해 실행하고 에러 메시지를 읽는다</p></div>'
        '<div class="step"><p class="n">3</p><h3>문제 풀기</h3><p class="txt">배운 내용으로 문제를 직접 코드로 작성해 실행한다</p></div>'
        '<div class="step"><p class="n">4</p><h3>답 확인</h3><p class="txt">답 슬라이드의 코드·결과와 비교하고, 다른 방법으로도 풀어 본다</p></div>'
        '</div>'
        f'<p class="next">매 차시 {total_h}시간 운영: {E(tp)}</p>',
        f"{t['label']}과정 · 수업 방법", "매 차시 예제 → 실행 → 문제 → 답 확인 순서로 진행한다."))
    sections["s0"] = {"description": f"{C['title']} 과정 소개와 수업 방법", "start": "cover"}

    for s in S_part:
        no = s["no"]
        tag = f"{pre}{no:02d}"
        foot = f"{t['label']} {no:02d}차시 · {s['title']}"
        # divider
        goals = "".join(f"<li>{E(g)}</li>" for g in s["goals"])
        chips = "".join(f'<p class="chip">{E(a)} {b}분</p>' for a, b in C["time_plan"])
        sid = f"{tag}-intro"
        add(sid, sec(sid, "dark",
            f'<div class="divrow"><p class="bignum">{no:02d}</p><div class="divmain">'
            f'<p class="eyebrow">{no:02d}차시 · {total_h}시간</p><h1 style="font-size:72px">{E(s["title"])}</h1>'
            f'<p class="book">교재: {E(s["book"])}</p>'
            f'<h3 style="color:#F2B880">학습 목표</h3><ol class="goals">{goals}</ol>'
            f'<div class="chips">{chips}</div></div></div>',
            "", f"{no}차시 도입. 지난 차시 과제를 2~3명 발표시키고 학습 목표를 함께 읽는다."))
        sections[f"s{no}"] = {"description": f"{no}차시 {s['title']}", "start": sid}
        seen = set()
        if True:
            term_slides(add, sec, tag, no, s["title"], foot)
        # concepts
        for ci, c in enumerate(s["concepts"], 1):
            sid = f"{tag}-c{ci}"
            head = f'<p class="eyebrow">{no:02d}차시 · 개념 {ci}</p><h2>{E(c["title"])}</h2>'
            gui = bool(c.get("code")) and is_gui(c["code"])
            if c.get("code") and not gui:
                out, _ = run(c["code"], c.get("inputs"), c.get("error", False))
                pts = "".join(f"<li>{E(p)}</li>" for p in c["points"])
                cl = c["code"].split("\n")
                csize = 28 if len(cl) <= 8 else 26 if len(cl) <= 11 else 24
                body = (f'<div class="cols"><ul class="pts">{pts}</ul><div class="side mini">'
                        f'<div class="codebox"><p class="code s{csize}">{highlight(c["code"])}</p></div>'
                        f'<div class="outbox"><p class="out">{out_html(out, 9)}</p></div></div></div>')
                notes = "핵심: " + " / ".join(c["points"]) + "\n\n실행 결과:\n" + out
            else:
                cards = "".join(f'<div class="card"><p class="txt">{E(p)}</p></div>' for p in c["points"])
                body = f'<div class="grid4">{cards}</div>'
                notes = "핵심: " + " / ".join(c["points"])
            add(sid, sec(sid, "", head + body, foot, notes))
            if gui:
                gui_slides(add, f"{sid}-run", no, f"개념 {ci}", c["title"], "", c["code"], foot)
            gram_slides(add, sec, sid, no, f"개념 {ci}", c["title"], foot)
            if c.get("code"):
                explain_slides(add, sec, tag, sid, no, f"개념 {ci}", c["title"], c["code"], c.get("inputs"), seen, foot,
                               words=sid not in GRAM)
        # examples
        for ei, e in enumerate(s["examples"], 1):
            sid = f"{tag}-e{ei}"
            if is_gui(e["code"]):
                gui_slides(add, sid, no, f"예제 {ei}", e["title"], e["desc"], e["code"], foot, "alt" if ei % 2 == 0 else "")
                explain_slides(add, sec, tag, sid, no, f"예제 {ei}", e["title"], e["code"], e.get("inputs"), seen, foot)
                continue
            out, _ = run(e["code"], e.get("inputs"), e.get("error", False))
            body = (f'<p class="eyebrow">{no:02d}차시 · 예제 {ei}</p><h2>{E(e["title"])}</h2>'
                    f'<p class="desc">{E(e["desc"])}</p>' + code_block(e["code"], out, e.get("inputs")))
            notes = (e.get("note") or e["desc"]) + "\n\n먼저 학생들에게 결과를 예측하게 한 뒤 실행한다.\n\n실행 결과:\n" + out
            add(sid, sec(sid, "alt" if ei % 2 == 0 else "", body, foot, notes))
            explain_slides(add, sec, tag, sid, no, f"예제 {ei}", e["title"], e["code"], e.get("inputs"), seen, foot)
        # problems (3 per slide)
        probs = s["problems"]
        chunks = [probs[i:i + 3] for i in range(0, len(probs), 3)]
        for pi, ch in enumerate(chunks, 1):
            sid = f"{tag}-p{pi}"
            items, notes = "", []
            for k, p in enumerate(ch, (pi - 1) * 3 + 1):
                pin = f'<p class="pin">입력 예시: {E(" / ".join(p["inputs"]))}</p>' if p.get("inputs") else ""
                items += (f'<div class="prob"><p class="pnum">{k}</p><div class="ptxt"><p>{E(p["q"])}</p>{pin}</div></div>')
                out, _ = run(p["sol"], p.get("inputs"))
                notes.append(f"[문제 {k} 예시 답안]\n{p['sol']}\n→ 결과: {out}")
            more = f" ({pi}/{len(chunks)})" if len(chunks) > 1 else ""
            add(sid, sec(sid, "",
                f'<p class="eyebrow">{no:02d}차시 · 문제 풀이{more}</p><h2>직접 풀어 보기</h2>'
                f'<div class="probs">{items}</div>', foot, "\n\n".join(notes)))
        # answers: 문제마다 답 슬라이드 (코드 + 실행 결과)
        for k, p in enumerate(probs, 1):
            sid = f"{tag}-a{k}"
            if is_gui(p["sol"]):
                gui_slides(add, sid, no, f"문제 {k} 답", f"문제 {k} 답", "", p["sol"], foot, "alt", q=p["q"])
                continue
            out, _ = run(p["sol"], p.get("inputs"))
            body = (f'<p class="eyebrow">{no:02d}차시 · 문제 {k} 답</p>'
                    f'<p class="desc" style="color:var(--ink);font-weight:600">{E(p["q"])}</p>' + code_block(p["sol"], out, p.get("inputs")))
            add(sid, sec(sid, "alt", body, foot, f"[문제 {k}] {p['q']}\n\n예시 답안:\n{p['sol']}\n\n실행 결과:\n{out}"))
        # wrap
        sid = f"{tag}-wrap"
        goals_li = "".join(f"<li>{E(g)}</li>" for g in s["goals"])
        nxt = next((x for x in S if x["no"] == no + 1), None)
        nxt_txt = f"다음 차시: {nxt['no']:02d}. {nxt['title']}" if nxt else "과정을 마칩니다. 수고했습니다!"
        add(sid, sec(sid, "alt",
            f'<p class="eyebrow">{no:02d}차시 · 정리</p><h2>오늘 배운 내용</h2>'
            f'<div class="wrapgrid"><div class="wcard"><h3>학습 목표 확인</h3><ul class="pts">{goals_li}</ul></div>'
            f'<div class="wcard"><h3>과제</h3><p class="txt">{E(s["hw"])}</p></div></div>'
            f'<p class="next">{E(nxt_txt)}</p>', foot,
            "정리: 학습 목표를 하나씩 읽으며 스스로 할 수 있는지 확인하고, 과제를 안내한다."))

    proj = os.path.join(outdir, "project")
    os.makedirs(os.path.join(proj, "slides"), exist_ok=True)
    for sid, h in slides.items():
        with open(os.path.join(proj, "slides", f"{sid}.html"), "w", encoding="utf-8") as f:
            f.write(h)
    with open(os.path.join(proj, "deck.css"), "w", encoding="utf-8") as f:
        f.write(deck_css(t) + (GUI_CSS if C["id"] == "adv" else ""))
    deck = {
        "v": 5, "createdOnFiles": {"v": 1, "at": NOW}, "lists": "css",
        "format": {"v": 1, "shared": ["project/deck.css"]},
        "title": f"{C['title']} {rng}차시 ({C['hours']}시간)",
        "order": order, "sections": sections, "cover": "cover",
        "faces": {
            "ibm-plex-sans-kr": {"family": "IBM Plex Sans KR",
                                 "href": "https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;600;700&display=swap"},
            "ibm-plex-mono": {"family": "IBM Plex Mono",
                              "href": "https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&display=swap"},
        },
        "designSystems": [],
    }
    with open(os.path.join(proj, "deck.json"), "w", encoding="utf-8") as f:
        json.dump(deck, f, ensure_ascii=False, indent=1)
    return len(order)


# ------------------------------------------------------------------ notebooks
def md(text):
    return {"cell_type": "markdown", "metadata": {}, "source": text}


def codecell(src, outputs=None):
    o = []
    if outputs:
        o = [{"output_type": "stream", "name": "stdout", "text": outputs + "\n"}]
    return {"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": o, "source": src}


def write_nb(path, cells):
    nb = {"nbformat": 4, "nbformat_minor": 5,
          "metadata": {"kernelspec": {"name": "python3", "display_name": "Python 3"},
                       "language_info": {"name": "python"}, "colab": {"provenance": []}},
          "cells": cells}
    with open(path, "w", encoding="utf-8") as f:
        json.dump(nb, f, ensure_ascii=False, indent=1)


def build_notebooks(mod, outdir):
    C, S = mod.COURSE, mod.S
    lab = THEMES[C["id"]]["label"]
    os.makedirs(outdir, exist_ok=True)
    for s in S:
        no = s["no"]
        head = (f"# [{lab} {no:02d}차시] {s['title']}\n\n"
                f"- 교재: {s['book']}\n- 시간: {C['hours']}시간\n\n**학습 목표**\n" +
                "\n".join(f"1. {g}" for g in s["goals"]) +
                "\n\n> 학습법: 예제는 **결과 예측 → 실행 → 확인**, 문제는 **직접 작성 → 실행 → 해설과 비교** 순서로 진행하세요.")
        for kind in ("실습", "해설"):
            sol = kind == "해설"
            cells = [md(head)]
            seen = set()
            if md_terms(C["id"][0], no):
                cells.append(md(md_terms(C["id"][0], no)))
            cells.append(md("## 1. 개념"))
            for ci, c in enumerate(s["concepts"], 1):
                cells.append(md(f"### {c['title']}\n" + "\n".join(f"- {p}" for p in c["points"])))
                g = md_gram(f"{C['id'][0]}{no:02d}-c{ci}")
                if g:
                    cells.append(md(g))
                if c.get("code"):
                    out, _ = run(c["code"], c.get("inputs"), c.get("error", False))
                    if is_gui(c["code"]):
                        cells.append(md(f"> {GUI_NOTE}"))
                        out = None
                    cells.append(codecell(c["code"], out if sol else None))
                    x = md_explain(c["code"], c.get("inputs"), seen, f"{C['id'][0]}{no:02d}-c{ci}")
                    if x:
                        cells.append(md(x))
            cells.append(md("## 2. 예제 (먼저 결과를 예측해 보세요)"))
            for i, e in enumerate(s["examples"], 1):
                note = f"\n\n입력 예시: `{' / '.join(e['inputs'])}`" if e.get("inputs") else ""
                cells.append(md(f"### 예제 {i}. {e['title']}\n{e['desc']}{note}"))
                out, _ = run(e["code"], e.get("inputs"), e.get("error", False))
                if is_gui(e["code"]):
                    cells.append(md(f"> {GUI_NOTE}"))
                    out = None
                cells.append(codecell(e["code"], out if sol else None))
                x = md_explain(e["code"], e.get("inputs"), seen, f"{C['id'][0]}{no:02d}-e{i}")
                if x:
                    cells.append(md(x))
            cells.append(md("## 3. 문제"))
            for i, p in enumerate(s["problems"], 1):
                note = f"\n\n입력 예시: `{' / '.join(p['inputs'])}`" if p.get("inputs") else ""
                cells.append(md(f"### 문제 {i}\n{p['q']}{note}"))
                if sol:
                    out, _ = run(p["sol"], p.get("inputs"))
                    if is_gui(p["sol"]):
                        cells.append(md(f"> {GUI_NOTE}"))
                        out = None
                    cells.append(codecell(p["sol"], out))
                    x = md_explain(p["sol"], p.get("inputs"), seen)
                    if x:
                        cells.append(md(x))
                else:
                    cells.append(codecell("# 여기에 코드를 작성하고 실행해 보세요\n"))
            cells.append(md(f"## 4. 과제\n{s['hw']}"))
            fname = f"{C['id']}{no:02d}_{kind}.ipynb"
            write_nb(os.path.join(outdir, fname), cells)


# ------------------------------------------------------------------ guide
def md_result(code, out):
    if not is_gui(code):
        return ["실행 결과:", "", "```text", out, "```", ""]
    info = gui_info(code)
    r = [f"> {GUI_NOTE}", "", "실행 화면:", "", f"![실행 화면](images/gui/{info['key']}.png)" if info else "(화면 없음)", ""]
    if out:
        r += ["출력:", "", "```text", out, "```", ""]
    return r


def build_guide(mod, path):
    C, S = mod.COURSE, mod.S
    L = [f"# {C['title']} — 강의계획서 · 예제 · 문제 해설", "",
         f"- 과정: {C['subtitle']}", f"- 대상: {C['audience']}",
         "- 교재: 『기초 정수론과 파이썬』(최근배·최은선·박남제, 홍릉) **제1부 파이썬 코딩 기초** (1장 설치, 2장 자료형, 3장 조건문, 4장 반복문, 5장 함수)",
         *C.get("guide_extra", []),
         f"- 실습 환경: {C.get('env', '구글 코랩 (VS Code·아나콘다도 가능)')}", "",
         "## 차시별 시간 운영", "", "| 단계 | 시간 |", "|---|---|"]
    L += [f"| {a} | {b}분 |" for a, b in C["time_plan"]]
    L += ["", "## 과정 개요", "", "| 차시 | 주제 | 교재 범위 | 예제 | 문제 |", "|---|---|---|---|---|"]
    L += [f"| {s['no']:02d} | {s['title']} | {s['book']} | {len(s['examples'])} | {len(s['problems'])} |" for s in S]
    L += ["", "## 평가 (예시)", "", "| 항목 | 비율 |", "|---|---|",
          "| 출석·수업 참여(실습 노트) | 20% |", "| 차시 과제 | 30% |",
          "| 중간 프로젝트 | 20% |", "| 최종 프로젝트(발표·설명서) | 30% |", ""]
    for s in S:
        no = s["no"]
        L += ["---", "", f"## {s['no']:02d}차시. {s['title']}", "", f"교재: {s['book']}", "", "**학습 목표**", ""]
        L += [f"{i}. {g}" for i, g in enumerate(s["goals"], 1)]
        if md_terms(C["id"][0], no):
            L += ["", md_terms(C["id"][0], no)]
        L += ["", "### 개념", ""]
        seen = set()
        for ci, c in enumerate(s["concepts"], 1):
            L += [f"**{c['title']}**", ""] + [f"- {p}" for p in c["points"]] + [""]
            g = md_gram(f"{C['id'][0]}{no:02d}-c{ci}")
            if g:
                L += [g, ""]
            if c.get("code"):
                out, _ = run(c["code"], c.get("inputs"), c.get("error", False))
                L += ["```python", c["code"], "```", ""] + md_result(c["code"], out)
                x = md_explain(c["code"], c.get("inputs"), seen, f"{C['id'][0]}{no:02d}-c{ci}")
                if x:
                    L += [x, ""]
        L += ["### 예제", ""]
        for i, e in enumerate(s["examples"], 1):
            out, _ = run(e["code"], e.get("inputs"), e.get("error", False))
            inp = f" (입력 예시: {' / '.join(e['inputs'])})" if e.get("inputs") else ""
            L += [f"**예제 {i}. {e['title']}** — {e['desc']}{inp}", "", "```python", e["code"], "```", ""] + md_result(e["code"], out)
            x = md_explain(e["code"], e.get("inputs"), seen, f"{C['id'][0]}{no:02d}-e{i}")
            if x:
                L += [x, ""]
        L += ["### 문제와 해설", ""]
        for i, p in enumerate(s["problems"], 1):
            out, _ = run(p["sol"], p.get("inputs"))
            inp = f" (입력 예시: {' / '.join(p['inputs'])})" if p.get("inputs") else ""
            L += [f"**문제 {i}.** {p['q']}{inp}", "", "예시 답안:", "", "```python", p["sol"], "```", ""] + md_result(p["sol"], out)
            x = md_explain(p["sol"], p.get("inputs"), seen)
            if x:
                L += [x, ""]
        L += ["### 과제", "", s["hw"], ""]
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(L))


if __name__ == "__main__":
    for mod in (content_basic, content_adv):
        cid = mod.COURSE["id"]
        n = [build_deck(mod, os.path.join(OUT, "slides", f"{cid}-{k}"), k) for k in (1, 2)]
        build_notebooks(mod, os.path.join(ROOT, "notebooks", cid))
        build_guide(mod, os.path.join(ROOT, f"guide_{cid}.md"))
        print(cid, "slides:", n)
