# -*- coding: utf-8 -*-
"""코드 한 조각을 분석해 ‘코드 풀이’ 표(항목, 종류, 설명)를 만든다.

명령어·문법은 glossary.G에서, 변수는 AST 분석 + 실제 실행 결과(마지막 값)로 설명한다.
"""
import ast
import builtins
import contextlib
import io
import keyword
import tokenize

from glossary import G, G_GUI, VAR_MEANING
from runner import is_gui, sandbox

G.setdefault("키워드 인자", ("옵션 정하기", "명령(이름=값): 명령에 옵션을 정해 준다. 예: sep='-'(사이 글자), reverse=True(큰 것부터)"))
G.setdefault("*나머지", ("나머지 모으기", "*이름: 남은 값을 모두 모아 하나의 리스트로 받는다"))

MODULES = {"math", "random", "fractions", "datetime", "collections", "json", "csv", "os", "statistics",
           "importlib", "numpy", "pandas", "tkinter", "messagebox"}


def _final_namespace(code, inputs):
    if is_gui(code):  # 창을 띄우는 코드는 실행하지 않는다
        return {}
    vals = list(inputs or [])
    ns = {"__name__": "__main__"}
    old = builtins.input

    def fake(prompt=""):
        if not vals:
            raise RuntimeError("no input")
        return vals.pop(0)

    builtins.input = fake
    try:
        with sandbox(), contextlib.redirect_stdout(io.StringIO()):
            exec(compile(code, "<cell>", "exec"), ns)
    except Exception:  # noqa: BLE001 - 에러를 보여 주는 예제도 있다
        pass
    finally:
        builtins.input = old
    return ns


def _short(v, n=22):
    s = repr(v)
    if " object at 0x" in s or s.startswith("<"):
        return None
    if isinstance(v, (range, type(len))) or callable(v):
        return None
    return s if len(s) <= n else s[: n - 1] + "…"


TYPE_KO = {"int": "정수", "float": "소수", "str": "글자", "list": "리스트",
           "dict": "사전", "tuple": "튜플", "bool": "참·거짓", "set": "집합",
           "NoneType": "None", "Fraction": "분수 Fraction", "date": "날짜 date"}


def _unparse(node, n=24):
    s = ast.unparse(node)
    return s if len(s) <= n else s[: n - 1] + "…"


def _term_rows(code):
    """(pos, key) 목록: 명령어·연산자·문법 요소가 처음 나오는 위치."""
    found = {}

    def add(pos, key):
        if key in G and key not in found:
            found[key] = pos

    try:
        toks = list(tokenize.generate_tokens(io.StringIO(code + "\n").readline))
    except (tokenize.TokenError, IndentationError, SyntaxError):
        toks = []
    depth = 0
    prev = [None, None]  # 직전 두 토큰
    for t in toks:
        pos = t.start
        name = tokenize.tok_name.get(t.type, "")
        if t.type == tokenize.COMMENT:
            add(pos, "#")
        elif name == "FSTRING_START" or (t.type == tokenize.STRING and t.string[:1] in "fF"):
            add(pos, "f-문자열")
        elif t.type == tokenize.STRING:
            add(pos, "따옴표")
        elif t.type == tokenize.INDENT:
            add(pos, "들여쓰기")
        elif t.type == tokenize.NAME:
            p1 = prev[1]
            if p1 is not None and p1.string == ".":
                mod = prev[0].string if prev[0] is not None else ""
                if f"{mod}.{t.string}" in G:
                    add(pos, f"{mod}.{t.string}")
                elif "." + t.string in G:
                    add(pos, "." + t.string)
            elif keyword.iskeyword(t.string) or t.string in ("True", "False", "None"):
                add(pos, t.string)
            elif t.string in MODULES:
                add(pos, t.string)
            elif t.string in G and t.string in dir(builtins):
                add(pos, t.string)
            elif t.string in ("Fraction", "date", "timedelta", "Counter", "defaultdict", "open", "super"):
                add(pos, t.string)
        elif t.type == tokenize.OP:
            s = t.string
            if s in "([{":
                depth += 1
            elif s in ")]}":
                depth -= 1
            elif s == "=":
                add(pos, "키워드 인자" if depth > 0 else "=")
            elif s == "*" and prev[1] is not None and prev[1].string in ("(", ",", "=") :
                add(pos, "*나머지")
            elif s in G:
                add(pos, s)
        if t.type not in (tokenize.NL, tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT, tokenize.COMMENT):
            prev = [prev[1], t]
    try:
        tree = ast.parse(code)
    except SyntaxError:
        tree = None
    if tree is not None:
        for n in ast.walk(tree):
            pos = (getattr(n, "lineno", 0), getattr(n, "col_offset", 0))
            if isinstance(n, ast.Subscript):
                add(pos, "슬라이싱" if isinstance(n.slice, ast.Slice) else "인덱스")
            elif isinstance(n, ast.List) and isinstance(n.ctx, ast.Load):
                add(pos, "리스트")
            elif isinstance(n, ast.Dict):
                add(pos, "딕셔너리")
            elif isinstance(n, ast.Set):
                add(pos, "집합")
            elif isinstance(n, (ast.ListComp, ast.GeneratorExp, ast.DictComp)):
                add(pos, "컴프리헨션")
            elif isinstance(n, ast.Return) and isinstance(n.value, ast.Tuple):
                add(pos, "튜플")
    return sorted(found.items(), key=lambda kv: kv[1])


def _display(key):
    if (key in dir(builtins) and callable(getattr(builtins, key)) and key not in ("True", "False", "None")) \
            or key in ("Fraction", "date", "timedelta") or (key.startswith(("math.", "random.", "tk.", "np.", "pd.", "json.", "csv.", "os.", "messagebox."))
                and key != "math.pi") or key in ("Counter", "defaultdict", "open", "super"):
        return key + "()"
    if key.startswith("."):
        return key + "()"
    return key


def _var_rows(code, ns):
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return []
    rows, seen = [], set()
    parents = {}
    for p in ast.walk(tree):
        for c in ast.iter_child_nodes(p):
            parents[c] = p

    def enclosing_fn(node):
        while node in parents:
            node = parents[node]
            if isinstance(node, ast.FunctionDef):
                return node.name
        return None

    def final(name, fn):
        if fn or name not in ns:
            return ""
        v = ns[name]
        s = _short(v)
        if s is None:
            return ""
        return f" → 실행이 끝나면 {s} ({TYPE_KO.get(type(v).__name__, type(v).__name__)})"

    def add(pos, name, kind, desc):
        if name in seen or name.startswith("__"):
            return
        seen.add(name)
        rows.append((pos, name, kind, desc))

    def names_in(target):
        if isinstance(target, ast.Name):
            return [target]
        if isinstance(target, (ast.Tuple, ast.List)):
            out = []
            for e in target.elts:
                out += names_in(e.value if isinstance(e, ast.Starred) else e)
            return out
        return []

    for n in ast.walk(tree):
        pos = (getattr(n, "lineno", 0), getattr(n, "col_offset", 0))
        if isinstance(n, ast.ClassDef):
            bases = ", ".join(ast.unparse(b) for b in n.bases)
            add(pos, n.name, "내가 만든 설계도",
                f"class로 만든 클래스" + (f" · {bases}을(를) 물려받음" if bases else "") +
                f" · {n.name}(…)으로 객체를 만든다")
            continue
        if isinstance(n, ast.FunctionDef) and isinstance(parents.get(n), ast.ClassDef):
            cls = parents[n].name
            args = [a.arg for a in n.args.args[1:]]
            special = {"__init__": "객체를 만들 때 저절로 실행되는 준비 메서드",
                       "__str__": "print(객체)가 보여 줄 글자를 돌려주는 특별 메서드",
                       "__lt__": "객체 < 객체 비교를 정하는 특별 메서드"}
            desc = special.get(n.name, f"{cls} 객체.{n.name}(…)으로 부르는 메서드")
            add(pos, n.name, "메서드", f"{desc} · 받는 값: {', '.join(args) or '없음 (self만)'}")
            for a in n.args.args:
                m = VAR_MEANING.get(a.arg)
                if a.arg == "self":
                    add((a.lineno, a.col_offset), "self", "받는 상자", "메서드를 부른 그 객체 자신이 들어온다")
                else:
                    add((a.lineno, a.col_offset), a.arg, "받는 상자",
                        f"{f'{m} · ' if m else ''}{n.name}(…)에 넣어 준 값이 들어온다")
            continue
        if isinstance(n, ast.FunctionDef):
            args = [a.arg for a in n.args.args] + ([("*" + n.args.vararg.arg)] if n.args.vararg else [])
            has_ret = any(isinstance(x, ast.Return) and x.value is not None for x in ast.walk(n))
            add(pos, n.name, "내가 만든 명령",
                f"def로 직접 만든 명령(함수) · 받는 값: {', '.join(args) or '없음'} · " +
                ("결과를 return으로 돌려줌" if has_ret else "화면에 보여 주기만 하고 돌려주는 값은 없음"))
            for a in n.args.args + ([n.args.vararg] if n.args.vararg else []) + n.args.kwonlyargs:
                m = VAR_MEANING.get(a.arg)
                add((a.lineno, a.col_offset), a.arg, "받는 상자",
                    f"{f'{m} · ' if m else ''}{n.name}(…)을 부를 때 괄호 안에 넣어 준 값이 이 상자에 들어온다")
        elif isinstance(n, ast.For):
            for t in names_in(n.target):
                m = VAR_MEANING.get(t.id)
                add((t.lineno, t.col_offset), t.id, "반복 상자",
                    f"{f'{m} · ' if m else ''}{_unparse(n.iter)}에서 하나씩 꺼낸 값이 차례로 들어온다")
        elif isinstance(n, ast.comprehension):
            for t in names_in(n.target):
                add((t.lineno, t.col_offset), t.id, "잠깐 쓰는 상자",
                    f"[ ] 안에서만 쓰는 상자 · {_unparse(n.iter)}에서 하나씩 꺼낸 값이 들어온다")
        elif isinstance(n, (ast.Assign, ast.AnnAssign, ast.AugAssign)):
            targets = n.targets if isinstance(n, ast.Assign) else [n.target]
            fn = enclosing_fn(n)
            for tg in targets:
                multi = isinstance(tg, (ast.Tuple, ast.List))
                for t in names_in(tg):
                    m = VAR_MEANING.get(t.id)
                    head = f"{m} · " if m else ""
                    where = f"함수 {fn} 안에서만 쓰는 상자 · " if fn else ""
                    if multi:
                        src = f"{_unparse(n.value, 18)}의 값을 나눠 담음"
                    elif isinstance(n, ast.AugAssign):
                        src = "들어 있던 값을 바꿔 넣음"
                    else:
                        src = f"처음에 넣은 값: {_unparse(n.value, 18)}"
                    fin = final(t.id, fn)
                    if not multi and not isinstance(n, ast.AugAssign) and t.id in ns and _short(ns[t.id]) == _unparse(n.value, 18):
                        fin = f" ({TYPE_KO.get(type(ns[t.id]).__name__, type(ns[t.id]).__name__)})"
                    add((t.lineno, t.col_offset), t.id, "변수(상자)", head + where + src + fin)
        elif isinstance(n, ast.Global):
            for g in n.names:
                pass
        elif isinstance(n, ast.ImportFrom) or isinstance(n, ast.Import):
            for a in n.names:
                if a.asname:
                    add(pos, a.asname, "별명", f"{a.name}을(를) 짧게 부르는 별명 (as)")
        elif isinstance(n, ast.ExceptHandler) and n.name:
            add(pos, n.name, "변수(상자)", "에러가 났을 때 그 에러의 내용이 담기는 상자")
    rows.sort(key=lambda r: r[0])
    return [(name, kind, desc) for _, name, kind, desc in rows]


def explain(code, inputs=None, seen=None):
    """코드 풀이 행 목록 [(항목, 종류, 설명)]. seen에 있는 용어는 건너뛴다(같은 차시 중복 방지)."""
    ns = _final_namespace(code, inputs)
    rows = []
    for key, _ in _term_rows(code):
        if seen is not None:
            if key in seen:
                continue
            seen.add(key)
        kind, desc = G[key]
        if key in G_GUI and is_gui(code):
            desc += G_GUI[key]
        rows.append((_display(key), kind, desc))
    var_rows = _var_rows(code, ns)
    return rows, var_rows
