import importlib, sys, unicodedata
from runner import run, is_gui
def width(s): return sum(2 if unicodedata.east_asian_width(c) in 'WF' else 1 for c in s)
bad=0
for modname in ['content_basic','content_adv']:
    m=importlib.import_module(modname)
    for s in m.S:
        items=[]
        for c in s['concepts']:
            if c.get('code'): items.append(('개념',c['title'],c['code'],None,c.get('error',False)))
        for e in s['examples']: items.append(('예제',e['title'],e['code'],e.get('inputs'),e.get('error',False)))
        for i,p in enumerate(s['problems'],1): items.append(('문제',str(i),p['sol'],p.get('inputs'),False))
        for kind,t,code,inp,err in items:
            out,ok=run(code,inp,err)
            if not ok or 'mock input exhausted' in out:
                bad+=1; print(f'!! {modname} {s["no"]} {kind} {t}\n{out}\n')
            L=code.split('\n'); mw=max(width(l) for l in L)
            # 창 코드는 코드 슬라이드를 따로 두므로 길어도 된다 (한 슬라이드 16줄씩)
            maxl = 40 if is_gui(code) else (16 if kind!='문제' else 18)
            if len(L)>maxl or (mw>66 and kind!='문제' and not is_gui(code)): print(f'-- size {modname} {s["no"]} {kind} {t}: lines={len(L)} w={mw}')
            if kind=='예제' and len(out.split('\n'))>16: print(f'-- outlong {modname} {s["no"]} {t}: {len(out.splitlines())}')
print('bad',bad)
