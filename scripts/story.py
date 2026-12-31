"""One file holds the whole story: research/story.csv. Only the standard library, runs on Linux, Mac and Windows.
python3 story.py search "الموضوع"      OpenCode searches the web and YouTube, one pass for every angle, and fills research/story.csv
python3 story.py build                 story.csv -> facts.csv, places.csv, series/*.csv, gaps.md (what the maps and charts read), then the gate check_research.py
python3 story.py pack                  the other way: an existing research/ folder -> story.csv
python3 story.py time in/text.txt      how long the narration will be (it must be 14 to 15 minutes)
OpenCode only finds: its rows arrive as read=found. Open the page yourself, then write full or snippet. A row that stays found never enters the film."""
import csv, sys, os, re, io, json, shutil, subprocess, tempfile, glob
R='research'; F=R+'/story.csv'; COL='kind angle claim value unit date name lon lat series x source url type read agree use note'.split()
KIND={'fact','place','point','gap','video'}   # point = one value of a yearly (or other) series: series=name of the file, x=year, value=number
ANGLES=dict(time='exact dates, with day when known',place='exact places with coordinates of every site',object='the one object that carries the story: size, material, parts',money='who paid, how much, who earned',decision='the decision that changed everything, and the option refused',documents='original documents: annual report, contract, ruling, patent',cause='how it happened, step by step',numbers='full series year by year (use kind=point rows)',context='what else happened around it at the same time',counter='what the other side says, the strongest case against the usual version',before_after='the same place before and after',arab='links to Saudi Arabia and the Arab world. Search in Arabic too',visual='how the place and the object really look: colours, materials, shapes',unknown='what is disputed or nobody knows',affected='who was affected, how many (no names of private persons)',**{'global':'every country linked to it with date and number, and the countries where it does not exist and why'},today='its effect now and the latest news')
MODELS=['opencode/deepseek','opencode/big-pickle']; TEMP=.65   # the owner's choice. The beginning of a name is enough; free names change, the list is read live
PROMPT='''You are a researcher for a documentary film. Topic: {t}
Angle of this pass: {a} = {d}
Search the web widely (English first, then Arabic, then the language of the country of the story). Follow links, open the pages, prefer original documents and published data. Look on YouTube too: documentaries, interviews and lectures on the topic, and use what their pages say; give them type youtube.
Never invent. A row without a page you opened is not allowed. If something important was not found write a row with kind=gap that says what you looked for.
Leave out politics, religion and war unless the topic is about them.
Answer with nothing but CSV between the lines BEGIN_CSV and END_CSV. First line is the header, exactly:
{c}
kind: fact, place (name, lon and lat in decimal degrees), point (one value of a series: series = short english file name, x = year or label, value = plain number), video (a useful YouTube video), gap.
angle is always {a}. claim: one short plain sentence in Arabic. value: a plain number or date. type: web, youtube, report or data. read: found. agree: how many independent sources say it. Leave use empty.
Put double quotes round every field that holds a comma. Give every detail you find, small or big: 20 to 60 rows, one fact in each row.
BEGIN_CSV'''
def load(p=F): return [ {k:(r.get(k) or '').strip() for k in COL} for r in csv.DictReader(open(p,encoding='utf-8-sig',newline=''))] if os.path.exists(p) else []
def save(rows,p=F):
    os.makedirs(os.path.dirname(p) or '.',exist_ok=True); seen=set(); o=[]
    for r in rows:
        k=(r['kind'],r['claim'],r['value'],r['name'],r['series'],r['x'],r['url'])
        if k in seen: continue
        seen.add(k); o.append(r)
    with open(p,'w',encoding='utf-8-sig',newline='') as f: w=csv.DictWriter(f,COL); w.writeheader(); w.writerows(o)   # utf-8-sig: Excel shows the Arabic right
    return o
def parse(t,angle):
    t=re.sub(r'\x1b\[[0-9;]*m','',t); t=t.split('BEGIN_CSV')[-1].split('END_CSV')[0]; L=t.replace('```csv','').replace('```','').strip().split('\n'); i=next((k for k,l in enumerate(L) if l.strip().lower().startswith('kind,')),None)
    if i is None: return []
    o=[]
    for r in csv.DictReader(io.StringIO('\n'.join(L[i:]))):
        r={k:str(r.get(k) or '').strip() for k in COL}; r['angle']=angle; r['kind']=r['kind'].lower(); r['read']='' if r['kind']=='gap' else 'found'; r['use']=''
        if r['kind'] in KIND and (r['kind']=='gap' or re.match(r'https?://\S+$',r['url'])): o.append(r)
    return o
def opencode():
    b=shutil.which('opencode') or shutil.which('opencode.cmd') or (glob.glob('node_modules/.bin/opencode*') or [None])[0]
    if not b: sys.exit('OpenCode is not installed: npm i -g opencode-ai   (exit 4)')
    return b
def search(topic,only=None):
    b=opencode(); b=os.path.abspath(b) if os.path.exists(b) else b; q=subprocess.run([b,'models'],capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=120).stdout.split(); M=[m for p in MODELS for m in q if m.startswith(p)] or [m for m in q if m.startswith('opencode/') and m.endswith('-free')][:2]
    if not M: sys.exit('no free OpenCode model in the list')
    d=tempfile.mkdtemp(); json.dump({'$schema':'https://opencode.ai/config.json','agent':{'story':dict(mode='primary',temperature=TEMP,prompt='You are a meticulous researcher. You never invent.',permission={'*':'deny','webfetch':'allow','websearch':'allow'})}},open(d+'/opencode.json','w')); env=dict(os.environ,OPENCODE_ENABLE_EXA='1'); os.makedirs(R+'/raw',exist_ok=True)   # it may read the web and nothing else: no shell, no files
    rows=load(); miss=[]
    for a,x in ANGLES.items():
        if only and a not in only: continue
        got=[]
        for m in M:
            try: r=subprocess.run([b,'run','-m',m,'--agent','story'],input=PROMPT.format(t=topic,a=a,d=x,c=','.join(COL)),cwd=d,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=1500,env=env); t=r.stdout+r.stderr
            except subprocess.TimeoutExpired: print(a,m,'too slow, next model'); continue
            if re.search(r'403 Forbidden|refused to open a tunnel|ENOTFOUND|Unable to connect',t) and 'BEGIN_CSV' not in t and 'kind,' not in t:
                print('OpenCode cannot reach its server from here. Either allow opencode.ai in the network settings of the session, or run the same command on your own computer and bring research/story.csv back. Until then do this pass with the web search you have, in the same file.'); sys.exit(3)
            open(f'{R}/raw/{a}.txt','w',encoding='utf-8').write(t); got=parse(r.stdout,a)
            if got: break
        print(f'{a}: {len(got)} rows',f'({m})' if got else '',flush=True); got or miss.append(a); rows=save(rows+got)
    print(len(rows),'rows in',F,'| angles with nothing:',miss or 'none')
def build():
    S=load(); os.makedirs(R+'/series',exist_ok=True); w=lambda p,c,q:csv.writer(open(p,'w',encoding='utf-8',newline='')).writerows([c]+q)
    if not S: sys.exit(F+' is missing or empty')
    fc='angle claim value unit date source url read agree note'.split(); w(R+'/facts.csv',fc,[[r[k] for k in fc] for r in S if r['kind']=='fact' and (r['read']!='found' or r['use'])]); w(R+'/leads.csv',fc,[[r[k] for k in fc] for r in S if r['kind']=='fact' and r['read']=='found' and not r['use']]); pc='name lon lat source url note'.split(); w(R+'/places.csv',pc,[[r[k] for k in pc] for r in S if r['kind']=='place'])
    for n in sorted({r['series'] for r in S if r['kind']=='point' and r['series']}):
        q=[r for r in S if r['kind']=='point' and r['series']==n]; n_=re.sub(r'[^\w-]','_',n)
        with open(f'{R}/series/{n_}.csv','w',encoding='utf-8',newline='') as f: f.write(f"# source: {q[0]['source']}\n# url: {q[0]['url']}\n"); csv.writer(f).writerows([['x','value']]+[[r['x'],r['value']] for r in q])
    open(R+'/gaps.md','w',encoding='utf-8').write('# ما لم نجده\n\n'+''.join(f"- {r['angle']}: {r['claim']}\n" for r in S if r['kind']=='gap')); print('built from',F,{k:sum(r['kind']==k for r in S) for k in sorted(KIND)}); u=[r for r in S if r['use'].lower() in('yes','1','نعم') and r['read'] in('found','')]
    for r in u: print('  STOP used but never opened:',r['claim'][:70])
    sys.exit(subprocess.run([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'check_research.py')]).returncode or bool(u))
def pack():
    rd=lambda p:list(csv.DictReader(l for l in open(p,encoding='utf-8-sig') if not l.startswith('#'))) if os.path.exists(p) else []; e=lambda **k:{**dict.fromkeys(COL,''),**{a:str(b or '') for a,b in k.items() if a in COL}}; o=load()
    o+=[e(kind='fact',type='web',**r) for r in rd(R+'/facts.csv')]+[e(kind='place',angle='place',type='data',read='full',**r) for r in rd(R+'/places.csv')]
    for p in sorted(glob.glob(R+'/series/*.csv')):
        t=open(p,encoding='utf-8-sig').read(); g=lambda k:(re.search(rf'^#\s*{k}\s*:\s*(.+)$',t,re.M) or ['',''])[1]; q=rd(p)
        if q and len(q[0])==2: a,b=list(q[0]); o+=[e(kind='point',angle='numbers',series=os.path.basename(p)[:-4],x=r[a],value=r[b],source=g('source'),url=g('url'),type='data',read='full') for r in q]
        else: print('kept beside it (more than two columns):',p)
    print(len(save(o)),'rows in',F)
def length(p): n=len(open(p,encoding='utf-8').read().split()); a=n/102+.4; ok=14<=a<=14.9; print(f'{n} words = about {a:.1f} minutes at the measured pace, pauses included:','good' if ok else 'too long, cut the weakest facts' if a>14.9 else 'too short, add a station of the story, not filler'); sys.exit(not ok)   # after the voice arrives its real length decides: 840 to 899 s
if __name__=='__main__':
    c=sys.argv[1] if len(sys.argv)>1 else ''; {'search':lambda:search(sys.argv[2],sys.argv[3:]),'build':build,'pack':pack,'time':lambda:length(sys.argv[2])}.get(c,lambda:print(__doc__))()
