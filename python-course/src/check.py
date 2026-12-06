import importlib, sys, unicodedata
from runner import run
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
            if kind!='문제':
                L=code.split('\n'); 
                if len(L)>16 or max(width(l) for l in L)>66: print(f'-- size {modname} {s["no"]} {kind} {t}: lines={len(L)} w={max(width(l) for l in L)}')
            if kind=='예제' and len(out.split('\n'))>16: print(f'-- outlong {modname} {s["no"]} {t}: {len(out.splitlines())}')
print('bad',bad)
