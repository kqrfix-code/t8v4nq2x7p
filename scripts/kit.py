"""Models, stage, actors, labels and movement helpers. 1 unit = 1 metre. Import * from here in episode.py."""
from core import *
import core, timing as TM
A,Z,PRE=TM.A,TM.Z,TM.PRE
SHOTS=[]; FX=[]; CHAPTERS=[]; D={}
from palette import HERO,RIVAL,STAGE,CLOTH,rgb   # every colour of the story lives in palette.py
def M(*n): return [MATS[k] for k in n]
def setup_mats():
    m=mat
    m('steel','#C3CDD2',metal=1,rough=2); m('steel_d','#46565D',metal=1,rough=3); m('dark','#10191D',f0=.05,rough=3); m('white','#EEF3F4',rough=3); m('cream','#F6EAD3',rough=3); m('ink','#14262D',f0=.05,rough=3); m('chrome','#E8EEF0',metal=1,rough=1); m('brass','#D9A441',metal=1,rough=2)
    m('hero',HERO,f0=.05,rough=2); m('rival',RIVAL,f0=.05,rough=2); m('lid','#ffffff','lid',f0=.05,rough=2); m('foil','#C9D0D4',f0=.3,rough=2,two=1); m('kraft','#ffffff','kraft',rough=5,f0=.02); m('wood','#ffffff','wood',rough=3,wrap=1); m('paper','#FCF8EE',f0=.02,rough=5,two=1)
    for k,c in CLOTH.items(): m(k,c,f0=.05,rough=2)
    m('shadow','#000000','shadow',alpha=1,lit=0,spec=0,f0=0); CAST[MATS['shadow']]=False; m('glass','#0A2026',alpha=.10,f0=.06,rough=1,lit=0)
    m('ringk','#000000','ring',lit=0,spec=0,f0=0,add=1); m('glowk','#000000','glow',lit=0,spec=0,f0=0,add=1); m('coin','#D5DBDF',metal=1,rough=2)
    m('leaf','#3F8F5B',f0=.05,rough=3,two=1); m('trunk','#9B6B45',rough=5,f0=.02); m('tyre','#1A1D1F',f0=.03,rough=4); m('window','#9BD0E0',rough=1,f0=.12); m('roof','#C8553D',rough=4,f0=.03); m('wall','#FBF1DF',rough=5,f0=.03)
    m('lamp_g','#1A3324',em='#3CF08A',emk=1.6); m('lamp_r','#33201A',em='#FF4B3A',emk=1.3); m('screen','#12313A',em='#8CE3F5',emk=.8,lit=.3); m('neon','#ffffff',em='#EAF8FF',emk=1.6,lit=.2)
import surfaces as SF
def pic(n,**k): # material from a texture of words.py: pic('sign_sale')
    kw=dict(f0=.04,rough=2,two=1,wrap=1); kw.update(k); return mat('tx_'+n,'#ffffff',n,**kw)
# ---------------------------------------------------------------- models
def g_tub(r0=.064,r1=.078,h=.17,seg=28,lid=True,hi=True):
    lh=.022; b=.004; side=[(r0,b),(r0+(r1-r0)*.5,h*.5),(r1,h)] if hi else [(r0,0),(r1,h)]
    P=[[(0,0),(r0-b,0)],side]; m=[0,0]
    if hi: P.insert(1,[(r0-b,0),(r0,b)]); m=[0,0,0]
    vr=[None]*(len(P)-1)+[(0.,1.)]
    if lid:
        R=r1+.0045
        P+=[[(r1,h-.001),(R,h-.001)],[(R,h-.001),(R,h+lh-.004)],[(R,h+lh-.004),(R-.001,h+lh-.0012),(R-.004,h+lh)],[(R-.004,h+lh),(R-.012,h+lh),(R-.013,h+lh-.004)],[(R-.013,h+lh-.004),(0,h+lh-.004)]] if hi else [[(R,h),(R,h+lh)],[(R,h+lh),(0,h+lh)]]
        m+=[1]*(4 if hi else 1)+[2]; vr+=[None]*(5 if hi else 2)
    return lathe(P,seg,m,vr)
def model(n,g,m,**k): D[n]=Dyn(g,m,**k)     # register any Geo as a movable object: model('kiosk',join([...]),M('wood','white'),ground=True)
def build_models():
    setup_mats(); model('tub',g_tub(),M('white','cream','lid'),ground=True)
    model('quad',plane(1,1),M('paper'),ao=False); model('fquad',floor_(1,1),M('shadow'),ao=False); model('ringf',floor_(1,1),M('ringk'),ao=False); model('ball',sphere(1,28,16),M('white'),ao=False); model('cube',rbox(1,1,1,.04,2),M('white'),ao=False); model('disc',cyl(1,.05,.012,48),M('white'),ao=False)
    model('box',rbox(.42,.30,.32,.008,2),M('kraft'),ground=True); model('board',rbox(1,1,.02,.008,2,mats=[1,1,1,1,0,1]),M('paper','white'),ao=False)
    model('coin',lathe([[(0,0),(.052,0)],[(.052,0),(.055,.003),(.055,.011),(.052,.014)],[(.052,.014),(.046,.014),(.045,.0125)],[(.045,.0125),(0,.0125)]],36),M('coin'))
    for i in range(3): model(f'bag{i}',bag(.27,.37,.13,seed=i),M('white','foil'),ground=True)
    model('pin',join([cyl(.0065,.05,.001,7).tf(RX(math.pi/2)),sphere(.0125,10,6).at(0,0,.050)]),M('hero'),ao=False)
    model('gate',join([rbox(.15,.40,.15,.02,3).at(0,.20,0),cyl(.030,.016,.004,18).tf(T(0,.30,.075)@RX(math.pi/2)).mat(1)]),M('hero','ink'),ground=True); model('arm',join([rbox(.074,.040,.030,.004,2,mats=[i%2]*6).at(.037+.074*i,0,0) for i in range(8)]),M('white','red'),ao=False)
    model('clock',join([cyl(.20,.04,.012,48).tf(RX(math.pi/2)),cyl(.180,.004,.001,48).tf(T(0,0,.039)@RX(math.pi/2)).mat(1)]+[rbox(.010,.030,.004,.001,1).tf(RZ(i*math.pi/6)@T(0,.152,.044)).mat(2) for i in range(12)]),M('steel_d','white','ink'),ao=False); model('hh',rbox(.018,.10,.006,.002,1).at(0,.045,.050),M('ink'),ao=False); model('hm',rbox(.011,.145,.006,.002,1).at(0,.067,.056),M('hero'),ao=False)
    w=lambda x,z:cyl(.085,.06,.012,24).tf(T(x,.085,z)@RX(math.pi/2)).mat(2); hub=lambda x,z:cyl(.040,.064,.004,16).tf(T(x,.085,z)@RX(math.pi/2)).mat(1)
    model('truck',join([rbox(.72,.40,.36,.02,3).at(-.14,.33,0),rbox(.24,.27,.34,.05,3).at(.36,.255,0).mat(3),rbox(.02,.12,.28,.01,2).at(.478,.30,0).mat(4),rbox(1.0,.04,.28,.01,2).at(0,.115,0).mat(2)]+[f(x,z) for x in(-.33,.34) for z in(.13,-.19) for f in(w,hub)]),M('rival','steel','tyre','white','window'),ground=True)
def house(w=.62,h=.36,d=.46): return join([rbox(w,h,d,.012,2,.1).at(0,h/2,0).mat(MATS['wall']),extrude([(np.array([(-w*.58,0),(w*.58,0),(0,h*.62)]),[])],d*1.12,(0,0)).at(0,h,-d*.56).mat(MATS['roof']),rbox(.12,.22,.02,.006,2).at(-w*.18,.11,d/2).mat(MATS['teal']),rbox(.14,.12,.02,.006,2).at(w*.2,h*.55,d/2).mat(MATS['window'])])   # static, for props=
def table(w=1.2,d=.6,h=.5,top='wood',leg='ink'): return join([rbox(w,.05,d,.012,2,.1).at(0,h-.025,0).mat(MATS[top])]+[rbox(.045,h-.05,.045,.006,2).at(x*(w/2-.07),(h-.05)/2,z*(d/2-.07)).mat(MATS[leg]) for x in(-1,1) for z in(-1,1)])
# ---------------------------------------------------------------- the stage: one display bay, lit once and baked
BW,BH,BZ0,BZ1=3.7,2.12,-1.05,.72
def cove(W,H,z0,z1,r=.28,tess=.06,mt=0):
    p=[(z1+(z0+r-z1)*k,0) for k in np.linspace(0,1,max(2,int((z1-z0-r)/tess)))]+[(z0+r-r*math.sin(a),r-r*math.cos(a)) for a in np.linspace(0,math.pi/2,9)[1:]]+[(z0,r+(H-r)*k) for k in np.linspace(0,1,max(2,int((H-r)/tess)))[1:]]
    xs=np.linspace(-W/2,W/2,int(W/tess)+1); P=np.array([[(x,y,z) for x in xs] for z,y in p]); g=surf(P); n=g.N; n[(n[:,1]<-.01)|(n[:,2]<-.01)]*=-1; return fixw(g).mat(mt)
def bay(name,back,floor=None,props=(),light='#FFF3E2',k=1.,sk='#F4F7FF',skk=.85,rail='#EEF2F2',lights=(),G=1,res=(9,6,6),local=(),nh=192,side=None,rough=5,dark=False,more=None):
    floor=floor or back; mb=mat(name+'_b',back,rough=rough,f0=.03); mf=mat(name+'_f',floor,rough=rough,f0=.03); ms=mat(name+'_s',side or back,rough=rough,f0=.03); mr=mat('bay_rail'+rail,rail,f0=.05,rough=3)
    P=(BZ1-BZ0); zc=(BZ0+BZ1)/2; g=[cove(BW,BH,BZ0,BZ1,mt=mb)]; r=g[0]; f=(r.P[:,1]<1e-4)&(r.N[:,1]>.99)
    if floor!=back: r.M=np.where(f[r.T].all(1),mf,mb).astype(I32)
    g+=[plane(P,BH,.08).tf(T(-BW/2,BH/2,zc)@RY(math.pi/2)).mat(ms),plane(P,BH,.08).tf(T(BW/2,BH/2,zc)@RY(-math.pi/2)).mat(ms),plane(BW,P,.10).tf(T(0,BH,zc)@RX(math.pi/2)).mat(ms)]
    for y in (-.085,BH+.085): g+=[rbox(BW+1.2,.17,.06,.012,3,.12).at(0,y,BZ1+.03).mat(mr)]
    for x in (-1,1): g+=[rbox(.10,BH+1.6,.09,.012,3,.12).at(x*(BW/2+.05),BH/2,BZ1+.02).mat(MATS['steel_d'])]
    g+=[plane(BW+1.2,.9,.2).at(0,-.62,BZ1-.25).mat(MATS['dark']),plane(BW+1.2,.9,.2).at(0,BH+.62,BZ1-.25).mat(MATS['dark'])]
    d={'bay':join(g)}
    if props: d['props']=join(list(props))
    d.update(more or {})
    L=[Light((0,BH-.02,BZ1-.30),(1.55,0,0),(0,-.02,.16),light,9.5*k,0)]+list(lights)
    u,v=np.array(L[0].a[3:6]),np.array(L[0].a[6:9])
    if np.cross(u,v)[1]>0: L[0].a[3:6]=list(-u)
    return Set(name,d,L,sky(sk,sk,'#5A6468',skk),G=G,box=((-BW/2+.1,.06,BZ0+.15),(BW/2-.1,BH-.15,BZ1+.9)),res=res,envpos=(0,1.0,1.2),nh=nh,ns=49,passes=2,local=local)
RAILZ=BZ1+.062; _S={}; BUILD={}
def stage(n): # get a stage by colour name, or one you registered: BUILD['kitchen']=lambda: bay('kitchen','#0F5160','#F4E3BE',[props...])
    if n not in _S:
        if n in BUILD: _S[n]=BUILD[n]()
        else: b,f,l,k,s=STAGE[n]; _S[n]=bay('st_'+n,b,f,light=l,k=k,skk=s)
    return _S[n]
def bv(n,ex=0.,ey=.98,ez=5.0,ax=0.,ay=.76,az=0.,fov=23.6,**k): # camera on a stage
    ay-=.10; fov+=1.6; kw=dict(exposure=1.16,dof=6,maxr=10,focus=ez-.10,bloom=.28,bth=1.05,contrast=.18,vig=.30,sat=1.08); kw.update(k); v=View(stage(n) if isinstance(n,str) else n,(ex,ey,ez),(ax,ay,az),fov,**kw); core.LASTV=v; return v
# ---------------------------------------------------------------- timeline and sound events
REC={}   # filled by sounds.py while it walks the film
def shot(t0,t1,tr='cut',d=.55,c=None): # tr: cut | push (through the lens) | whip, whipr (fast pan) | iris (opens from the point c=(x,y) 0..1) | slab (sheets of the story colours) | post (something passes the lens) | dip (through black) | fade
    def w(f): SHOTS.append(dict(t0=t0,t1=t1,f=f,tr=tr,d=d if tr!='cut' else 0,c=c)); return f
    return w
def chapter(t,n): CHAPTERS.append((t,n))
def fx(t,name,db=0.,pan=0.): FX.append((t,name,db,pan))   # a hand placed sound, see foley.py for names
def ev(kind,t,*a):
    if core.__dict__.get('RECORD'): REC.setdefault((kind,round(float(t),3))+tuple(round(float(x),2) if isinstance(x,(int,float,np.floating)) else x for x in a[:1]),(core.CUR,)+a)
def pan(v,p): x,y,z=v.project(p); return float(np.clip(x/core.W*2-1,-1,1)) if z>0 else 0.
BR=(1850,935); BL=(70,935)   # label corners: bottom right is the default
def lab(v,name,t,a,b,at=BR,anchor=(1,.5),dy=54,rot=.045,scale=1.,din=.42,dout=.26):
    if t<a or t>b+dout: return
    ev('lab',a,name,b,at[0]/960-1-(.27 if anchor[0]>.9 else 0)); k=back(t,a,a+din,1.5); o=ein(t,b,b+dout,2); al=seg(t,a,a+din*.55)*(1-o); v.ov.append((name,at[0],at[1]+dy*(1-k)+o*46,dict(scale=scale*(.95+.05*k),alpha=al,rot=rot*(1-k),anchor=anchor)))
def labp(v,name,t,a,b,p,dx=0,dy=0,**k): # label pinned to a point in the 3-D world
    if t<a or t>b+.3: return
    x,y,z=v.project(p); 
    if z>0: lab(v,name,t,a,b,at=(x*1080/core.H+dx,y*1080/core.H+dy),anchor=k.pop('anchor',(.5,.5)),**k)
def digits(v,n,cx,cy,scale=1.,alpha=1.):
    s=f'{int(n):,}'; ws=[(52 if c==',' else 116)*scale for c in s]; x=cx-sum(ws)/2
    for c,w in zip(s,ws): v.ov.append(('dg'+('c' if c==',' else c),x+w/2,cy,dict(scale=scale,alpha=alpha))); x+=w
# ---------------------------------------------------------------- actors and objects
def shadow(v,x,z,r,a=.6,gy=0.,rz=None): return None  # owner order 2027-01-01: shadows deleted everywhere (they showed as dots)
def angd(a,b): return (b-a+math.pi)%(2*math.pi)-math.pi
def look(t,a,b,amp=.4,f=.55): return amp*math.sin((t-a)*2*math.pi*f)*bump(t,a,a+.3,b-.3,b)
def tub(v,label,x,y,z,ry=0.,s=1.7,sh=.7,gy=None,tilt=0.,roll=0.,alpha=1.,tint=(1,1,1),em=(0,0,0),sy=1.,layer=0): # label = texture name made with wraplabel()
    ry+=.92*math.atan2(v.eye[0]-x,v.eye[2]-z)  # labels always turn to the lens
    v.add(D['tub'],T(x,y,z)@RY(ry)@RZ(roll)@RX(tilt)@S(s,s*sy,s),[pic(label),MATS['white'],MATS['lid']],tint=tint,em=em,alpha=alpha,layer=layer)
    if sh>0: g=y if gy is None else gy; shadow(v,x,z,.082*s,sh*(1-clamp((y-g)*2.2)),g)
def bagd(v,label,x,y,z,ry=0.,rx=-.03,rz=0.,s=1.,i=0,sh=.6,gy=None):
    v.add(D[f'bag{i%3}'],T(x,y,z)@RY(ry)@RX(rx)@RZ(rz)@S(s),[pic(label,rough=1,f0=.07),MATS['foil']])
    if sh>0: g=y if gy is None else gy; shadow(v,x,z,.135*s,sh*(1-clamp((y-g)*2.2)),g,.075*s)
def obj(v,n,x,y,z,ry=0.,s=1.,r=.2,sh=.6,gy=0.,mats=None,**k): v.add(D[n],T(x,y,z)@RY(ry)@S(s),mats,**k); shadow(v,x,z,r,sh*(1-clamp((y-gy)*2.2)),gy)
def board(v,label,x,y,z,w,h,ry=0.,rx=0.,rz=0.): v.add(D['board'],T(x,y,z)@RY(ry)@RX(rx)@RZ(rz)@S(w,h,1),[pic(label,rough=5,f0=.02),MATS['white']])
def clock(v,x,y,z,hours): v.add(D['clock'],T(x,y,z)); v.add(D['hh'],T(x,y,z)@RZ(-hours/12*2*math.pi)); v.add(D['hm'],T(x,y,z)@RZ(-(hours%1)*2*math.pi))
def drop(t,a,h=1.1,d=.26,snd='tub'): # drop with two small bounces: height above target
    """use: q=drop(t,a); if q is not None: tub(v,'lbl',x,q,z,gy=0)"""
    x=t-a
    if 0<=x<d+.4: ev('drop',a+d,snd)
    if x<0: return None
    if x<d: return h*(1-(x/d)**2)
    x-=d
    for hh,dd in ((.10*h,.20),(.03*h,.12)):
        if x<dd: k=x/dd; return hh*4*k*(1-k)
        x-=dd
    return 0.
def ringp(v,x,y,z,t,a,r=.5,d=.6,col=rgb(HERO,1.9),k=1.,face=False):
    q=seg(t,a,a+d)
    if 0<q<1: ev('ring',a,x)
    if 0<q<1: R=r*(.25+.75*(1-(1-q)**3)); MM=T(x,y,z)@(RX(math.pi/2) if face else np.eye(4))@S(2*R,1,2*R); v.add(D['ringf'],MM,tint=(1,1,1),em=tuple(c*k*(1-q)*1.6 for c in col),mats=M('ringk'),layer=4)
def glow(v,p,r,col,a): # soft additive ball facing the lens
    f=v.eye-np.array(p); yaw=math.atan2(f[0],f[2]); pit=-math.atan2(f[1],math.hypot(f[0],f[2])); v.add(D['quad'],T(*p)@RY(yaw)@RX(pit)@S(2*r,2*r,1),M('glowk'),em=tuple(c*a for c in col),layer=4)
def coins(v,x,y,z,n,s=2.6,t=None,a=0.,dt=.06,j=1):
    for i in range(n):
        q=0. if t is None else drop(t,a+i*dt,.9,.22,'coin')
        if q is None: continue
        rg=np.random.RandomState(i*7+j); v.add(D['coin'],T(x+rg.uniform(-.008,.008)*s*.4,y+i*.0142*s+q,z+rg.uniform(-.008,.008)*s*.4)@RY(rg.uniform(-.5,.5))@S(s))
    if n and (t is None or t>=a+.15): shadow(v,x,z,.058*s,.7,y)
def coinfly(v,t,a,p0,p1,d=.5,s=2.0):
    f=seg(t,a,a+d)
    if 0<f<1: ev('fly',a,d)
    if 0<f<1: x,y,z=lerp3(p0,p1,ss(f)); v.add(D['coin'],T(x,y+.45*4*f*(1-f)*.7,z)@RX(math.pi/2+9*f)@RY(6*f)@S(s))
def rail(v,name,x,t,a,b,w=.96,h=.24): # physical label on the front edge of the stage
    if t<a or t>b+.35: return
    ev('lab',a,name,b,x/1.6); k=back(t,a,a+.5,1.3); o=ein(t,b,b+.3,2); v.add(D['quad'],T(x+(1-k)*.9,-.085-o*.3,RAILZ+.012)@S(w,h,1),[pic(name,rough=5,f0=.02)])
