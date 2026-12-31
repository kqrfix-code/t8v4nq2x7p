"""The plate: a flat ink-and-print picture, painted ONCE at start, then only moved, cut and lit. A frame costs a fraction of a 3-D one.
 The law of the plate: it is night and everything is one quiet colour; colour exists only where light falls. night(img) gives the dark twin of a painting, a light shape shows the coloured one."""
import skia,numpy as np,cv2,math,random
import core,typo
from fontTools.pens.basePen import BasePen
def C(h,a=1.): h=h.lstrip('#'); return skia.Color(int(h[:2],16),int(h[2:4],16),int(h[4:6],16),int(a*255))
_nz=np.random.default_rng(5).uniform(-1,1,4096)
def _n1(x,s=0): x=np.asarray(x,float)+s*37.7; i=np.floor(x).astype(int); f=x-i; f=f*f*(3-2*f); return _nz[i%4096]*(1-f)+_nz[(i+1)%4096]*f
def poly(P,close=True): p=skia.Path(); p.addPoly([skia.Point(float(a),float(b)) for a,b in P],close); return p
class _GP(BasePen):
    def __init__(s,g,k,x,y,p): super().__init__(g); s.k,s.x,s.y,s.p=k,x,y,p
    def q(s,a): return s.x+a[0]*s.k,s.y-a[1]*s.k
    def _moveTo(s,a): s.p.moveTo(*s.q(a))
    def _lineTo(s,a): s.p.lineTo(*s.q(a))
    def _curveToOne(s,a,b,c): s.p.cubicTo(*s.q(a),*s.q(b),*s.q(c))
    def _qCurveToOne(s,a,b): s.p.quadTo(*s.q(a),*s.q(b))
    def _closePath(s): s.p.close()
def text_path(t,x,y,z,w='k',anchor=.5): # baseline y, z = size
    G,W=typo.shape(t,w); f=typo.font(w); k=z/f[1]; p=skia.Path(); x-=W*z*anchor
    for g,_,gx,gy in G: f[3][g].draw(_GP(f[3],k,x+gx*k,y-gy*k,p))
    return p,W*z
class Ink:
    """The hand that draws. Nothing is ruler-straight, lines swell and thin, colour sits a hair off its line as in cheap printing."""
    def __init__(s,w,h,seed=1,wob=1.3): s.a=np.zeros((h,w,4),np.uint8); s.sf=skia.Surface(s.a,colorType=skia.kRGBA_8888_ColorType); s.c=s.sf.getCanvas(); s.w,s.h,s.wob=w,h,wob; s.k=seed; s.r=random.Random(seed); s.K='14181C'
    def pt(s,c,a=1.): return skia.Paint(Color=C(c,a),AntiAlias=True)
    def path(s,p,c,a=1.): s.c.drawPath(p,s.pt(c,a)); return s
    def _way(s,P,close,step=16):
        P=np.array(P,float); P=np.vstack([P,P[:1]]) if close else P; o=[]
        for a,b in zip(P[:-1],P[1:]): n=max(1,int(np.hypot(*(b-a))/step)); o.append(a+(b-a)*np.linspace(0,1,n,endpoint=False)[:,None])
        o.append(P[-1:]); o=np.vstack(o); s.k+=1; u=np.r_[0,np.cumsum(np.hypot(*np.diff(o,axis=0).T))]; return o+np.stack([_n1(u/46,s.k),_n1(u/46,s.k+9)],1)*s.wob,u
    def fill(s,P,c,a=1.,off=(1.6,1.2)): s.c.drawPath(poly(s._way(P,True)[0]+off),s.pt(c,a)); return s
    def line(s,P,w=2.6,c=None,close=False,a=1.,taper=.35):
        q,u=s._way(P,close); d=np.gradient(q,axis=0); d/=np.hypot(*d.T)[:,None]+1e-9; n=np.stack([-d[:,1],d[:,0]],1); W=w*.5*(1+.32*_n1(u/30,s.k+4)); e=min(26.,u[-1]*.3)+1e-6
        if not close: W=W*np.clip(np.minimum(u,u[-1]-u)/e,taper,1)
        s.c.drawPath(poly(np.vstack([q+n*W[:,None],(q-n*W[:,None])[::-1]])),s.pt(c or s.K,a)); return s
    def shape(s,P,c,w=2.8,lc=None): s.fill(P,c); return s.line(P,w,lc,True) if w else s
    def box(s,x,y,w,h,c=None,lw=2.6,lc=None): P=[(x,y),(x+w,y),(x+w,y+h),(x,y+h)]; s.fill(P,c) if c else None; return s.line(P,lw,lc,True) if lw else s
    def hatch(s,P,ang=62,gap=9,w=1.6,c=None,a=.8,skip=.12): # shade is made of pen strokes, never of a soft gradient
        P=np.array(P,float); s.c.save(); s.c.clipPath(poly(P),True); m=P.mean(0); R=np.hypot(*(P-m).T).max()*1.1; d=np.array([math.cos(math.radians(ang)),math.sin(math.radians(ang))]); n=np.array([-d[1],d[0]]); y=-R
        while y<R:
            if s.r.random()>skip: b=m+n*(y+s.r.uniform(-1.5,1.5)); q=s.r.uniform(.75,1.05); s.line([b-d*R*q,b+d*R*s.r.uniform(.75,1.05)],w,c,a=a)
            y+=gap*s.r.uniform(.8,1.25)
        s.c.restore(); return s
    def stones(s,x,y,w,h,bh=30,bw=72,c=None,lw=1.4,keep=.62,a=.7): # courses of cut stone, the joints not all inked
        j=0; yy=y+bh
        while yy<y+h-4:
            u=x
            while u<x+w-10:
                L=min(s.r.uniform(60,190),x+w-u)
                if s.r.random()<keep: s.line([(u+4,yy),(u+L-4,yy)],lw,c,a=a)
                u+=L
            u=x+(bw/2 if j%2 else 0)
            while u<x+w-6:
                if u>x+6 and s.r.random()<keep*.8: s.line([(u,yy-bh+3),(u,yy-3)],lw,c,a=a)
                u+=bw*s.r.uniform(.8,1.2)
            yy+=bh; j+=1
        return s
    def disc(s,x,y,r,c=None,w=2.4,ry=None,lc=None): ry=ry or r; n=max(12,int(r*1.2)); u=np.linspace(0,2*np.pi,min(n,90),endpoint=False); P=np.stack([x+r*np.cos(u),y+ry*np.sin(u)],1); s.fill(P,c) if c else None; return s.line(P,w,lc,True) if w else s
    def text(s,t,x,y,z,c,w='k',anchor=.5): p,W=text_path(t,x,y,z,w,anchor); s.c.drawPath(p,s.pt(c)); return W
    def done(s,grain=.07,wear=.5): s.sf.flushAndSubmit() if hasattr(s.sf,'flushAndSubmit') else None; return paper(s.a,grain,wear,s.k)
def paper(a,grain=.07,wear=.5,seed=1): # the tooth of the paper goes into the picture itself, so it never swims
    h,w=a.shape[:2]; r=np.random.default_rng(seed); g=r.normal(0,1,(h,w)).astype(np.float32); f=cv2.GaussianBlur(g,(0,0),1.1)*2.4+g*.35; m=cv2.resize(r.normal(0,1,(h//24+2,w//24+2)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC); k=1+grain*(f*.6+m*.26); k+=wear*.5*(cv2.GaussianBlur(g,(0,0),1.6)*3.2>2.6)
    o=a.copy(); o[...,:3]=np.minimum(np.clip(a[...,:3]*k[...,None],0,255),a[...,3:]).astype(np.uint8); return o
def img(a): return skia.Image.fromarray(np.ascontiguousarray(a),colorType=skia.kRGBA_8888_ColorType)
def _hx(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16) for i in(0,2,4)],np.float32)
def night(a,lo='0C1519',hi='5E8580',keep=.10): # the same drawing with its colour asleep
    al=np.maximum(a[...,3:].astype(np.float32),1)/255; c=a[...,:3]/al; l=(c@np.array([.3,.59,.11],np.float32)/255)[...,None]; q=(_hx(lo)*(1-l)+_hx(hi)*l)*(1-keep)+c*l*keep; o=a.copy(); o[...,:3]=np.clip(q*al,0,255); return o
class Plate:
    """What a shot returns: Plate(paint) with paint(canvas). .ov works as in a View."""
    flat=True
    def __init__(s,paint): s.paint=paint; s.ov=[]
    def add2(s,*a,**k): s.ov.append((*a,k)) if a else None
    def render(s,seed=0):
        W,H=core.W,core.H; a=np.zeros((H,W,4),np.uint8); a[...,3]=255; sf=skia.Surface(a,colorType=skia.kRGBA_8888_ColorType); c=sf.getCanvas(); c.scale(W/1920,H/1080); s.paint(c); return cv2.cvtColor(a,cv2.COLOR_RGBA2RGB)
_S=skia.SamplingOptions(skia.FilterMode.kLinear)
def put(c,im,x=0.,y=0.,k=1.,a=1.,blend=None): # x,y = where the picture's top-left lands
    p=skia.Paint(Alphaf=a); p.setBlendMode(blend) if blend else None; c.save(); c.translate(x,y); c.scale(k,k); c.drawImage(im,0,0,_S,p); c.restore()
class lit: # with lit(canvas,path): only what the light touches is painted
    def __init__(s,c,p): s.c,s.p=c,p
    def __enter__(s): s.c.save(); s.c.clipPath(s.p,True); return s.c
    def __exit__(s,*a): s.c.restore()
def beam(x,y,cx,cy,rx,ry,w=30): # a lamp's cone down to its pool on the ground
    u=np.linspace(0,math.pi,40); return poly([(x-w/2,y),(x+w/2,y)]+[(cx+rx*math.cos(q),cy+ry*math.sin(q)) for q in u])
def person(R,lightcol,black='0A0D10',thr=None,l=0,speck=None): # shade.cast -> two pictures: the black body, and its lit shapes
    import shade; cov,o=shade.shapes(R,thr,l,speck=speck); f=lambda m,h:np.dstack([(m[...,None]*_hx(h)),m*255]).astype(np.uint8); b=f(cov,black); t=np.zeros((*cov.shape,4),np.float32)
    for m,q in o.items(): col=lightcol.get(m,lightcol.get('*')); t=t*(1-q[...,None])+f(q,col).astype(np.float32) if col else t
    return img(b),img(np.clip(t,0,255).astype(np.uint8)),cov

def asleep(c,path,a=1.,lo='08145A',hi='5AA0FF'): # everything inside path goes to one living blue; call it after drawing. Never darken with a grey or a see-through black: yellow turns olive, orange turns brown
    if a<=0: return
    im=c.getSurface().makeImageSnapshot(); l,h=_hx(lo)/255,_hx(hi)/255; m=[]
    for i in range(3): d=float(h[i]-l[i]); m+=[d*.3,d*.59,d*.11,0,float(l[i])]
    m+=[0,0,0,1,0]; c.save(); c.clipPath(path,True); c.resetMatrix(); c.drawImage(im,0,0,skia.SamplingOptions(),skia.Paint(Alphaf=a,ColorFilter=skia.ColorFilters.Matrix(m))); c.restore()
