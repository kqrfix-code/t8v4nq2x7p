"""Motion graphics that live inside the miniature film. from motion import *   (it brings kit with it)
Everything is tied to the voice: words come with their own second (align.py), lines and numbers grow and leave, nothing just appears.
Positions are pixels of a 1920x1080 picture; p = a point (x,y,z) of the 3-D world, the graphic follows it while the camera moves.
  say       the spoken line, word by word on its exact time. *key* = the one strong word. ـ = the letter that stretches with the voice
  world_say the same words standing inside the set: actors pass in front of them, the lens blurs them
  count     a number that rolls like a meter        compare  bars that grow against each other
  callout   a dot on the object, a line, its name   measure  a dimension between two points
  lasso     a marker circle round something         trail    a path that draws itself (orbit, route, fuel)
  years     the road of years, moving to the next   steps    a list ticked while it is said
  chain     cause, then result, then result         focus    the world steps back so a graphic can speak
  Split     two places side by side"""
from kit import *
from palette import INK,PAPER
import typo as Y, re, functools, hashlib
from clean import clean
class _Clean:   # every word on screen passes here
    def sub(s,_,x): return clean(x)
MARKS=_Clean(); _hx=lambda c:tuple(int(c.lstrip('#')[i:i+2],16) for i in (0,2,4))
def _lum(c): return float(np.dot([(q/255)**2.2 for q in _hx(c)],(.2126,.7152,.0722)))
def readable(c,on=INK,need=4.6): # the hero colour, lifted only as far as it must be to read as type on dark
    q=np.array(_hx(c),float)
    while (max(_lum('#%02x%02x%02x'%tuple(int(x) for x in q)),_lum(on))+.05)/(min(_lum('#%02x%02x%02x'%tuple(int(x) for x in q)),_lum(on))+.05)<need: q=q+(255-q)*.04
    return '#%02X%02X%02X'%tuple(int(x) for x in q)
HERO_T=readable(HERO)
# ================================================================ the visual system: one place for every size, weight, colour, distance and speed. Change it here, never in a shot
class DS:
    RIGHT,LEFT,TOP,BOTTOM=1800,120,110,960       # the safe frame. Type hangs from RIGHT, numbers and names share one edge
    HAIR,THIN,MAIN=1.6,2.2,3.4                   # three line weights and no other: guide, pointer, hero path
    IN,OUT,STEP=.55,.26,.05                      # enter slow and soft, leave quick, neighbours 0.05 s apart
    QUIET=.82                                    # secondary type is the same warm white at 82 %, never grey
    HALO=.36                                     # soft dark under light type
def _sty(col,halo=.55): # halo = soft dark around light letters, so they read over any picture
    k=f'{col}{halo}'; r,g,b=_hx(col); Y.STYLES.setdefault(k,((b,g,r),((0,0,0),halo) if halo else None)); return k   # typo works in b,g,r: given reversed it returns r,g,b
def _ov(v,f): v.ov.append((f,0,0,{}))
def _img(v,a,x,y,**k): v.ov.append((a,x,y,k))
def _note(v,s,x0,y,w,z,col,a): v.__dict__.setdefault('tx',[]).append((s,x0,y-z*.62,x0+w,y+z*.62,col,a,len(v.ov)-1))   # remembered for layout.py
@functools.lru_cache(400)
def txt(s,z,col=PAPER,wt='s',halo=.45): # still text -> (picture, width)
    w=Y._Word(MARKS.sub('',s),z,_sty(col,halo),.1,wt,Q=1.); return w(w.n),w.w,(w.anc[0]/w.shp[1],w.anc[1]/w.shp[0])
def put(v,s,x,y,z,col=PAPER,al='r',wt='s',alpha=1.,halo=DS.HALO,clip=None,scale=1.,dy=0.): # still text at a baseline-middle point. al r|c|l
    if alpha<=.004 or not s: return 0
    im,w,a=txt(s,z,col,wt,halo); ax=a[0]+{'r':.5,'c':0,'l':-.5}[al]*w/im.shape[1]; _img(v,im,x,y+dy,anchor=(ax,a[1]),alpha=alpha,clip=clip,scale=scale); _note(v,s,x-{'r':1.,'c':.5,'l':0.}[al]*w,y+dy,w,z,col,alpha); return w*scale
# ---------------------------------------------------------------- vector lines, drawn smooth at any size
def _mask(im,P,draw): # small supersampled area around the shape
    k=core.H/1080; P=np.asarray(P,float)*k; H_,W_=im.shape[:2]; pad=int(14*k)+3; x0,y0=np.maximum(np.floor(P.min(0)).astype(int)-pad,0); x1,y1=np.minimum(np.ceil(P.max(0)).astype(int)+pad,(W_,H_))
    if x1<=x0 or y1<=y0: return None
    S_=2 if (x1-x0)*(y1-y0)>9e5 else 3; m=np.zeros(((y1-y0)*S_,(x1-x0)*S_),np.uint8); draw(m,np.round((P-[x0,y0])*S_*16).astype(np.int32),k*S_); return cv2.resize(m,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA),x0,y0
def _mix(im,q,col,a):
    if q is None: return im
    m,x0,y0=q; d=im[y0:y0+m.shape[0],x0:x0+m.shape[1]]; m=(m.astype(np.float32)*(a/255))[...,None]; d[:]=(d*(1-m)+np.array(_hx(col),np.float32)*m+.5).astype(np.uint8); return im
def line(v,P,w=DS.THIN,col=PAPER,a=1.,shadow=.22):
    P=np.asarray(P,float)
    if len(P)<2 or a<=.004: return
    def f(im):
        def d(m,q,k,g=0.): cv2.polylines(m,[q.reshape(-1,1,2)],False,255,max(1,int(round((w+g)*k))),cv2.LINE_AA,4)
        if shadow:
            q=_mask(im,P+[0,2.],lambda m,q,k:d(m,q,k,3.))
            if q: q=(cv2.GaussianBlur(q[0],(0,0),max(.6,2.2*core.H/1080)),q[1],q[2]); im=_mix(im,q,'#05070A',a*shadow)
        return _mix(im,_mask(im,P,d),col,a)
    _ov(v,f)
def shape(v,P,col,a=1.):
    P=np.asarray(P,float)
    if a>.004: _ov(v,lambda im:_mix(im,_mask(im,P,lambda m,q,k:cv2.fillPoly(m,[q],255,cv2.LINE_AA,4)),col,a))
def box(v,x,y,w,h,col,a=1.,r=0):
    if w<=.5 or h<=.5: return
    r=min(r,w/2,h/2); shape(v,[(x,y),(x+w,y),(x+w,y+h),(x,y+h)] if r<=0 else [(cx+r*math.cos(q),cy+r*math.sin(q)) for cx,cy,s in ((x+w-r,y+r,-90),(x+w-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)) for q in np.radians(np.linspace(s,s+90,7))],col,a)
def dot(v,x,y,r,col,a=1.,ring=0): P=[(x+r*math.cos(q),y+r*math.sin(q)) for q in np.linspace(0,2*math.pi,49)]; line(v,P,ring,col,a,0) if ring else shape(v,P,col,a)
def part(P,k): # the first k (0..1) of a path
    P=np.asarray(P,float)
    if len(P)<2: return P
    L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
    if L[-1]<=1e-9: return P[:1]
    q=clamp(k)*L[-1]; n=int(np.searchsorted(L,q)); return np.vstack([P[:max(1,n)],[np.interp(q,L,P[:,j]) for j in range(P.shape[1])]])
def on(v,p): # world point -> picture point (or None behind the lens)
    x,y,z=v.project(p); k=1080/core.H; return (x*k,y*k) if z>.02 else None
def focus(v,t,a,b,k=.62,blur=16,col=INK,din=.5): # the picture softens and steps back
    q=bump(t,a,a+din,b-.4,b)
    if q<=.01: return
    def f(im):
        s=max(1,int(4*core.H/1080)); H_,W_=im.shape[:2]; m=cv2.resize(cv2.GaussianBlur(cv2.resize(im,(W_//s,H_//s),interpolation=cv2.INTER_AREA),(0,0),max(.4,blur*q*core.H/1080/s)),(W_,H_)); m=cv2.addWeighted(im,1-min(1,q*1.6),m,min(1,q*1.6),0); return cv2.addWeighted(m,1-k*q,np.full_like(m,_hx(col)),k*q,0)
    v.ov.insert(0,(f,0,0,{}))
def scrim(v,side='r',k=.62,w=.62): # quiet dark behind type on one side: r l t b. It keeps the colour of the place, only deeper
    k=min(1.,k*1.35)   # deepens the colour that is there, so a sky stays blue
    def f(im):
        H_,W_=im.shape[:2]; n=W_ if side in'rl' else H_; u=np.linspace(0,1,n); u=u if side in'rb' else 1-u; g=np.clip((u-(1-w))/w,0,1); g=(k*g*g*(3-2*g)).astype(np.float32); g=g[None,:,None] if side in'rl' else g[:,None,None]; z=im.astype(np.float32); return (z*(1-g*(1-z*(.94/255)))*(1-.22*g)+.5).astype(np.uint8)
    v.ov.insert(0,(f,0,0,{}))
def veil(v,x0,y0,x1,y1,k=.36): # a soft local shade under a word on a bright picture. It deepens the colour that is there (a sky stays blue), so no box, no smoke, no edge
    k=min(1.,k*1.9)
    def f(im):
        H_,W_=im.shape[:2]; q=core.H/1080; cx,cy=(x0+x1)/2*q,(y0+y1)/2*q; sx,sy=((x1-x0)/2+330)*q,((y1-y0)/2+300)*q; a,b=max(0,int(cx-sx)),max(0,int(cy-sy)); c,d=min(W_,int(cx+sx)),min(H_,int(cy+sy))
        if c-a<4 or d-b<4: return im
        X=(np.arange(a,c)-cx)/sx; Y_=(np.arange(b,d)-cy)/sy; h=lambda u:(1-np.clip(np.abs(u),0,1)**2)**2; m=(k*h(X)[None,:]*h(Y_)[:,None]).astype(np.float32)[...,None]
        z=im[b:d,a:c].astype(np.float32); im[b:d,a:c]=(z*(1-m*(1-z/255*.92))*(1-.12*m)+.5).astype(np.uint8); return im
    k>.01 and _ov(v,f)
# ---------------------------------------------------------------- the spoken line
_nm=lambda w:re.sub('[أإآٱ]','ا',TM._n(w)).replace('ى','ي').replace('ة','ه')
@functools.lru_cache(500)
def _match(i,rows): # every shown word finds its own second in the voice. Shown words must be spoken words, in order; some may be left out
    q=TM.ws(i); k=0; o=[]
    for r in rows:
        L=[]; key=False
        for w in r.split():
            s=w.startswith('*'); e=w.rstrip('،.؟:').endswith('*') and len(w)>1; key=key or s; n=_nm(w.replace('*',''))
            j=next((j for j in range(k,len(q)) if _nm(q[j][0])==n),None) or next((j for j in range(k,len(q)) if n and n in _nm(q[j][0])),None) if not(k<len(q) and _nm(q[k][0])==n) else k
            if j is None: raise ValueError(f'line {i}: "{w}" is not spoken there. The voice says: {TM.TXT[i]}')
            L.append((MARKS.sub('',w.replace('*','')),key,q[j][1],q[j][2])); k=j+1; key=key and not e
        o.append(tuple(L))
    return tuple(o)
def _layout(i,rows,size,big,wt):
    R=[]; 
    for r in _match(i,tuple(rows)):
        z=size*(big if all(w[1] for w in r) else 1.); f='k' if all(w[1] for w in r) else wt; R.append((z,f,[(s,k,a,b,(Y.least(s,z,f) if Y.T in s else Y.width(s,z,f))) for s,k,a,b in r]))
    return R
def say(v,t,i,rows,x=1800,y=430,b=None,size=92,al='r',col=PAPER,hero=HERO_T,big=1.95,gap=1.34,wt='s',halo=DS.HALO,lead=.07,stretch=1.45,snd=True,rule=True):
    """say(v,t,5,['لم يكن فيها','*أحـد*']): line 5, two rows. A row that is all *key* is bigger. b = when it leaves (default: just after the line ends)"""
    b=TM.Z(i)+.55 if b is None else b; R=_layout(i,rows,size,big,wt)
    if t<R[0][2][0][2]-.3 or t>b+.35: return
    if rule and al=='r' and len(R)>1: # one thin upright line ties the rows: it grows while they arrive
        h=sum((R[n-1][0]+R[n][0])/2*gap for n in range(1,len(R))); y0,y1=y-R[0][0]*.46,y+h+R[-1][0]*.50; ta=R[0][2][0][2]-.1; k=eout(t,ta,max(ta+.6,R[-1][2][0][2]+.3),3); o_=1-ein(t,b,b+DS.OUT,2); line(v,[(x+30,y0),(x+30,y0+(y1-y0)*k)],DS.THIN,hero,o_)
    if R: # shade under the block, only as deep as it must be
        H=sum((R[n-1][0]+R[n][0])/2*gap for n in range(1,len(R))); Wm=max(sum(w[4] for w in L)+z*.27*(len(L)-1) for z,f,L in R); X0={'r':x-Wm,'c':x-Wm/2,'l':x}[al]; veil(v,X0,y-R[0][0]*.6,X0+Wm,y+H+R[-1][0]*.6,.40*eout(t,R[0][2][0][2]-.2,R[0][2][0][2]+.5,3)*(1-ein(t,b,b+DS.OUT,2)))
    cy=y
    for n,(z,f,L) in enumerate(R):
        if n: cy+=(R[n-1][0]+z)/2*gap
        sp=z*.27; W_=sum(w[4]*(stretch if Y.T in w[0] else 1) for w in L)+sp*(len(L)-1); cx={'r':x,'c':x+W_/2,'l':x+W_}[al]; o=ein(t,b+.04*n,b+.04*n+.24,2)
        for s,k,a,e,w in L:
            q=round((a-lead)*30)/30; w1=w*(stretch if Y.T in s else 1); c=hero if k else col
            if t>=q-1e-6 and o<1:
                if snd: ev('key' if k else 'word',a,cx/960-1)
                e_=round(max(e,a+.35)+.5,2); wn=w+(w1-w)*eio5(t,q+.05,e_)   # the first letter stays where it is, the word grows to the left
                if Y.T in s: g=_madd(s,round(z,1),_sty(c,halo),q,e_,w,w1,f)
                else: g=Y.word(s,round(z,1),_sty(c,halo),round(min(.30,.07+.03*len(s)),2),f)
                _img(v,g(int(round((t-q)*30))),cx-(wn if Y.T in s else w)/2,cy-26*o,anchor=(g.anc[0]/g.shp[1],g.anc[1]/g.shp[0]),scale=g.q,alpha=1-o); _note(v,s,cx-wn,cy-26*o,wn,z*.9,c,(1-o)*seg(t,q,q+.3))
            cx-=w1+sp
@functools.lru_cache(60)
def _madd(s,z,sty,a,b,w0,w1,f): return Y.madd_word(s,z,sty,lambda q:w0+(w1-w0)*eio5(q,a+.05,b),a,b+.1,.26,f)
def world_say(v,t,i,rows,x,y,z,h=.30,b=None,ry=0.,rx=0.,col=PAPER,hero=HERO_T,al='c',big=1.6,gap=1.25,wt='k',k=1.,rise=.10,lead=.07):
    """type that stands in the set: h = letter size in metres. Dolls in front of it cover it"""
    b=TM.Z(i)+.6 if b is None else b; R=_layout(i,rows,100.,big,wt)
    if t<R[0][2][0][2]-.3 or t>b+.35: return
    B=T(x,y,z)@RY(ry)@RX(rx); cy=0.
    for n,(sz,f,L) in enumerate(R):
        if n: cy-=(R[n-1][0]+sz)/2*gap*h/100
        W_=(sum(w[4] for w in L)+sz*.27*(len(L)-1))*h/100; cx={'r':0.,'c':W_/2,'l':W_}[al]
        for s,ky,a,e,w in L:
            q=eout(t,a-lead,a-lead+.45,4)*(1-ein(t,b+.04*n,b+.04*n+.25,2)); m,(iw,ih),an=_wordmat(MARKS.sub('',s).replace(Y.T,''),sz,f,hero if ky else col,k); u=h/100
            if q>.004: ev('key' if ky else 'word',a,0.); v.add(D['quad'],B@T(cx-w*u/2+(.5-an[0])*iw*u,cy-rise*(1-q)-(.5-an[1])*ih*u,0)@S(iw*u,ih*u,1),[m],alpha=q,layer=2+n%2)
            cx-=(w+sz*.27)*u
@functools.lru_cache(200)
def _wordmat(s,z,f,col,k):
    im,w,a=txt(s,z*2.,'#FFFFFF',f,0); n='ty_'+hashlib.md5(f'{s}{z}{f}'.encode()).hexdigest()[:10]; q=np.full(im.shape,255,np.uint8); q[...,3]=im[...,3]; yy,xx=np.nonzero(q[...,3]>2); y0,y1,x0,x1=max(0,yy.min()-6),yy.max()+7,max(0,xx.min()-6),xx.max()+7; H0,W0=q.shape[:2]; q=q[y0:y1,x0:x1]; a=((a[0]*W0-x0)/q.shape[1],(a[1]*H0-y0)/q.shape[0]); im=q; tex(n,q); m=mat(n+col+str(k),'#000000',n,lit=0,spec=0,f0=0,rough=5,em=col,emk=k,two=1); CAST[m]=False; return m,(im.shape[1]/2,im.shape[0]/2),a
# ---------------------------------------------------------------- numbers
def count(v,t,a,b,n0,n1,x,y,size=190,unit='',col=PAPER,out=None,al='r',wt='n',ease=eio5,sep=True,usize=None):
    """a meter: every digit rolls. from n0 to n1 between a and b, leaves at out"""
    o=0. if out is None else ein(t,out,out+.25,2); i_=eout(t,a-.25,a+.1,3)*(1-o)
    if i_<=.004: return
    if a<=t<=b: ev('count',a,b)
    f_=lambda q:n0+(n1-n0)*ease(q,a,b); x_=f_(t); fast=abs(f_(t+1/30)-x_)>.45; x_=round(x_) if fast else x_; unit=unit(int(x_)) if callable(unit) else unit
    nd=max(len(str(int(n0))),len(str(int(n1)))); dw=max(Y.width(str(d),size,wt) for d in range(10))*1.02; cw=size*.16; us=usize or size*.36; uw=Y.width(unit,us,'s')+size*.16 if unit else 0
    show=[clamp(x_-(10**d-1)) if d else 1. for d in range(nd)]; tot=sum(dw*q for q in show)+(sum(cw*show[d] for d in range(3,nd,3)) if sep else 0)+uw; L={'r':x-tot,'c':x-tot/2,'l':x}[al]; yy=y+26*(1-i_); half=size*.56; X=L+tot
    veil(v,L,yy-size*.6,L+tot,yy+size*.6,.42*i_)
    if unit: put(v,unit,L+uw-size*.16,yy+size*.19,us*.92,PAPER,'r','s',i_*DS.QUIET)   # Arabic: the unit stands to the left of the number
    for d in range(nd):
        if show[d]<=.01: continue
        if sep and d and d%3==0: X-=cw*show[d]
        lo=int(x_//10**d); f=x_%1. if d==0 else clamp(x_%10**d-(10**d-1)); c=(0,yy-half,1920,yy+half)
        for j,off in ((lo%10,f),((lo+1)%10,f-1)):
            if abs(off)<.98: put(v,str(j),X-dw*show[d]/2,yy-off*size*1.12,size,col,'c',wt,i_*show[d]*(1-abs(off))**.7,clip=c)
        X-=dw*show[d]
ar_unit=lambda one,two,few,many:lambda n:one if n==1 else two if n==2 else few if 3<=n%100<=10 or n==0 else many   # Arabic counting: count(...,unit=DAYS)
DAYS=ar_unit('يوم','يومان','أيام','يوماً'); YEARS=ar_unit('سنة','سنتان','سنوات','سنة')
def compare(v,t,rows,x=DS.RIGHT,y=380,w=1150,h=None,gap=170,out=None,col=PAPER,size=50):
    """rows=[(name, value, shown text, time, colour)]: name at the right, number at the left, one slim rounded bar under both. Bars grow from the right, the longest fills w"""
    m=max(r[1] for r in rows); o=0. if out is None else ein(t,out,out+DS.OUT,2); h=12
    for i,(n,val,s,a,c) in enumerate(rows):
        k=eout(t,a,a+1.0,4); al=seg(t,a-.15,a+.2)*(1-o); yy=y+i*max(gap,size*2.9)
        if al<=0: continue
        ev('bar',a,.4); L=max(h,w*val/m*k); q=1-eout(t,a-.15,a+DS.IN,4); box(v,x-w,yy+h/2-1,w,2,col,.16*al,1); box(v,x-L,yy,L,h,c,al,h/2); put(v,n,x,yy-size*.80+18*q,size,col,'r','s',al); put(v,s,x-w,yy-size*.92+18*q,size*1.35,readable(c) if c!=PAPER else PAPER,'l','n',al*seg(k,.25,.7))
def gauge(v,t,a,b,val,x,y,r=150,label='',col=HERO,out=None,of=100): # a share as one thin ring that closes, the number inside
    o=0. if out is None else ein(t,out,out+DS.OUT,2); k=eio5(t,a,b); al=seg(t,a-.1,a+.25)*(1-o)
    if al<=0: return
    ev('ink',a,.3); P=lambda u:[(x+r*math.sin(q),y-r*math.cos(q)) for q in np.linspace(0,-2*math.pi*u,max(3,int(90*u)))]; line(v,P(1.),DS.THIN,PAPER,.22*al,0); val*k>.2 and line(v,P(val/of*k),7,col,al,0); e=P(max(.003,val/of*k))[-1]; dot(v,*e,8,col,al); put(v,f'{val*k:.0f}',x,y-(r*.10 if label else 0),r*.74,PAPER,'c','n',al); label and put(v,label,x,y+r*.42,r*.22,PAPER,'c','s',al*DS.QUIET)
def field(v,t,a,b,n,x,y,of=100,cols=10,p=34,r=8,col=HERO,out=None): # n of `of` small round lights, exact. (x,y) = top right corner
    o=0. if out is None else ein(t,out,out+DS.OUT,2)
    for i in range(of): c,q=i%cols,i//cols; f=eout(t,a-.3+.006*i,a+.006*i,3)*(1-o); g=back(t,a+(b-a)*i/max(1,n),a+(b-a)*i/max(1,n)+.3,1.6) if i<n else 0.; f>.02 and dot(v,x-c*p-r,y+q*p+r,r*(.55+.45*g),col if g>.02 else PAPER,f*(.22+.78*min(1,g)) if i<n else .22*f)
def stat(v,t,a,b,num,label,x=DS.RIGHT,y=330,size=170,col=HERO_T): # small quiet label, thin line, one big number: the standard way to show a figure that is not counted up
    if t<a or t>b+.3: return
    ev('key',a,x/960-1); q=eout(t,a,a+DS.IN,4); o=ein(t,b,b+DS.OUT,2); A_=q*(1-o); put(v,label,x,y-size*.92+16*(1-q),size*.27,PAPER,'r','s',A_*DS.QUIET); line(v,[(x,y-size*.66),(x-size*1.5*eio5(t,a,a+.8),y-size*.66)],DS.HAIR,PAPER,.5*(1-o)); put(v,num,x,y+34*(1-q)-16*o,size,col,'r','n',A_,clip=(0,y-size*.62,1920,1080))
# ---------------------------------------------------------------- lines that explain the object
def callout(v,t,a,b,p,name,sub='',dx=230,dy=-150,col=PAPER,acc=HERO,size=50):
    """a small open ring on the object, a hairline grows out of it, the name rises from the line"""
    q=on(v,p)
    if q is None or t<a or t>b+.3: return
    ev('call',a,q[0]/960-1); o=ein(t,b,b+DS.OUT,2); A_=1-o; x,y=q; r=eout(t,a,a+.35,3); dot(v,x,y,3.6*r,acc,A_); dot(v,x,y,11*r,acc,A_,DS.THIN); u=seg(t,a+.25,a+1.15); 0<u<1 and dot(v,x,y,11+26*(1-(1-u)**3),acc,A_*(1-u)*.6,DS.HAIR)
    s=1 if dx>0 else -1; sg=size*.60; w=max(Y.width(MARKS.sub('',name),size,'k'),Y.width(MARKS.sub('',sub),sg,'r') if sub else 0)+10
    dx=next((dx*k for k in (1,.7,.45,.25) if 60<x+dx*k+s*w<1860),None) or -dx; s=1 if dx>0 else -1   # near the edge the line gets shorter, only then it turns round
    if y+dy-size*1.3<40: dy=-dy
    e=(x+dx,y+dy); d=math.hypot(dx,dy); p0=(x+dx/d*12,y+dy/d*12); line(v,part([p0,e,(e[0]+s*w,e[1])],eio5(t,a+.05,a+.75)),DS.HAIR,col,A_*.85)
    X=e[0]+(w if s>0 else 0)-2; veil(v,X-w,e[1]-size*1.2,X,e[1]+(sg*1.4 if sub else 0),.34*A_*seg(t,a+.2,a+.7)); k=eout(t,a+.40,a+.95,4); put(v,name,X,e[1]-size*.64+size*.9*(1-k),size,col,'r','k',A_*k,clip=(0,0,1920,e[1]-3)); sub and put(v,sub,X,e[1]+sg*.95-sg*.7*(1-eout(t,a+.55,a+1.05,4)),sg,readable(acc),'r','s',A_*seg(t,a+.55,a+.85),clip=(0,e[1]+3,1920,1080))
def measure(v,t,a,b,p0,p1,label,off=46,col=PAPER,size=44): # off = pixels away from the object, to the left of p0->p1
    q0,q1=on(v,p0),on(v,p1)
    if not q0 or not q1 or t<a or t>b+.3: return
    ev('call',a,q0[0]/960-1); q0,q1=np.array(q0),np.array(q1); d=(q1-q0)/max(1.,np.linalg.norm(q1-q0)); n=np.array([d[1],-d[0]]); A_=1-ein(t,b,b+DS.OUT,2); k=eio5(t,a,a+.8)/2; c=(q0+q1)/2+n*off; h=(q1-q0)*k; line(v,[c-h,c+h],DS.THIN,HERO,A_)
    for e in (c-h,c+h): dot(v,*e,5,HERO,A_*seg(t,a+.1,a+.3))
    j=eout(t,a+.4,a+.95,4); m=c+n*(size*.95 if abs(n[1])>.5 else size*.6); al='c' if abs(n[1])>.5 else ('l' if n[0]>0 else 'r'); put(v,label,m[0],m[1]-n[1]*18*(1-j),size,col,al,'s',A_*j)
def lasso(v,t,a,b,p,rx=130,ry=None,col=HERO,w=DS.MAIN,seed=0,d=.8): # a fine pen circle, never perfect
    q=on(v,p); ry=ry or rx*.8
    if q is None or t<a or t>b+.25: return
    ev('ink',a,q[0]/960-1); g=np.random.RandomState(seed+3); u=np.linspace(0,1,90); th=-2.2-u*2*math.pi*1.13; f=1+.05*np.sin(th*2+g.rand()*6)+.03*np.sin(th*3+g.rand()*6)+.07*u; P=np.stack([q[0]+rx*f*np.cos(th),q[1]+ry*f*np.sin(th)],1); line(v,part(P,eio(t,a,a+d)),w,col,1-ein(t,b,b+.25,2))
def trail(v,t,a,b,pts,col=HERO,w=DS.MAIN,head=True,out=None,dash=False):
    """a 3-D path that draws itself from a to b: a fine line stays, a brighter and thicker stretch travels at its front and fades behind it"""
    if t<a: return
    ev('ink',a,0.); w=min(w,DS.MAIN+1.2); A_=1. if out is None else 1-ein(t,out,out+.3,2); k=eio5(t,a,b); P=part(pts,k); q=[on(v,p) for p in P]; run=[]; R=[]
    for z in q+[None]:
        if z is None: len(run)>1 and R.append(run); run=[]
        else: run.append(z)
    for r in R: line(v,r,w*.62,col,A_*.80)
    if head and R and q[-1]:
        g=1-seg(t,b,b+.5); r=np.array(R[-1]); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(r,axis=0),axis=1))]
        if g>0 and L[-1]>4:
            for f,c in ((.30,.25),(.18,.45),(.08,.9)): u=np.linspace(max(0,L[-1]-f*max(L[-1],260)),L[-1],24); line(v,np.c_[np.interp(u,L,r[:,0]),np.interp(u,L,r[:,1])],w*(.8+.6*c),col,A_*g*c,0)
        dot(v,*q[-1],w*1.25,PAPER,A_); dot(v,*q[-1],w*2.6,col,A_,DS.THIN)
# ---------------------------------------------------------------- time, lists, causes
def years(v,t,a,b,L,i0,i1,y=560,x0=1640,x1=280,size=210,col=PAPER,move=None):
    """the road of years: L=['1935','1969',...] runs right to left. The marker travels from i0 to i1 and the year grows. Put focus() under it"""
    if t<a or t>b+.3: return
    A_=seg(t,a,a+.25)*(1-ein(t,b,b+.28,2)); m0,m1=move or (a+.45,a+1.35); f=[int(q) for q in L]; X=[x0+(x1-x0)*((q-f[0])/(f[-1]-f[0])*.45+j/max(len(L)-1,1)*.55) if len(L)>1 else (x0+x1)/2 for j,q in enumerate(f)]; k=eio5(t,m0,m1); xm=X[i0]+(X[i1]-X[i0])*k; ev('go_year',m0,m1); e=eio(t,a,a+.6)
    line(v,[(x0+70,y),(x0+70+(x1-x0-140)*e,y)],DS.HAIR,col,A_*.45); line(v,[(X[0],y),(xm,y)],DS.MAIN,HERO,A_*seg(e,.3,1.))
    for j,q in enumerate(X):
        c=eout(e,j/len(X)*.7,j/len(X)*.7+.3,3); near=clamp(1-abs(q-xm)/90); line(v,[(q,y-10*c),(q,y+10*c)],DS.THIN,col,A_*(.9 if q>=xm-2 else .5)); put(v,L[j],q,y+58,38,col,'c','s',A_*c*(.85 if q>=xm-2 else .45)*(1-near*.0))
    dot(v,xm,y,8,HERO,A_); dot(v,xm,y,18,HERO,A_,DS.THIN); r=int(round(f[i0]+(f[i1]-f[i0])*eio5(t,m0,m1+.1))); put(v,str(r),clamp((xm-420)/1080)*1080+420,y-185,size,col,'c','n',A_)
def steps(v,t,rows,x=DS.RIGHT,y=330,gap=112,size=56,out=None,col=PAPER,acc=HERO):
    """rows=[(text, second)]: a fine upright line, a ring for every step that fills when it is said"""
    o=0. if out is None else ein(t,out,out+DS.OUT,2); n=len(rows); e=y+(n-1)*gap; k_=[eout(t,a-.1,a+.5,3) for _,a in rows]; L=y+gap*(sum(k_)-1) if sum(k_)>1 else y; t>rows[0][1]-.1 and line(v,[(x,y),(x,min(e,L))],DS.HAIR,col,.5*(1-o))
    for i,(s,a) in enumerate(rows):
        if t<a-.1: continue
        ev('ink',a,.5); k=eout(t,a-.1,a+DS.IN,4); yy=y+i*gap; A_=k*(1-o); now=1. if i==n-1 or t<rows[i+1][1] else DS.QUIET; dot(v,x,yy,10,INK,A_); dot(v,x,yy,10*k,acc,A_,DS.THIN); dot(v,x,yy,5.5*back(t,a+.1,a+.45,1.8),acc,1-o); put(v,s,x-40-26*(1-k),yy,size,col,'r','k' if now==1. else 's',A_*now)
def chain(v,t,nodes,x=DS.RIGHT,y=880,size=56,gap=110,out=None,col=PAPER,acc=HERO_T):
    """nodes=[(text, second)]: cause, result, result, right to left on one fine line; the last one is the strong colour"""
    o=0. if out is None else ein(t,out,out+DS.OUT,2); X=x
    for i,(s,a) in enumerate(nodes):
        f='k' if i==len(nodes)-1 else 's'; w=Y.width(MARKS.sub('',s),size,f)
        if i:
            k=eio5(t,a-.40,a); yy=y+size*.10
            if k>0: line(v,part([(X+gap-20,yy),(X+20,yy)],k),DS.THIN,acc,1-o); k>=1 and line(v,[(X+31,yy-9),(X+20,yy),(X+31,yy+9)],DS.THIN,acc,1-o)
        if t>=a-.08: ev('key' if i==len(nodes)-1 else 'word',a,X/960-1); k=eout(t,a-.08,a+.45,4); put(v,s,X,y+22*(1-k),size,acc if i==len(nodes)-1 else col,'r',f,k*(1-o))
        X-=w+gap
class Split:
    """two places in one picture: return Split(view_a,view_b,k) from a shot. k = where the seam stands (0..1 from the left), a fills the right side (it is read first)"""
    def __init__(s,a,b,k=.5,seam=PAPER,w=3): s.a,s.b,s.k,s.seam,s.w=a,b,k,seam,w; s.ov=[]; s.post=a.post; s.focus,s.at,s.eye=a.focus,a.at,a.eye; a.shift=((k-0.)/2*core.W/core.H,a.shift[1]); b.shift=(-(1-k)/2*core.W/core.H,b.shift[1])
    cam=lambda s:s.a.cam()
    project=lambda s,p:s.a.project(p)
    def render(s,seed=0):
        W_=core.W; x=int(round(W_*s.k)); a=s.a.render(seed) if x<W_ else None; o=s.b.render(seed) if x>0 else a
        for u,im in ((s.a,a),(s.b,o)):
            for n,X,Y_,k in u.ov: im is not None and (blit(im,n,X,Y_,**k) if not callable(n) else im.__setitem__(slice(None),n(im)))
        if a is not None and x>0: o=o.copy(); o[:,x:]=a[:,x:]
        w=max(1,int(s.w*core.H/1080)); 
        if 0<x<W_: o[:,max(0,x-w//2):x+w//2+1]=_hx(s.seam)
        return np.ascontiguousarray(o)
# ---------------------------------------------------------------- money: the owner's rule, always with its sign
@functools.lru_cache(64)
def _riyal(px): # the official sign of the Saudi riyal (U+20C1), as a soft mask of that height
    from PIL import Image,ImageDraw,ImageFont
    f=ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)),'fonts','SaudiRiyal-Bold.ttf'),px*3); b=f.getbbox('\u20c1'); im=Image.new('L',(b[2]-b[0]+6,b[3]-b[1]+6)); ImageDraw.Draw(im).text((3-b[0],3-b[1]),'\u20c1',font=f,fill=255)
    m=np.asarray(im); h=px; return cv2.resize(m,(max(1,int(m.shape[1]*h/m.shape[0])),h),interpolation=cv2.INTER_AREA)
def cur_sign(v,cur,x,y,size,col=PAPER,alpha=1.): # the sign of a currency: cur '$' or 'SAR'. x = its right edge, y = the middle of the digits. returns its width
    if cur=='$': w=Y.width('$',size,'n'); put(v,'$',x,y,size,col,'r','n',alpha); return w
    h=size*.80; m0=_riyal(100); w=h*m0.shape[1]/m0.shape[0]
    def f(im):
        q=core.H/1080; m=_riyal(max(4,int(round(h*q)))); x0,y0=int(round((x-w)*q)),int(round((y-h*.5)*q)); H_,W_=im.shape[:2]; a,b=max(0,-x0),max(0,-y0); m=m[b:H_-y0,a:W_-x0]
        return _mix(im,(m,x0+a,y0+b),col,alpha) if m.size else im
    alpha>.004 and (_ov(v,f),_note(v,'ريال',x-w,y,w,size,col,alpha)); return w
def money(v,t,a,b,n,x,y,size=210,unit='',cur='$',col=PAPER,out=None,sar=None,more=''): # an amount that counts up: number, its sign at the left of it, then the unit. sar='1.875 مليار' adds the same amount in riyals under it
    o=0. if out is None else ein(t,out,out+.25,2); i_=eout(t,a-.25,a+.1,3)*(1-o)
    if i_<=.004: return
    count(v,t,a,b,0,n,x,y,size,'',col,out); s=str(int(n)); w=sum([max(Y.width(str(d),size,'n') for d in range(10))*1.02]*len(s))+size*.16*((len(s)-1)//3); g=size*.14; X=x-w-g; X-=cur_sign(v,cur,X,y+26*(1-i_),size*.80,col,i_)+g
    if unit: put(v,unit,X,y+size*.19+26*(1-i_),size*.33,PAPER,'r','s',i_*DS.QUIET)
    if sar:
        k=eout(t,b-.1,b+.4,4)*(1-o); yy=y+size*.95; z=size*.40; w=put(v,sar.split()[0],x,yy+20*(1-k),z,PAPER,'r','n',k); X=x-(w or 0)-z*.22; X-=cur_sign(v,'SAR',X,yy+20*(1-k),z,PAPER,k)+z*.24; put(v,' '.join(sar.split()[1:])+more,X,yy+z*.10+20*(1-k),z*.70,PAPER,'r','s',k*DS.QUIET)
