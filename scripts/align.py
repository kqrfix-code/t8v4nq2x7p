"""Exact time of every spoken word: narration + its own text, no transcript needed.
in:  in/voice.(mp3|wav|m4a|ogg) and in/text.txt (the narrator's words, one sentence per line, as spoken)
out: in/voice.srt (one chunk per line, A(n) = line n), in/words.json (every word), script.txt (captions)
python3 align.py            the model (Omnilingual ASR, Apache 2.0, 290 MB) comes once from GitHub
Long films are fine: the sound is read in pieces cut at pauses, then the whole text is fitted at once."""
import os,re,json,sys,glob,subprocess,tarfile,urllib.request
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); SR=16000
MODEL='sherpa-onnx-omnilingual-asr-1600-languages-300M-ctc-int8-2025-11-12'; URL=f'https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/{MODEL}.tar.bz2'
CACHE=os.path.expanduser('~/.cache/arabic-motion/')
MARKS=re.compile('[\u064b-\u0652\u0670\u0640]'); PUN=re.compile(r'[^\w\u0600-\u06ff]|[؟،؛٪]')
bare=lambda w:PUN.sub('',MARKS.sub('',w))
# ---------------------------------------------------------------- numbers as they are said
_1=['','واحد','اثنين','ثلاثة','أربعة','خمسة','ستة','سبعة','ثمانية','تسعة','عشرة','أحد عشر','اثني عشر','ثلاثة عشر','أربعة عشر','خمسة عشر','ستة عشر','سبعة عشر','ثمانية عشر','تسعة عشر']
_10=['','','عشرين','ثلاثين','أربعين','خمسين','ستين','سبعين','ثمانين','تسعين']; _100=['','مئة','مئتين','ثلاثمئة','أربعمئة','خمسمئة','ستمئة','سبعمئة','ثمانمئة','تسعمئة']
def say(n):
    n=int(n)
    if n==0: return 'صفر'
    o=[]
    for v,one,two,few,many in ((10**9,'مليار','مليارين','مليارات','مليار'),(10**6,'مليون','مليونين','ملايين','مليون'),(1000,'ألف','ألفين','آلاف','ألف')):
        q,n=divmod(n,v)
        if q: o.append(one if q==1 else two if q==2 else say(q)+' '+(few if 3<=q<=10 else many))
    q,n=divmod(n,100)
    if q: o.append(_100[q])
    if 0<n<20: o.append(_1[n])
    elif n: o+=([_1[n%10]] if n%10 else [])+[_10[n//10]]
    return ' و'.join(o)
def spoken(w):
    d=bare(w).translate(str.maketrans('٠١٢٣٤٥٦٧٨٩','0123456789')); m=re.match(r'^(\D*)(\d+)(\D*)$',d)
    return bare(m[1]+say(m[2])+m[3]) if m else bare(w)
# ---------------------------------------------------------------- sound -> letters
def model():
    d=CACHE+MODEL+'/'
    if not os.path.exists(d+'model.int8.onnx'):
        os.makedirs(CACHE,exist_ok=True); t=CACHE+'m.tar.bz2'; print('downloading the timing model once (290 MB)',flush=True)
        with urllib.request.urlopen(URL,timeout=60) as r,open(t,'wb') as f:
            while (b:=r.read(1<<20)): f.write(b)
        with tarfile.open(t) as z: z.extractall(CACHE,filter='data')
        os.remove(t)
    return d
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32)
def pieces(x,want=22): # cut points at the quietest moment near every `want` seconds
    h=SR//50; n=len(x)//h; e=np.convolve((x[:n*h].reshape(n,h)**2).mean(1),np.ones(9)/9,'same'); c=[0]
    while (n-c[-1])/50>want*1.4: a=c[-1]+int(want*.6*50); c.append(a+int(np.argmin(e[a:c[-1]+int(want*1.4*50)])))
    return [(a*h,b*h) for a,b in zip(c,c[1:]+[n])]
def letters(x):
    import onnxruntime as ort
    d=model(); tok={}
    for l in open(d+'tokens.txt',encoding='utf-8'): l=l.rstrip('\n'); i=l.rfind(' '); tok[l[:i]]=int(l[i+1:])
    s=ort.InferenceSession(d+'model.int8.onnx'); L=[]; T=[]
    for a,b in pieces(x):
        y=x[a:b]; o=s.run(None,{'x':((y-y.mean())/(y.std()+1e-6))[None].astype(np.float32)})[0][0].astype(np.float32); m=o.max(1,keepdims=True); L.append(o-m-np.log(np.exp(o-m).sum(1,keepdims=True))); T.append((a+(np.arange(len(o)))*(b-a)/len(o))/SR); print(f'\r{b/SR:.0f} s of {len(x)/SR:.0f}',end='',flush=True)
    print(); return tok,np.vstack(L),np.r_[np.concatenate(T),len(x)/SR]
def fit(tok,L,TT,words): # best path of the whole text through the whole sound
    ids,own=[],[]; sp=tok.get(' ')
    for n,w in enumerate(words):
        for c in spoken(w):
            if c in tok: ids.append(tok[c]); own.append(n)
        if n<len(words)-1 and sp is not None: ids.append(sp); own.append(-1)
    e=np.array([0]+[q for i in ids for q in(i,0)]); N,T=len(e),len(L); assert T>len(ids),'the narration is shorter than its text'
    V=np.full(N,-1e18); V[0]=L[0,0]; V[1]=L[0,e[1]]; B=np.zeros((T,N),np.int8); j=np.arange(N); sk=np.zeros(N,bool); sk[2:]=(e[2:]!=0)&(e[2:]!=e[:-2])
    for q in range(1,T): c=np.stack([V,np.r_[-1e18,V[:-1]],np.where(sk,np.r_[-1e18,-1e18,V[:-2]],-1e18)]); k=c.argmax(0); V=c[k,j]+L[q,e]; B[q]=k
    p=N-1 if V[-1]>V[-2] else N-2; P=[p]
    for q in range(T-1,0,-1): p-=int(B[q,p]); P.append(p)
    P=np.array(P[::-1]); on=P%2==1; own=np.array(own+[-1]); w_=np.where(on,own[np.minimum(P//2,len(own)-1)],-1); O=[]
    for n,w in enumerate(words): f=np.nonzero(w_==n)[0]; O.append([w,float(TT[f[0]]),float(TT[f[-1]+1]),float(L[f,e[P[f]]].mean())] if len(f) else [w,None,None,0.])
    for i,o in enumerate(O):
        if o[1] is None: a=O[i-1][2] if i else 0.; b=next((q[1] for q in O[i+1:] if q[1] is not None),float(TT[-1])); o[1],o[2]=a+.02,max(a+.1,b-.02)
    return O
def heard(tok,L,TT,a,b): # what the model hears by itself between two times: to compare with the text
    inv={v:k for k,v in tok.items()}; q=L[(TT[:-1]>=a)&(TT[:-1]<b)].argmax(1); return ''.join(inv.get(int(x),'') for i,x in enumerate(q) if x and (i==0 or q[i-1]!=x)).strip()
def main():
    os.chdir(HERE); lines=[l.strip() for l in open('in/text.txt',encoding='utf-8-sig') if l.strip()]; W=[(i,w) for i,l in enumerate(lines) for w in l.split() if bare(w)]
    x=load(next(f for e in('mp3','wav','m4a','ogg') for f in glob.glob('in/voice.'+e))); tok,L,TT=letters(x); O=fit(tok,L,TT,[w for _,w in W]); from timing import fmt
    J=[]; S=[]; weak=[]
    for i,l in enumerate(lines):
        q=[o for (k,_),o in zip(W,O) if k==i]; a,b=q[0][1],q[-1][2]; J.append([[w,round(s,2),round(e,2)] for w,s,e,_ in q]); S.append((a,b,l)); m=float(np.mean([o[3] for o in q])); m<-2.2 and weak.append((i+1,round(a,1),round(m,1),l,heard(tok,L,TT,a-.1,b+.1)))
    json.dump(J,open('in/words.json','w',encoding='utf-8'),ensure_ascii=False); open('in/voice.srt','w',encoding='utf-8').write('\n\n'.join(f'{i+1}\n{fmt(a)} --> {fmt(b)}\n{t}' for i,(a,b,t) in enumerate(S))+'\n'); open('script.txt','w',encoding='utf-8').write('\n'.join(f'{i+1}|{t}' for i,(_,_,t) in enumerate(S))+'\n')
    print(len(S),'lines',len(O),'words, first',round(S[0][0],2),'last',round(S[-1][1],2),'of',round(len(x)/SR,2),'s')
    for w in weak: print('CHECK line %d at %ss (score %s)\n   text : %s\n   heard: %s'%w)
    if not weak: print('every line of the text was found in the sound')
if __name__=='__main__': main()
