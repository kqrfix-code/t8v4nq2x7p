"""The director looking over his own shoulder: python3 layout.py [shot names or numbers]     run it after every batch, before render.py
For every shot, three moments. It draws the picture without the words, then judges each word where it stands:
  OVER   two texts touch               EDGE   outside the safe frame        DIM    not enough contrast with what is behind it
  BUSY   lies on detail (a sign, a shelf, a map name)       CROWD  more than three texts at once       MANY  more than three pins or more than two bright colours in the type
and says which side of the picture is the quietest, so the words can move there. Zero lines = ready."""
import sys; from film import *; import film, cv2
import motion as MO
def lum(c): c=np.asarray(c,float)/255; return float(np.dot(np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4),(.2126,.7152,.0722)))
def judge(sh,t):
    v=sh['f'](t)
    if getattr(v,'flat',False): return [] # a plate is judged by eye, with sheet.py
    T_=[q for q in getattr(v,'tx',[]) if q[6]>.55 and q[4]-q[2]>30]; v2=sh['f'](t); skip=set()
    if hasattr(v2,'tx'): skip={q[7] for q in v2.tx}
    im=v2.render(1)
    for i,(n,x,y,k) in enumerate(v2.ov):
        if callable(n): im=n(im)
    k=core.H/1080; g=cv2.cvtColor(im,cv2.COLOR_RGB2GRAY); e=cv2.Canny(cv2.GaussianBlur(g,(3,3),0),40,100)>0; bad=[]; W_=[]
    for s,x0,y0,x1,y1,c,a,_ in T_: # letters of one row count as one text
        for q in W_:
            if abs(q[1]-y0)<14 and abs(q[3]-y1)<14 and x0<q[2]+60 and x1>q[0]-60: q[0]=min(q[0],x0); q[2]=max(q[2],x1); q[4]=s+' '+q[4]; break
        else: W_.append([x0,y0,x1,y1,s,c,y1-y0])
    big=[q for q in W_ if q[6]>30]
    for i,q in enumerate(big):
        x0,y0,x1,y1,s,c,h=q
        if x0<70 or x1>1862 or y0<34 or y1>1012: bad.append(('EDGE',s))
        a=[int(max(0,z*k)) for z in (x0,y0+h*.12,x1,y1-h*.12)]; b=im[a[1]:a[3],a[0]:a[2]]; d=e[a[1]:a[3],a[0]:a[2]]
        if b.size<40: continue
        L=np.percentile(b.reshape(-1,3),85,axis=0); l1,l2=lum(MO._hx(c)),lum(L)*.62; r=(max(l1,l2)+.05)/(min(l1,l2)+.05); r<3. and bad.append(('DIM %.1f'%r,s)); d.mean()>.17 and bad.append(('BUSY %.2f'%d.mean(),s))
        for p in big[i+1:]:
            w,hh=min(x1,p[2])-max(x0,p[0]),min(y1,p[3])-max(y0,p[1])
            if w>8 and hh>.22*min(h,p[6]): bad.append(('OVER',f'{s} / {p[4]}'))
    if len(big)>5: bad.append(('CROWD',f'{len(big)} texts'))
    n_=sum(d[0] is D.get('mappin') for d in v.dr); n_>3 and bad.append(('MANY',f'{n_} pins: use spot(), dots() or colour the country'))
    col={c for *_,c,h in big if h>40}-{PAPER}; len(col)>2 and bad.append(('MANY','colours '+' '.join(col)))
    if bad:
        Z=dict(right=(1080,120,1840,620),left=(80,120,840,620),top=(400,60,1520,300),low=(1000,640,1840,980)); q={n:e[int(b*k):int(d*k),int(a*k):int(c*k)].mean()+max(0,lum(np.percentile(im[int(b*k):int(d*k),int(a*k):int(c*k)].reshape(-1,3),85,axis=0))-.25) for n,(a,b,c,d) in Z.items()}; bad.append(('quiet',min(q,key=q.get)))
    return bad
if __name__=='__main__':
    boot(640,360,2); n=0; only=sys.argv[1:]
    for i,sh in enumerate(SHOTS):
        nm=sh['f'].__name__
        if only and nm not in only and str(i) not in only: continue
        a,b=sh['t0']+(sh['d'] if sh['tr']!='cut' else 0),sh['t1']; seen=set()
        for u in (.45,.72,.90):
            t=a+(b-a)*u
            for w,s in judge(sh,t):
                if w=='quiet': q=s; continue
                if (w.split()[0],s) in seen: continue
                seen.add((w.split()[0],s)); n+=1; print(f'{i} {nm} {t:.1f}s {w}: {s}')
        if seen: print(f'      quietest place: {q}')
    print('layout: clean' if not n else f'layout: {n} to fix')
