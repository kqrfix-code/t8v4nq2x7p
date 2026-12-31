"""النص العربي: تشكيل صحيح، دخول حرف حرف، والمد المتحرك.

المد: اكتب علامة التطويل ـ في مكان المد داخل الكلمة، مثل: العيـون
- لو الخط فيه مدّات مرسومة من مصممه بعدة أطوال (مثل ثمانية) تتحرك هي نفسها.
- لو ما فيه، يُرسم وصل منحني بسماكة الخط نفسه. الحروف نفسها لا تنمط أبدًا."""
import os,re,math,functools
import numpy as np,cv2,uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
HERE=os.path.dirname(os.path.abspath(__file__));FPS=30
RED=(238,8,24);DRED=(208,6,22);WHITE=(250,247,247);INK=(16,14,16);T='\u0640'
_A=HERE+'/fonts/Alexandria-'
FONTS=dict(k=_A+'Hero.ttf',K=_A+'Hero.ttf',s=_A+'Text.ttf',r=_A+'Text.ttf',n=_A+'Num.ttf',f=_A+'Fine.ttf')   # one family, contrast by weight: k الكلمة القوية 680، s الكلام المساند 440، n الأرقام 560، r نص صغير، f رقم الفصل والخطوط الكبيرة الخفيفة 330
STYLES=dict(w=(WHITE,((255,60,60),.55)),r=((255,14,30),((255,0,18),1.0)),R=(DRED,None),i=(INK,None))
_F={};_LV={}
def set_fonts(display=None,bold=None,text=None):
    """display = العناوين، bold = الكلمات القوية في الواجهات، text = النص الصغير. اللي ما تحدده ياخذ من اللي قبله"""
    bold=bold or display;text=text or bold
    for ks,p in(('k',display),('K',bold),('sr',text)):
        for q in ks:
            if p: FONTS[q]=p
    _F.clear();_LV.clear();word.cache_clear()
def font(w):
    if w not in _F:
        p=FONTS[w];f=TTFont(p);u=f['head'].unitsPerEm;gs=f.getGlyphSet();_F[w]=[f,u,hb.Font(hb.Face(open(p,'rb').read())),gs,f.getGlyphOrder(),f.getBestCmap()]
        lo,hi=ink('العملة',1.,w);_F[w][1]=u*(hi-lo)/.90 if hi>lo else u          # كل الخطوط تنزل بنفس الحجم البصري
        miss=[c for c in 'ابتثجحخدذرزسشصضطظعغفقكلمنهوي؟' if ord(c) not in _F[w][5]]
        if miss: raise SystemExit(f'الخط {os.path.basename(p)} ناقصه حروف: {"".join(miss)}')
    return _F[w]
_LTR=re.compile(r'[A-Za-z0-9\u0660-\u0669](?:[A-Za-z0-9\u0660-\u0669.,:%+/\-]*[A-Za-z0-9\u0660-\u0669%+])?(?:\s+[A-Za-z][A-Za-z0-9.+\-]*)*')
def shape(t,w):
    """-> [(glyph, cluster, x, y)] بوحدات الخط، والعرض مقسوم على حجم الخط. الأرقام واللاتيني داخل العربي تبقى من اليسار لليمين"""
    if any('\u0600'<=c<='\u065f' or '\u066a'<=c<='\u06ff' for c in t) and _LTR.search(t):
        R=[];p=0
        for m in _LTR.finditer(t): R+=[(p,m.start(),0),(m.start(),m.end(),1)];p=m.end()
        G=[];x=0.;u=font(w)[1]
        for a,b,l in reversed([q for q in R+[(p,len(t),0)] if q[1]>q[0]]): g,W_=_shape(t[a:b],w,'ltr' if l else 'rtl');G+=[(q[0],q[1]+a,q[2]+x,q[3]) for q in g];x+=W_*u
        return G,x/u
    return _shape(t,w,'rtl' if any('\u0600'<=c<='\u06ff' for c in t) else 'ltr')
def _shape(t,w,d):
    f,u,h,gs,o,cm=font(w);b=hb.Buffer();b.add_str(t);b.guess_segment_properties();b.direction=d
    hb.shape(h,b);x=0;G=[]
    for i,p in zip(b.glyph_infos,b.glyph_positions): G.append((o[i.codepoint],i.cluster,x+p.x_offset,p.y_offset));x+=p.x_advance
    return G,x/u
def width(t,z,w='k'): return shape(t.replace(T,''),w)[1]*z
def ink(t,z,w='k'):
    """أعلى وأسفل الحروف المرسومة، مقاسة من خط منتصف الكلمة"""
    G,_=shape(t,w);f=font(w);lo,hi=1e9,-1e9
    for g in G:
        p=BoundsPen(f[3]);f[3][g[0]].draw(p)
        if p.bounds: k=z/f[1];lo=min(lo,(p.bounds[1]+g[3])*k);hi=max(hi,(p.bounds[3]+g[3])*k)
    return (.34*z-hi,.34*z-lo) if hi>lo else (0,0)
def _area(P): return .5*float(np.sum(P[:,0]*np.roll(P[:,1],-1)-np.roll(P[:,0],-1)*P[:,1]))
_B=np.linspace(0,1,17)[1:,None]
def _contours(ops,P):
    """نقاط الحرف -> خطوط مغلقة"""
    j=0;R=[];c=[]
    for o in ops:
        if o=='moveTo':
            if len(c)>2: R.append(np.vstack(c))
            c=[P[j:j+1]];j+=1
        elif o=='lineTo': c.append(P[j:j+1]);j+=1
        elif o=='curveTo': a=c[-1][-1];b,d,e=P[j],P[j+1],P[j+2];c.append((1-_B)**3*a+3*(1-_B)**2*_B*b+3*(1-_B)*_B*_B*d+_B**3*e);j+=3
    if len(c)>1: R.append(np.vstack(c))
    return R
def fill(C,w,h,SS=4):
    """يملأ الخطوط بعدد الالتفاف (non-zero): تداخل الحروف يبقى ممتلئًا، والفراغات تبقى فراغات -> 0..1"""
    O=np.zeros((h,w),np.float32);C=[c for c in C if len(c)>2]
    if not C: return O
    A=np.vstack(C);B=np.vstack([np.roll(c,-1,0) for c in C]);x0,y0=max(0,int(A[:,0].min())-1),max(0,int(A[:,1].min())-1);x1,y1=min(w,int(A[:,0].max())+2),min(h,int(A[:,1].max())+2)
    if x1<=x0 or y1<=y0: return O
    A=(A-[x0,y0])*SS;B=(B-[x0,y0])*SS;W_,H_=(x1-x0)*SS,(y1-y0)*SS;up=A[:,1]>B[:,1];lo=np.where(up[:,None],B,A);hi=np.where(up[:,None],A,B);r0=np.clip(np.ceil(lo[:,1]-.5),0,H_).astype(int);n=np.clip(np.ceil(hi[:,1]-.5),0,H_).astype(int)-r0;k=n>0;lo,hi,r0,n,up=lo[k],hi[k],r0[k],n[k],up[k];i=np.repeat(np.arange(len(n)),n);r=r0[i]+np.arange(len(i))-np.repeat(np.cumsum(n)-n,n)
    x=lo[i,0]+(r+.5-lo[i,1])*((hi[:,0]-lo[:,0])/(hi[:,1]-lo[:,1]))[i];c=np.clip(np.ceil(x-.5),0,W_).astype(int);G=np.zeros((H_,W_+1),np.int8);np.add.at(G,(r,c),np.where(up,-1,1).astype(np.int8)[i]);m=(np.cumsum(G,1,dtype=np.int8)[:,:W_]!=0).astype(np.uint8)*255;O[y0:y1,x0:x1]=cv2.resize(m,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    return O
def light(cov,style,z):
    """تغطية 0..1 -> صورة ملونة مع التوهج حولها"""
    col,glow=STYLES[style];A=cov.astype(np.float32);out=np.array(col[::-1],np.float32)*A[...,None];al=A
    if glow:
        gc,k=glow
        for sg,g in((z*.05,.55),(z*.16,.42),(z*.42,.30)):
            q=max(1,int(sg/3));s=cv2.resize(A,(max(2,A.shape[1]//q),max(2,A.shape[0]//q)),interpolation=cv2.INTER_AREA);b=cv2.resize(cv2.GaussianBlur(s,(0,0),sg/q),(A.shape[1],A.shape[0]))*g*k;c=b*(1-al);out=out+np.array(gc[::-1],np.float32)*c[...,None];al=al+c
    return np.clip(np.dstack([out,al*255]),0,255).round().astype(np.uint8)
def _arrive(P,i,st,A,z2,shp):
    """كل حرف يدخل من ضباب خفيف ويرتفع لمكانه"""
    h,w=shp;c=np.zeros((h,w),np.float32)
    for j,p in enumerate(P):
        v=(i+1-j*st)/A
        if v<=0: continue
        p=p() if callable(p) else p
        if v<1:
            e=1-(1-v)**3;b=(1-e)*z2*.085
            if b>.4: p=cv2.GaussianBlur(p,(0,0),b)
            p=cv2.warpAffine(p,np.float32([[1,0,0],[0,1,(1-e)*z2*.30]]),(w,h))*min(1,v*2.2);c=c+p*(1-c)
        else: c=np.maximum(c,p)
    return c
class _Word:
    def __init__(s,t,z,style,dur,wt,Q=1.22,A=9):
        G,W=shape(t,wt);f=font(wt);z2=z*Q;pad=int(z2*(.75 if STYLES[style][1] else .32));w,h=int(W*z2+2*pad),int(z2*1.75+2*pad*.8);by=int(pad*.8+z2*1.12);k=z2/f[1];cl=sorted({g[1] for g in G});s.P=[]
        for c in cl:
            cs=[]
            for g in G:
                if g[1]==c: ops,p=_outline(wt,g[0]);cs+=_contours(ops,np.c_[pad+(p[:,0]+g[2])*k,by-(p[:,1]+g[3])*k]) if len(p) else []
            s.P.append(fill(cs,w,h))
        s.st=max(1,round(dur*FPS))/max(1,len(cl));s.n=int(math.ceil((len(cl)-1)*s.st))+A;s.A=A;s.z2=z2;s.style=style;s.shp=(h,w);s.q=1/Q;s.anc=(w/2,by-z2*.34);s.w=W*z;s._still=None
    def __call__(s,i):
        if i>=s.n:
            if s._still is None: s._still=light(functools.reduce(np.maximum,s.P),s.style,s.z2)
            return s._still
        return light(_arrive(s.P,i,s.st,s.A,s.z2,s.shp),s.style,s.z2)
@functools.lru_cache(maxsize=40)
def word(t,z,style='w',dur=.34,wt='s'): return _Word(t,z,style,dur,wt)
# ---------------------------------------------------------------- المد
def _outline(w,g):
    r=DecomposingRecordingPen(font(w)[3]);font(w)[3][g].draw(r);ops,pts=[],[];st=None
    for o,v in r.value:
        if o=='qCurveTo':                                              # منحنيات TrueType -> نقاط مفردة
            v=list(v)
            if v[-1] is None: v=v[:-1]+[((v[0][0]+v[-2][0])/2,(v[0][1]+v[-2][1])/2)]
            P0=pts[-1]
            for j in range(len(v)-1):
                c=v[j];e=v[-1] if j==len(v)-2 else ((v[j][0]+v[j+1][0])/2,(v[j][1]+v[j+1][1])/2);ops.append('curveTo');pts+=[(P0[0]+2/3*(c[0]-P0[0]),P0[1]+2/3*(c[1]-P0[1])),(e[0]+2/3*(c[0]-e[0]),e[1]+2/3*(c[1]-e[1])),e];P0=e
            continue
        if o=='moveTo': st=v[0]
        if o=='closePath' and ops and ops[-1]=='lineTo' and abs(pts[-1][0]-st[0])<.6 and abs(pts[-1][1]-st[1])<.6: ops.pop();pts.pop()
        ops.append(o);pts+=list(v)
    return ops,np.array(pts,float).reshape(-1,2)
def _levels(a,b,w):
    """عرض الكلمة عند كل طول، ونقاط كل حرف عند كل طول: الحركة بينها خطية"""
    if (a,b,w) in _LV: return _LV[(a,b,w)]
    u=font(w)[1];R=[]
    for n in range(1,6):
        G,W_=shape(a+T*n+b,w);O=[]
        for g in G: ops,P=_outline(w,g[0]);O.append((g[0].split('_kashida')[0],g[1],ops,P+[g[2],g[3]] if len(P) else P))
        if not R or W_*u-R[-1][0]>20: R.append((W_*u,O))
    B=R[0][1];ok=[r for r in R if [q[0] for q in r[1]]==[q[0] for q in B] and [q[2] for q in r[1]]==[q[2] for q in B]];tat=font(w)[5].get(0x640);cl=sorted({q[1] for q in B})
    if len(ok)>1 and not any(q[0]==tat for q in B):                     # الخط له مدّات مرسومة
        e=np.array([r[0] for r in ok]);out=(e,[(cl.index(q[1]),q[2],np.stack([r[1][i][3] for r in ok])) for i,q in enumerate(B)],len(cl),e[0]-110)
    else:                                                                # وصل منحني نرسمه بين الحرفين
        G,W_=shape(a+T+b,w);W0=W_*u;bp=BoundsPen(font(w)[3]);font(w)[3][tat].draw(bp);x0,y0,x1,y1=bp.bounds or(0,0,200,120);i=[g[0] for g in G].index(tat);gx=G[i][2];adv=(G[i+1][2] if i+1<len(G) else W0)-gx;S=(.12,14.);e=np.array([W0+adv*(q-1) for q in S]);rk={c:j for j,c in enumerate(sorted({g[1] for g in G if g[0]!=tat}))};N=24;v=np.linspace(0,1,N);O=[];sgn=None
        for j,g in enumerate(G):
            if g[0]==tat: O.append(None);continue
            ops,P=_outline(w,g[0])
            if sgn is None and len(P)>3: sgn=np.sign(_area(P))
            O.append((rk[g[1]],ops,np.stack([P+[g[2]+(adv*(q-1) if g[2]>gx+1 else 0),g[3]] for q in S]) if len(P) else np.zeros((2,0,2))))
        Q=[]
        for q in S: L=adv*q;X=gx-6+(L+12)*v;sag=-(v*(1-v))**2*16*L*.038;P=np.r_[np.c_[X,y0+sag],np.c_[X[::-1],(y1+sag)[::-1]]];Q.append(P if np.sign(_area(P))==(sgn or 1) else P[::-1])
        O[i]=(rk.get(max([g[1] for g in G if g[1]<G[i][1]] or [0]),0),['moveTo']+['lineTo']*(2*N-1)+['closePath'],np.stack(Q));out=(e,O,len(rk),e[0])
    _LV[(a,b,w)]=out;return out
def least(t,z,w='k'): a,b=t.split(T,1);return _levels(a,b.replace(T,''),w)[3]*z/font(w)[1]
class _Madd:
    """عرض الكلمة بالبكسل = width(t) في كل إطار"""
    def __init__(s,t,z,style,width,n0,n1,dur,wt,Q=1.15,A=9):
        a,b=t.split(T,1);b=b.replace(T,'');s.L=_levels(a,b,wt);s.k=z*Q/font(wt)[1];s.Q=Q;s.V=[[max(width((n+u)/FPS),s.L[3]*z/font(wt)[1]) for u in np.linspace(-.28,.28,13)] for n in range(n0,n1)];s.w=max(max(v) for v in s.V);z2=z*Q;pad=int(z2*(.75 if STYLES[style][1] else .32));s.shp=(int(z2*1.9+2*pad*.8),int(s.w*Q+2*pad));s.by=int(pad*.8+z2*1.12);s.z2=z2;s.style=style;s.A=A;s.st=max(1,dur*FPS)/s.L[2];s.q=1/Q;s.anc=(s.shp[1]/2,s.by-z2*.34)
    def cov(s,W_,c=None,SS=4):
        h,w=s.shp;Q=[];e,O,_,_2=s.L;U=W_*s.Q/s.k;i=int(np.clip(np.searchsorted(e,U)-1,0,len(e)-2));f=(U-e[i])/(e[i+1]-e[i])
        for r,ops,P in O:
            if (c is None or r==c) and P.shape[1]: p=P[i]+(P[i+1]-P[i])*f;Q+=_contours(ops,np.c_[w/2-W_*s.Q/2+p[:,0]*s.k,s.by-p[:,1]*s.k])
        return fill(Q,w,h,SS)
    def __call__(s,i):
        v=s.V[min(i,len(s.V)-1)];N=s.L[2]
        if (i+1-(N-1)*s.st)/s.A>=1: sp=abs(v[-1]-v[0]);m=1 if sp<1.5 else 5 if sp<12 else 13;c=sum(s.cov(v[j],None,4 if m<13 else 2) for j in(np.linspace(0,12,m).round().astype(int) if m>1 else [6]))/m
        else: c=_arrive([(lambda j=j:s.cov(v[6],j)) for j in range(N)],i,s.st,s.A,s.z2,s.shp)
        return light(c,s.style,s.z2)
def madd_word(t,z,style,width,t0,t1,dur,wt='k'): return _Madd(t,z,style,width,int(round(t0*FPS)),int(round(t1*FPS)),dur,wt)
