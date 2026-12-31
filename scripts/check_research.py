"""Is the research finished? python3 check_research.py [folder]   -> what is missing, angle by angle. Method: references/research.md"""
import csv, sys, os, re, glob
R=sys.argv[1] if len(sys.argv)>1 else 'research'; ANGLES='time place object money decision documents cause numbers context counter before_after arab visual unknown affected global today'.split(); bad=[]; warn=[]
rows=lambda p:list(csv.DictReader(q for q in open(p,encoding='utf-8-sig') if not q.startswith('#')))
F=rows(R+'/facts.csv') if os.path.exists(R+'/facts.csv') else bad.append('facts.csv is missing') or []; gaps=open(R+'/gaps.md',encoding='utf-8').read() if os.path.exists(R+'/gaps.md') else ''; os.path.exists(R+'/gaps.md') or bad.append('gaps.md is missing: write honestly what was not found')
have={a:[f for f in F if (f.get('angle') or '').strip()==a] for a in ANGLES}
for a in ANGLES:
    if not have[a]: (warn if re.search(rf'\b{a}\b',gaps) else bad).append(f'angle {a}: nothing found'+(' (explained in gaps.md)' if re.search(rf'\b{a}\b',gaps) else ' and not explained in gaps.md'))
for i,f in enumerate(F,2):
    c=(f.get('claim') or '')[:50]; n=int(re.sub(r'\D','',f.get('agree') or '') or 0)
    if (f.get('angle') or '').strip() not in ANGLES: bad.append(f'facts.csv:{i} unknown angle {f.get("angle")!r}')
    if not (f.get('source') or '').strip(): bad.append(f'facts.csv:{i} no source: {c}')
    if not re.match(r'https?://|computed|book:|file:',(f.get('url') or '')): bad.append(f'facts.csv:{i} no link (or computed / book: / file:): {c}')
    if (f.get('read') or '') not in('full','snippet','computed'): bad.append(f'facts.csv:{i} '+('found by OpenCode, not opened yet' if f.get('read')=='found' else 'read must be full, snippet or computed')+f': {c}')
    if n<2 and f.get('read')=='snippet': warn.append(f'facts.csv:{i} one source, not opened: {c}')
if not any(have[a] for a in ('counter',)) : bad.append('the other side has no line. Its answer is part of the story')
P=rows(R+'/places.csv') if os.path.exists(R+'/places.csv') else bad.append('places.csv is missing: no true places, no map') or []
for i,p in enumerate(P,2):
    try: x,y=float(p['lon']),float(p['lat']); assert -180<=x<=180 and -90<=y<=90
    except Exception: bad.append(f'places.csv:{i} bad coordinates: {p.get("name")}')
    if not (p.get('source') or '').strip(): bad.append(f'places.csv:{i} no source: {p.get("name")}')
S=glob.glob(R+'/series/*.csv'); S or bad.append('series/ is empty: find at least one full series to draw')
for p in S:
    t=open(p,encoding='utf-8-sig').read(); n=len(rows(p))
    if not re.search(r'^#\s*source\s*:\s*\S',t,re.M) or not re.search(r'^#\s*url\s*:\s*\S',t,re.M): bad.append(f'{os.path.basename(p)}: needs "# source:" and "# url:"')
    if n<4: warn.append(f'{os.path.basename(p)}: only {n} points, a number and not a story')
full=sum(f.get('read')=='full' for f in F); print(f'{len(F)} facts ({full} read in full, {sum(f.get("read")=="computed" for f in F)} computed by us), {len(P)} places, {len(S)} series, {sum(bool(q) for q in have.values())}/{len(ANGLES)} angles')
if F and full<len(F)*.4: warn.append('less than 40% was read in full: open the pages behind the key claims')
[print('  look ',w) for w in warn]; [print('  MISSING',b) for b in bad]; print('research: NOT finished' if bad else 'research: finished'); sys.exit(bool(bad))
