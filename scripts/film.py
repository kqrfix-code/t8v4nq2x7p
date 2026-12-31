"""Puts the shots on the timeline: frame(t) returns the finished picture at narration time t."""
import sys, os
from kit import *
from palette import INK,PAPER
import kit, core, episode
SHOTS.sort(key=lambda s:s['t0'])
END=SHOTS[-1]['t1']; CH=[(a,n) for a,n in CHAPTERS]
class _O: pass
SHUT=.5/30  # 180 degree shutter
def speed(v0,v1):
    c=v0.cam(); z=v0.post and (v0.focus or np.linalg.norm(v0.at-v0.eye)); m=0.
    for dx,dy in ((0,0),(-.3,-.15),(.3,.15)):
        p=v0.eye+c[9:12]*z+c[3:6]*z*dx+c[6:9]*z*dy; a,b=v0.project(p),v1.project(p)
        if a[2]>0 and b[2]>0: m=max(m,math.hypot(a[0]-b[0],a[1]-b[1])*1080/core.H)
    return m
def draw(sh,t,seed):
    v=sh['f'](t)
    if getattr(v,'flat',False): # plate.py: a painted picture, no 3-D
        im=np.ascontiguousarray(v.render(seed))
        for n,x,y,k in v.ov: im=n(im) if callable(n) else (blit(im,n,x,y,**k),im)[1]
        return im
    sp=speed(v,sh['f'](t+SHUT)); n=1 if sp<4.5 else min(9,2+int(sp/6))
    if n==1: im=np.ascontiguousarray(v.render(seed))
    else: # one render, then blur along the camera's own path (depth based)
        im0=v.render(seed); im=np.empty_like(im0); core.lib.eng_mblur(core.bp(im0),core.bp(im),core.fp(v.cam()),core.fp(sh['f'](t-SHUT/2).cam()),core.fp(sh['f'](t+SHUT/2).cam()),core.ct.c_float(core.H*.12)); v=sh['f'](t)
    if getattr(v,'skylut',None) is not None: core.lib.eng_skyfill(core.bp(im),core.fp(v.cam()),core.fp(v.skylut))
    for Q_,s_,L_ in getattr(v,'cuts',()): core.lib.eng_cut(core.bp(im),core.fp(v.cam()),core.ci(len(Q_)),core.fp(Q_),core.fp(s_),core.fp(L_))
    if getattr(v,'spotl',None): L_,Q_,b_=v.spotl; core.lib.eng_spot(core.bp(im),core.fp(v.cam()),core.fp(L_),core.ci(len(Q_)),core.fp(Q_),core.cf(b_))
    for n,x,y,k in v.ov:
        if callable(n): im=n(im)
        else: blit(im,n,x,y,**k)
    return im
def chapters(im,t):
    for a,n in CH:
        if a<=t<a+3.2: o=_O(); o.ov=[]; k=eout(t,a,a+.45,4); q=ein(t,a+2.8,a+3.1,2); blit(im,f'ch{n}',1850+(1-k)*260+q*120,96,alpha=min(1,seg(t,a,a+.25))*(1-q),anchor=(1,.5))
    return im
_post=None
def post_sprite():
    global _post
    if _post is None or _post.shape[0]!=core.H:
        w=int(210*core.H/1080); x=np.linspace(0,1,w); base=np.interp(x,[0,.06,.12,.30,.36,.62,.70,.90,.95,1],[.10,.30,.17,.13,.42,.20,.12,.10,.05,.02]); r=np.stack([base*.80,base*.97,base*1.04],-1); y=np.linspace(0,1,core.H)[:,None,None]; _post=np.clip(r[None]*(1.1-.35*y)*255,0,255).astype(np.uint8)
    return _post
def wipe(a,b,p,d):
    """the upright between two shelf bays passes the lens (d=1: moves right to left)"""
    H_,W_=core.H,core.W; e=ss(p)*.55+p*.45; ps=post_sprite(); pw=ps.shape[1]; x=int(round((W_+pw)*(1-e)-pw)); sh=.16*W_; da,db=int(-sh*e),int(sh*(1-e))
    if d<0: a,b=a[:,::-1],b[:,::-1]
    o=np.empty_like(a); xa=max(0,min(W_,x+pw//2)); A_=np.zeros_like(a); A_[:,:W_+da]=a[:,-da:] if da<0 else a; B_=np.zeros_like(b); B_[:,db:]=b[:,:W_-db] if db>0 else b; bl=max(1,int(W_*.022*4*p*(1-p)))
    if bl>2: A_=cv2.blur(A_,(bl,1)); B_=cv2.blur(B_,(bl,1))
    o[:,:xa]=A_[:,:xa]; o[:,xa:]=B_[:,xa:]; x0,x1=max(0,x),min(W_,x+pw)
    for off,k in ((-int(.030*W_),.45),(int(.030*W_),.45)): # soft shadow next to the post
        s0,s1=sorted((x+(0 if off<0 else pw),x+(0 if off<0 else pw)+off)); s0,s1=max(0,s0),min(W_,s1)
        if s1>s0: g=np.linspace(1 if off<0 else 1-k,1-k if off<0 else 1,s1-s0)[None,:,None]; o[:,s0:s1]=(o[:,s0:s1]*g).astype(np.uint8)
    if x1>x0: o[:,x0:x1]=ps[:,x0-x:x1-x]
    return np.ascontiguousarray(o[:,::-1] if d<0 else o)
_n=[0]
def _zoom(im,s0,s1,n=15): # one picture scaled from s0 to s1 inside one frame = a real push of the lens
    H_,W_=im.shape[:2]; ac=np.zeros(im.shape,np.float32)
    for s in np.linspace(s0,s1,n): ac+=cv2.warpAffine(im,np.float32([[s,0,W_/2*(1-s)],[0,s,H_/2*(1-s)]]),(W_,H_),borderMode=cv2.BORDER_REFLECT)
    return (ac/n).astype(np.uint8)
def push(a,b,p,dp=.06): # through the lens into the next picture, cut hidden at the fastest moment
    f=lambda q:1+.55*q**3 if q<1 else 1.55
    if p<.5: q=p*2; return _zoom(a,f(q),f(min(1,q+dp*2)))
    q=(1-p)*2; g=lambda q:1+.40*max(0.,q)**3; return _zoom(b,g(q),g(q-dp*2))
def whip(a,b,p,d=1): # fast pan
    W_=core.W; e=eio5(p,0,1); v=30*p*p*(1-p)**2*W_*.10; x=int(round(W_*e)); q=np.concatenate([a,b] if d>0 else [b,a],1); x=x if d>0 else W_-x; q=np.ascontiguousarray(q[:,x:x+W_]); k=int(v)|1
    return cv2.blur(q,(k,1),borderType=cv2.BORDER_REFLECT) if k>2 else q
def iris(a,b,p,c=(.5,.5)): # the next picture opens from a point (a hole, a lens, the hero object)
    H_,W_=core.H,core.W; R=eio5(p,0,1)*math.hypot(max(c[0],1-c[0])*W_,max(c[1],1-c[1])*H_)*1.04; m=np.zeros((H_,W_),np.uint8); cv2.circle(m,(int(c[0]*W_*16),int(c[1]*H_*16)),int(R*16),255,-1,cv2.LINE_AA,4); m=m[...,None].astype(np.uint16); o=((a.astype(np.uint16)*(255-m)+b.astype(np.uint16)*m)//255).astype(np.uint8)
    w=H_*.010*(1-p); cv2.circle(o,(int(c[0]*W_*16),int(c[1]*H_*16)),int(R*16),SLAB[1],max(1,int(w)),cv2.LINE_AA,4); return o
SLAB=[tuple(int(x.lstrip('#')[i:i+2],16) for i in (0,2,4)) for x in (INK,HERO,PAPER)]
def slab(a,b,p): # three clean sheets of the story's colours cross right to left, the way Arabic reads
    H_,W_=core.H,core.W; o=a.copy(); sk=.16*H_
    def edge(k): return W_+sk-(W_+2*sk)*k
    def cover(o,src,x):
        P=np.array([[x+sk,-2],[W_+sk*2,-2],[W_+sk*2,H_+2],[x-sk,H_+2]]); m=np.zeros((H_,W_),np.uint8); cv2.fillPoly(m,[np.round(P*16).astype(np.int32)],255,cv2.LINE_AA,4); m=m[...,None].astype(np.uint16); return ((o.astype(np.uint16)*(255-m)+np.asarray(src,np.uint16)*m)//255).astype(np.uint8)
    for i,s in enumerate((SLAB[0],SLAB[1],b)): k=eio5(p,.13*i,.74+.13*i); o=cover(o,s,edge(k)) if k>0 else o
    return o
def frame(t,seed=0):
    i=max((k for k,s in enumerate(SHOTS) if s['t0']<=t+1e-6),default=0); sh=SHOTS[i]; im=None
    if sh['tr']!='cut' and i>0 and t<sh['t0']+sh['d']:
        p=clamp((t-sh['t0'])/sh['d']); pv=SHOTS[i-1]
        if sh['tr']=='dip': im=fade(draw(pv,t,seed),ss(p*2)) if p<.5 else fade(draw(sh,t,seed),1-ss(p*2-1))
        elif sh['tr']=='fade': im=cv2.addWeighted(draw(pv,t,seed),1-ss(p),draw(sh,t,seed),ss(p),0)
        elif sh['tr'] in('post','postr'): im=wipe(draw(pv,t,seed),draw(sh,t,seed),p,1 if sh['tr']=='post' else -1)
        elif sh['tr']=='push': im=push(draw(pv,t,seed),None,p) if p<.5 else push(None,draw(sh,t,seed),p)
        elif sh['tr'] in('whip','whipr'): im=whip(draw(pv,t,seed),draw(sh,t,seed),p,1 if sh['tr']=='whip' else -1)
        elif sh['tr']=='iris': im=iris(draw(pv,t,seed),draw(sh,t,seed),p,sh.get('c') or (.5,.5))
        elif sh['tr']=='slab': im=slab(draw(pv,t,seed),draw(sh,t,seed),p)
    if im is None: im=draw(sh,t,seed)
    im=chapters(im,t)
    if t<-PRE+.25: im=fade(im,1-seg(t,-PRE,-PRE+.25))
    if t>END-1.0: im=fade(im,ss((t-END+1.0)/.95))
    return im
def boot(w=1920,h=1080,threads=1): init(w,h,threads); build_models(); getattr(episode,'build',lambda:0)()
