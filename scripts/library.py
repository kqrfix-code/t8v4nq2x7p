"""Rich ready-made things and places. from library import *  (brings motion + kit). Call build_library() first in build().
Every place is a real set: things near the lens, the action, depth behind; every model has seams, screws, wear. Copy a function and change it for a new object - never start from a bare box.
Tools: area() light, world() a free set (no display bay), scatter() many small things that never repeat."""
from motion import *
from palette import WOOD
import surfaces as SF, random
def area(c,to,w=.5,h=.5,col='#FFFFFF',power=5.,g=0): # a soft lamp at c that looks at `to`
    c,to=np.array(c,float),np.array(to,float); n=to-c; n/=np.linalg.norm(n); u=np.cross([0,1,0] if abs(n[1])<.95 else [1,0,0],n); u/=np.linalg.norm(u); q=np.cross(n,u); return Light(tuple(c),tuple(u*w/2),tuple(q*h/2),col,power,g)
def world(name,parts,lights,sk=('#1A2636','#2A3646','#1A1A1A',.25),box=((-2,.05,-2),(2,2,2)),res=(8,5,6),envpos=(0,.9,.8),ns=49,passes=2,**k): return Set(name,parts,lights,sky(*sk),box=box,res=res,envpos=envpos,nh=192,ns=ns,passes=passes,**k)
def cam(st,eye,at,fov=30,dof=7,focus=None,**k): # a view with the film's grade
    kw=dict(exposure=1.15,dof=dof,maxr=13,bloom=.32,bth=1.0,contrast=.24,vig=.36,sat=1.04,focus=focus if focus is not None else float(np.linalg.norm(np.subtract(at,eye)))); kw.update(k); v=View(stage(st) if isinstance(st,str) else st,eye,at,fov,**kw); core.LASTV=v; return v
def scatter(n,seed,x,z,f): r=random.Random(seed); return [f(r,r.uniform(*x),r.uniform(*z)) for _ in range(n)]
def rock(r=.1,seed=0,m='stone'): # broken stone, never a ball
    g=sphere(1,14,9); d=np.random.RandomState(seed); k=np.ones(len(g.P)); 
    for _ in range(9): n=d.randn(3); n/=np.linalg.norm(n); k=np.minimum(k,d.uniform(.55,.92)/np.maximum(g.P@n,1e-3))
    P=g.P*k[:,None]*[1.2,.7,1.]*r; q=g.copy(); q.P=P.astype(F32); a,b,c=(P[g.T[:,i]] for i in range(3)); f=np.cross(b-a,c-a); N=np.zeros_like(P); [np.add.at(N,g.T[:,i],f) for i in range(3)]; q.N=(N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-12)).astype(F32); return SF.uvbox(q,.5).mat(MATS[m])
def bush(seed=0,s=.2): r=np.random.RandomState(seed); return join([tube([(0,0,0),(math.sin(a)*s*.35,s*.45*q,math.cos(a)*s*.35),(math.sin(a+.3)*s*.8*q,s*(.6+.5*q),math.cos(a+.3)*s*.8*q)],np.array([.012,.008,.002])*s*4,5) for a,q in zip(r.uniform(0,6.3,22),r.uniform(.4,1.,22))]).mat(MATS['shrub'])
def rich(n,g,**k): # register a model whose parts carry real materials (up to 8 different ones)
    u=np.unique(g.M); assert len(u)<=8,(n,'has',len(u),'materials, 8 at most'); q=g.copy(); q.M=np.searchsorted(u,g.M).astype(I32); D[n]=Dyn(q,[int(x) for x in u],**k); return g
def lib_mats():
    k=SF.skin; k('hull','panels','#C9CDCE',3,scale=.8); k('hull_d','panels','#4A525A',7,scale=.7); k('hull_n','panels','#22344E',5); k('tps','tiles','#2B2A2B',2,scale=1.3); k('quilt','quilt','#C9C5BA',4,scale=.8); k('quilt_d','quilt','#39434E',4,scale=.9); k('suit','quilt','#D8D5CC',6,scale=1.6); k('suit_b','quilt','#41658C',6,scale=1.6); [k('f_'+q,'felt',c,11) for q,c in CLOTH.items()]
    k('brush','brushed','#C6CACD',2,metal=.72); k('brass_b','brushed','#FFC53D',3,metal=.62); k('iron','brushed','#3E5A78',8,metal=.7,rough=3); k('planks','planks',WOOD,2,scale=.7); k('planks_d','planks','#8A5A30',9,scale=.8); k('sandy','sand','#E8C88A',3); k('conc','concrete','#5E93B8',5); k('plast','plaster','#2E7CA8',5); k('leath','leather','#14507A',5); k('foam','felt','#1B4F72',5); k('blueprint','grid','#1B6CA8',5); k('corkb','cork','#E8A85C',3); k('stone','plaster','#C9B18A',3); k('cloth_o','felt','#FF9E2C',3)
    m=mat; m('shrub','#5E5F45',rough=5,f0=.02,two=1); m('rubber','#16191D',f0=.05,rough=4); m('screen_a','#0D1A22',em='#8FC4DE',emk=.55,lit=.4,rough=1,f0=.08); m('led_w','#FFFFFF',em='#FFE9C8',emk=5.,lit=.2); m('led_h','#33240A',em=HERO,emk=2.6); m('led_r','#2A0C08',em='#FF5A3C',emk=1.6); m('led_g','#0C2416',em='#58D68D',emk=1.1); m('moon','#FFFFFF',em='#E8EEF6',emk=1.4,lit=0); m('star','#FFFFFF',em='#DCE8FF',emk=2.2,lit=0,spec=0,f0=0); m('porth','#0B1118',f0=.14,rough=1); m('solar','#1B2B4A',f0=.10,rough=1)
    if 'solarp' not in MATS:
        n=512; im=np.zeros((n,n,3),np.float32)+np.array([150,98,62]); r=np.random.RandomState(3)
        for j in range(8):
            for i in range(8): im[j*64:(j+1)*64,i*64:(i+1)*64]*=r.uniform(.82,1.15)
        for q in range(0,n,64): im[q:q+4]=(150,160,170); im[:,q:q+4]=(150,160,170)
        for q in range(0,n,16): im[q:q+1]*=1.25; im[:,q:q+1]*=1.25
        tex('sk_solarp',np.dstack([np.clip(im,0,255).astype(np.uint8),np.full((n,n),255,np.uint8)]),clampm=0); mat('solarp','#ffffff','sk_solarp',wrap=1,f0=.12,rough=1,two=1)
    if 'earth' not in MATS: tex('sk_earth',SF.earth(),clampm=0); mat('earth','#ffffff','sk_earth',wrap=1,f0=.03,rough=4)
# ================================================================ spacecraft
CR0,CR1,CH_=.62,.27,.70   # capsule: bottom radius, top radius, height
def g_capsule(door=False,windows=True): # origin at the bottom centre. door=True leaves the side hole open (facing +z)
    a0=.36 if door else 0.; s=[(CR0,.06),(CR0-.012,.10),(CR1+.03,CH_-.03),(CR1,CH_)]; m=MATS; r_at=lambda y:CR0-.012+(CR1+.03-CR0+.012)*(y-.10)/(CH_-.13); sl=math.atan2(CR0-CR1-.04,CH_-.13); g=[]
    prof=[(r_at(y),y) for y in np.linspace(.10,CH_-.03,9)]; lo=[(r_at(y),y) for y in np.linspace(.10,.17,3)]; mid=[(r_at(y),y) for y in np.linspace(.17,.52,8)]; hi=[(r_at(y),y) for y in np.linspace(.52,CH_-.03,4)]
    g+=[SF.uv(lathe([lo],72,None),9,.5).mat(m['tps']),SF.uv(lathe([hi],72),4,.5).mat(m['hull']),SF.uv(lathe([mid],72,None,None,a0-0.,2*math.pi-a0),4,1.2).mat(m['hull'])]
    g+=[lathe([[(0,-.035),(.30,-.030),(.50,0),(CR0-.02,.035),(CR0,.06),(CR0+.004,.085),(CR0-.012,.10)]],72).mat(m['tps']),lathe([[(CR1+.03,CH_-.03),(CR1+.034,CH_-.012),(CR1,CH_)],[(CR1,CH_),(CR1-.05,CH_)],[(CR1-.05,CH_),(CR1-.06,CH_+.07),(CR1-.085,CH_+.075)],[(CR1-.085,CH_+.075),(0,CH_+.075)]],48).mat(m['iron'])]
    g+=[SF.ring_bolts(CR1-.022,24,CH_,.009,.006,m['steel']),SF.ring_bolts(CR1-.11,12,CH_+.075,.008,.005,m['steel']),lathe([[(r_at(.17)+.001,.163),(r_at(.17)+.010,.168),(r_at(.18)+.010,.178),(r_at(.18)+.001,.184)]],72).mat(m['iron']),lathe([[(r_at(.52)+.001,.513),(r_at(.52)+.009,.518),(r_at(.53)+.009,.528),(r_at(.53)+.001,.534)]],72).mat(m['iron'])]
    on_=lambda q,y,o=0.:RY(q)@T(0,y,r_at(y)+o)@RX(-sl)
    for q in np.linspace(0,2*math.pi,8,endpoint=False)+.393: g+=[rbox(.016,.36,.014,.004,2).tf(on_(q,.345)).mat(m['iron'])] if not(door and (q<.5 or q>5.8)) else []
    for q in (1.05,-1.05,2.2,-2.2,3.6): # thruster pods: a housing with three small nozzles
        g+=[rbox(.15,.11,.05,.014,3).tf(on_(q,.225,.012)).mat(m['hull_d'])]+[lathe([[(.010,0),(.013,.012),(.024,.034)],[(.024,.034),(.021,.034),(.010,.010)]],16).tf(on_(q,.225+dy,.034)@T(dx,0,0)@RX(math.pi/2)).mat(m['brush']) for dx,dy in ((-.042,.018),(.042,.018),(0,-.024))]
    if windows:
        for q,y in ((.62,.42),(-.62,.42),(1.7,.42),(-1.7,.42)): g+=[lathe([[(.050+.012*math.cos(z),.012*math.sin(z)+.004) for z in np.linspace(0,math.pi,8)]],24).tf(on_(q,y)@RX(math.pi/2)).mat(m['steel']),cyl(.049,.006,.001,24).tf(on_(q,y)@RX(math.pi/2)).mat(m['porth']),SF.ring_bolts(.062,10,.006,.005,.004,0).tf(on_(q,y)@RX(math.pi/2)).mat(m['steel_d'])]
    return join(g),r_at,sl
def g_door(r_at,sl): # curved side hatch, hinge line on its right edge (x=+), origin = capsule axis
    P=lambda o:surf(np.array([[((r_at(y)+o)*math.sin(q),y,(r_at(y)+o)*math.cos(q)) for q in np.linspace(-.345,.345,13)] for y in np.linspace(.515,.175,9)])); a=SF.uv(P(.010),.8,.8).mat(0); b=P(-.028); b.N*=-1; b=SF.uv(fixw(b),1.2,1.).mat(1); r=[tube([((r_at(y)-.010)*math.sin(q),y,(r_at(y)-.010)*math.cos(q)) for q,y in E],.017,8).mat(2) for E in ([(q,.515) for q in np.linspace(-.345,.345,12)],[(q,.175) for q in np.linspace(-.345,.345,12)],[(-.345,y) for y in np.linspace(.175,.515,8)],[(.345,y) for y in np.linspace(.175,.515,8)])]
    on_=lambda q,y,o=0.:RY(q)@T(0,y,r_at(y)+o)@RX(-sl); h=[SF.handle_bar(.11,.008,.035,2).tf(on_(-.18,.33,.010)@RZ(math.pi/2)),lathe([[(.044+.010*math.cos(z),.010*math.sin(z)+.003) for z in np.linspace(0,math.pi,8)]],24).tf(on_(.05,.42,.010)@RX(math.pi/2)).mat(2),cyl(.043,.006,.001,24).tf(on_(.05,.42,.010)@RX(math.pi/2)).mat(3)]+[SF.screw(.007,.005,2).tf(on_(q,y,.010)@RX(math.pi/2)) for q in np.linspace(-.30,.30,7) for y in (.20,.49)]
    q0=.355; H0=np.array([(r_at(.345)+.008)*math.sin(q0),0,(r_at(.345)+.008)*math.cos(q0)]); return join([a,b]+r+h).at(*-H0),H0
def g_chute(R=.9,n=16,seed=0): # one parachute canopy with gores that swell, a vent and its lines down to (0,-L,0)
    L=1.75*R; a=np.linspace(.10,1.42,14); th=np.linspace(0,2*math.pi,n*6+1); P=[[((R*math.sin(q))*(1+.045*abs(math.sin(n*t/2))*math.sin(q))*math.sin(t),R*.82*math.cos(q)-.03*R*(abs(math.cos(n*t/2))**3)*(q>1.2),(R*math.sin(q))*(1+.045*abs(math.sin(n*t/2))*math.sin(q))*math.cos(t)) for t in th] for q in a]; g=surf(np.array(P)); c=g.copy(); gore=((np.arange(len(th)-1)//6)%2); idx=np.tile(np.repeat(gore,2),len(a)-1); ring=np.repeat(np.arange(len(a)-1),2*(len(th)-1)); c.M=np.where((idx==0)&(ring<9),0,np.where((idx==1)&(ring<9),1,np.where(ring>=11,1,0))).astype(I32)
    e=[tube([(1.0*R*math.sin(1.42)*math.sin(t),R*.82*math.cos(1.42),R*math.sin(1.42)*math.cos(t)),(0.02*math.sin(t),-L,.02*math.cos(t))],.0042*R,4).mat(2) for t in np.linspace(0,2*math.pi,n,endpoint=False)]; return join([c]+e),L
def g_bagland(): # landing cushions, six quilted bags in a ring
    return join([SF.uv(lathe([[(max(.15*abs(math.cos(a))**.8,0),.105*math.copysign(abs(math.sin(a))**.8,math.sin(a))) for a in np.linspace(-math.pi/2,math.pi/2,15)]],22),2,1).tf(RY(q)@T(0,0,.40)@S(1.05,1,1.)) for q in np.linspace(0,2*math.pi,6,endpoint=False)]+[SF.cable([(.40*math.sin(q+.5),.10,.40*math.cos(q+.5)),(.52*math.sin(q+.5),.02,.52*math.cos(q+.5)),(.46*math.sin(q+.5),.13,.46*math.cos(q+.5))],.008).mat(1) for q in np.linspace(0,2*math.pi,6,endpoint=False)])
# ================================================================ places
def terrain(w,d,z0,f,tess=.09,m='sandy',s=1.1): # ground whose height is f(x,z)
    nx,nz=int(w/tess),int(d/tess); X,Z=np.meshgrid(np.linspace(-w/2,w/2,nx),np.linspace(z0,z0+d,nz)); Y_=np.vectorize(f)(X,Z); g=surf(np.stack([X,Y_,Z],-1)); g.N[g.N[:,1]<0]*=-1; g=fixw(g); g.UV=(np.stack([X,Z],-1).reshape(-1,2)/s).astype(F32); return g.mat(MATS[m])
def stars(n=520,R=30,seed=4,ymin=.04): # small real points in depth
    r=np.random.RandomState(seed); o=[]
    for _ in range(n): a=r.uniform(-1.25,1.25); e=r.uniform(ymin,1.25); s=R*.0006*r.choice([.7,.9,1.3,2.1],p=[.5,.3,.15,.05]); o.append(plane(s*2,s*2).tf(T(R*math.sin(a)*math.cos(e),R*math.sin(e),-R*math.cos(a)*math.cos(e))@RY(-a)@RX(e)@RZ(.78)))
    return join(o).mat(MATS['star'])
def ridge(z,h,w,seed,m): # a far mountain line
    r=np.random.RandomState(seed); x=np.linspace(-w/2,w/2,240); y=sum(r.uniform(.4,1.)/k*np.sin(x*k*r.uniform(.5,.9)+r.uniform(0,6)) for k in (.6,1.3,2.9,6.1,12)); y=h*(.62+.38*(y-y.min())/np.ptp(y)); return surf(np.array([np.c_[x,y,np.full(240,z)],np.c_[x,y*0-.3,np.full(240,z)]])).mat(MATS[m])
def desert(): # night landing field: dunes, ridges, stones, dry bushes, recovery lights, a truck
    m=MATS; dune=lambda x,z:.05*math.sin(x*1.3+z*.7)+.035*math.sin(x*2.9-z*1.7)+.30*max(0,-z-2.2)**1.25*.35*(1+.4*math.sin(x*.8))*(abs(x)**.5*.35+.25)-.02-.05*math.exp(-(x*x+z*z)/.6); mat('ridge1','#0C1522',lit=0,spec=0,f0=0); mat('ridge2','#131F30',lit=0,spec=0,f0=0)
    g=[terrain(15,10.6,-7,dune),ridge(-9.,1.55,30,3,'ridge1'),ridge(-12,2.7,40,8,'ridge2')]; r=random.Random(5)
    for i in range(120): x,z=r.uniform(-4.6,4.6),r.uniform(-4.5,2.3); s=r.choice([.02,.03,.045,.08]); (abs(x)>.85 or abs(z)>.85) and g.append(rock(s*r.uniform(.8,1.5),i%17).tf(T(x,dune(x,z)+s*.2,z)@RY(r.uniform(0,6))))
    for i in range(26): x,z=r.uniform(-4.4,4.4),r.uniform(-4.2,1.4); (abs(x)>1.1 or z<-1.2) and g.append(bush(i,r.uniform(.14,.30)).at(x,dune(x,z)-.01,z))
    for x,z,q in ((-1.95,-1.1,.6),(2.62,-1.25,-.6)): # light masts
        y=dune(x,z); g+=[cyl(.022,1.62,.004,12).at(x,y,z).mat(m['iron']),rbox(.42,.05,.05,.01,2).tf(T(x,y+1.62,z)@RY(q)).mat(m['iron'])]+[tube([(x,y+.55,z),(x+.34*math.sin(a),y,z+.34*math.cos(a))],.012,8).mat(m['iron']) for a in (0,2.1,4.2)]+[rbox(.12,.12,.06,.012,2).tf(T(x,y+1.62,z)@RY(q)@T(d,-.01,.05)@RX(.5)).mat(m['rubber']) for d in (-.13,.13)]+[plane(.095,.095).tf(T(x,y+1.62,z)@RY(q)@T(d,-.01,.05)@RX(.5)@T(0,0,.0315)).mat(m['led_w']) for d in (-.13,.13)]+[SF.cable([(x,y+.02,z),(x*.8,dune(x*.8,z+.4)+.02,z+.4),(x*.62,dune(x*.62,z+.1)+.02,z+.15)],.010).mat(m['rubber'])]
    g+=[rbox(.30,.20,.22,.012,2).tf(T(-1.45,.09,.25)@RY(.4)).mat(m['cloth_o']),rbox(.31,.03,.23,.008,2).tf(T(-1.45,.17,.25)@RY(.4)).mat(m['rubber']),SF.handle_bar(.14,.008,.04).tf(T(-1.45,.185,.25)@RY(.4)@RX(-math.pi/2)).mat(m['steel']),rbox(.24,.16,.18,.012,2).tf(T(-1.17,.07,.42)@RY(-.3)).mat(m['iron']),SF.hatch(.20,.12,.01,0,0).rem([m['steel']]).tf(T(-1.17,.07,.42)@RY(-.3)@T(0,0,.09))]
    g+=[t.tf(T(2.75,dune(2.75,-2.1)-.02,-2.1)@RY(-.75)@S(1.25)) for t in rover()]
    L=[area((-3.8,4.6,-1.6),(0,.3,0),2.4,2.4,'#9DBBEA',9.),area((-1.88,1.55,-1.0),(0,.2,0),.34,.18,'#FFDCAE',150),area((2.54,1.55,-1.15),(0,.2,0),.34,.18,'#FFDCAE',150),area((1.6,3.2,3.6),(0,.35,0),1.6,1.6,'#FFE6C6',7.5),area((-3.4,1.7,3.0),(0,.4,0),1.2,1.2,'#8FB0E0',4.)]
    return world('desert',{'ground':join(g[:3]),'things':join(g[3:]),'stars':stars()},L,('#16263C','#33496A','#2A2620',.55),box=((-3,.05,-3),(3,2.4,2.4)),res=(10,5,9),envpos=(0,.9,.6))
NIGHT=dict(bg=((.004,.009,.022),(.040,.066,.115)),fog=(.030,.048,.080),fogk=.035,fogz=6.,maxr=4,actor=((-.55,.55,.62),(.20,.25,.34)),actorz=-9)   # camera settings of a night place: cam('desert',...,**NIGHT)
def rover(): # recovery truck, static, faces +x
    m=MATS; w=lambda x,z:[cyl(.115,.09,.022,26).tf(T(x,.115,z)@RX(math.pi/2)).mat(m['rubber']),cyl(.062,.096,.008,18).tf(T(x,.115,z)@RX(math.pi/2)).mat(m['steel']),SF.ring_bolts(.040,6,.096,.007,.005,m['steel_d']).tf(T(x,.115,z)@RX(math.pi/2))]
    return [SF.uvbox(rbox(.66,.34,.44,.02,3),.5).at(-.20,.40,0).mat(m['hull_n']),rbox(.30,.30,.42,.05,4).at(.31,.33,0).mat(m['hull']),rbox(.05,.14,.36,.012,2).tf(T(.452,.385,0)@RZ(.16)).mat(m['porth']),rbox(.16,.12,.43,.01,2).at(.31,.39,0).mat(m['porth']),rbox(1.02,.06,.36,.012,2).at(.0,.16,0).mat(m['iron']),rbox(.04,.07,.40,.01,2).at(.475,.20,0).mat(m['steel_d'])]+[plane(.05,.04).tf(T(.4965,.215,z)@RY(math.pi/2)).mat(m['led_w']) for z in (-.14,.14)]+[q for x in (-.38,-.12,.32) for z in (.15,-.24) for q in w(x,z)]+[SF.grille(.20,.14,5,0).tf(T(-.20,.42,.222)).mat(m['iron']),SF.handle_bar(.5,.010,.04).tf(T(-.2,.575,.12)@RX(-math.pi/2)).mat(m['steel'])]

def g_seat(): # crew seat facing +z, origin on the floor
    m=MATS; q=lambda w,h,d,r=.03:SF.uvbox(rbox(w,h,d,r,4),.34).mat(m['quilt_d']); B=T(0,.30,-.14)@RX(-.30); g=[q(.40,.10,.40).tf(T(0,.27,.06)@RX(-.06)),q(.38,.50,.09).tf(B@T(0,.27,0)),q(.26,.17,.10).tf(B@T(0,.62,.012)),q(.07,.42,.13).tf(B@T(-.205,.25,.035)),q(.07,.42,.13).tf(B@T(.205,.25,.035)),q(.32,.09,.22).tf(T(0,.16,.32)@RX(.75))]
    g+=[tube([(sx*.23,.02,.24),(sx*.24,.20,.22),(sx*.245,.34,-.08),(sx*.23,.70,-.28),(sx*.13,1.0,-.38)],.014,10).mat(m['brush']) for sx in(-1,1)]+[tube([(-.23,.03,y),(.23,.03,y)],.012,8).mat(m['iron']) for y in(-.12,.24)]+[tube([(sx*.23,.03,-.14),(sx*.23,.30,-.16)],.012,8).mat(m['iron']) for sx in(-1,1)]
    for sx in(-1,1): # harness: straps hanging open, nobody in them
        S_=[(sx*.075,.56,.055),(sx*.085,.42,.075),(sx*.10,.26,.080),(sx*.135,.10,.12),(sx*.16,.02,.20)]; W_=surf(np.array([[(B@np.array([x+d,y,z,1]))[:3] for d in np.linspace(-.022,.022,3)] for x,y,z in S_])); g+=[W_.mat(m['leath']),rbox(.055,.036,.012,.004,2).tf(B@T(sx*.10,.27,.088)).mat(m['brass_b'])]
    g+=[SF.cable([(.24,.30,.0),(.34,.22,.05),(.33,.08,.10),(.24,.03,.14)],.010).mat(m['rubber']),rbox(.10,.035,.24,.012,2).at(.30,.36,.02).mat(m['iron']),cyl(.013,.075,.004,12).tf(T(.30,.375,.10)@RX(-.2)).mat(m['rubber'])]
    return join(g)
def switches(nx,ny,p=.034,seed=0): # a field of small switches, lamps and guards, facing +z
    r=random.Random(seed); m=MATS; g=[]
    for j in range(ny):
        for i in range(nx):
            x,y=(i-(nx-1)/2)*p,(j-(ny-1)/2)*p; k=r.random(); g+=[cyl(.0075,.014,.002,10).tf(T(x,y,0)@RX(math.pi/2)).mat(m['steel']),rbox(.005,.013,.005,.001,1).tf(T(x,y+.004,.016)@RX(.5)).mat(m['steel'])] if k<.55 else [rbox(.016,.016,.008,.002,2).at(x,y,.004).mat(m[r.choice(['steel_d','ink','led_h','led_g','led_w' if r.random()<.15 else 'cream'])])] if k<.86 else [cyl(.010,.012,.002,14).tf(T(x,y,0)@RX(math.pi/2)).mat(m['rubber'])]
    return join(g)
def cabin(): # inside the capsule: two seats, instruments, hoses; the hatch light comes from the right
    m=MATS; r=random.Random(3); a=np.linspace(-1.9,1.9,60); R=1.28; wall=surf(np.array([[(R*(1-.30*max(0,(y-.55))**1.5)*math.sin(q),y,-R*(1-.30*max(0,(y-.55))**1.5)*math.cos(q)+.25) for q in a] for y in np.linspace(0,1.75,24)])); inw=np.einsum('ij,ij->i',wall.N,wall.P*[-1,0,-1])<0; wall.N[inw]*=-1; wall=fixw(wall); rr=lambda y:R*(1-.30*max(0,(y-.55))**1.5); at_=lambda q,y,o=.012:T((rr(y)-o)*math.sin(q),y,-(rr(y)-o)*math.cos(q)+.25)@RY(-q)
    g=[SF.uv(wall,5,2.2).mat(m['hull_d']),SF.uv(floor_(3.4,3.4,.10),4,4).mat(m['iron'])]
    for q in np.linspace(-1.5,1.5,9): g+=[tube([(at_(q,y,.012)@np.array([0,0,0,1]))[:3] for y in np.linspace(0,1.7,14)],.020,8).mat(m['iron'])]
    for q in (-1.12,-.75,-.375,0,.375,.75,1.12):
        k=r.random(); g+=[SF.hatch(.34,.20,.02,0,1,5).rem([m['hull'],m['steel']]).tf(at_(q,.95,.04)),switches(8,4,.034,int(q*100)+200).tf(at_(q,.95,.062))] if k<.55 else [SF.hatch(.34,.20,.02,0,1,5).rem([m['iron'],m['steel']]).tf(at_(q,.95,.04)),SF.gauge(.048,0,1,2,r.uniform(-1.5,1.5)).rem([m['steel'],m['cream'],m['ink']]).tf(at_(q,.95,.062)@T(-.085,0,0)),SF.gauge(.048,0,1,2,r.uniform(-1.5,1.5)).rem([m['steel'],m['cream'],m['ink']]).tf(at_(q,.95,.062)@T(.03,0,0)),switches(2,4,.034,7).tf(at_(q,.95,.062)@T(.125,0,0))]
        g+=[SF.hatch(.30,.24,.018,0,1,4).rem([m['hull'],m['steel']]).tf(at_(q,.62,.04)),SF.grille(.24,.13,6,0).mat(m['iron']).tf(at_(q,.62,.064))] if r.random()<.5 else [rbox(.30,.24,.10,.014,2).tf(at_(q,.62,.07)).mat(m['quilt']),SF.handle_bar(.14,.007,.03).tf(at_(q,.62,.122)).mat(m['steel'])]
        g+=[rbox(.24,.022,.016,.006,2).tf(at_(q,1.16,.05)).mat(m['led_w'])]
    for q0,q1,y,sg in ((-1.3,-.3,.80,.03),(.25,1.35,.79,.05),(-.9,.9,1.26,.06),(-1.2,.2,.44,.05)): g+=[SF.hose([(at_(q0+(q1-q0)*k,y-sg*math.sin(k*math.pi*3)**2,.07)@np.array([0,0,0,1]))[:3] for k in np.linspace(0,1,9)],.018,0,.024).mat(m['rubber'] if sg>.04 else m['cloth_o'])]
    for x in (-.33,.33): g+=[g_seat().at(x,0,-.02)]
    g+=[rbox(1.5,.14,.12,.03,3).tf(T(0,.10,1.05)@RX(-.35)).mat(m['hull_d']),switches(26,3,.036,4).tf(T(0,.155,1.02)@RX(-1.15)),SF.handle_bar(.5,.013,.06).tf(T(0,.20,1.10)@RX(-.8)).mat(m['brass_b'])]
    for x in (-.33,.33): g+=[SF.hose([(x+.24,.42,-.25),(x+.30,.62,-.45),(x+.20,.75,-.72)],.020,0,.028).mat(m['cloth_o'])]
    L=[area((1.5,1.15,1.3),(-.1,.45,-.1),.75,.95,'#D5E4FF',34),area((0,1.65,.35),(0,.3,-.2),.9,.5,'#FFE4BE',12),area((-1.2,.9,1.5),(0,.5,-.3),.7,.7,'#8FAAD2',9)]+[Light(tuple((at_(q,1.145,.07)@np.array([0,0,0,1]))[:3]),(.11,0,0),(0,0,-.012),'#FFE6C2',60) for q in (-.75,0,.75)]
    return world('cabin',{'cabin':join(g)},L,('#0E1622','#0E1622','#0A0D12',.35),box=((-1.05,.05,-.85),(1.05,1.5,1.2)),res=(8,5,7),envpos=(0,.8,.5))
def solar(w=2.4,h=.62): m=MATS; return join([SF.uv(plane(w,h,.12),w/h*.5,.5).at(0,0,.010).mat(m['solarp']),plane(w,h,.3).tf(T(0,0,-.010)@RY(math.pi)).mat(m['iron'])]+[rbox(w+.03,.016,.016,.004,1).at(0,y,0).mat(m['brush']) for y in (-h/2,0,h/2)]+[rbox(.014,h,.014,.004,1).at(x,0,0).mat(m['brush']) for x in np.linspace(-w/2,w/2,7)])
def truss(L,s=.13,n=14): # open lattice along x
    m=MATS; o=[]; c=[(s/2,s/2),(s/2,-s/2),(-s/2,-s/2),(-s/2,s/2)]
    for y,z in c: o.append(rbox(L,.012,.012,.003,1).at(0,y,z))
    for i in range(n+1):
        x=-L/2+L*i/n
        for j in range(4): (y0,z0),(y1,z1)=c[j],c[(j+1)%4]; o.append(tube([(x,y0,z0),(x,y1,z1)],.005,5)); i<n and o.append(tube([(x,y0,z0),(x+L/n,y1,z1)],.004,5))
    return join(o).mat(m['brush'])
def station(): # a module cut by a big window, lit and lived in; arrays and lattice behind
    m=MATS; R=.62; r=random.Random(8); u=np.linspace(-1.9,1.9,150); a=np.linspace(0,2*math.pi,110); P=np.array([[(x,R*math.sin(q),R*math.cos(q)) for q in a] for x in u]); sh=surf(P,np.stack(np.meshgrid(a/2/math.pi*3,(u+1.9)/3.8*3.),-1)); out=np.einsum('ij,ij->i',sh.N,sh.P*[0,1,1])<0; sh.N[out]*=-1; sh=fixw(sh); c=sh.P[sh.T].mean(1); keep=~((c[:,0]**2+c[:,1]**2<.395**2)&(c[:,2]>0)); sh.T=sh.T[keep]; sh.M=sh.M[keep]
    inn=sh.copy(); inn.P=(inn.P*[1,.955,.955]).astype(F32); inn.N=-inn.N; inn=fixw(inn); g=[sh.mat(m['hull']),SF.uv(inn,1.,1.).mat(m['plast2'] if 'plast2' in m else mat('plast2','#D9D4C8',rough=4))]
    ring=[(.462,-.12),(.462,.05),(.44,.072),(.375,.072),(.36,.055),(.36,-.12)]; g+=[lathe([ring],72).tf(T(0,0,.565)@RX(math.pi/2)).mat(m['iron']),SF.ring_bolts(.405,28,.072,.011,.008,m['steel']).tf(T(0,0,.565)@RX(math.pi/2)),lathe([[(.352+.010*math.cos(q),.010*math.sin(q)) for q in np.linspace(-math.pi,math.pi,9)]],72).tf(T(0,0,.63)@RX(math.pi/2)).mat(m['brass_b'])]
    for x in (-1.9,-1.35,-.72,.72,1.35,1.9): g+=[lathe([[(R+.001,-.03),(R+.022,-.022),(R+.022,.022),(R+.001,.03)]],80).tf(T(x,0,0)@RZ(math.pi/2)).mat(m['iron'])]
    for s in (-1,1): g+=[lathe([[(R,0),(R*.80,.16),(.34,.24)],[(.34,.24),(.34,.46)],[(.34,.46),(.38,.46),(.38,.54)],[(.38,.54),(0,.54)]],64).tf(T(s*1.9,0,0)@RZ(-s*math.pi/2)).mat(m['hull_d'])]
    for x,q in ((-1.05,.35),(1.05,.2),(-1.62,-.35),(1.62,.75),(1.06,-.7),(-1.08,1.1)): B=RX(-q)@T(x,0,R); g+=[SF.hatch(.26,.26,.03,0,1,4).rem([m['hull_n'] if x>1.5 else m['hull'],m['steel']]).tf(B),SF.handle_bar(.17,.009,.05).tf(B@T(0,.0,.03)@RZ(r.choice((0,1.57)))).mat(m['brass_b'])]
    for q in (-.9,.62,1.35): g+=[tube([(x,R*math.sin(q)+.03*math.sin(q),R*math.cos(q)+.03*math.cos(q)) for x in np.linspace(-1.85,1.85,20)],.014,8).mat(m['cloth_o' if q>1 else 'iron'])]
    g+=[truss(7.,.20,34).at(0,1.02,-.35),tube([(0,.6,-.2),(0,1.,-.35)],.04,12).mat(m['iron'])]+[solar(1.5,2.3).tf(T(x,1.02+s*1.32,-.40)@RY(.35)) for x in (-2.75,2.75,-3.0+7.6) for s in (-1,1)]+[rbox(.62,.02,.9,.004,1).tf(T(x,1.24,-.8)@RX(.4)).mat(m['white']) for x in (-1.2,-.5,.5,1.2)]
    for i in range(26): # lockers and gear on the inside wall
        q=r.uniform(2.2,4.1); x=r.uniform(-.52,.52); g+=[rbox(r.uniform(.10,.2),r.uniform(.07,.13),.07,.012,2).tf(T(x,.54*math.sin(q),.54*math.cos(q))@RX(-q)@RY(math.pi)@T(0,0,.05)).mat(m[r.choice(['quilt','hull','hull_n','f_cloth','cloth_o','iron'])])]
    g+=[rbox(.8,.03,.05,.01,2).at(0,.50,-.05).mat(m['led_w']),SF.hose([(-.5,.36,-.38),(-.2,.27,-.42),(.1,.38,-.40),(.45,.30,-.40)],.018,0).mat(m['rubber'])]
    L=[area((-3.2,3.4,3.6),(0,0,0),1.5,1.5,'#FFF4E2',46),area((2.5,-3.,2.5),(0,0,0),4,4,'#6F9BD0',2.2),Light((0,.47,-.05),(.38,0,0),(0,0,-.10),'#FFE2B4',13),Light((0,-.45,.10),(-.3,0,0),(0,0,-.08),'#FFE9CB',4.)]
    for l in L[2:]: # up/down lights
        n=np.cross(l.a[3:6],l.a[6:9]); (n[1]>0)==(l.a[1]>0) and l.a.__setitem__(slice(3,6),[-q for q in l.a[3:6]])
    return world('station',{'station':join(g),'stars':join([stars(380,30,4,-.9),stars(300,30,9,-.9)])},L,('#04070D','#070C14','#18304E',.35),box=((-.6,-.45,-.45),(.6,.45,.45)),res=(6,5,5),envpos=(0,0,.1))
def sunlit(d=(-.62,.45,.64),col=(1.,.96,.90),amb=(.030,.042,.066),k=1.35): # light of open space for v.add(..., sh=sunlit())
    d=np.array(d,float); d/=np.linalg.norm(d); c=np.array(col)*k; o=np.zeros((9,3),F32); o[0]=c*.30+np.array(amb); o[1],o[2],o[3]=c*.55*d[1],c*.55*d[2],c*.55*d[0]; return o.reshape(27)
def space(): # nothing but stars and one sun: for globes, orbits, diagrams
    return world('space',{'stars':join([stars(700,30,4,-1.2),stars(500,30,9,-1.2)])},[area((-4,3,4),(0,0,0),2,2,'#FFF4E2',30)],('#04070D','#070C14','#05070A',.3),box=((-2,-2,-2),(2,2,2)),res=(2,2,2),envpos=(0,0,2))
SPACE=dict(bg=((.0015,.0025,.006),(.003,.006,.013)),bloom=.40,maxr=5)
def build_earth():
    if 'atmo' not in MATS:
        n=512; y,x=np.mgrid[0:n,0:n]; q=np.hypot(x-n/2+.5,y-n/2+.5)/(n/2); a=np.where(q<.90,np.clip((q-.60)/.30,0,1)**3*.34,np.clip(1-(q-.90)/.10,0,1)**2.2*.62); tex('sk_atmo',np.dstack([np.full((n,n,3),255,np.uint8),(a*255).astype(np.uint8)])); m_=mat('atmo','#000000','sk_atmo',lit=0,spec=0,f0=0,add=1); CAST[m_]=False
    model('earth',SF.uv(sphere(1,96,64),1,1),[MATS['earth']],ao=False)
def earth(v,c,R=1.,lon=0.,tilt=.35,col=(.30,.52,.86),k=.8,sun=(-.62,.45,.64)): # lon in degrees faces the lens
    c=np.array(c,float); f=v.eye-c; d=np.linalg.norm(f); yaw=math.atan2(f[0],f[2]); g_='globe' in D; v.add(D['globe' if g_ else 'earth'],T(*c)@RY(yaw)@RX(tilt)@RY(-D2R(lon if g_ else lon+90))@S(R),sh=sunlit(sun))   # after build_gis() the ground has its true colours; r=R*d/math.sqrt(max(d*d-R*R,1e-6))/.90; pit=-math.atan2(f[1],math.hypot(f[0],f[2])); v.add(D['quad'],T(*(c+f/d*R*.02))@RY(yaw)@RX(pit)@S(2*r,2*r,1),M('atmo'),em=tuple(q*k for q in col),layer=4)
def page(n='',head=RIVAL): # face of a calendar leaf, drawn once
    k=f'pg{n}{head}'
    if k not in MATS:
        im=np.full((256,256,3),(244,241,234),np.uint8); im[:66]=_hxc(head); [cv2.circle(im,(x,26),9,(40,46,54),-1,cv2.LINE_AA) for x in (74,182)]; im[250:]=(205,200,190)
        if n: a,w,_=txt(str(n),150,INK,'k',0); h0,w0=a.shape[:2]; y0,x0=160-h0//2,128-w0//2; ys,xs=max(0,y0),max(0,x0); sub=a[ys-y0:ys-y0+256-ys,xs-x0:xs-x0+256-xs]; al=sub[...,3:]/255.; q=im[ys:ys+sub.shape[0],xs:xs+sub.shape[1]]; q[:]=(q*(1-al)+sub[...,:3]).astype(np.uint8)
        else:
            for i in range(3): cv2.line(im,(46,112+i*42),(210-60*(i==2),112+i*42),(196,192,184),9,cv2.LINE_AA)
        tex('sk_'+k,np.dstack([im[...,::-1],np.full((256,256),255,np.uint8)])); mat(k,'#ffffff','sk_'+k,f0=.02,rough=5,two=1)
    return MATS[k]
_hxc=lambda c:tuple(int(c.lstrip('#')[i:i+2],16) for i in (0,2,4))
# ---------------------------------------------------------------- the work table: a dark foam tray that waits for the story's pieces
def outline(n,s=1.): # silhouettes cut in the foam. Add your story's own
    c=lambda r,x=0,y=0,k=40:np.array([(x+r*math.cos(a),y+r*math.sin(a)) for a in np.linspace(0,2*math.pi,k,endpoint=False)])
    if n=='lock': b=[(-.062,-.085),(.062,-.085),(.062,.012),(.046,.012)]+[(.046*math.cos(a),.030+.050*math.sin(a)) for a in np.linspace(0,math.pi,18)]+[(-.046,.012),(-.062,.012)]; return np.array(b)*s
    if n=='needle': return np.array([(-.156,.0),(-.10,.009),(.120,.013),(.150,.011),(.158,0),(.150,-.011),(.120,-.013),(-.10,-.009)])*s
    if n=='nut': return np.array([(.074*math.cos(a),.074*math.sin(a)) for a in np.linspace(0,2*math.pi,7)[:-1]+math.pi/6])*s
    if n=='seal': return c(.066)*s
    raise KeyError(n)
SLOTX=dict(lock=.42,needle=.13,nut=-.16,seal=-.42)   # places in the tray, first piece on the right
TR=T(0,.605,.06)   # tray centre on the table
def g_tray(w=1.22,d=.34,names=('lock','needle','nut','seal')):
    m=MATS; o=np.array([(-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2)]); H_=[outline(n,1.06)+[SLOTX[n],0] for n in names]; f=extrude([(o,H_)],.034,(m['foam'],m['foam'])).tf(RX(-math.pi/2)); f=SF.uvbox(f,.25); k=np.abs(f.N[:,1])>.9; g=[f,rbox(w+.04,.012,d+.04,.004,1).at(0,-.004,0).mat(m['iron'])]
    for x,z,a,b in ((0,d/2+.012,w+.05,.024),(0,-d/2-.012,w+.05,.024),(w/2+.012,0,.024,d+.05),(-w/2-.012,0,.024,d+.05)): g+=[rbox(a,.066,b,.006,2).at(x,.022,z).mat(m['brush'])]
    return join(g+[SF.bolts([(sx*(w/2+.012),.055,sz*(d/2+.012)) for sx in(-1,1) for sz in(-1,1)],.008,.005,m['steel_d'])])
def tools(r): # a pegboard's worth of hand tools, flat, facing +z
    m=MATS; ex=lambda P,d=.012,k='brush':extrude([(np.array(P),[])],d,(m[k],m[k])); c=lambda R,x,y,a0,a1,n=14:[(x+R*math.cos(q),y+R*math.sin(q)) for q in np.linspace(a0,a1,n)]
    sp=lambda s:ex([(-.012*s,-.12*s),(.012*s,-.12*s),(.013*s,.07*s)]+c(.030*s,0,.10*s,-.9,1.1)+[(.010*s,.098*s),(-.010*s,.098*s)]+c(.030*s,0,.10*s,2.04,4.04)+[(-.013*s,.07*s)])
    dr=lambda k,s=1.:join([lathe([[(0,0),(.015,0)],[(.015,0),(.019,.012),(.016,.05),(.018,.09),(.010,.104)],[(.010,.104),(0,.104)]],12).mat(m[k]),cyl(.0045,.13,.001,8).at(0,.10,0).mat(m['steel'])]).tf(S(s)@RX(math.pi)@T(0,-.1,0))
    ham=join([cyl(.010,.24,.003,10).at(0,-.16,0).mat(m['planks']),rbox(.11,.034,.034,.007,2).at(0,.09,0).mat(m['iron'])]); pl=join([tube([(sx*.004,.05,0),(sx*.018,.0,0),(sx*.030,-.06,0),(sx*.022,-.13,0)],[.009,.008,.008,.006],8).mat(m['cloth_o']) for sx in(-1,1)]+[ex([(-.012,.04),(.012,.04),(.004,.12),(-.004,.12)],.012,'iron')]); sq=ex([(-.07,-.10),(-.045,-.10),(-.045,.075),(.08,.075),(.08,.10),(-.07,.10)],.006,'steel')
    return dict(sp=sp,dr=dr,ham=ham,pl=pl,sq=sq)
def workshop(tray=True): # the main place: table, tray, lamp, pegboard, drawers, plans - night outside. 'bench' = the same without the tray, for lessons
    m=MATS; r=random.Random(12); W_=4.4; g=[SF.uv(plane(W_,2.6,.10),4,2.4).at(0,1.3,-1.12).mat(m['plast']),SF.uv(floor_(W_,3.4,.12),3,2.4).at(0,0,.3).mat(m['conc'])]
    top=SF.uv(rbox(2.5,.07,.92,.012,3,.035),1.,1.); g+=[SF.uvbox(top,.95).at(0,.565,.02).mat(m['planks'])]+[rbox(.08,.53,.08,.010,2).at(x,.265,z).mat(m['iron']) for x in(-1.15,1.15) for z in(-.35,.38)]+[rbox(2.3,.10,.04,.008,2).at(0,.47,.40).mat(m['planks_d']),rbox(2.3,.10,.04,.008,2).at(0,.47,-.36).mat(m['planks_d'])]
    g+=[SF.uv(rbox(2.3,.98,.03,.006,2),2.3,1).at(-.15,1.42,-1.08).mat(m['corkb'])]+[rbox(2.36,.035,.05,.006,2).at(-.15,y,-1.07).mat(m['planks_d']) for y in(.92,1.92)]
    K=tools(r); x=-1.18
    for i,(n,q) in enumerate([('sp',1.5),('sp',1.25),('sp',1.05),('sp',.9),('dr','cloth_o'),('dr','navy'),('dr','cloth_o'),('ham',0),('pl',0),('pl',0),('sq',0)]):
        b=K[n](q) if n in('sp','dr') else K[n]; g+=[b.tf(T(x+(.0 if i<4 else .02),1.64,-1.045)@RZ(r.uniform(-.05,.05))),SF.screw(.008,.02,m['steel']).tf(T(x,1.64+.10,-1.062)@RX(math.pi/2))]; x+=.165 if n!='ham' else .19
    for x,y,w,h,k,q in ((-.92,1.31,.52,.36,'blueprint',.02),(-.34,1.31,.34,.40,'paper',-.03),(.12,1.36,.30,.22,'blueprint',.04),(.60,1.32,.44,.32,'blueprint',-.02),(-.98,1.03,.22,.14,'paper',-.05)): # plans pinned on the board
        g+=[plane(w,h).tf(T(x,y,-1.058)@RZ(q)).mat(m[k])]+[SF.screw(.007,.006,m['brass_b']).tf(T(x,y,-1.058)@RZ(q)@T(sx*(w/2-.02),h/2-.02,0)@RX(math.pi/2)) for sx in(-1,1)]
        if k=='blueprint': g+=[tube([(x+rr*w*math.cos(a),y+rr*w*math.sin(a),-1.056) for a in np.linspace(0,6.28,30)],.0016,4).mat(m['paper']) for rr in(.10,.16,.26)]+[tube([(x-w*.4,y+o,-1.056),(x+w*.4,y+o,-1.056)],.0012,4).mat(m['paper']) for o in(0,-h*.3)]
        else: g+=[rbox(w*.7*r.uniform(.6,1.),.006,.001,.0004,1).at(x,y+h*.36-.034*i,-1.056).mat(m['grey']) for i in range(int(h/.045))]
    for i in range(6): # drawer cabinet on the right
        for j in range(4): g+=[rbox(.155,.092,.05,.006,2).at(1.26+.165*j,.70+.10*i,-.92).mat(m['navy' if (i*3+j)%5 else 'steel_d']),rbox(.05,.012,.02,.004,2).at(1.26+.165*j,.69+.10*i,-.885).mat(m['steel']),rbox(.055,.026,.003,.001,1).at(1.26+.165*j,.722+.10*i,-.893).mat(m['cream'])]
    g+=[rbox(.70,.66,.30,.01,2).at(1.51,.95,-1.07+.02).mat(m['iron']),SF.uv(rbox(.86,.04,.34,.008,2),1,.3).at(1.50,1.33,-.95).mat(m['planks_d'])]
    for i in range(6): h=r.uniform(.12,.2); q=1.18+.125*i; g+=[cyl(.048,h,.006,18).at(q,1.35,-.95).mat(m[r.choice(['cream','cloth_o','navy','steel','green'])]),cyl(.050,.022,.004,18).at(q,1.35+h,-.95).mat(m['iron'])]
    B=T(-.98,.60,-.18); g+=[cyl(.095,.022,.006,28).tf(B).mat(m['iron']),tube([(-.98,.61,-.18),(-1.06,.95,-.20),(-1.0,1.24,-.16)],.012,10).mat(m['brass_b']),tube([(-1.0,1.24,-.16),(-.78,1.42,-.04),(-.60,1.40,.03)],.011,10).mat(m['brass_b']),sphere(.022,12,8).at(-1.,1.24,-.16).mat(m['steel'])]; H=T(-.56,1.36,.05)@RZ(.42)@RX(.18); g+=[lathe([[(.024,.09),(.035,.085),(.055,.04),(.105,-.045)],[(.105,-.045),(.101,-.045),(.052,.035),(.0,.06)]],36).tf(H).mat(m['cloth_o']),sphere(.036,14,10).tf(H@T(0,-.005,0)).mat(m['led_w'])]
    g+=[SF.gauge(.09,0,1,2,.6).rem([m['brass_b'],m['cream'],m['ink']]).tf(T(.92,.70,-.24)@RY(-.35)@RX(-.15)),rbox(.10,.09,.08,.01,2).tf(T(.92,.63,-.28)@RY(-.35)).mat(m['iron'])]
    g+=[cyl(.055,.13,.006,22).at(.72,.60,-.30).mat(m['steel_d'])]+[cyl(.0055,r.uniform(.17,.24),.001,8).tf(T(.72+r.uniform(-.03,.03),.62,-.30+r.uniform(-.03,.03))@RZ(r.uniform(-.2,.2))@RX(r.uniform(-.2,.2))).mat(m[r.choice(['cloth_o','navy','ink','red'])]) for _ in range(9)]
    g+=[rbox(.34,.006,.24,.002,1).tf(T(-.70+.02*i,.603+.006*i,.16+.01*i)@RY(.12*i-.2)).mat(m['paper' if i else 'blueprint']) for i in range(0)]+[tube([(1.02+.05*math.sin(a),.615+a*.0006,.20+.05*math.cos(a)) for a in np.linspace(0,25,120)],.0055,6).mat(m['cloth_o'])]
    for i in range(16): g+=[SF.screw(.008,.006,m[r.choice(['steel','brass_b'])]).tf(T(r.uniform(.78,1.14),.600,r.uniform(.02,.36))@RX(r.choice((0,1.57)))@RY(r.uniform(0,6)))]
    g+=[K['sp'](1.1).tf(T(.86,.602,.30)@RY(.5)@RX(-math.pi/2)),K['dr']('cloth_o').tf(T(-.86,.618,.30)@RY(1.2)@RZ(math.pi/2)),rbox(.26,.030,.18,.006,2).tf(T(-1.02,.615,.14)@RY(.25)).mat(m['leath']),rbox(.25,.004,.17,.001,1).tf(T(-1.02,.632,.14)@RY(.25)).mat(m['paper']),g_tray().tf(TR) if tray else SF.uv(rbox(.96,.010,.44,.004,2),2,1).at(0,.605,.0).mat(m['leath'])]
    L=[area((-.50,1.235,.055),(-.04,.6,.06),.16,.16,'#FFDDAC',250),area((0,2.35,.75),(0,.6,0),1.6,.8,'#FFEBD0',10.),area((2.05,1.7,1.4),(0,.9,-.6),.9,1.2,'#8FB0E0',24),area((-2.0,1.6,1.3),(-.1,1.2,-.9),.8,.8,'#FFD9A8',13)]
    return world('workshop' if tray else 'bench',{'room':join(g)},L,('#182130','#1D2735','#15130F',.42),box=((-1.2,.62,-.8),(1.2,1.8,.9)),res=(9,5,7),envpos=(0,1.,.35))
# ================================================================ a clean modern room (the owner's rule: every place is modern, elegant and visually clean)
def _leaf(L,w,m): return surf(np.array([[(w*x*math.sin(math.pi*min(1,(y+.03)/1.03))**.8,.10*L*math.sin(2.4*y)-.10*L*abs(x)*0+.18*w*abs(x),L*y) for x in np.linspace(-1,1,5)] for y in np.linspace(0,1,8)])).mat(m)
def plant(h=.9,n=15,seed=0,pot='clay_a'): # a real house plant: stems, broad leaves, a ceramic pot. origin on the floor
    interior_mats(); m=MATS; r=np.random.RandomState(seed); s=h/.9; g=[lathe([[(0,0),(.095,0)],[(.095,0),(.125,.10),(.135,.20),(.132,.215)],[(.132,.215),(.120,.213),(.112,.17),(0,.165)]],48).tf(S(s)).mat(m[pot]),cyl(.113,.006,.001,30).at(0,.166,0).tf(S(s)).mat(m['soil_i'])]
    for i in range(n):
        a=i*2.399+r.uniform(-.2,.2); u=.35+.65*(i+1)/n; y=.20+u*(.62)*r.uniform(.8,1.05); R=.05+.17*math.sin(math.pi*u)*r.uniform(.7,1.1); p=(math.sin(a)*R,y,math.cos(a)*R); g+=[tube([(0,.17,0),(p[0]*.25,y*.6,p[2]*.25),p],[.005,.004,.0022],6).tf(S(s)).mat(m['stem_i']),_leaf(.21*r.uniform(.8,1.15),.058*r.uniform(.85,1.15),m[('leaf_i','leaf_j','leaf_k')[i%3]]).tf(S(s)@T(*p)@RY(a)@RX(-.55+1.0*r.uniform(.2,.9)))]
    return join(g)
def interior_mats():
    if 'wall_i' in MATS: return
    SF.skin('wall_i','plaster','#1E7A8C',seed=5,rough=5,f0=.02); SF.skin('oak','planks','#D99A55',seed=2,scale=.8,rough=4,f0=.03) if 'oak' not in MATS else 0; SF.skin('oak_d','planks','#A8743A',seed=6,scale=.8,rough=4,f0=.03); SF.skin('floor_i','planks','#C98A4B',seed=9,scale=1.1,rough=4,f0=.03); m=mat
    for n,c in (('clay_a','#E86A4A'),('clay_b','#FFF1D6'),('clay_c','#FFB52E'),('clay_d','#1B6CA8'),('clay_e','#3DBE7A')): m(n,c,rough=4,f0=.03)
    m('soil_i','#8A5A30',rough=5,f0=.02); m('stem_i','#2E9E5B',rough=5,f0=.02); m('leaf_i','#2FA84F',rough=3,f0=.04,two=1); m('leaf_j','#57C24A',rough=3,f0=.04,two=1); m('leaf_k','#1E8A4C',rough=3,f0=.04,two=1); m('linen','#FFF6E0',rough=5,f0=.02); m('opal','#FFFFFF',em='#FFE7C6',emk=.85,lit=.4,rough=3)
    n=512; y,x=np.mgrid[0:n,0:n]/n; q=SF._noise(n,90,3,4); sky_=np.stack([.94-.24*(1-y),.86-.10*(1-y),.72+.14*(1-y)],-1); tr=np.clip((y-.56-.20*(q-.5)-.05*SF._noise(n,30,5,3))*22,0,1)[...,None]; im=sky_*(1-tr)+np.array((.36,.46,.27))*(.75+.6*SF._noise(n,24,8,4)[...,None])*tr; im=cv2.GaussianBlur(np.clip(im*255,0,255).astype(np.uint8),(0,0),5); tex('sk_view_i',np.dstack([im[...,::-1],np.full((n,n),255,np.uint8)])); m('view_i','#6A6A6A','sk_view_i',em='#FFFFFF',emk=0,lit=1,rough=5,f0=0) if 0 else mat('view_i','#ffffff','sk_view_i',lit=0,spec=0,f0=0,rough=5)
def interior(w=5.2,h=2.75,green=True): # wall at z=0 facing +z, floor at y=0: painted wall, oak slats, one shelf, a window on a garden, one plant. Few things, each complete
    interior_mats(); m=MATS; r=random.Random(4); g=[SF.uv(plane(w,h,.12),3.4,1.8).at(0,h/2,0).mat(m['wall_i']),SF.uv(floor_(w,3.6,.14),3,2.2).at(0,0,1.8).mat(m['floor_i']),rbox(w,.09,.018,.004,1).at(0,.045,.009).mat(m['linen'])]
    g+=[SF.uv(plane(1.36,h-.09),1,2).at(1.62,h/2+.045,.012).mat(m['oak_d'])]+[SF.uvbox(rbox(.030,h-.09,.036,.004,1),.6).at(.965+.0545*i,h/2+.045,.034).mat(m['oak']) for i in range(25)]
    x,y=-1.72,1.52; g+=[plane(1.02,1.42).at(x,y,.010).mat(m['view_i'])]+[rbox(.035,1.50,.06,.006,2).at(x+d,y,.02).mat(m['linen']) for d in(-.52,0,.52)]+[rbox(1.075,.035,.06,.006,2).at(x,y+d,.02).mat(m['linen']) for d in(-.725,.10,.725)]+[SF.uvbox(rbox(1.20,.035,.16,.008,2),.5).at(x,y-.765,.07).mat(m['oak'])]
    g+=[SF.uvbox(rbox(1.50,.035,.20,.008,2),.5).at(-.12,1.50,.10).mat(m['oak'])]+[rbox(.012,.10,.12,.003,1).at(-.12+d,1.44,.06).mat(m['brass_b']) for d in(-.55,.55)]
    V=lambda P,k,x_,s_=1.:lathe([P],40).tf(T(x_,1.5175,.10)@S(s_)).mat(m[k]); g+=[V([(0,0),(.045,0),(.075,.05),(.070,.11),(.030,.17),(.026,.22),(.034,.235),(.028,.235),(.020,.2)],'clay_a',-.76),V([(0,0),(.050,0),(.064,.03),(.066,.085),(.058,.12),(.050,.12),(.052,.08)],'clay_b',-.56),V([(0,0),(.035,0),(.052,.06),(.046,.14),(.052,.165),(.044,.16)],'clay_d',.46),V([(0,0),(.04,0),(.085,.045),(.090,.06),(.080,.058),(0,.02)],'clay_c',.24)]
    q=-.40
    for i in range(8): b=r.uniform(.024,.040); hh=r.uniform(.17,.24); g+=[rbox(b,hh,.15,.004,1).at(q+b/2,1.5175+hh/2,.10).mat(m[('clay_d','linen','clay_a','clay_e','clay_c')[i%5]]),rbox(b*.6,.004,.002,.0005,1).at(q+b/2,1.5175+hh*.8,.176).mat(m['brass_b'])]; q+=b+.002
    return g+([plant(1.30,18,3).at(-1.06,0,.40)] if green else [])   # the right third stays empty: that is where the words stand
def studio(): # the table of the film ('bench'): one oak table in a clean modern room, soft daylight, a slim lamp
    interior_mats(); m=MATS; g=[x.tf(T(0,-.15,-1.75)@S(1.12)) for x in interior()]+[SF.uvbox(rbox(2.6,.045,.96,.016,4,.035),.95).at(0,.589,.02).mat(m['oak']),rbox(2.35,.05,.70,.006,2).at(0,.545,.02).mat(m['oak_d'])]+[tube([(sx*1.08,.56,sz*.34),(sx*1.18,-.1,sz*.40)],[.020,.013],14).mat(m['brass_b']) for sx in(-1,1) for sz in(-1,1)]
    g+=[SF.uv(plane(4.2,3.1,.14),2.6,1.8).tf(T(sx*2.91,1.35,.33)@RY(-sx*math.pi/2)).mat(m['wall_i']) for sx in(-1,1)]   # side walls: the camera may turn
    g+=[cyl(.070,.012,.004,36).at(-1.02,.612,-.26).mat(m['brass_b']),tube([(-1.02,.62,-.26),(-1.02,.94,-.26)],.006,12).mat(m['brass_b']),sphere(.085,36,22).at(-1.02,1.02,-.26).mat(m['opal'])]
    L=[area((-1.6,2.5,1.4),(0,.6,0),1.1,.8,'#FFF1DE',31),area((1.9,2.2,1.6),(.2,.7,0),1.3,1.2,'#CFE0F2',12),area((-1.02,1.02,-.17),(-.4,.6,.1),.14,.14,'#FFDDAE',26),area((-.2,2.6,-.7),(0,1.3,-1.75),2.0,.5,'#FFE4C2',14)]
    return world('studio',{'room':join(g)},L,('#26323C','#37424A','#1E1914',.42),box=((-1.2,.62,-.8),(1.2,1.8,.9)),res=(9,5,7),envpos=(0,1.,.35))
def pieces(): # the four real parts of this story, ready to lie in the tray
    m=MATS; rich('nut',SF.hexnut(.070,.046,.036,m['brass_b'],5))
    rich('needle',join([tube([(-.150,0,0),(-.10,0,0),(.05,0,0),(.12,0,0)],[.0006,.0042,.0056,.0060],12).mat(m['steel']),tube([(.120,0,0),(.128,.0,.005),(.142,0,.005),(.150,0,0),(.142,0,-.005),(.128,0,-.005),(.120,0,0)],.0022,8).mat(m['steel'])]))
    rich('seal',join([lathe([[(.018,0),(.056,0)],[(.056,0),(.062,.006),(.062,.022),(.056,.028)],[(.056,.028),(.018,.028)],[(.018,.028),(.018,0)]],44).mat(m['cream']),lathe([[(.0625+.004*math.cos(a),.014+.004*math.sin(a)) for a in np.linspace(-1.6,1.6,7)]],44).mat(m['rubber'])]))
    b=[rbox(.118,.092,.030,.010,3).at(0,-.037,.017).mat(m['brass_b']),tube([(-.036,.0,.017),(-.036,.036,.017)]+[(.036*-math.cos(a),.036+.036*math.sin(a),.017) for a in np.linspace(.2,math.pi-.2,12)]+[(.036,.036,.017),(.036,.0,.017)],.0085,12).mat(m['steel']),cyl(.010,.003,.001,18).tf(T(0,-.028,.032)@RX(math.pi/2)).mat(m['iron']),rbox(.006,.020,.002,.001,1).at(0,-.042,.0335).mat(m['iron'])]+[SF.screw(.006,.003,m['steel']).tf(T(x,y,.032)@RX(math.pi/2)) for x in(-.047,.047) for y in(-.070,-.004)]; rich('lock',join(b).tf(RX(-math.pi/2)))
    rich('tin',join([lathe([[(0,0),(.060,0)],[(.060,0),(.064,.004),(.064,.030)],[(.064,.030),(.067,.031),(.067,.050),(.063,.055)],[(.063,.055),(.045,.055),(.043,.052),(0,.052)]],56).mat(m['brass_b'])]+[rbox(.0022,.017,.003,.0008,1).tf(RY(a)@T(0,.0405,.0672)).mat(m['brass_b']) for a in np.linspace(0,2*math.pi,56,endpoint=False)]))

# ================================================================ air: dust, puffs, light in a hole
def _soft():
    if 'puff' not in MATS:
        n=256; y,x=np.mgrid[0:n,0:n]; q=np.hypot(x-n/2+.5,y-n/2+.5)/(n/2); a=np.clip(1-q,0,1)**1.4*(.45+.75*SF._noise(n,70,3,4)); tex('sk_puff',np.dstack([np.full((n,n,3),255,np.uint8),(np.clip(a,0,1)*255).astype(np.uint8)])); m_=mat('puff','#CDBDA0','sk_puff',f0=0,spec=0,rough=5); CAST[m_]=False
def _bill(v,p,s,m,a,layer,em=(0,0,0),rz=0.): f=v.eye-np.array(p,float); v.add(D['quad'],T(*p)@RY(math.atan2(f[0],f[2]))@RX(-math.atan2(f[1],math.hypot(f[0],f[2])))@RZ(rz)@S(s,s,1),M(m),alpha=a,layer=layer,em=em)
def dust(v,t,a,x,y,z,r=1.,n=24,seed=0,d=1.5): # a ring of ground dust thrown out by something heavy
    if not a<=t<a+d: return
    ev('puff',a,x/2); g=np.random.RandomState(seed); q=min(1.,(t-a)/d); e=1-(1-q)**3
    for i in range(n): th=i/n*6.283+g.uniform(-.2,.2); R=r*(.80+e*g.uniform(.4,1.0)); _bill(v,(x+R*math.sin(th),y+.05+e*g.uniform(.05,.28),z+R*math.cos(th)*.8),(.30+.75*e)*r*g.uniform(.6,1.1),'puff',.42*(1-q)**1.6*min(1,q*14),2+i%2,rz=g.uniform(0,6)+q)
def motes(v,t,box=((-1,.7,-.5),(1,1.6,.7)),n=34,col=(1.,.86,.66),k=.35,seed=1): # slow dust in a beam of light
    g=np.random.RandomState(seed); lo,hi=np.array(box[0]),np.array(box[1])
    for i in range(n): b=g.rand(3); p=lo+(hi-lo)*((b+np.array([.010,.006,.004])*t*g.uniform(-1,1,3)*3+.02*np.sin(t*.7+i))%1.); w=k*(.5+.5*math.sin(t*g.uniform(.4,1.2)+i)); _bill(v,p,g.uniform(.006,.014),'glowk',1.,4,tuple(c*w for c in col))
def slot_light(v,name,k,col=rgb(HERO,1.)): # a cut-out of the tray wakes up
    if k>.01: v.add(D['slot_'+name],TR@T(SLOTX[name],.027 if name=='needle' else .0045,0),em=tuple(c*1.5*k for c in col))
def build_tray(names=('lock','needle','nut','seal')):
    for n in names: model('slot_'+n,extrude([(outline(n,1.05),[])],.003,(0,0)).tf(RX(-math.pi/2)),M('ink'),ao=False)
def title3d(n,word,size=.2,depth=.045,face='paper',side='brass_b'): # the name of the film as a real object. A flat face reads better than metal
    g,w=text3d(word,size,depth,wght=800,mats=(0,1)); model(n,g,M(face,side),ao=False); D[n].w=w; return w
def build_library(): # call first in build()
    lib_mats(); build_earth(); _soft(); g,r,s=g_capsule(True); rich('capsule',g); d,h=g_door(r,s); model('door',d,M('hull','quilt','steel','porth')); D['door'].hinge=h; model('bags',g_bagland(),M('quilt','rubber'),ground=True); c,L=g_chute(); mat('silk1','#DFDBD0',rough=5,f0=.02,two=1); mat('hero_f',HERO,rough=5,f0=.02); mat('silk2',HERO,rough=5,f0=.02,two=1); model('chute',c,M('silk1','silk2','steel_d'),ao=False); D['chute'].L=L
    i=lathe([[(CR0-.09,.09),(CR1-.03,CH_-.06)],[(CR1-.03,CH_-.06),(0,CH_-.05)],[(0,.085),(CR0-.09,.09)]],40); i.N=-i.N; model('capsule_in',SF.uv(fixw(i),5,1.5),M('quilt_d'),ao=False); rich('seat',g_seat()); model('leaf_c',rbox(.17,.185,.010,.003,1,mats=[1,1,1,1,0,1]),M('paper','cream'),ao=False); pieces(); build_tray()
    BUILD.update(desert=desert,cabin=cabin,station=station,space=space,workshop=workshop,bench=studio,workbench=lambda:workshop(False))
def capsule(v,x,y,z,ry=0.,s=1.,door=0.,rz=0.,inside=True): # door 0..1
    B=T(x,y,z)@RY(ry)@RZ(rz)@S(s); v.add(D['capsule'],B); v.add(D['door'],B@T(*D['door'].hinge)@RY(1.95*door))
    if inside and door>0: v.add(D['capsule_in'],B,tint=(.55,.55,.6)); [v.add(D['seat'],B@T(q,.09,-.06)@S(.40),tint=(.8,.8,.85)) for q in(-.13,.13)]; v.add(D['quad'],B@T(0,.55,-.05)@RX(math.pi/2)@S(.35,.10,1),M('led_w'))
def chutes(v,x,y,z,t,s=1.): # three canopies over the point (x,y,z), breathing
    for i,(a,b) in enumerate(((-.40,.05),(.38,.10),(.02,-.42))): w=.035*math.sin(t*1.3+i*2.1); k=1+.02*math.sin(t*2.6+i); v.add(D['chute'],T(x,y,z)@RZ(-a+w)@RX(b+w*.6)@T(0,D['chute'].L*s,0)@RY(i*.7)@S(s*k,s,s*k))
