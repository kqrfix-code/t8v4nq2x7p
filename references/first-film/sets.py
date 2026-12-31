"""The places of the film. Each set is built once, lit once (GI bake) and cached."""
from props import *
import random
PW=.80; X0=-11*PW; ND=24   # freezer: 24 doors, hero door is index 11 -> its hinge post stands at x=0
SHY=[.24,.60,.94,1.28,1.62]
def hinge_l(): # leaf on the post + barrel
    g=[rbox(.062,.40,.012,.004,2).at(-.004,0,.041)]+[cyl(.021,.124,.004,20).at(.046,-.20+.138*k,.052) for k in range(3)]
    g+=[cyl(.0085,.006,.002,12).tf(T(-.004,y,.046)@RX(math.pi/2)) for y in (-.14,0,.14)]; return join(g)
def hinge_r(): # leaf on the door, origin on the barrel axis
    g=[rbox(.150,.40,.012,.004,2).at(.088,0,-.006)]+[cyl(.0085,.006,.002,12).tf(T(x,y,-.001)@RX(math.pi/2)) for y in (-.14,0,.14) for x in (.06,.125)]; return join(g)
def door_frame(): # origin on barrel axis (x=.046,z=.052 from post centre); slots 0 frame 1 handle
    w,h,b=PW-.052,1.90,.042; cx=w/2-.02; g=[rbox(b,h,.034,.006,2).at(cx-w/2+b/2,h/2+.18,-.024),rbox(b,h,.034,.006,2).at(cx+w/2-b/2,h/2+.18,-.024),rbox(w,b,.034,.006,2).at(cx,.18+b/2,-.024),rbox(w,b,.034,.006,2).at(cx,.18+h-b/2,-.024)]
    hx=cx+w/2-.045; g+=[tube([(hx,.86,-.008),(hx,.86,.030),(hx,.90,.040),(hx,1.40,.040),(hx,1.44,.030),(hx,1.44,-.008)],.012,12).mat(1)]; return join(g)
def tub_static(t,hi=0): g=g_tub(seg=28 if hi else 18,hi=bool(hi)); return g.rem([MATS[t],MATS['white' if t[4]=='c' else 'cream'],MATS['lid' if t[4]=='c' else 'lidh']])
COLD=['tub_c1','tub_c2','tub_c3','tub_c4','tub_c5','tub_c6','tub_c7','tub_c8']
def row(rg,kinds,n,run=(2,3)): # facings come in runs, like a real shelf
    o=[]
    while len(o)<n: k=rg.choice(kinds); o+=[k]*rg.choice(run)
    return o[:n]
def cabinet(i0,i1,empty=(),skip_hero=True,seed=3,products=True):
    """freezer run from post i0 to post i1"""
    x0,x1=X0+i0*PW,X0+i1*PW; L=x1-x0; cx=(x0+x1)/2; g=[]; st=MATS
    g+=[plane(L,1.98,.07).tf(T(cx,1.17,-.62)).mat(st['white']),floor_(L,.62,.07).at(cx,.186,-.31).mat(st['white']),plane(L,.62,.07).tf(T(cx,2.14,-.31)@RX(math.pi/2)).mat(st['white'])]
    g+=[rbox(L,.18,.70,.004,1,.12).at(cx,.09,-.33).mat(st['dark']),rbox(L,.38,.78,.01,2,.12).at(cx,2.34,-.31).mat(st['ink']),plane(.62,2.0,.1).tf(T(x0+.001,1.16,-.31)@RY(math.pi/2)).mat(st['white']),plane(.62,2.0,.1).tf(T(x1-.001,1.16,-.31)@RY(-math.pi/2)).mat(st['white'])]
    for i in range(i0,i1+1):
        x=X0+i*PW; g+=[rbox(.064,1.97,.062,.008,2,.09).at(x,1.165,.005).mat(st['gun'])]
        if i>i0: g+=[rbox(.010,1.80,.012,.003,1,.2).at(x-.026,1.16,-.036).mat(st['em_w'])]
        if i<i1: g+=[rbox(.010,1.80,.012,.003,1,.2).at(x+.026,1.16,-.036).mat(st['em_w'])]
    for y in SHY: g+=[rbox(L,.012,.52,.004,1,.09).at(cx,y-.006,-.33).mat(st['steel']),plane(L,.044,.10,uvs=(L/.62,1)).tf(T(cx,y+.004,-.062)@RX(-.12)).mat(st['rail'])]
    out={f'cab{i0}':join(g)}; rg=random.Random(seed+i0)
    if products:
        for i in range(i0,i1):
            if i in empty: continue
            hi=9<=i<=13; pr=[]
            for s,y in enumerate(SHY):
                ks=row(rg,COLD,5); 
                for j,t in enumerate(ks):
                    if i==11 and s==0 and j==0 and skip_hero: continue
                    x=X0+i*PW+.08+j*.16+rg.uniform(-.003,.003)
                    for z in ((-.145,-.315) if hi else (-.145,)): pr.append(tub_static(t,hi).tf(T(x,y,z+rg.uniform(-.006,.006))@RY(rg.uniform(-.12,.12))))
            out[f'pr{i}']=join(pr)
    return out
def doors_static(i0,i1,skip=()):
    g=[]; f,h,hr,hl=door_frame().rem([MATS['steel_d'],MATS['chrome']]),None,hinge_r().mat(MATS['hinge']),hinge_l().mat(MATS['hinge'])
    for i in range(i0,i1):
        x=X0+i*PW; g+=([] if i in skip else [hl.at(x,.38,0)])+[hl.at(x,1.86,0)]
        if i in skip: continue
        g+=[f.at(x+.046,0,.052),hr.at(x+.046,.38,.052),hr.at(x+.046,1.86,.052)]
    return join(g)
def door_lights(i0,i1,k=1.,g=1):
    L=[]
    for i in range(i0,i1+1):
        x=X0+i*PW
        for s in (-1,1):
            if (i==i0 and s<0) or (i==i1 and s>0): continue
            L.append(Light((x+s*.030,1.16,-.045),(s*.010,0,.010),(0,.90,0),'#DDF4FF',34*k,g)); 
            u,v=np.array(L[-1].a[3:6]),np.array(L[-1].a[6:9]); n=np.cross(u,v)
            if n[2]>0 or n[0]*s<0: L[-1].a[3:6]=list(-u)
        if i<i1: L.append(Light((x+PW/2,1.16,-.028),(-.33,0,0),(0,.92,0),'#E9F8FF',.62*k,g))  # front fill so labels read
    return L
def freezer():
    m=mat; fl=m('fz_floor','#6E8E92','tile',f0=.05,rough=2,mirror=.85,wrap=1); ce=m('fz_ceil','#33484F',rough=5,f0=.02); wl=m('fz_wall','#2C4850',rough=5,f0=.03); pn=m('fz_panel','#9FC9D6',em='#9CCBE0',emk=.55); dk=m('fz_dark','#25393F',rough=4)
    x0,x1=X0-1.6,X0+ND*PW+1.6; L=x1-x0; cx=(x0+x1)/2; env=[floor_(L,5.4,.11,uvs=(L/1.2,4.5)).at(cx,0,2.7).mat(fl),plane(5.6,3.5,.25).tf(T(x0,1.75,2.2)@RY(math.pi/2)).mat(wl),plane(5.6,3.5,.25).tf(T(x1,1.75,2.2)@RY(-math.pi/2)).mat(wl)]; opp=[plane(L,3.5,.3).tf(T(cx,1.75,4.95)@RY(math.pi)).mat(wl)]; ceil=[plane(L,5.6,.3).tf(T(cx,3.5,2.2)@RX(math.pi/2)).mat(ce)]; far=[floor_(L,11,.35,uvs=(L/1.2,9.17)).at(cx,0,10.9).mat(fl)]
    env+=[plane(1.6,1.0,.2).tf(T(X0-.8,3.0,-.62)).mat(wl),plane(1.6,3.5,.2).tf(T(X0-.8,1.75,-.10)).mat(wl),plane(1.6,3.5,.2).tf(T(X0+ND*PW+.8,1.75,-.10)).mat(wl),plane(ND*PW,1.0,.2).tf(T(X0+ND*PW/2,3.02,-.10)).mat(wl)]
    LG=door_lights(0,ND)
    for x in np.arange(x0+1.6,x1-1,2.4): ceil.append(rbox(1.3,.03,.28,.01,1,.2).at(x,3.48,2.0).mat(pn)); LG.append(Light((x,3.45,2.0),(.65,0,0),(0,0,.14),'#A9D3E8',3.2,0))
    rg=random.Random(4) # opposite aisle in silhouette
    for y in (.10,.55,1.0,1.45,1.9): opp.append(rbox(L-3,.03,.5,.005,1,.4).at(cx,y,4.6).mat(dk))
    for y in (.12,.57,1.02,1.47):
        x=x0+1.7
        while x<x1-1.9:
            w,h=rg.uniform(.12,.30),rg.uniform(.18,.36); opp.append(rbox(w,h,.2,.01,1).at(x+w/2,y+h/2,4.45).mat(dk).col(rg.choice(['#ffffff','#99aabb','#cc9977','#77aacc','#ccbbaa']))); x+=w+.015
    for i in range(0,ND,3): env.append(plane(1.05,.13).tf(T(X0+(i+1.5)*PW,2.35,.0815)).mat(MATS['s_frozen']))
    d={'env':join(env),'opp':join(opp),'far':join(far),'ceil':join(ceil)}; d.update(cabinet(0,12,empty=(0,1),seed=3)); d.update(cabinet(12,24,seed=9)); 
    d['doors']=doors_static(0,ND,skip=(11,))
    LG.append(Light((.9,3.2,2.6),(.5,0,0),(0,-.25,.35),'#FFF0DC',24.0,2))  # warm key above the hero door, own group
    u,v=np.array(LG[-1].a[3:6]),np.array(LG[-1].a[6:9]); 
    if np.cross(u,v)[2]>0: LG[-1].a[3:6]=list(-u)
    return Set('freezer',d,LG,sky('#0B1A20','#0B1A20','#0B1A20',.25,0),G=3,box=((X0-1,.1,-.5),(X0+ND*PW+1,2.6,4.2)),res=(48,6,12),envpos=(.6,1.0,1.4),nh=128,ns=36,passes=2,envgain=[1,1,1],local=[(((.02,.30,-.32),(.78,2.0,-.12)),(6,11,3)),(((X0+.05,.30,-.32),(X0+2*PW-.05,2.0,-.12)),(8,11,3))])
_S={}
BUILD={'freezer':freezer}
def get(n):
    if n not in _S: _S[n]=BUILD[n]()
    return _S[n]
def build_dyn():
    d=lambda n,g,m,**k: D.__setitem__(n,Dyn(g,m,key=n,**k))
    d('door',door_frame(),M('steel_d','chrome')); d('hinge_r',hinge_r(),M('hinge')); d('hinge_l',hinge_l(),M('hinge')); d('gdoor',plane(PW-.13,1.82),M('glass'),ao=False); d('glong',plane(1,1.86),M('glass'),ao=False)
def door(v,th=0.,x=0.,frost=0.,xr=0.): # hero door opened by th radians
    A=T(x+.046,0,.052)@RY(-th); v.add(D['door'],A); ly,al=(3,1-.86*xr) if xr>.01 else (0,1.); v.add(D['hinge_r'],A@T(0,.38,0),layer=ly,alpha=al); v.add(D['hinge_l'],T(x,.38,0),layer=ly,alpha=al); v.add(D['hinge_r'],A@T(0,1.86,0)); v.add(D['gdoor'],A@T((PW-.052)/2-.02,1.13,-.024),layer=2)
    if frost: v.add(D['quad'],A@T((PW-.052)/2-.02,1.13,-.020)@S(PW-.13,1.82,1),M('frost'),alpha=frost,layer=3)
def glass_run(v): # all other doors
    a=X0; b=0.; v.add(D['glong'],T((a+b)/2,1.13,.028)@S(b-a,1,1),layer=2); a=PW; b=X0+ND*PW; v.add(D['glong'],T((a+b)/2,1.13,.028)@S(b-a,1,1),layer=2)
# ================================================================== display bays: every story beat lives on one long shelf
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
RAILZ=BZ1+.062
# --- props for the bays
def palm(h=1.0,seed=0,lean=.12):
    rg=np.random.RandomState(seed); t=np.linspace(0,1,14); path=np.stack([lean*h*t**2,h*t,0*t],1); g=[tube(path,np.interp(t,[0,.12,1],[.040*h,.028*h,.017*h]),10).mat(MATS['trunk'])]; top=path[-1]
    for i in range(9):
        a=i*2*math.pi/9+rg.uniform(-.2,.2); L=h*rg.uniform(.40,.52); s=np.linspace(0,1,12); x=L*s; y=h*.10*np.sin(s*2.2)-h*.30*s**2.2; w=h*.075*np.sin(np.clip(s*1.02+.03,0,1)*math.pi)**.7; prof=[(-1,-.35),(-.5,.05),(0,.16),(.5,.05),(1,-.35)]
        P=np.array([[(xx,yy+wy*ww*.6,q*ww) for q,wy in prof] for xx,yy,ww in zip(x,y,w)]); g.append(surf(P).tf(T(*top)@RY(a)).mat(MATS['leaf' if i%2 else 'leafd']))
    g.append(sphere(.035*h,12,8).at(*top).mat(MATS['trunk'])); return join(g)
def house(w=.62,h=.36,d=.46,wall='wall_h',roof='roof'):
    g=[rbox(w,h,d,.012,2,.12).at(0,h/2,0).mat(MATS[wall])]; rh=.24*w/.62; ov=.05; P=np.array([(-w/2-ov,0),(w/2+ov,0),(0,rh)]); g.append(extrude([(P,[])],d+2*ov).tf(T(0,h-.004,-(d/2+ov))).mat(MATS[roof]))
    g+=[rbox(.11,.20,.02,.005,2).at(-.12*w/.62,.10,d/2+.004).mat(MATS['door_h']),rbox(.15,.12,.02,.005,2).at(.14*w/.62,.19,d/2+.002).mat(MATS['white']),rbox(.125,.095,.02,.004,1).at(.14*w/.62,.19,d/2+.006).mat(MATS['win_h']),rbox(.07,.15,.07,.006,2).at(w*.27,h+rh*.62,-.02).mat(MATS['wall_h'])]; return join(g)
def sale(): return join([rbox(.022,.34,.022,.004,2).at(0,.17,0).mat(MATS['wood']),rbox(.26,.14,.018,.006,2,mats=[1,1,1,1,0,1]).rem([MATS['s_sale'],MATS['white']]).at(0,.33,.014)])
def hills(seed,y0,amp,z,m,W=3.6,n=60):
    rg=np.random.RandomState(seed); x=np.linspace(-W/2,W/2,n); y=y0+amp*(np.sin(x*1.7+rg.uniform(0,6))*.5+np.sin(x*3.1+rg.uniform(0,6))*.28+np.sin(x*5.3+rg.uniform(0,6))*.12); P=np.r_[np.c_[x,y],[(W/2,0),(-W/2,0)]]; return extrude([(P,[])],.05).at(0,0,z).mat(MATS[m])
def table(w,d,h,top='wood',leg='white',t=.05):
    g=[rbox(w,t,d,.014,3,.06).at(0,h-t/2,0).mat(MATS[top])]
    for x in (-1,1):
        for z in (-1,1): g.append(cyl(.024,h-t,.004,14).at(x*(w/2-.09),0,z*(d/2-.08)).mat(MATS[leg]))
    return join(g)
def bowl(r=.105,h=.075,m='white'): return lathe([[(0,0),(r*.45,0)],[(r*.45,0),(r*.47,.010),(r*.62,.022),(r*.86,h*.55),(r,h)],[(r,h),(r-.004,h+.004),(r-.010,h)],[(r-.010,h),(r*.80,h*.5),(r*.5,.026),(0,.020)]],32,[0]*4).mat(MATS[m])
def machine(): # ice-cream maker body (static); paddle and lamp are animated
    g=[rbox(.50,.30,.42,.05,4,.06).at(0,.15,0).mat(MATS['cream']),lathe([[(.155,0),(.165,.004),(.165,.16),(.160,.166)],[(.160,.166),(.150,.166),(.145,.160)],[(.145,.160),(.140,.03),(0,.03)]],40,[0]*3).at(-.05,.30,0).mat(MATS['steel']),rbox(.09,.46,.12,.02,3,.06).at(.20,.45,0).mat(MATS['cream']),rbox(.36,.07,.12,.02,3,.06).at(.07,.68,0).mat(MATS['cream']),cyl(.020,.10,.003,14).at(-.05,.56,0).mat(MATS['steel'])]
    g+=[cyl(.040,.022,.005,24).tf(T(.13,.15,.21)@RX(math.pi/2)).mat(MATS['orange']),cyl(.018,.014,.004,16).tf(T(.02,.15,.21)@RX(math.pi/2)).mat(MATS['steel_d']),cyl(.018,.014,.004,16).tf(T(-.05,.15,.21)@RX(math.pi/2)).mat(MATS['steel_d'])]; return join(g)
def jar(c,h=.16,r=.045): return join([cyl(r,h,.008,24).col(c).mat(MATS['white']),cyl(r*.92,.022,.004,24).at(0,h,0).mat(MATS['wood'])])
def crate_stack(): return join([rbox(.42,.30,.32,.008,2,.1).mat(MATS['kraft'])])
def carton(w=.42,h=.30,d=.32,face='box_c'): # open carton with flaps
    t=.008; g=[rbox(w,t,d,.003,1,.1).at(0,t/2,0),rbox(t,h,d,.003,1,.1).at(-w/2,h/2,0),rbox(t,h,d,.003,1,.1).at(w/2,h/2,0),rbox(w,h,t,.003,1,.1).at(0,h/2,-d/2)]; g=[x.mat(1) for x in g]+[rbox(w,h,t,.003,1,.1,mats=[1,1,1,1,0,1]).at(0,h/2,d/2)]
    for x,a in ((-w/2,.7),(w/2,-.7)): g.append(rbox(.17,t,d,.003,1).at(-.085 if x<0 else .085,0,0).tf(T(x,h,0)@RZ(-a if x<0 else -a)).mat(1))
    for z,a in ((-d/2,-.8),(d/2,.8)): g.append(rbox(w,t,.15,.003,1).at(0,0,-.075 if z<0 else .075).tf(T(0,h,z)@RX(a)).mat(1))
    return join(g)
def b_cali(): 
    P=[hills(3,.62,.16,-.96,'hill2'),hills(8,.40,.13,-.82,'hill1'),cyl(.24,.02,.004,40).tf(T(-1.05,1.42,-.985)@RX(math.pi/2)).mat(MATS['sun']),palm(1.25,1,.10).at(-1.42,0,-.35),palm(.95,2,-.14).at(1.52,0,-.50),palm(.72,4,.12).at(.42,0,-.66)]
    P+=[house().tf(T(-.72,0,-.42)@RY(.16)),house(.54,.32,.42,'cream','door_h').tf(T(1.02,0,-.36)@RY(-.22)),house(.44,.27,.36,'wall_h','roof').tf(T(.14,0,-.52)@RY(.05)),sale().tf(T(-.34,0,-.02)@RY(.15)),sale().tf(T(1.42,0,.06)@RY(-.2)),floor_(3.6,.26,.08).at(0,.004,.36).mat(mat('road','#8A8178',rough=5,f0=.02))]
    return bay('b_cali','#A5DCE4','#E8C08E',P,light='#FFE9C6',k=1.25,sk='#FFF2DC',skk=.95)
def b_peach(): return bay('b_peach','#F0A878','#F6CFA4',light='#FFF0DA',k=1.1)
def b_doc(): 
    P=[table(1.1,.5,.42,'white','steel').at(.75,0,-.35),rbox(.44,.56,.02,.01,2,.1).at(-1.10,1.30,-1.03).mat(MATS['white']),rbox(.40,.12,.02,.01,2).at(.80,1.42,-1.03).mat(MATS['teal']),rbox(.12,.40,.02,.01,2).at(.80,1.42,-1.028).mat(MATS['teal'])]+[rbox(.30-.05*i,.016,.01,.004,1).at(-1.10,1.48-.075*i,-1.012).mat(MATS['ink']) for i in range(5)]
    P+=[rbox(.20,.008,.27,.003,1).tf(T(.62,.425,-.25)@RY(.2)).mat(MATS['paper']),cyl(.035,.09,.004,18).at(1.10,.42,-.40).mat(MATS['teal']),rbox(.62,.05,.5,.02,3,.08).at(-1.15,.26,-.45).mat(MATS['teal']),rbox(.56,.24,.44,.02,2,.1).at(-1.15,.12,-.45).mat(MATS['white'])]
    return bay('b_doc','#CFE3DE','#EDF3F0',P,light='#F6FBFF')
def b_taste():
    P=[rbox(3.1,.30,.72,.03,3,.06).at(0,.15,-.16).mat(MATS['cream'])]+[bowl(.155,.108).at(-1.05+.70*i,.30,-.06) for i in range(4)]+[palm(.5,7).at(5,0,0)]
    return bay('b_taste','#E9B95E','#F3D79B',P[:-1],light='#FFF2DC',k=1.05)
def b_kitchen():
    ti=mat('ktile','#2F8088','tile',rough=2,f0=.06,wrap=1); P=[plane(BW-.02,1.75,.06,uvs=(9,4.4)).at(0,1.24,-1.045).mat(ti),rbox(BW-.04,.36,.98,.02,3,.06).at(0,.18,-.44).mat(mat('ktop','#F3E7D0',rough=2,f0=.06)),machine().at(-.80,.36,-.46)]
    P+=[rbox(1.35,.03,.20,.006,2,.08).at(.95,1.36,-.93).mat(MATS['wood'])]+[jar(c,h).at(.42+.17*i,1.375,-.93) for i,(c,h) in enumerate([('#F6D9A0',.17),('#C98A5B',.13),('#FFFFFF',.19),('#8FC1B4',.14),('#E8A08C',.17),('#6B3D26',.15)])]
    P+=[rbox(.80,.66,.03,.01,2,.08).at(-1.12,1.38,-1.035).mat(MATS['white']),rbox(.36,.58,.034,.004,1).at(-1.31,1.38,-1.03).mat(MATS['win_h']),rbox(.36,.58,.034,.004,1).at(-.93,1.38,-1.03).mat(MATS['win_h']),cyl(.11,.17,.01,28).at(-.28,.36,-.72).mat(MATS['copper']),bowl(.10,.07,'cream').at(-.22,.36,-.28)]
    return bay('b_kitchen','#2F8088','#D9C7A5',P,light='#FFEFD6',k=1.15,sk='#FFF4E4')
def b_teal(): return bay('b_teal','#0F5160','#17616F',light='#FFF1DE',k=1.5,skk=.95)
def b_cold(): return bay('b_cold','#CFE6EC','#E6F1F3',light='#F2FBFF',k=1.05,sk='#E6F3FA',skk=.9,rail='#EEF2F2')
def tubrow(y,z,n,s,seed,x0=-1.6,p=.30,sh=True):
    rg=random.Random(seed); g=[]
    for i,k in enumerate(row(rg,COLD,n)): g.append(tub_static(k,0).tf(T(x0+i*p,y,z)@RY(rg.uniform(-.1,.1))@S(s)))
    return g+([rbox(BW-.02,.03,.34,.006,2,.08).at(0,y-.015,z).mat(MATS['white']),plane(BW-.02,.055,.2,uvs=(5,1)).at(0,y-.02,z+.172).mat(MATS['rail'])] if sh else [])
def b_ice(): return bay('b_ice','#CFE6EC','#E6F1F3',tubrow(1.30,-.84,11,1.45,5,-1.55,.31),light='#F2FBFF',k=1.05,sk='#E6F3FA',skk=.9)
def b_lemon(): return bay('b_lemon','#F0D693','#F7E9C2',[rbox(.62,.80,.03,.01,2,.08).at(-1.30,1.36,-1.035).mat(MATS['white']),rbox(.54,.72,.034,.004,1).at(-1.30,1.36,-1.03).mat(MATS['win_h']),rbox(.03,.72,.04,.004,1).at(-1.30,1.36,-1.022).mat(MATS['white']),rbox(.54,.03,.04,.004,1).at(-1.30,1.36,-1.022).mat(MATS['white']),rbox(1.0,.30,.03,.01,2,.08,mats=[1,1,1,1,0,1]).rem([mat('s_frozen2','#ffffff','s_frozen',f0=.02,rough=5),MATS['white']]).at(.05,1.56,-1.03)],light='#FFF6E2',k=1.05,skk=.9)
def b_lav(): return bay('b_lav','#C5C3E6','#DAD8EF',[rbox(.17,.004,.035,.001,1).at(-1.6+.30*i,.003,.42).mat(MATS['white']) for i in range(11)]+[rbox(3.4,.004,.02,.001,1).at(0,.003,.60).mat(MATS['white'])],light='#F8F6FF',k=1.05,skk=.9)
def b_mint():
    g=[]; cs=['orange','white','brass','teal']
    for s in range(3):
        x0=-1.7+s*1.14
        for i in range(7): u=(i+.5)/7; x=x0+1.12*u; y=1.86-.16*4*u*(1-u); g.append(extrude([(np.array([(-.062,0),(.062,0),(0,-.15)]),[])],.006).at(x,y,-.70+.01*s).mat(MATS[['orange','white','red','teal'][(i+s)%4]]))
        g.append(tube([(x0+1.12*u,1.865-.16*4*u*(1-u),-.70+.01*s) for u in np.linspace(0,1,12)],.006,6).mat(MATS['white']))
    return bay('b_mint','#B4DFCB','#D6EFE2',g,light='#FFFDF2',k=1.05,skk=.9)
def b_rose(): return bay('b_rose','#F0BDB0','#F8DCD2',tubrow(1.30,-.84,11,1.45,8,-1.55,.31),light='#FFF6EE',k=1.05,skk=.9)
def b_deal():
    P=[table(1.7,.62,.50,'woodd','ink',.06).at(0,0,-.30),cyl(.012,.62,.003,10).at(0,1.50,-.30).mat(MATS['ink']),lathe([[(.05,.0),(.20,-.12)],[(.20,-.12),(.19,-.12),(.045,-.005)]],32,[0,0]).at(0,1.50,-.30).mat(MATS['orange']),sphere(.05,16,10).at(0,1.40,-.30).mat(MATS['em_w']),rbox(.52,.72,.02,.008,2,.1).at(-1.20,1.28,-1.035).mat(MATS['cream']),rbox(.44,.64,.022,.004,1).at(-1.20,1.28,-1.03).mat(MATS['teal']),rbox(.9,.03,.2,.006,2,.08).at(1.15,1.20,-.94).mat(MATS['woodd'])]+[jar(c,h,.05).at(.86+.19*i,1.215,-.94) for i,(c,h) in enumerate([('#E9D7B4',.18),('#A9C7BE',.24),('#D98A6A',.14),('#EDE6D6',.21)])]
    Lp=Light((0,1.36,-.30),(.17,0,0),(0,0,-.17),'#FFD9A0',26,0); u,v=np.array(Lp.a[3:6]),np.array(Lp.a[6:9]); 
    if np.cross(u,v)[1]>0: Lp.a[3:6]=list(-u)
    return bay('b_deal','#2D5A4C','#54796A',P,light='#FFE9CC',k=.7,skk=.55,lights=[Lp])
def geo_us():
    import json,tarfile; f=HERE+'/cache/us.npz'
    if os.path.exists(f): z=np.load(f,allow_pickle=True); return z['st'].item(),z['co'].item()
    tj=json.load(tarfile.open(HERE+'/us-atlas-3.0.1.tgz').extractfile('package/counties-10m.json')); sc,tr=tj['transform']['scale'],tj['transform']['translate']; arcs=[np.cumsum(np.array(a,float),0)*sc+tr for a in tj['arcs']]
    def ring(r):
        o=[]
        for a in r: p=arcs[a] if a>=0 else arcs[~a][::-1]; o.append(p if not o else p[1:])
        return np.concatenate(o)
    def geom(g): return [[ring(r) for r in p] for p in (g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']])]
    st={g['id']:geom(g) for g in tj['objects']['states']['geometries'] if g.get('arcs')}; co={g['id']:geom(g) for g in tj['objects']['counties']['geometries'] if g.get('arcs') and g['id'].startswith('06')}; np.savez(f,st=np.array(st,object),co=np.array(co,object)); return st,co
def albers(p,l0=-96,f1=29.5,f2=45.5,f0=37.5):
    r=np.pi/180; n=(math.sin(f1*r)+math.sin(f2*r))/2; C=math.cos(f1*r)**2+2*n*math.sin(f1*r); q=lambda f:np.sqrt(C-2*n*np.sin(f*r))/n; th=n*(p[:,0]-l0)*r; rh=q(p[:,1]); return np.c_[rh*np.sin(th),q(f0)-rh*np.cos(th)]
def simp(p,e): q=cv2.approxPolyDP((p*1e4).astype(F32).reshape(-1,1,2),e*1e4,True).reshape(-1,2)/1e4; return q
MAPT=T(0,.99,-.62)@RX(-.10)   # both maps stand on the shelf, leaning back a little
SOCAL=['06037','06059','06065','06071','06073','06025','06111','06083','06079','06029']
def usmap():
    st,_=geo_us(); out=[]; 
    for k,ps in st.items():
        if k in ('02','15','72','78','66','69','60'): continue
        for p in ps:
            q=simp(albers(p[0]),.0022)
            if len(q)>3 and abs(poly_area(q))>2e-4: out.append(q)
    a=np.concatenate(out); c=(a.min(0)+a.max(0))/2; s=2.62/np.ptp(a[:,0]); return [(q-c)*s for q in out]
def calmap():
    _,co=geo_us(); out=[]
    for k in sorted(co):
        p=max(co[k],key=lambda p:abs(poly_area(p[0]))); out.append((k,simp(albers(p[0],-119.5,34,40.5,37),.0004)))
    a=np.concatenate([q for _,q in out]); c=(a.min(0)+a.max(0))/2; s=1.56/np.ptp(a[:,1]); return [(k,(q-c)*s) for k,q in out]
def pts_in(polys,n,seed,md): # blue-noise-like scatter inside polygons, weights by area
    rg=np.random.RandomState(seed); a=np.concatenate(polys); lo,hi=a.min(0),a.max(0); S=900/np.ptp(a,axis=0).max(); sz=np.ceil((hi-lo)*S).astype(int)+4; m=np.zeros((sz[1],sz[0]),np.uint8)
    for q in polys: cv2.fillPoly(m,[np.round((q-lo)*S+2).astype(np.int32)],255)
    m=cv2.erode(m,np.ones((3,3),np.uint8)); ys,xs=np.nonzero(m); pick=rg.permutation(len(xs)); occ=np.zeros(m.shape,np.uint8); r=max(1,int(md*S)); o=[]
    for i in pick:
        if occ[ys[i],xs[i]]: continue
        o.append((xs[i],ys[i])); cv2.circle(occ,(int(xs[i]),int(ys[i])),r,1,-1)
        if len(o)>=n: break
    return (np.array(o)-2)/S+lo
def border(q,z,w=.0032): # thin dark line along a boundary
    q=np.asarray(q); n=len(q); a,b=q,np.roll(q,-1,0); d=b-a; L=np.maximum(np.linalg.norm(d,axis=1,keepdims=True),1e-9); e=np.c_[-d[:,1:],d[:,:1]]/L*w/2; d=d/L*w*.4; P=np.concatenate([a-d-e,b+d-e,a-d+e,b+d+e]); P=np.c_[P,np.full(4*n,z)]; i=np.arange(n)
    return fixw(Geo(P,np.tile([0,0,1.],(4*n,1)),np.zeros((4*n,2)),np.concatenate([np.stack([i,i+n,i+2*n],1),np.stack([i+n,i+3*n,i+2*n],1)]),mat('map_l','#0E3F4A',f0=.02,rough=5)))
def b_map():
    rg=random.Random(2); P=[extrude([(q,[])],.045,(0,1)).rem([mat(f'map_{(j:=rg.randrange(3))}',['#2C8794','#338F9C','#277C89'][j],f0=.04,rough=4),mat('map_e','#0F4450',f0=.04,rough=4)]).tf(MAPT) for q in [simp(x,.004) for x in usmap()]]+[border(simp(x,.004),.0455).tf(MAPT) for x in usmap()]; return bay('b_map','#0D3E4A','#124B58',P,light='#F3FAFF',k=1.5,skk=.8)
def b_cal():
    rg=random.Random(1); P=[extrude([(q,[])],(.056 if k in SOCAL else .040),(0,1)).rem([mat(f'cal_s{i%3}',['#49A7AE','#52B0B6','#429DA5'][i%3],f0=.04,rough=4) if k in SOCAL else mat(f'cal_n{i%3}',['#1D5F6C','#216774','#1A5663'][i%3],f0=.04,rough=4),MATS['ink']]).tf(MAPT) for i,(k,q) in enumerate(calmap())]+[border(q,.0565 if k in SOCAL else .0405).tf(MAPT) for k,q in calmap()]; return bay('b_cal','#0D3E4A','#124B58',P,light='#F3FAFF',k=1.5,skk=.8)
def b_desk():
    P=[plane(3.0,2.25,.05).tf(T(0,.004,-.16)@RX(-math.pi/2)@S(1.0,.72,1)).mat(MATS['plan_blue'])]; return bay('b_desk','#2A6FA8','#C99B6A',P,light='#FFF6E8',k=1.1)
def b_road():
    rd=mat('road','#8A8178',rough=5,f0=.02); P=[floor_(3.7,.50,.08).at(0,.004,.22).mat(rd)]+[rbox(.16,.004,.022,.002,1).at(-1.7+.38*i,.006,.22).mat(MATS['white']) for i in range(10)]
    def shop(w,c): return join([rbox(w,.52,.5,.012,2,.1).at(0,.26,0).mat(MATS['wall_h']),rbox(w+.04,.12,.10,.01,2,.1).at(0,.50,.24).mat(MATS[c]),rbox(w*.36,.28,.02,.004,1).at(-w*.22,.16,.25).mat(MATS['win_h']),rbox(w*.24,.33,.02,.004,1).at(w*.26,.165,.25).mat(MATS['door_h'])])
    P+=[shop(.72,'green').at(-1.32,0,-.42),shop(.72,'red').at(-.44,0,-.42),shop(.72,'teal').at(.44,0,-.42)]
    dp=[rbox(.86,.62,.52,.012,2,.1).at(1.38,.31,-.44).mat(MATS['blue']),rbox(.34,.40,.02,.006,1).at(1.24,.20,-.175).mat(MATS['steel_d']),cyl(.05,.40,.006,18).at(1.66,.60,-.52).mat(MATS['white'])]
    return bay('b_road','#BBDCE4','#CFC4A8',P,light='#FFF6E6',k=1.2,more={'depot':join(dp)})
BUILD.update(b_cali=b_cali,b_peach=b_peach,b_doc=b_doc,b_taste=b_taste,b_kitchen=b_kitchen,b_teal=b_teal,b_cold=b_cold,b_ice=b_ice,b_lemon=b_lemon,b_lav=b_lav,b_mint=b_mint,b_rose=b_rose,b_deal=b_deal,b_map=b_map,b_cal=b_cal,b_desk=b_desk,b_road=b_road)
# ================================================================== the bright side of the shop
WARMB=['bag_b1','bag_b2','bag_b3','bag_b4','bag_b5','bag_b6','bag_b7','bag_b8']
GCOL=['#C8553D','#E2B04A','#6E8B57','#EADBC0','#4F7F86','#D9803F','#B98AA0','#8E3B46','#7FA7A0','#F0E3CC','#A9713F','#5E7F9E']
def lbag(k,seed=0,nx=7,ny=9,w=.25,h=.335,d=.115): return bag(w,h,d,nx,ny,seed).rem([MATS[k],MATS['foil']])
_lb={}
def bagrow(rg,x0,x1,y,z,kinds,pitch=.272,rows=(0.,-.15),run=(3,4),force=None,hi=False):
    n=int(round((x1-x0)/pitch)); ks=force or row(rg,kinds,n,run); g=[]
    for i,k in enumerate(ks[:n]):
        for r_ in rows:
            sd=rg.randrange(3); q=_lb.setdefault((k,sd,hi),lbag(k,sd,*((13,17) if hi else (7,9)))); g.append(q.tf(T(x0+(i+.5)*pitch,y,z+r_+rg.uniform(-.008,.008))@RY(rg.uniform(-.07,.07))@RX(-.05)))
    return g
def goods(rg,x0,x1,y,z,hmax=.30,d=.16,run=(2,4)): # generic boxes facing +z
    g=[]; x=x0
    while x<x1-.08:
        w,h=rg.uniform(.10,.19),rg.uniform(.55,1.)*hmax; m=MATS[f'g{rg.randrange(6)}']; c=rg.choice(GCOL)
        for _ in range(rg.choice(run)):
            if x+w>x1: break
            g.append(rbox(w-.008,h,d,.005,1,mats=[m]*6).at(x+w/2,y+h/2,z-d/2).col(c)); x+=w
        x+=.012
    return g
def gondola(W_,ys,dep=.46,top=2.0,back='#E9E2D2',rails=True): # shelving facing +z, front edge at z=0
    mb=mat('gon'+back,back,f0=.04,rough=4); g=[plane(W_,top,.08).tf(T(0,top/2,-dep+.004)).mat(mb),rbox(W_,.14,dep,.006,1,.15).at(0,.07,-dep/2).mat(MATS['steel_d'])]
    for y in ys: g+=[rbox(W_,.022,dep-.01,.004,1,.08).at(0,y-.011,-dep/2).mat(MATS['white'])]+([plane(W_,.045,.2,uvs=(W_/.62,1)).tf(T(0,y-.012,.006)).mat(MATS['rail'])] if rails else [])
    n=int(W_//1.2)
    for i in range(n+1): g.append(rbox(.035,top,.05,.004,1,.2).at(-W_/2+W_*i/max(n,1),top/2,-dep+.03).mat(MATS['steel']))
    return g
def lamp(c,u,v,col,p,g=0,down=True):
    L=Light(c,u,v,col,p,g); a,b=np.array(L.a[3:6]),np.array(L.a[6:9])
    if (np.cross(a,b)[1]>0)==down: L.a[3:6]=list(-a)
    return L
SHC=[.16,.56,.96,1.36,1.76]
def chips():
    rg=random.Random(11); fl=mat('ch_floor','#D9D2C2','tile',f0=.05,rough=2,mirror=.38,wrap=1); wl=mat('ch_wall','#E7C98F',rough=5,f0=.02); W_=6.6
    env=[floor_(12,6,.12,uvs=(10,5)).at(0,0,3-.46).mat(fl),plane(12,1.6,.15).at(0,2.8,-.40).mat(wl),plane(3,3.6,.2).at(-4.8,1.8,-.55).mat(wl),plane(3,3.6,.2).at(4.8,1.8,-.55).mat(wl),rbox(2.4,.44,.05,.015,3,.1,mats=[1,1,1,1,0,1]).rem([MATS['s_chips'],MATS['white']]).at(0,2.42,-.02)]+gondola(W_,SHC)
    bags=[]
    for s,y in enumerate(SHC):
        n=24; x0=-n*.272/2
        if s==2: bags+=bagrow(rg,x0,x0+8*.272,y,-.10,WARMB,hi=True)+bagrow(rg,-x0-8*.272,-x0,y,-.10,WARMB,hi=True)
        elif s==3: bags+=bagrow(rg,x0,x0+8*.272,y,-.10,WARMB,force=row(rg,WARMB,8,(3,4)),hi=True)+bagrow(rg,x0+15*.272,-x0,y,-.10,WARMB,force=row(rg,WARMB,9,(3,3)),hi=True); run=bagrow(rg,x0+8*.272,x0+15*.272,y,-.10,WARMB,force=['bag_lays']*7,hi=True)
        else: bags+=bagrow(rg,x0,-x0,y,-.10,WARMB,hi=(s in(1,4)))
    LG=[lamp((x,3.5,1.55),(1.0,0,0),(0,0,.30),'#FFF6E6',15) for x in (-2.4,0,2.4)]+[lamp((0,1.6,4.6),(2.6,0,0),(0,.8,0),'#FFFDF8',1.5)]
    a=LG[-1].a
    if np.cross(np.array(a[3:6]),np.array(a[6:9]))[2]>0: a[3:6]=list(-np.array(a[3:6]))
    return Set('chips',{'env':join(env),'bags':join(bags),'run':join(run)},LG,sky('#FFF7EA','#F6EFE2','#8A8478',.42),box=((-3,.1,-.3),(3,2.2,3.6)),res=(13,7,9),envpos=(0,1.2,1.5),nh=144,ns=36,local=[(((-1.05,1.02,-.40),(1.05,1.30,.04)),(12,4,5))],alias={'runalt':('run',{MATS['bag_lays']:MATS['bag_b4']})})
def rack(): # little wire stand for the counter
    g=[]; 
    for y in (.02,.36,.72): g+=[rbox(.60,.010,.20,.003,1,.1).at(0,y,0).mat(MATS['steel_d']),rbox(.60,.045,.008,.003,1,.1).at(0,y+.02,.10).mat(MATS['orange'])]
    for x in (-.30,.30):
        for z in (-.10,.10): g.append(cyl(.008,1.12,.002,8).at(x,0,z).mat(MATS['steel_d']))
    g.append(rbox(.60,.13,.012,.004,2,.1).at(0,1.10,.10).mat(MATS['orange'])); return join(g)
def register():
    g=[rbox(.34,.10,.34,.02,3).at(0,.05,0).mat(MATS['ink']),cyl(.022,.20,.004,14).at(0,.09,-.06).mat(MATS['steel_d']),rbox(.36,.25,.035,.012,3).tf(T(0,.40,-.04)@RX(-.12)).mat(MATS['ink']),rbox(.32,.21,.036,.004,1).tf(T(0,.40,-.036)@RX(-.12)).mat(MATS['em_s'])]; return join(g)
def till():
    rg=random.Random(21); fl=mat('ch_floor','#D9D2C2','tile',f0=.05,rough=2,mirror=.38,wrap=1); wl=mat('till_wall','#8FC0BE',rough=5,f0=.02); env=[floor_(9,6.5,.12,uvs=(8,5.6)).at(0,0,.4).mat(fl),plane(9,3.6,.15).at(0,1.8,-2.8).mat(wl)]
    env+=[rbox(2.7,.80,.70,.02,3,.07).at(.55,.40,-.20).mat(MATS['white']),rbox(2.78,.045,.78,.014,3,.07).at(.55,.822,-.20).mat(MATS['wood']),rbox(1.15,.02,.46,.008,2,.06).at(1.10,.850,-.18).mat(MATS['belt']),register().tf(T(.16,.845,-.30)@RY(.25)),rack().tf(T(-.52,.845,-.02)@RY(.10)),rbox(.10,.17,.05,.012,3).tf(T(.42,.93,.06)@RX(-.35)).mat(MATS['ink'])]
    env+=[x.at(0,0,-2.3) for x in gondola(6.4,[.16,.58,1.0,1.42,1.84],top=2.15,back='#DDE7E3')]
    for y in (.16,.58,1.0,1.42,1.84): env+=[q.at(0,0,-2.34) for q in goods(rg,-3.1,3.1,y,0,.33)]
    LG=[lamp((x,3.4,.6),(.9,0,0),(0,0,.35),'#FFF6E6',15) for x in (-1.6,1.4)]+[lamp((0,3.4,-1.4),(2.2,0,0),(0,0,.25),'#FFF6E6',7),lamp((-.4,1.9,3.9),(1.8,0,0),(0,.7,0),'#FFFDF8',2.4)]; a=LG[-1].a
    if np.cross(np.array(a[3:6]),np.array(a[6:9]))[2]>0: a[3:6]=list(-np.array(a[3:6]))
    return Set('till',{'env':join(env)},LG,sky('#FFF7EA','#EEF2EE','#8A8478',.36),box=((-2.4,.1,-1.6),(2.6,2.2,2.6)),res=(11,7,9),envpos=(-.2,1.4,1.4),nh=144,ns=36,local=[(((-.86,.88,-.16),(-.18,1.75,.12)),(6,7,3))])
# candy lane + self checkouts (seen from the side and from above)
LANE=[(4.6,2.02),(-2.15,2.02),(-2.62,1.80),(-2.78,1.42),(-2.62,1.04),(-2.15,.82),(-.55,.82),(-.16,.62),(0,.22),(0,-.55)]
SEGK=['choc','drink','snack']
def fixture(rg,x0,x1,segs,h=1.02,face=1):
    """low double shelf along x, front faces +z; segs = list of kinds, 1 unit wide"""
    W_=x1-x0; cx=(x0+x1)/2; g=[rbox(W_,.10,.34,.01,2,.12).at(cx,.05,0).mat(MATS['steel_d']),rbox(W_,h-.1,.03,.006,1,.10).at(cx,.1+(h-.1)/2,0).mat(MATS['white']),rbox(W_+.02,.03,.36,.01,2,.12).at(cx,h+.015,0).mat(MATS['teal'])]; k=W_/len(segs)
    for sd in (1,-1):
        for y in (.13,.43,.73): g+=[rbox(W_,.016,.16,.004,1,.12).at(cx,y-.008,sd*.09).mat(MATS['white'])]
        for i,s in enumerate(segs):
            a=x0+i*k+.03; b=a+k-.06; o=[]
            for y in (.13,.43,.73):
                if s=='choc':
                    m=rg.choice(['bar1','bar2','bar3','bar4']); n=int((b-a)/.085)
                    for r_ in range(2):
                        for j in range(int((b-a)/.172)): o.append(rbox(.160,.062,.10,.006,1,mats=[1,1,1,1,0,1]).rem([MATS[m if j<2 else ('bar1' if m!='bar1' else 'bar4')],MATS['kraft']]).at(a+(j+.5)*.172,y+.034+r_*.066,.10))
                elif s=='drink':
                    m=rg.choice(['can2','can3','can4']); c=g_can()
                    for j in range(int((b-a)/.076)): o.append(c.rem([MATS[m if j<5 else 'can3'],MATS['steel']]).at(a+(j+.5)*.076,y,.115)); o.append(c.rem([MATS[m if j<5 else 'can3'],MATS['steel']]).at(a+(j+.5)*.076,y+.122,.115))
                else: o+=[lbag(kk,1,7,9,.155,.215,.07).at(a+(j+.5)*.165,y,.11) for j,kk in enumerate((['bag_lays']*3+['bag_b2','bag_b1','bag_b3'])[:int((b-a)/.165)])]
            g+=[q if sd>0 else q.tf(RY(math.pi)@T(-2*(x0+i*k+k/2),0,0)) for q in o]
    return join(g)
def g_can(): return lathe([[(0,0),(.030,0)],[(.032,.004),(.032,.108)],[(.032,.108),(.026,.119)],[(.026,.119),(0,.119)]],12,[1,0,1,1],[None,(0.,1.),None,None])
def selfco(): # one machine, slot-free (static)
    return join([rbox(.62,.80,.52,.03,3,.1).at(0,.40,0).mat(MATS['white']),rbox(.62,.03,.52,.01,2,.1).at(0,.815,0).mat(MATS['steel']),rbox(.10,.62,.10,.02,2,.1).at(-.16,1.10,-.18).mat(MATS['white']),rbox(.40,.30,.05,.018,3).tf(T(-.10,1.42,-.10)@RX(-.18)).mat(MATS['ink']),rbox(.35,.25,.052,.004,1).tf(T(-.10,1.42,-.097)@RX(-.18)).mat(MATS['em_s']),cyl(.018,.62,.003,12).at(.25,.82,-.20).mat(MATS['steel'])])
def selfs():
    rg=random.Random(31); fl=mat('sf_floor','#D5DEDB','tile',f0=.05,rough=2,mirror=.30,wrap=1); g=[floor_(16,12,.14,uvs=(14,10.5)).at(0,0,0).mat(fl)]; S3=SEGK
    d={'env':None,'fx_mid':join([fixture(rg,-1.55,4.45,['choc','drink','snack','choc','drink','snack']).at(0,0,1.42)]),'fx_front':fixture(rg,-2.6,4.4,['choc','snack','drink','choc','snack','drink','choc']).at(0,0,2.64),'fx_back':join([fixture(rg,.75,4.05,['snack','choc','drink']).at(0,0,.22),fixture(rg,-3.6,-.75,['choc','drink','snack']).at(0,0,.22)])}
    for x in (-2.55,-.85,.85,2.55): g.append(selfco().at(x,0,-2.05))
    g+=[plane(16,3.4,.2).at(0,1.7,-3.4).mat(mat('sf_wall','#7FB4B4',rough=5,f0=.02)),rbox(3.4,.50,.05,.015,3,.12,mats=[1,1,1,1,0,1]).rem([MATS['s_self'],MATS['white']]).at(0,2.35,-3.32)]; d['env']=join(g)
    LG=[lamp((x,4.6,z),(1.5,0,0),(0,0,.5),'#FFF8EC',12) for x in (-3,0.6,4.2) for z in (-1.0,2.6)]+[lamp((0,1.9,7.0),(3.2,0,0),(0,1.0,0),'#FFFDF8',2.4)]; a=LG[-1].a
    if np.cross(np.array(a[3:6]),np.array(a[6:9]))[2]>0: a[3:6]=list(-np.array(a[3:6]))
    return Set('selfs',d,LG,sky('#FFF9F0','#F0F4F2','#8A8478',.40),box=((-4.4,.1,-2.6),(5.2,1.9,4.2)),res=(15,5,13),envpos=(0,1.3,3.2),nh=112,ns=25)
# walk through the shop: main corridor along -z, aisle ends on the left
GZ=[-.6-2.7*i for i in range(5)]; EX_=-1.30
def endcap(rg,kinds,blue=False): # local: faces +z, width .96
    g=gondola(.98,[.16,.58,1.0,1.42],dep=.42,top=1.95,back='#E9E2D2')+[rbox(1.02,.34,.05,.012,2,.1).at(0,1.98,-.02).mat(MATS['blue' if blue else 'cream']),rbox(.03,1.95,.42,.006,1,.12).at(-.50,.975,-.21).mat(MATS['white']),rbox(.03,1.95,.42,.006,1,.12).at(.50,.975,-.21).mat(MATS['white'])]
    for y in (.16,.58,1.0,1.42): g+=bagrow(rg,-.408,.408,y,-.10,kinds,hi=True) if blue else goods(rg,-.44,.44,y,-.02,.34)
    return join(g)
def aisle():
    rg=random.Random(41); fl=mat('ch_floor','#D9D2C2','tile',f0=.05,rough=2,mirror=.38,wrap=1); wl=mat('ai_wall','#DCE6E2',rough=5,f0=.02); ce=mat('ai_ceil','#EDEFEA',rough=5,f0=.02)
    g=[floor_(11,20,.16,uvs=(9,16.6)).at(-3.4,0,-5.6).mat(fl),plane(11,20,.4).tf(T(-3.4,3.3,-5.6)@RX(math.pi/2)).mat(ce)]; g+=[plane(20,3.3,.2).tf(T(1.75,1.65,-5.6)@RY(-math.pi/2)).mat(wl),plane(20,3.3,.25).tf(T(-8.8,1.65,-5.6)@RY(math.pi/2)).mat(wl),plane(11,3.3,.2).at(-3.4,1.65,-15.0).mat(wl)]
    d={}
    for i,z in enumerate(GZ):
        L=6.6; cx=EX_-.42-L/2
        for sd in (1,-1):
            q=gondola(L,[.16,.62,1.08,1.54],dep=.42,top=2.0,back='#E3DDCF',rails=(i in(1,2)))
            chips_side=(i==1 and sd<0) or (i==2 and sd>0)
            for y in (.16,.62,1.08,1.54): q+=bagrow(rg,-L/2+.02,L/2-.02,y,-.10,WARMB+['bag_lays']*3,rows=(0.,)) if chips_side else goods(rg,-L/2+.02,L/2-.02,y,-.02,.36)
            g+=[x.tf(T(cx,0,z+sd*.44)@(RY(0) if sd>0 else RY(math.pi))) for x in q]
        ec=endcap(rg,['bag_lays'],blue=(i==2)); d[f'cap{i}']=ec.tf(T(EX_,0,z)@RY(math.pi/2))
    for zz,nm in ((GZ[1]-1.35,'s_chips'),): g+=[rbox(1.5,.38,.04,.012,2,.12,mats=[1,1,1,1,0,1]).rem([MATS[nm],MATS['white']]).tf(T(EX_-.30,2.62,zz)@RY(math.pi/2)),cyl(.006,.5,.001,6).at(EX_-.30,2.8,zz-.6).mat(MATS['steel']),cyl(.006,.5,.001,6).at(EX_-.30,2.8,zz+.6).mat(MATS['steel'])]
    # milk fridge at the far end
    g+=[rbox(5.2,2.25,.10,.01,1,.2).at(-.75,1.12,-14.9).mat(MATS['ink']),plane(4.9,1.85,.1).at(-.75,1.15,-14.83).mat(mat('milk_back','#F4FBFD',em='#DFF4FB',emk=.55))]
    for y in (.30,.74,1.18,1.62): g+=[rbox(4.9,.02,.42,.004,1,.15).at(-.75,y-.01,-14.62).mat(MATS['white'])]+[mk.at(-3.05+.155*j,y,-14.56) for j,mk in enumerate([_milk()]*30)]
    g+=[rbox(5.2,.36,.5,.012,2,.15).at(-.75,2.36,-14.7).mat(MATS['ink']),rbox(1.9,.30,.04,.01,2,mats=[1,1,1,1,0,1]).rem([MATS['s_milk'],MATS['white']]).at(-.75,2.36,-14.43)]
    # right wall: simple shelves
    q=gondola(15,[.16,.62,1.08,1.54],dep=.42,top=2.0,back='#E3DDCF',rails=False)
    for y in (.16,.62,1.08,1.54): q+=goods(rg,-7.4,7.4,y,-.02,.36)
    g+=[x.tf(T(1.35,0,-6.2)@RY(-math.pi/2)) for x in q]
    LG=[lamp((0.1,3.27,z),(.22,0,0),(0,0,1.0),'#FFF7E8',17) for z in (1.4,-1.4,-4.2,-7.0,-9.8,-12.6)]+[lamp((-4.6,3.27,z-1.35),(1.9,0,0),(0,0,.14),'#FFF7E8',7) for z in GZ]
    d={'env':join(g),**d}; return Set('aisle',d,LG,sky('#FFF7EA','#F0F2EE','#8A8478',.25),box=((-4,.1,-14),(1.2,2.4,3.6)),res=(7,5,20),envpos=(-.1,1.4,-3.0),nh=96,ns=25)
def _milk(): return join([rbox(.12,.23,.12,.006,1,mats=[0]*6).at(0,.115,0),extrude([(np.array([(-.06,0),(.06,0),(0,.06)]),[])],.12,(1,1)).tf(T(-.06,.23,0)@RY(math.pi/2))]).rem([MATS['milk'],MATS['blue']])
# the whole shop as a table-top model
MG=[-1.5,-.9,-.3,.3,.9]; TRIP=[(1.92,2.05),(1.92,1.02),(1.70,.92),(-1.05,.92),(-1.20,.80),(-1.20,-1.10),(-1.05,-1.26),(-.05,-1.28)]; TRIP2=[(-.05,-1.28),(1.10,-1.28),(1.22,-1.14),(1.22,.78),(1.10,.92),(.66,.98),(.60,1.10),(.60,1.62),(.72,1.76),(1.75,1.80),(1.92,1.92),(1.92,2.35)]
def model():
    rg=random.Random(51); tb=mat('md_table','#C9A47A','wood',rough=3,f0=.04,wrap=1); fl=mat('md_floor','#EFE9DC',rough=4,f0=.04); wa=mat('md_wall','#F7F2E6',rough=4,f0=.04); g=[floor_(14,10,.14,uvs=(5,3.6)).at(0,-.10,0).mat(tb),rbox(5.3,.10,3.9,.02,2,.07).at(0,-.05,0).mat(fl)]
    def w(x0,z0,x1,z1,h=.40): return rbox(abs(x1-x0)+.05,h,abs(z1-z0)+.05,.008,2,.08).at((x0+x1)/2,h/2,(z0+z1)/2).mat(wa)
    g+=[w(-2.6,-1.9,2.6,-1.9),w(-2.6,-1.9,-2.6,1.9),w(2.6,-1.9,2.6,1.9),w(-2.6,1.9,1.5,1.9,.22),w(2.34,1.9,2.6,1.9,.22)]
    def mini(L,wd,h,cols): # gondola along z
        o=[rbox(wd,.03,L,.004,1,.1).at(0,.015,0).mat(MATS['steel_d']),rbox(.012,h,L,.003,1,.1).at(0,h/2,0).mat(MATS['white'])]
        for sd in (-1,1):
            for y in (.03,.12,.21):
                o.append(rbox(wd/2,.006,L,.002,1,.1).at(sd*wd/4,y,0).mat(MATS['white'])); z=-L/2+.01
                while z<L/2-.03:
                    q=rg.uniform(.035,.07); hh=rg.uniform(.055,.08); o.append(rbox(.07,hh,q-.006,.004,1).at(sd*.06,y+.003+hh/2,z+q/2).col(rg.choice(cols)).mat(MATS['white'])); z+=q
        return join(o)
    d={}
    for i,x in enumerate(MG):
        o=[mini(1.52,.26,.31,GCOL).at(x,0,-.12)]
        c=['#1F55D6'] if i==2 else GCOL; o+=[rbox(.27,.31,.10,.008,2,.08).at(x,.155,.70).mat(MATS['white'])]
        for y in (.05,.14,.23): o+=[rbox(.068,.075,.03,.006,1).at(x-.085+.085*j,y+.04,.762).col(rg.choice(c)).mat(MATS['white']) for j in range(3)]
        d[f'gon{i}']=join(o)
    g+=[rbox(1.9,.36,.22,.01,2,.08).at(-.05,.18,-1.76).mat(MATS['ink'])]+[rbox(.058,.075,.05,.004,1).at(-.92+.068*k,.05+.10*j,-1.625).mat(MATS['white']) for k in range(26) for j in range(3)]+[rbox(1.8,.02,.02,.002,1).at(-.05,.345,-1.64).mat(MATS['em_s'])]
    g+=[rbox(.22,.36,2.6,.01,2,.08).at(-2.44,.18,-.15).mat(MATS['ink'])]+[rbox(.03,.27,.19,.003,1).at(-2.325,.18,-1.32+.215*k).mat(MATS['em_s']) for k in range(12)]
    for i,x in enumerate((-1.35,-.65,.05,.75)): g+=[rbox(.18,.15,.46,.012,2,.06).at(x,.075,1.38).mat(MATS['white']),rbox(.12,.012,.26,.004,1).at(x,.155,1.44).mat(MATS['belt']),rbox(.09,.07,.02,.004,1).at(x,.215,1.22).mat(MATS['em_s']),rbox(.10,.14,.07,.006,1).at(x-.17,.07,1.18).mat(MATS['white'])]+[rbox(.028,.045,.02,.004,1).at(x-.20+.03*j,.155,1.21).mat(MATS['blue']) for j in range(3)]
    g+=[house(.62,.36,.46).tf(T(3.55,-.10,1.25)@RY(-.45)),palm(.62,3).at(4.15,-.10,.85),palm(.5,5,-.1).at(3.05,-.10,.65)]
    LG=[lamp((-1.6,3.6,-1.2),(1.0,0,0),(0,0,.8),'#FFF0D8',20),lamp((2.4,3.9,2.6),(1.2,0,0),(0,0,.8),'#F2F8FF',7)]
    return Set('model',{'env':join(g),**d},LG,sky('#FFFFFF','#F4EEE2','#8A8478',.42),box=((-2.5,.03,-1.8),(4.2,.7,2.4)),res=(17,4,13),envpos=(0,.9,.4),nh=144,ns=49)
def tabletop():
    tb=mat('md_table','#C9A47A','wood',rough=3,f0=.04,wrap=1); LG=[lamp((-1.6,3.6,-1.2),(1.0,0,0),(0,0,.8),'#FFF0D8',20),lamp((2.4,3.9,2.6),(1.2,0,0),(0,0,.8),'#F2F8FF',7)]
    return Set('tabletop',floor_(14,10,.14,uvs=(5,3.6)).at(0,-.10,0).mat(tb),LG,sky('#FFFFFF','#F4EEE2','#8A8478',.42),box=((-2.5,.03,-1.8),(4.2,.7,2.4)),res=(9,4,7),envpos=(0,.9,.4),nh=144,ns=49)
def wall():
    m=MATS; fr=[]; pw,ph=1.60,.90; g=[floor_(16,7,.16,uvs=(12,5)).at(0,-.42,3.3).mat(mat('wl_floor','#4E6C72','tile',f0=.05,rough=2,mirror=.80,wrap=1)),plane(16,7,.3).at(0,3.0,-.12).mat(mat('wl_back','#16272D',rough=5,f0=.02))]; L=[]; P={}
    for r in range(4):
        for c_ in range(6):
            i=r*6+c_; x=(2.5-c_)*(pw+.13); y=.10+(3-r)*(ph+.13)+ph/2; f=mat(f'still{i}','#101010',f'still{i}',em='#ffffff',emk=1.0,lit=.2,spec=.3); P[f'pn{i}']=plane(pw,ph).at(x,y,0).mat(f); L.append(Light((x,y,.02),(pw/2,0,0),(0,ph/2,0),'#CFE9F2',.55,1))
            fr+=[rbox(.05,ph+.09,.07,.008,2,.2).at(x-pw/2-.03,y,.01).mat(m['gun']),rbox(.05,ph+.09,.07,.008,2,.2).at(x+pw/2+.03,y,.01).mat(m['gun']),rbox(pw+.1,.05,.07,.008,2,.2).at(x,y+ph/2+.03,.01).mat(m['gun']),rbox(pw+.1,.05,.07,.008,2,.2).at(x,y-ph/2-.03,.01).mat(m['gun'])]+[hinge_r().tf(S(.55)).at(x-pw/2-.045,y+dy,.065).mat(m['hinge']) for dy in (-.30,.30)]
    return Set('wall',{'env':join(g+fr),**P},L,sky('#22383F','#1A2C32','#0B1A20',.5),G=2,box=((-5,0,.2),(5,4,4)),res=(9,5,5),envpos=(0,1.8,2.5),nh=96,ns=16)
BUILD.update(tabletop=tabletop,wall=wall,chips=chips,till=till,selfs=selfs,aisle=aisle,model=model)
