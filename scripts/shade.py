"""Shadow people. Never drawn line by line, never a face, never a lit hand: a body is modelled (sculpt.c), one hard light falls on it, and only what the light touches is printed.
 Units: one head = 1. A standing man is 7.6 high, feet at y=0, looking to +z. Light colours come from the story; black is the paper itself."""
import numpy as np,ctypes as ct,cv2,math,os,hashlib
HERE=os.path.dirname(os.path.abspath(__file__)); _L=ct.CDLL(HERE+'/libsculpt.so')
FACE,CLOTH,SHIRT,TIE,HAT,THING,SKIN,TRIM=range(8)
A=np.array
class Body:
    def __init__(s): s.p=[]
    def limb(s,a,b,r1,r2=None,mat=CLOTH,side=(1,0,0),flat=1.,k=.12,cut=False,cap=0,fold=0.,n=5.,slant=.8): s.p.append([*a,*b,r1,r1 if r2 is None else r2,*side,flat,k,mat,0,-1 if cut else 1,cap,fold,n,slant]); return s
    def ring(s,c,ax,R,r,mat=THING,side=(1,0,0),flat=1.,k=0.): s.p.append([*c,*(A(c)+A(ax)),R,r,*side,flat,k,mat,1,1,0,0,0,0]); return s
    def slab(s,a,b,w,r=.02,mat=THING,side=(1,0,0),flat=1.,k=0.,cut=False): s.p.append([*a,*b,w,r,*side,flat,k,mat,2,-1 if cut else 1,0,0,0,0]); return s
def look(yaw=0.,pitch=0.):
    a,b=math.radians(yaw),math.radians(pitch); R=A([math.cos(a),0,-math.sin(a)]); B=A([math.sin(a)*math.cos(b),math.sin(b),math.cos(a)*math.cos(b)]); return np.concatenate([R,np.cross(B,R),B])
def cast(body,box,h=1200,yaw=0.,pitch=0.,lights=((-3,3,2,0),)):
    """box=(x0,y0,x1,y1) in heads -> dict of maps. Kept on disk: a body is only ever computed once."""
    F=np.array(body.p,np.float32); C=look(yaw,pitch).astype(np.float32); Lt=np.array(lights,np.float32).reshape(-1,4); x0,y0,x1,y1=box; px=(y1-y0)/h; w=int((x1-x0)/px); key=hashlib.md5(F.tobytes()+C.tobytes()+Lt.tobytes()+repr((box,h)).encode()+open(HERE+'/sculpt.c','rb').read()).hexdigest()[:16]; f=HERE+f'/cache/sh_{key}.npz'
    if os.path.exists(f): return dict(np.load(f))
    M=np.zeros((h,w),np.uint8); N=np.zeros((h,w,3),np.float32); Z=np.zeros((h,w),np.float32); S=np.zeros((h,w,len(Lt)),np.float32); p=lambda a,t=ct.c_float:a.ctypes.data_as(ct.POINTER(t))
    _L.sculpt(p(F),len(F),w,h,ct.c_float(x0),ct.c_float(y1),ct.c_float(px),p(C),p(Lt),len(Lt),p(M,ct.c_ubyte),p(N),p(Z),p(S)); os.makedirs(HERE+'/cache',exist_ok=True); np.savez(f,M=M,N=N,Z=Z,S=S,px=px); return dict(M=M,N=N,Z=Z,S=S,px=px)
def _smooth(m,s): return np.clip((cv2.GaussianBlur(m.astype(np.float32),(0,0),max(s,.6))-.5)*max(1.5,s*1.9)+.5,0,1)
def _clean(m,a): # an inker leaves out specks
    n,l,st,_=cv2.connectedComponentsWithStats(m.astype(np.uint8)); ok=st[:,4]>=a; ok[0]=False; return ok[l]
def shapes(R,thr=None,l=0,s=None,speck=None):
    """-> cover (0..1 the whole body), {material: lit shape 0..1}"""
    M,S=R['M'],R['S'][...,l]; h=M.shape[0]; s=s or h/520; speck=speck or (h/70)**2; T={CLOTH:.42,SHIRT:.10,TIE:.75,HAT:.40,THING:.45,TRIM:.35}; T.update(thr or {}); T.pop(FACE,0); T.pop(SKIN,0) # face and hands are always shadow
    S=cv2.GaussianBlur(S,(0,0),h/900); o={}
    for m,t in T.items():
        q=(M==m)&(S>t)
        if q.any(): q=_clean(~_clean(~q,speck*.6),speck); o[m]=_smooth(q,s)
    return _smooth(M<255,s*.7),o

# ---------------------------------------------------------------- bodies. h = head turn is left to the pose; every joint is a point you can move
def head(b,c,up=(0,1,0),bare=True): # c = centre. No eyes, no nose, no mouth: FACE never takes light
    c=A(c,float); b.limb(c+(0,.16,-.04),c+(0,-.12,.04),.40,.33,FACE,flat=1.12,k=.1); b.limb(c+(0,-.14,.10),c+(0,-.36,.13),.27,.19,FACE,k=.2); b.limb(c+(0,-.3,-.06),c+(0,-.95,-.14),.25,.30,FACE,k=.12)
    if bare: b.limb(c+(0,.24,-.10),c+(0,.05,-.16),.42,.38,TRIM,flat=1.12,k=.1).limb(c+(0,-.02,.34),c+(0,-.5,.4),.40,.40,TRIM,cut=True,k=.05)
    return b
def fedora(b,c,tilt=.12): # brim, crown pinched at the front, band
    c=A(c,float)+(0,.27,0); u=A([0,math.cos(tilt),math.sin(tilt)]); f=np.cross((1,0,0),u); b.limb(c-u*.012,c+u*.012,.74,.74,HAT,flat=1.18,k=.02,cap=1); b.limb(c+(0,.02,.72),c+(0,.02,.62),.10,.2,HAT,k=.0) if False else None
    b.limb(c,c+u*.34,.43,.37,HAT,flat=1.20,k=.05,cap=1); b.limb(c+u*.33,c+u*.345,.37,.33,HAT,flat=1.2,k=.09); b.limb(c+u*.50+f*.1,c+u*.46-f*.42,.13,.09,HAT,cut=True,k=.10)
    for q in(-1,1): b.limb(c+u*.34+A((q*.36,0,0))-f*-.0+A((0,0,.34)),c+u*.18+A((q*.30,0,.50)),.09,.05,HAT,cut=True,k=.12)
    b.limb(c+u*.015,c+u*.125,.445,.44,TIE,flat=1.20,k=0,cap=1); return b
def ghutra(b,c,side=1): # the cloth hangs from two black rings and falls on both shoulders; the face stays inside it
    c=A(c,float); b.limb(c+(0,.17,-.05),c+(0,.02,-.10),.42,.44,SHIRT,flat=1.12,k=.1)
    for s in(-1,1): b.limb(c+(s*.33,.10,-.06),c+(s*.50,-.92,.08),.13,.33,SHIRT,side=(1,0,0),flat=1.5,k=.24,fold=.035,n=2.6,slant=1.6); b.limb(c+(s*.50,-.80,.22),c+(s*.42,-1.65,.42),.32,.14,SHIRT,flat=.40,k=.28,fold=.03,n=2.4)
    b.limb(c+(0,.0,-.34),c+(0,-1.25,-.50),.36,.72,SHIRT,flat=.55,k=.26,fold=.04,n=2.6); b.limb(c+(0,-.02,.36),c+(0,-.62,.42),.27,.30,SHIRT,cut=True,k=.08)
    for y,r in((.27,.445),(.36,.415)): b.ring(c+(0,y,-.08),(0,.97,.16),r,.046,TIE,flat=1.12)
    return b
def torso(b,hip,chest,mat=CLOTH,w=1.,open_=.0,fold=.03):
    h,c=A(hip,float),A(chest,float); b.limb(h,h*.4+c*.6,.66*w,.62*w,mat,flat=.72,k=.3,fold=0); b.limb(h*.7+c*.3,c,.63*w,.76*w,mat,flat=.70,k=.5,fold=fold*.8,n=1.6); b.limb(c+(-.62*w,.22,-.04),c+(.62*w,.22,-.04),.30,.30,mat,side=(0,1,0),flat=1.1,k=.35); b.limb(c+(0,.22,-.05),c+(0,.52,-.08),.42,.27,mat,flat=.85,k=.3); return b
def suit(b,hip,chest): # shirt, tie, two lapels laid over the coat
    c=A(chest,float); h=A(hip,float); f=c+(0,.05,.60); b.limb(f+(0,.36,-.16),h*.45+c*.55+(0,0,.52),.30,.05,SHIRT,flat=.35,k=.05); b.slab(f+(0,.30,.02),h*.42+c*.58+(0,0,.58),.055,.02,TIE,flat=.4); b.limb(f+(0,.40,-.0),f+(0,.26,.03),.085,.06,TIE,flat=.7)
    for s in(-1,1): b.limb(c+(s*.36,.50,.22),h*.45+c*.55+(s*.05,-.04,.60),.17,.05,CLOTH,side=(1,0,-.5*s),flat=.32,k=.06); b.limb(c+(s*.10,.58,.28),c+(s*.24,.34,.44),.10,.02,SHIRT,side=(1,.4*s,0),flat=.35,k=.03)
    return b
def arm(b,sh,el,wr,mat=CLOTH,cuff=True,w=1.,fold=.05,hand=None):
    s,e,r=(A(q,float) for q in(sh,el,wr)); b.limb(s,e,.27*w,.215*w,mat,k=.2,fold=fold,n=4.); b.limb(e,r,.225*w,.165*w,mat,k=.12,fold=fold*1.2,n=4.5); d=(r-e)/np.linalg.norm(r-e)
    if cuff: b.limb(r-d*.02,r+d*.14,.135*w,.135*w,SHIRT,k=0,cap=1)
    hd=A(hand,float) if hand is not None else r+d*.52; b.limb(r+d*.05,(r+d*.1)*.4+hd*.6,.095,.12,SKIN,k=.08); b.limb((r+d*.1)*.4+hd*.6,hd,.12,.075,SKIN,k=.1); return b
def leg(b,hp,kn,an,toe,mat=CLOTH,fold=.04):
    h,k_,a,t=(A(q,float) for q in(hp,kn,an,toe)); b.limb(h,k_,.40,.27,mat,k=.25,fold=fold,n=4.); b.limb(k_,a,.27,.19,mat,k=.12,fold=fold,n=4.5); b.limb(a+(0,-.06,0),t,.13,.10,TIE,k=.05); return b

def writing_hand(b): # a right hand holding a pen, seen from the writer's left; the table is y=0. Units here: hand length about 1.9
    b.limb((3.4,.95,-.35),(1.75,.62,-.10),.78,.60,CLOTH,flat=.86,k=.05,fold=.05,n=2.4,slant=1.4); b.limb((1.9,.63,-.10),(1.32,.55,-.05),.50,.47,SHIRT,flat=.84,k=.03)
    b.limb((1.5,.56,-.05),(.75,.66,.0),.33,.42,SKIN,side=(0,0,1),flat=.72,k=.2); b.limb((.75,.68,.0),(.12,.62,.02),.42,.34,SKIN,side=(0,0,1),flat=.66,k=.25)
    F=[((.16,.86,.22),(-.42,.80,.30),(-.74,.44,.22),.145),((.12,.80,.0),(-.40,.60,.12),(-.66,.26,.12),.15),((.12,.62,-.18),(-.30,.36,-.05),(-.40,.12,.06),.145),((.16,.46,-.32),(-.14,.18,-.22),(-.06,.10,.02),.135)]
    for a,e,t,r in F: m=(A(e)+t)/2+(-.06,.03,0); b.limb(a,e,r*1.12,r,SKIN,k=.09); b.limb(e,m,r,r*.92,SKIN,k=.03); b.limb(m,t,r*.92,r*.72,SKIN,k=.03)
    b.limb((.62,.52,.34),(.06,.38,.52),.23,.17,SKIN,k=.16); b.limb((.06,.38,.52),(-.54,.40,.40),.165,.12,SKIN,k=.05)
    d=A((-.62,-.68,.06)); d/=np.linalg.norm(d); t=A((-.98,.02,.28)); b.limb(t,t-d*.34,.012,.055,TRIM,k=0); b.limb(t-d*.34,t-d*2.9,.075,.085,THING,k=0); b.limb(t-d*.40,t-d*.55,.10,.10,TRIM,k=0,cap=1); return b

def man_coat(): # standing in a long coat, hands in pockets
    b=Body(); hip,ch=(0,4.0,0),(0,5.75,.0); torso(b,hip,ch,w=1.05); b.limb((0,4.5,0),(0,1.55,.05),.70,.98,CLOTH,flat=.72,k=.3,cap=0,fold=.07,n=2.6,slant=1.4)
    b.limb((0,1.2,0),(0,-.5,0),1.5,1.5,CLOTH,cut=True,k=.05,cap=1)
    for s in(-1,1): leg(b,(s*.30,3,0),(s*.32,1.9,.05),(s*.34,.35,0),(s*.44,.12,.55)); arm(b,(s*.92,5.95,-.02),(s*1.22,4.75,-.12),(s*.95,3.85,.30),cuff=False,hand=(s*.8,3.7,.3))
    suit(b,hip,ch); head(b,(0,7.05,.12),bare=False); fedora(b,(0,7.05,.12)); return b
def bisht_phone(): # a merchant at his desk, thobe under a dark cloak with a woven edge, the receiver at his ear
    b=Body(); hip,ch=(0,3.7,-.1),(0,5.70,0); torso(b,hip,ch,CLOTH,w=1.0,fold=.03); c=(.04,7.0,.16); head(b,c,bare=False); ghutra(b,c)
    b.limb((0,6.15,.52),(0,3.6,.74),.26,.38,SHIRT,flat=.34,k=.02,fold=.03,n=3.) 
    for s_ in(-1,1): b.limb((s_*.34,6.12,.50),(s_*.50,3.6,.72),.075,.085,THING,flat=.6,k=0); b.limb((s_*.95,6.0,-.1),(s_*1.02,4.1,-.1),.30,.46,CLOTH,flat=.75,k=.3,fold=.06,n=2.6,slant=1.5)
    arm(b,(-.96,5.92,.05),(-1.42,4.95,.62),(-.74,6.28,.86),SHIRT,cuff=False,w=.86,fold=.03,hand=(-.52,6.72,.72)); b.limb((-.98,5.95,.0),(-1.40,4.80,.62),.29,.31,CLOTH,k=.2,fold=.05,n=3.); b.limb((-1.40,4.80,.62),(-1.10,5.42,.76),.30,.29,CLOTH,k=.12,fold=.05,n=3.,cap=0)
    b.limb((.95,5.95,.0),(1.26,4.75,.35),.29,.31,CLOTH,k=.2,fold=.05,n=3.); b.limb((1.26,4.75,.35),(.72,4.28,1.0),.31,.28,CLOTH,k=.12,fold=.05,n=3.); b.limb((.80,4.33,.92),(.34,4.08,1.24),.17,.14,SHIRT,k=.04); b.limb((.34,4.08,1.24),(-.10,3.98,1.40),.13,.09,SKIN,k=.05)
    b.limb((-.52,7.20,.52),(-.42,6.40,.98),.07,.07,TRIM,k=.05); b.limb((-.52,7.20,.52),(-.44,7.18,.46),.16,.15,TRIM,k=.06); b.limb((-.42,6.40,.98),(-.32,6.45,.90),.16,.14,TRIM,k=.06); return b
def walker(ph,dress='thobe'): # one of the moments of a step; ph 0..1. Look at it from the side: cast(...,yaw=-90)
    b=Body(); a=2*math.pi*ph; y=.10*abs(math.cos(a)); hip,ch=(0,3.95-y,0),(0,5.72-y,.10); m=SHIRT if dress=='thobe' else CLOTH; torso(b,hip,ch,m,fold=.03)
    for s,q in((-1,a),(1,a+math.pi)):
        f=math.sin(q); up=max(0,math.cos(q)); an=(s*.28,.36+.42*up*(.6 if f<.9 else .2),1.25*f-.1*up); kn=(s*.29,2.05+.12*up,.62*f+.34*up); leg(b,(s*.30,3.5-y,0),kn,an,(an[0]*1.1,an[1]-.20+.10*max(0,f)-.10*max(0,-f),an[2]+.55),TIE)
        e=(s*1.14,4.72-y,-.42*f-.12); arm(b,(s*.90,5.92-y,.06),e,(s*1.02,3.86-y,-.95*f+.18),m,cuff=False,hand=(s*.98,3.52-y,-1.1*f+.30))
    sw=abs(math.sin(a)); lo=.75 if dress=='thobe' else 1.75; b.limb((0,4.3-y,0),(0,lo+.2,.02),.66,.80 if dress=='thobe' else .92,m,side=(1,0,0),flat=.78+.42*sw,k=.25,fold=.06,n=2.4,slant=1.5); b.limb((0,lo,0),(0,-1.4,0),2.2,2.2,m,cut=True,cap=1,k=.03)
    c=(0,7.0-y,.24); head(b,c,bare=False); ghutra(b,c) if dress=='thobe' else fedora(b,c); return b

def worker_(ph=0,load=None,pose='walk',cap=True): # shirt, trousers, cap. load='sack': on the shoulder. pose 'stand' | 'walk' | 'reach' (both arms up and forward)
    b=Body(); a=2*math.pi*ph if pose=='walk' else 0; y=.10*abs(math.cos(a)) if pose=='walk' else .03; ln=.16 if load else .06; hip,ch=(0,3.95-y,0),(0,5.68-y,ln); torso(b,hip,ch,CLOTH,w=1.,fold=.035); b.limb((0,4.2-y,0),(0,3.6-y,0),.66,.60,TIE,flat=.74,k=.1)
    for s,q in((-1,a),(1,a+math.pi)):
        f=math.sin(q) if pose=='walk' else .16*s; up=max(0,math.cos(q)) if pose=='walk' else 0; an=(s*.28,.36+.42*up,1.2*f-.1*up); kn=(s*.29,2.05+.12*up,.62*f+.34*up); leg(b,(s*.30,3.5-y,0),kn,an,(an[0]*1.1,an[1]-.2+.1*max(0,f)-.1*max(0,-f),an[2]+.55),TIE,fold=.05)
        sh=(s*.90,5.88-y,ln)
        if load and s>0: arm(b,sh,(1.18,5.5-y,1.05),(.92,6.55-y,1.05),cuff=False,hand=(.85,6.9-y,.9))
        elif pose=='reach': arm(b,sh,(s*1.0,5.2-y,1.0),(s*.8,5.75-y,1.85),cuff=False,hand=(s*.7,5.9-y,2.1))
        else: arm(b,sh,(s*1.14,4.7-y,-.4*f-.1),(s*1.02,3.86-y,-.9*f+.25),cuff=False,hand=(s*.98,3.5-y,-1.05*f+.36))
    c=(-.12 if load else 0,6.98-y,.26+ln); head(b,c,bare=False); b.limb(A(c)+(0,.10,-.05),A(c)+(0,.02,-.1),.44,.43,HAT,flat=1.1,k=.05) if cap else None; b.limb(A(c)+(0,.16,.2),A(c)+(0,.13,.62),.30,.26,HAT,side=(1,0,0),flat=.16,k=.03) if cap else None
    if load: b.limb((.70,7.25-y,-.95),(.62,7.22-y,1.0),.60,.56,THING,flat=.86,k=.1,fold=.05,n=2.); b.limb((.70,7.25-y,-1.15),(.70,7.27-y,-1.55),.22,.34,THING,k=.2)
    return b
