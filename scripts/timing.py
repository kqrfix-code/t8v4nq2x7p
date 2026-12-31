from clean import clean
"""Clock of the film. in/voice.srt = transcript chunks, in/voice.(mp3|wav|m4a) = narration, script.txt = corrected captions.
A(i) = start of chunk i in seconds (A(12.5) = half way through it), Z(i) = its end. PRE = picture before the voice starts."""
import re, os, glob, json
HERE=os.path.dirname(os.path.abspath(__file__)); PRE=1.6
def _p(s): h,m,x=s.strip().split(':'); return int(h)*3600+int(m)*60+float(x.replace(',','.'))
Q=[None]; TXT=['']
_f=HERE+'/in/voice.srt'
for b in re.split(r'\n\s*\n',open(_f,encoding='utf-8-sig').read().replace('\r','').strip()) if os.path.exists(_f) else []:
    q=b.strip().split('\n'); a,c=q[1].split(' --> '); Q.append((_p(a),_p(c))); TXT.append(' '.join(q[2:]))
def A(i): k=int(i); return Q[k][0]+(Q[k][1]-Q[k][0])*(i-k)
def Z(i): return Q[i][1]
WORDS=[None]+(json.load(open(HERE+'/in/words.json',encoding='utf-8')) if os.path.exists(HERE+'/in/words.json') else [])   # from align.py
_n=lambda w:re.sub('[\u064b-\u0652\u0670\u0640]','',re.sub(r'[^\w\u0600-\u06ff]|[؟،؛٪]','',w))
def ws(i): # words of line i: [(word, start, end)]. Without words.json they are spread by length
    if i<len(WORDS): return [tuple(x) for x in WORDS[i]]
    q=TXT[i].split(); n=[len(_n(w))+1 for w in q]; a,b=Q[i]; o=[]; c=0
    for w,k in zip(q,n): o.append((w,a+(b-a)*c/sum(n),a+(b-a)*(c+k)/sum(n))); c+=k
    return o
def W(i,w,k=0): # start of the word w inside line i: W(7,'أيام'). k = which one, when it comes twice. The exact moment for a hit
    f=[a for x,a,_ in ws(i) if _n(w) in _n(x)]
    if not f: raise KeyError(f'line {i} has no word {w}: {TXT[i]}')
    return f[k]
def voice(): return next(f for e in('mp3','wav','m4a','ogg') for f in glob.glob(HERE+'/in/voice.'+e))
def caps(): # script.txt: one caption per line, "chunk|corrected text"
    return [(float(a),b.strip()) for a,b in (x.split('|',1) for x in open(HERE+'/script.txt',encoding='utf8').read().strip().split('\n') if x.strip())]
def wrap(tx,n=42):
    if len(tx)<=n: return tx
    w=tx.split(' '); best=min(range(1,len(w)),key=lambda i:abs(len(' '.join(w[:i]))-len(' '.join(w[i:])))-(6 if w[i-1][-1] in '،:.,' else 0)); return ' '.join(w[:best])+'\n'+' '.join(w[best:])
def fmt(t): ms=int(round(t*1000)); return f'{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}'
def write(p='out/captions.srt'):
    C=caps(); o=[]
    for k,(i,tx) in enumerate(C):
        a=A(i); n=A(C[k+1][0]) if k+1<len(C) else Q[-1][1]+.6; e=max([q[1] for q in Q[1:] if a<=q[0]<n] or [n]); o.append((a+PRE,min(e+.18,n-.02)+PRE,clean(tx)))
    open(p,'w',encoding='utf8').write('\n\n'.join(f'{i+1}\n{fmt(a)} --> {fmt(b)}\n{wrap(t)}' for i,(a,b,t) in enumerate(o))+'\n'); print(len(o),'captions, longest line',max(len(l) for x in o for l in wrap(x[2]).split('\n')),', shortest %.2f s'%min(b-a for a,b,_ in o))
if __name__=='__main__': write()
