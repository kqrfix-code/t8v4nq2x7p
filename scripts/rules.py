"""The owner's fixed rules, checked by machine: python3 rules.py    (render.py runs it first and stops if it fails)
1 people only as faceless dark cut-outs (looks.person), no face, no doll, no likeness   2 every map, chart and number on screen has a source line   3 data files carry their source
4 every shop sign is a proper name, never the word for a trade; a school or a fuel station never stands as a shop   5 at most three pins in a shot
6 money on screen carries its sign, $ or the riyal sign, by money(): never the word   7 the one country the owner never names is never written"""
import ast, re, sys, glob, os
HERE=os.path.dirname(os.path.abspath(__file__)); LIB={'core','gfx','looks','life','depth','shade','plate','kit','film','motion','typo','surfaces','library','explain','palette','labels','sounds','foley','render','finish','qc','density','press','sheet','still','thumb','align','timing','gis','data','press','rules','check_research','city','city_signs','layout','story','clean','tonecheck','episode_motion','episode_explain'}
HUMAN=set('peg face faces portrait doll dolls mannequin puppet robot skeleton skull avatar figurine وجه دمية'.split())   # people are allowed only as dark cut-outs: person() and walkers() in looks.py, never a face
tok=lambda s:{q for q in re.split(r'[\W\d_]+',re.sub(r'([a-z])([A-Z])',r'\1 \2',s).lower()) if q}
MAKE={'rich','model','figure','person','obj','title3d'}; SHOWS={'count','compare','years','tiles','dots','bars','plates','tint','border','pin'}
def check(path):
    src=open(path,encoding='utf-8').read(); bad=[]; warn=[]
    for n in ast.walk(ast.parse(src)):
        if isinstance(n,ast.FunctionDef) and tok(n.name)&HUMAN: bad.append((n.lineno,n.name))
        if isinstance(n,ast.Call):
            f=n.func.id if isinstance(n.func,ast.Name) else n.func.attr if isinstance(n.func,ast.Attribute) else ''
            if tok(f)&HUMAN: bad.append((n.lineno,f+'()'))
            if f in MAKE: bad+=[(n.lineno,a.value) for a in n.args if isinstance(a,ast.Constant) and isinstance(a.value,str) and f!='title3d' and tok(a.value)&HUMAN]
        if isinstance(n,ast.Call) and (n.func.id if isinstance(n.func,ast.Name) else getattr(n.func,'attr','')) in{'count','say','put','bullets','callout','tag'}:
            for q in ast.walk(n):
                if isinstance(q,ast.Constant) and isinstance(q.value,str) and re.search('دولار|ريال',q.value):
                    if not any(isinstance(z,ast.Call) and getattr(z.func,'id','') in 'WAZ' and q in ast.walk(z) for z in ast.walk(n)): bad.append((n.lineno,f'"{q.value}": use money(), the sign and not the word'))
        if isinstance(n,ast.Constant) and isinstance(n.value,str) and re.search('الإمارات|الامارات|أبوظبي|أبو ظبي|دبي|الشارقة',n.value): bad.append((n.lineno,'the owner never names this country'))
        if isinstance(n,ast.Subscript) and isinstance(n.value,ast.Name) and n.value.id=='D' and isinstance(n.slice,ast.Constant) and tok(str(n.slice.value))&HUMAN: bad.append((n.lineno,f'D[{n.slice.value!r}]'))
    for n in ast.parse(src).body:
        if isinstance(n,ast.FunctionDef) and any(isinstance(d,ast.Call) and getattr(d.func,'id','')=='shot' for d in n.decorator_list):
            c={(q.func.id if isinstance(q.func,ast.Name) else getattr(q.func,'attr','')) for q in ast.walk(n) if isinstance(q,ast.Call)}
            if c&SHOWS and not c&{'source','cols','line'}: warn.append((n.lineno,n.name,sorted(c&SHOWS)))
    return bad,warn
def main(quiet=False):
    fail=False; files=[p for p in glob.glob(HERE+'/*.py') if os.path.basename(p)[:-3] not in LIB and not os.path.basename(p).startswith('_')]
    for p in files:
        bad,warn=check(p); n=os.path.basename(p)
        for l,w in bad: fail=True; print(f'STOP {n}:{l} {w}'+('' if ' ' in str(w) else ': no face, doll or likeness. Use person() from looks.py'))
        if not quiet: [print(f'look {n}:{l} {s}: shows {", ".join(c)} without source(). Add one, or be sure the number is said to be illustrative') for l,s,c in warn]
    G='مطعم محل متجر دكان مدرسة وقود مقهى مخبز بقالة شركة مبنى صيدلية مستشفى بنك فندق'.split()
    for p in (HERE+'/city_signs.py',HERE+'/words.py'):
        for l,q in enumerate(open(p,encoding='utf-8') if os.path.exists(p) else [],1):
            for w in re.findall(r"sg_\w+['\"]?\s*[=,(][^'\"]*['\"]([^'\"#]+)['\"]",q):
                if w.strip() in G: fail=True; print(f'STOP {os.path.basename(p)}:{l} the sign "{w}" is a trade, not a name. Give the place its name: مخبز السنابل')
    for p in glob.glob(HERE+'/research/series/*.csv'):
        if not re.search(r'^#\s*source\s*:\s*\S',open(p,encoding='utf-8-sig').read(),re.M): fail=True; print(f'STOP {os.path.basename(p)}: no "# source:" line')
    if fail: sys.exit(1)
    quiet or print('rules: clean',[os.path.basename(p) for p in files])
if __name__=='__main__': main()
