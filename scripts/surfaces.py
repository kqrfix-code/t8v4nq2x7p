"""Skins and small parts: what turns a plain shape into a real object. import surfaces as SF (kit does it) - all drawn here, nothing to license.
Skins (textures, made once at build):  SF.skin('hull','panels',base='#C9CED2')  then use the material name 'hull' in model()/mat lists
  panels  sheet metal: seams, rivets, hatches, stencils, wear       tiles    small square tiles, each a little different
  brushed long fine scratches (use metal=1)                          quilt    stitched soft cover (blanket, suit, seat)
  concrete, sand, plaster, leather, felt, planks, cork               grid     engineer's paper     earth  the real continents
Parts (Geo):  bolts, ring_bolts, ribs, hose, hexnut, thread, hatch, grille, gauge, handle_bar, cable, screw"""
from core import *
import cv2, random
_c=lambda h:np.array([int(h.lstrip('#')[i:i+2],16) for i in (0,2,4)],np.float32)
def _noise(n,cell,seed=0,oct=4,sx=1,sy=1): # tileable soft noise 0..1
    g=np.random.RandomState(seed); o=np.zeros((n,n),np.float32); a=1.; s=0.
    for k in range(oct):
        m=max(1,int(n/cell*2**k)); mx,my=max(1,min(n,int(m*sx))),max(1,min(n,int(m*sy))); q=g.rand(my,mx).astype(np.float32); q=np.pad(q,((1,1),(1,1)),'wrap'); r=cv2.resize(q,(int(n*(mx+2)/mx),int(n*(my+2)/my)),interpolation=cv2.INTER_CUBIC); x0,y0=int(n/mx),int(n/my); o+=a*r[y0:y0+n,x0:x0+n]; s+=a; a*=.5
    o/=s; return np.clip((o-o.min())/(np.ptp(o)+1e-6),0,1)
def _emboss(h,k=1.,ang=(-.5,-.8)): # height -> light and shade, so flat faces catch the light like real relief
    h=h.astype(np.float32)
    gx=cv2.Sobel(np.pad(h,2,'wrap'),cv2.CV_32F,1,0,ksize=3)[2:-2,2:-2]; gy=cv2.Sobel(np.pad(h,2,'wrap'),cv2.CV_32F,0,1,ksize=3)[2:-2,2:-2]; return 1+np.clip((gx*-ang[0]+gy*-ang[1])*k,-.45,.45)
def draw(kind,base='#B8BEC4',n=1024,seed=1,accent=None,scale=1.):
    g=np.random.RandomState(seed); r=random.Random(seed); im=np.ones((n,n,3),np.float32)*_c(base); f=_noise(n,n/3,seed)
    if kind=='panels':
        h=np.ones((n,n),np.float32); tone=np.ones((n,n),np.float32); cells=[(0,0,n,n)]; out=[]
        while cells:
            x,y,w,q=cells.pop(); big=max(w,q)
            if big>n*.50 or (big>n*.20*scale and r.random()<.72):
                k=r.choice((.38,.5,.62)); cells+=[(x,y,int(w*k),q),(x+int(w*k),y,w-int(w*k),q)] if w>=q else [(x,y,w,int(q*k)),(x,y+int(q*k),w,q-int(q*k))]
            else: out.append((x,y,w,q))
        for x,y,w,q in out:
            tone[y:y+q,x:x+w]=r.uniform(.90,1.06); cv2.rectangle(h,(x,y),(x+w-1,y+q-1),0.,3)
            p=26
            if r.random()<.75:
                for i in range(x+p//2,x+w-4,p): [cv2.circle(h,(i,j),4,1.5,-1,cv2.LINE_AA) for j in (y+11,y+q-12)]
                for j in range(y+p//2+p,y+q-p,p): [cv2.circle(h,(i,j),4,1.5,-1,cv2.LINE_AA) for i in (x+11,x+w-12)]
            if min(w,q)>90 and r.random()<.30: a,b=int(w*.28),int(q*.28); cv2.rectangle(h,(x+a,y+b),(x+w-a,y+q-b),.35,4); tone[y+b:y+q-b,x+a:x+w-a]*=r.uniform(.84,.95)
        im*=tone[...,None]; im*=_emboss(cv2.GaussianBlur(h,(0,0),1.1),.40)[...,None]; im*=(.45+.55*cv2.GaussianBlur((h>.05).astype(np.float32),(0,0),1.2))[...,None]
        st=_noise(n,40,seed+4,3,1,.12); im*=(1-.16*np.clip(st-.55,0,1)*2)[...,None]; im*=(.93+.12*f)[...,None]
        if accent:
            for x,y,w,q in r.sample(out,min(2,len(out))): im[y+4:y+q-4,x+4:x+w-4]=im[y+4:y+q-4,x+4:x+w-4]*.12+_c(accent)*.86*tone[y+4:y+q-4,x+4:x+w-4,None]
    elif kind=='tiles':
        m=max(6,int(20*scale)); s=n//m
        for j in range(m+1):
            for i in range(m+1): im[j*s:(j+1)*s,i*s:(i+1)*s]*=r.uniform(.80,1.08)*(1 if r.random()<.93 else .72)
        h=np.ones((n,n),np.float32)
        for q in range(0,n,s): h[max(0,q-1):q+2]=0; h[:,max(0,q-1):q+2]=0
        im*=_emboss(cv2.GaussianBlur(h,(0,0),1.),.35)[...,None]*(.55+.45*h[...,None]); im*=(.92+.14*f)[...,None]
    elif kind=='brushed': q=_noise(n,5,seed,2,.02,1.); w=_noise(n,260,seed+2,3); im*=(.84+.24*q)[...,None]*(.92+.14*w)[...,None]
    elif kind=='quilt':
        m=max(3,int(8*scale)); u=np.linspace(0,m,n,endpoint=False); X,Y=np.meshgrid(u,u); a,b=np.abs(np.sin(np.pi*(X+Y)/1.)),np.abs(np.sin(np.pi*(X-Y)/1.)); h=(a*b)**.35; w=_noise(n,60,seed,4); im*=_emboss(cv2.GaussianBlur(h+w*.35,(0,0),2),.9)[...,None]; im*=(.66+.34*np.clip(h*1.5,0,1))[...,None]*(.94+.10*f)[...,None]
        st=(np.minimum(a,b)<.05)&((((X+Y)*26).astype(int)%2)==0); im[st]=im[st]*1.18
    elif kind=='planks':
        m=max(3,int(6*scale)); s=n//m
        for j in range(m): q=_noise(n,34,seed+j*3,5,.05,1.); o=r.randrange(n); y0,y1=j*s,min(n,(j+1)*s); im[y0:y1]*=(r.uniform(.78,1.08)*(.70+.48*np.roll(q,o,1)[y0:y1]))[...,None]; im[y0:y0+3]*=.38; x=r.randrange(n); im[y0:y1,x:x+3]*=.45; [cv2.circle(im,((x+d)%n,y),4,tuple(float(c)*.35 for c in _c(base)),-1,cv2.LINE_AA) for d in (-14,18) for y in (y0+s//4,y1-s//4)]
    elif kind=='sand': q=_noise(n,150,seed,3,.5,1.4); w=np.sin((np.linspace(0,2*np.pi*26,n)[:,None]+q*9)); im*=_emboss(cv2.GaussianBlur((w*.5+.5).astype(np.float32),(0,0),1.5),.5)[...,None]; im*=(.88+.2*f)[...,None]; im*=(.95+.10*g.rand(n,n))[...,None].astype(np.float32)
    elif kind=='concrete': im*=(.84+.24*f)[...,None]*(.93+.12*g.rand(n,n))[...,None].astype(np.float32); p=_noise(n,18,seed+5,2); im*=(1-.35*(p>.86))[...,None]; [cv2.line(im,(0,q),(n,q),tuple(float(c)*.55 for c in _c(base)),3) for q in range(0,n,n//2)]; [cv2.line(im,(q,0),(q,n),tuple(float(c)*.55 for c in _c(base)),3) for q in range(0,n,n//2)]
    elif kind=='plaster': im*=(.93+.10*f)[...,None]*(.975+.05*g.rand(n,n))[...,None].astype(np.float32)
    elif kind=='leather': q=_noise(n,16,seed,3); im*=_emboss(q,1.1)[...,None]*(.86+.2*f)[...,None]
    elif kind=='felt': im*=(.86+.24*cv2.GaussianBlur(g.rand(n,n).astype(np.float32),(0,0),1.)+.08*f)[...,None]
    elif kind=='cork': q=_noise(n,14,seed,2); im*=(.72+.5*q)[...,None]
    elif kind=='grid':
        for s_,k in ((n//32,.90),(n//8,.74)):
            for q in range(0,n,s_): im[q:q+2]*=k; im[:,q:q+2]*=k
        im*=(.96+.06*f)[...,None]
    elif kind=='earth': return earth(base,accent or '#5E7D8C')
    else: raise KeyError(kind)
    im=np.clip(im,0,255).astype(np.uint8); return np.dstack([im[...,::-1],np.full((n,n),255,np.uint8)])
def earth(sea='#16304A',land='#7F8F84',ice='#E9EEF0',clouds=.55,n=2048): # real coastlines (global-land-mask, open data) in the story's colours
    m=cv2.imread(HERE+'/land.png',0); m=cv2.GaussianBlur(cv2.resize(m,(n,n//2),interpolation=cv2.INTER_AREA).astype(np.float32)/255,(0,0),.7); f=_noise(n,n/9,5,6)[:n//2]; lat=np.abs(np.linspace(1,-1,n//2))[:,None]; im=_c(sea)*(.80+.34*f)[...,None]; coast=cv2.GaussianBlur(m,(0,0),9); im=im*(1+.9*(coast*(1-m)))[...,None]
    dry=np.clip(1-np.abs(lat-.28)*4.5,0,1)*(.4+.8*f); L=_c(land)*(.66+.55*f)[...,None]; L=L*(1-.45*dry[...,None])+_c('#C7AE84')*.45*dry[...,None]; L=L*_emboss(f,3.)[...,None]; im=im*(1-m[...,None])+L*m[...,None]; k=np.clip((lat+f*.10-.80)*9,0,1)*np.clip(m+.35,0,1); im=im*(1-k[...,None])+_c(ice)*k[...,None]
    c=_noise(n,n/7,9,6,.7,1.5)[:n//2]; c=np.clip((c-.52)*3.6,0,1)*clouds; im=im*(1-c[...,None])+245*c[...,None]; im=np.clip(im,0,255).astype(np.uint8); return np.dstack([im[...,::-1],np.full(im.shape[:2],255,np.uint8)])
def skin(name,kind,base='#B8BEC4',seed=1,accent=None,scale=1.,n=1024,**k): # -> material. metal= rough= f0= as in mat()
    if name in MATS: return MATS[name]
    tex('sk_'+name,draw(kind,base,n,seed,accent,scale),clampm=0); kw=dict(brushed=dict(metal=1,rough=2),panels=dict(f0=.06,rough=3),tiles=dict(f0=.05,rough=3),leather=dict(f0=.06,rough=2),planks=dict(f0=.045,rough=3)).get(kind,dict(f0=.02,rough=5)); kw.update(k); return mat(name,'#ffffff','sk_'+name,wrap=1,**kw)
def uv(g,su=1.,sv=1.,du=0.,dv=0.): q=g.copy(); q.UV=(g.UV*[su,sv]+[du,dv]).astype(F32); return q       # repeat a skin more or less often
def uvbox(g,s=1.): # lay a skin on any shape by its real size: s = metres per repeat
    q=g.copy(); a=np.abs(g.N).argmax(1); P=g.P/s; q.UV=np.where((a==0)[:,None],P[:,[2,1]],np.where((a==1)[:,None],P[:,[0,2]],P[:,[0,1]])).astype(F32)*[1,-1]; q.UV=q.UV.astype(F32); return q
# ---------------------------------------------------------------- small parts. m = material id (or slot)
def screw(r=.012,h=.007,m=0): return join([lathe([[(r,0),(r,h*.5)],[(r,h*.5),(r*.75,h*.9),(0,h)]],14).mat(m)])
def bolts(P,r=.012,h=.007,m=0,axis='y'): # screws on a list of points; axis = the way they stick out (y, z, x)
    R={'y':np.eye(4),'z':RX(math.pi/2),'x':RZ(-math.pi/2)}[axis]; b=screw(r,h,m); return join([b.tf(T(*p)@R) for p in P])
def ring_bolts(R,n,y=0.,r=.012,h=.007,m=0,z=False): return bolts([(R*math.sin(q),y,R*math.cos(q)) if not z else (R*math.sin(q),R*math.cos(q),y) for q in np.linspace(0,2*math.pi,n,endpoint=False)],r,h,m,'z' if z else 'y')
def ribs(r0,r1,h,n,w=.012,d=.012,m=0): # upright stiffeners round a cone from radius r0 (bottom) to r1 (top)
    a=math.atan2(r0-r1,h); L=math.hypot(h,r0-r1); return join([rbox(w,L,d,.003,1).tf(RY(q)@T(0,h/2,(r0+r1)/2)@RX(-a)).mat(m) for q in np.linspace(0,2*math.pi,n,endpoint=False)])
def hose(P,r=.02,m=0,ring=.03,seg=12): # corrugated flexible hose through points
    P=np.asarray(P,float); u=np.linspace(0,1,len(P)); n=max(12,int(np.linalg.norm(np.diff(P,axis=0),axis=1).sum()/ring)*4); v=np.linspace(0,1,n); from scipy.interpolate import make_interp_spline as sp; Q=sp(u,P,k=min(3,len(P)-1))(v); return tube(Q,r*(1+.14*np.sin(np.arange(n)*np.pi/2)),seg).mat(m)
def cable(P,r=.006,m=0): P=np.asarray(P,float); from scipy.interpolate import make_interp_spline as sp; return tube(sp(np.linspace(0,1,len(P)),P,k=min(3,len(P)-1))(np.linspace(0,1,14*len(P))),r,8).mat(m)
def hexnut(r=.1,h=.08,hole=.055,m=0,turns=6): # a real nut: six chamfered sides, a hole, thread inside
    a=np.linspace(0,2*math.pi,7)[:-1]+math.pi/6; o=np.c_[r*np.cos(a),r*np.sin(a)]; g=np.linspace(0,2*math.pi,33)[:-1]; H_=np.c_[hole*np.cos(g),hole*np.sin(g)]; b=extrude([(o,[H_])],h*.72,(m,m)).tf(RX(-math.pi/2)).at(0,h*.14,0); q=[b]
    for y,s in ((h*.14,-1),(h*.86,1)): q.append(lathe([[(hole*1.04,y+s*h*.14),(r*.86,y+s*h*.14)],[(r*.86,y+s*h*.14),(r*.985,y+s*.001)]] if s>0 else [[(r*.985,y),(r*.86,y-h*.14)],[(r*.86,y-h*.14),(hole*1.04,y-h*.14)]],6*8).mat(m))
    q.append(thread(hole*1.02,h,turns,m,inside=True)); return fixw(join(q))
def thread(r,h,turns=8,m=0,inside=False,d=None): # helical ridge
    d=d or r*.10; s=-1 if inside else 1; u=np.linspace(0,turns*2*math.pi,turns*28); y=np.linspace(0,h,len(u)); p=h/turns; P=[[((r+s*(d if k==1 else 0))*math.sin(a),yy+(k-1)*p*.5,(r+s*(d if k==1 else 0))*math.cos(a)) for a,yy in zip(u,y)] for k in (0,1,2)]; g=surf(np.array(P)); c=(g.P*[1,0,1]); w=np.einsum('ij,ij->i',g.N,c)*s<0; g.N[w]*=-1; return fixw(g).mat(m)
def hatch(w=.3,h=.3,d=.02,m=0,mb=0,n=4,r=.03): # a cover plate with screws all round, facing +z
    P=[(x,y,d) for x in np.linspace(-w/2+.02,w/2-.02,n) for y in (-h/2+.02,h/2-.02)]+[(x,y,d) for y in np.linspace(-h/2+.02,h/2-.02,n)[1:-1] for x in (-w/2+.02,w/2-.02)]; return join([rbox(w,h,d,min(d*.4,.006),2).at(0,0,d/2).mat(m),bolts(P,.008,.005,mb,'z')])
def grille(w=.3,h=.2,n=7,m=0,d=.02): return join([rbox(w,h/n*.45,d,.003,1).tf(T(0,-h/2+h*(i+.5)/n,0)@RX(.5)).mat(m) for i in range(n)]+[rbox(.012,h+.02,d*1.3,.003,1).at(x,0,0).mat(m) for x in (-w/2,w/2)]+[rbox(w+.012,.012,d*1.3,.003,1).at(0,y,0).mat(m) for y in (-h/2,h/2)])
def gauge(r=.06,mr=0,mf=1,mk=2,turn=.7): # round instrument facing +z: rim, white face, ticks, needle
    return join([cyl(r,.03,.006,32).tf(RX(math.pi/2)).mat(mr),cyl(r*.86,.004,.001,32).tf(T(0,0,.029)@RX(math.pi/2)).mat(mf)]+[rbox(r*.05,r*.20,.002,.0005,1).tf(RZ(q)@T(0,r*.68,.034)).mat(mk) for q in np.linspace(-2.2,2.2,9)]+[rbox(r*.055,r*.62,.002,.0005,1).tf(RZ(turn)@T(0,r*.24,.036)).mat(mk),cyl(r*.11,.006,.001,16).tf(T(0,0,.032)@RX(math.pi/2)).mat(mk)])
def handle_bar(w=.2,r=.009,d=.05,m=0): return tube([(-w/2,0,0),(-w/2,0,d*.7),(-w/2+d*.3,0,d),(w/2-d*.3,0,d),(w/2,0,d*.7),(w/2,0,0)],r,10).mat(m)

def earth(sea='#1450A0',land='#F0AE2E',ice=None,clouds=0,n=2048): # flat: one sea, one land, black coast
    m=cv2.imread(HERE+'/land.png',0); m=cv2.GaussianBlur(cv2.resize(m,(n,n//2),interpolation=cv2.INTER_AREA).astype(np.float32)/255,(0,0),.8)[...,None]; e=np.clip(1-np.abs(m-.5)*3,0,1); im=(_c(sea)*(1-m)+_c(land)*m)*(1-e); im=np.clip(im,0,255).astype(np.uint8); return np.dstack([im[...,::-1],np.full(im.shape[:2],255,np.uint8)])
