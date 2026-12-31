"""Objects and places of «الحبّة». No people anywhere: grain, wood, water and doors tell it."""
from data import *
from city import *
def sign(n): return mat('lit_'+n,'#ffffff',n,lit=0,spec=0,f0=0,rough=5)
def bump_(g,k=.01,f=30,seed=1): r=np.random.RandomState(seed); a=r.uniform(-1,1,(4,3))*f; q=g.copy(); d=sum(np.sin(g.P@v+i) for i,v in enumerate(a))/4; q.P=(g.P+g.N*(d*k)[:,None]).astype(F32); return q
def lying(n,w,h,t=.0035): return join([rbox(w,t,h,.001,1).mat(MATS['paper']),floor_(w*.985,h*.985).at(0,t/2+.0004,0).mat(pic(n,rough=5,f0=.02))])
def put3(v,n,M_,**k): [v.add(D[q],M_,**k) for q in PART[n]]
def box_(w,h,d,m,b=.004,s=.5): return SF.uvbox(rbox(w,h,d,b,1,.12),s).mat(MATS[m])
def gable(w,h,d,over=.05,m='roof_w',mw='wood_b'): # a pitched roof standing on y=0, ridge along x
    s=math.hypot(d/2+over,h*(1+2*over/d)); a=math.atan2(h,d/2); g=[extrude([(np.array([(-d/2,0),(d/2,0),(0,h)]),[])],w,(MATS[mw],MATS[mw])).tf(RY(math.pi/2)@T(0,0,-w/2))]
    for q in(-1,1): g+=[SF.uvbox(rbox(w+2*over,.014,s,.003,1,.1),.35).tf(T(0,h/2-over*.0+.004,q*(d/4+over*.35))@RX(q*a)).mat(MATS[m])]
    return g
# ------------------------------------------------ grain
def g_kernel(): # one grain of wheat, large: plump body, deep crease, small brush at the tip. lies along x
    u=np.linspace(-1,1,49); w=np.linspace(-math.pi,math.pi,65); P=[]
    for x in u:
        r=(1-abs(x)**2.3)**.55; cr=[1-.40*math.exp(-(q/.20)**2)*r**.5 for q in w]; P.append([(x*.5+.02*(1-x*x),(.215*math.cos(q))*r*c*1.02+.02*(1-x*x),.235*math.sin(q)*r*c**.4) for q,c in zip(w,cr)])
    g=surf(np.array(P)); g=bump_(g,.006,26,3); r=np.random.RandomState(2); germ=sphere(1,24,16).tf(T(-.41,-.02,0)@RZ(.35)@S(.085,.045,.085)); h=[tube([(.485,.03+.03*math.sin(a)*q,.03*math.cos(a)*q),(.56,.035+.055*math.sin(a)*q,.055*math.cos(a)*q)],[.0022,.0008],5) for a,q in zip(r.uniform(0,6.28,46),r.uniform(.2,1,46))]
    return join([SF.uvbox(g,.5).mat(MATS['grain_l']),germ.mat(MATS['grain_g'])]+[q.mat(MATS['straw']) for q in h])
def g_seed(k=.030): u=np.linspace(-1,1,7); w=np.linspace(-math.pi,math.pi,9); return surf(np.array([[(x*k*.5,.42*k*.5*math.cos(q)*(1-abs(x)**2.4)**.6,.46*k*.5*math.sin(q)*(1-abs(x)**2.4)**.6) for q in w[::-1]] for x in u]))
def heap(R,h,n,seed=0,m='grain_s',k=.028,base='grain_b'): # a heap of real grains on a cone
    r=np.random.RandomState(seed); f=lambda q:h*(1-(q/R)**1.25); q=np.sqrt(r.uniform(0,1,n))*R; a=r.uniform(0,6.283,n); s=g_seed(k); g=[lathe([[(R*x,max(0,f(R*x)-.004)) for x in np.linspace(1,0,14)]],40).mat(MATS[base])]
    for i in range(n): c=np.array([.90,.93,.86])*r.uniform(.82,1.12); o=s.tf(T(q[i]*math.cos(a[i]),f(q[i])+.002,q[i]*math.sin(a[i]))@RY(r.uniform(0,6.3))@RZ(r.uniform(-.7,.7))@RX(r.uniform(0,3))); o.C=(o.C*c).astype(F32); g.append(o.mat(MATS[m]))
    return join(g)
def bed(w,d,n,seed=0,m='grain_s',k=.028,base='grain_b',hump=.03): # grain filling a box, slightly heaped
    r=np.random.RandomState(seed); f=lambda x,z:hump*(1-(2*x/w)**2)*(1-(2*z/d)**2); s=g_seed(k); X,Z=np.meshgrid(np.linspace(-w/2,w/2,15),np.linspace(-d/2,d/2,9)); g=[fixw(surf(np.stack([X,f(X,Z)-.004,Z],-1))).mat(MATS[base])]
    for i in range(n): x,z=r.uniform(-w/2,w/2),r.uniform(-d/2,d/2); o=s.tf(T(x,f(x,z)+.001,z)@RY(r.uniform(0,6.3))@RZ(r.uniform(-.6,.6))); o.C=(o.C*r.uniform(.82,1.12)).astype(F32); g.append(o.mat(MATS[m]))
    return join(g)
def g_ear(h=.62,seed=0,full=True): # an ear of wheat with its stalk, blades and awns
    r=np.random.RandomState(seed); b=.10*h; ln=lambda y:(b*(y/h)**2.2,y,0); g=[tube([ln(h*q) for q in np.linspace(0,1,9)],np.linspace(.0055,.0028,9)*h/.62,7).mat(MATS['straw'])]; s=g_seed(.056*h/.62)
    for i in range(11):
        y=h*(.70+.030*i)
        for q in range(4 if full else 2): a=q*math.pi/2+i*.78; c=np.array(ln(y)); o=T(*c)@RY(a)@T(.0105*h/.62,0,0)@RZ(1.16); g+=[s.tf(o).mat(MATS['grain_s']),tube([tuple((o@np.array([.02*h/.62,0,0,1]))[:3]),tuple((o@np.array([.15*h/.62,.012,.004*(q-1.5),1]))[:3])],[.0009,.0003],4).mat(MATS['straw'])]
    for a,y in((.6,.25),(3.7,.42)): g+=[surf(np.array([[(.009*x*math.sin(math.pi*min(1,k_+.05))**.6+.16*h*k_*math.sin(a),y*h+.20*h*k_-.26*h*k_**2.4,.16*h*k_*math.cos(a)) for x in(-1,0,1)] for k_ in np.linspace(0,1,8)])).mat(MATS['straw'])]
    return join(g)
def g_wheat(w=.42,d=.42,n=150,h=.17,seed=0,m='wheat_a'): # a patch of standing wheat, low cost
    r=np.random.RandomState(seed); g=[]; e=surf(np.array([[(.0052*math.sin(q)*math.sin(math.pi*min(1,max(.03,y))),.050*y,.0052*math.cos(q)*math.sin(math.pi*min(1,max(.03,y)))) for q in np.linspace(0,6.283,6)] for y in(0,.35,.75,1.)])); bl=surf(np.array([[(x*.0030,y,0) for x in(-1,1)] for y in(0,h*.55,h)]))
    for i in range(n): k=r.uniform(.82,1.12); a=r.uniform(0,6.3); M_=T(r.uniform(-w/2,w/2),0,r.uniform(-d/2,d/2))@RY(a)@RX(r.uniform(-.10,.16)); c=r.uniform(.78,1.12); q=[bl.tf(M_@S(1,k,1)).mat(MATS['wheat_s']),e.tf(M_@T(0,h*k,0)@RX(r.uniform(.05,.5))).mat(MATS[m])]; [setattr(o,'C',(o.C*c).astype(F32)) for o in q]; g+=q
    return join(g)
def g_corn(): # an ear of corn, husk open
    m=MATS; r=np.random.RandomState(1); g=[]; L_=.30; R=lambda x:.036*(1-max(0,(x-.55)/.50)**2.2)*(.86+.14*min(1,x*6)); g+=[lathe([[(R(x)*.8,x*L_) for x in np.linspace(0,1,14)]],20).mat(m['grain_b'])]; s=sphere(1,8,6)
    for i in range(24):
        y=(i+.6)/24.5
        for q in range(14): a=2*math.pi*(q+.5*0)/14+.02*i; g+=[s.tf(RY(a)@T(0,y*L_,R(y))@S(.0072*R(y)/.036+.0008,.0062,.0058)).mat(m['corn'])]
    for a in(1.75,3.14,4.55): g+=[surf(np.array([[(math.sin(a+x*.75*math.sin(math.pi*(.12+.80*k)))*(.040+.055*k**2.2),-.015+.27*k-.05*k**3,math.cos(a+x*.75*math.sin(math.pi*(.12+.80*k)))*(.040+.055*k**2.2)) for x in np.linspace(-1,1,7)] for k in np.linspace(0,1,10)])).mat(m['husk'])]
    g+=[cyl(.013,.035,.004,14).at(0,-.045,0).mat(m['husk'])]; return join(g)
def g_soy(): s=sphere(1,14,10); r=np.random.RandomState(4); return join([s.tf(T(.075*math.sqrt(u)*math.cos(a),.010+.016*(1-u),.075*math.sqrt(u)*math.sin(a))@S(.0105,.0095,.0100)).mat(MATS['soy']) for u,a in zip(r.uniform(0,1,95),r.uniform(0,6.3,95))])
# ------------------------------------------------ kitchen
def g_egg(): return lathe([[(.0445*math.cos(a)*(1-.10*math.sin(a)),.058+.058*math.sin(a)*(1.0 if a<0 else 1.10)) for a in np.linspace(-math.pi/2,math.pi/2,30)]],48).mat(MATS['shell'])
def g_friedegg():
    q=np.linspace(-math.pi,math.pi,73); f=lambda a:.098+.010*math.sin(3*a+.4)+.007*math.sin(5*a); g=[surf(np.array([[(f(a)*k*math.sin(a),.010*(1-k**6)+.004*math.exp(-((k-.55)/.2)**2),f(a)*k*math.cos(a)) for a in q] for k in np.linspace(.02,1,12)])).mat(MATS['white_e'])]
    return join(g+[lathe([[(.036*math.cos(a),.006+.026*math.sin(a)) for a in np.linspace(0,math.pi/2,12)]],36).at(.008,.004,.004).mat(MATS['yolk'])])
def g_breakfast(): # a round breakfast sandwich: muffin, egg, cheese
    m=MATS; r=random.Random(3); g=[lathe([[(0,0),(.090,0)],[(.090,0),(.100,.008),(.100,.026),(.092,.034)],[(.092,.034),(0,.034)]],56).mat(m['bread']),surf(np.array([[(x,.040-.030*max(0,(abs(x)+abs(z))/.17-.66)**1.3,z) for x in np.linspace(-.092,.092,15)] for z in np.linspace(-.092,.092,15)])).mat(m['cheese']),g_friedegg().tf(T(0,.040,0)@S(1.06,.9,1.06)),lathe([[(0,.070),(.092,.070)],[(.092,.070),(.101,.077),(.100,.092),(.088,.106),(.050,.113),(0,.115)]],56).mat(m['bread'])]
    for i in range(60): a=r.uniform(0,6.3); q=r.uniform(0,.084); g+=[sphere(1,6,4).tf(T(q*math.sin(a),.1145-.010*(q/.085)**3,q*math.cos(a))@S(.0022,.0010,.0022)).mat(m['cream'])]
    return join(g)
def g_plate(): return lathe([[(0,0),(.085,0)],[(.085,0),(.150,.016),(.153,.019),(.149,.020)],[(.149,.020),(.095,.007),(0,.006)]],72).mat(MATS['china'])
def g_carton(n=(6,2)): # an egg box, open
    m=MATS; g=[rbox(.10*n[0]+.02,.030,.10*n[1]+.02,.010,2).at(0,.018,0).mat(m['pulp'])]
    for i in range(n[0]):
        for j in range(n[1]): g+=[lathe([[(.024,.004),(.046,.046)],[(.046,.046),(.048,.047),(.045,.048),(.026,.012),(0,.010)]],20).at((i-(n[0]-1)/2)*.10,.010,(j-(n[1]-1)/2)*.10).mat(m['pulp'])]
    return join(g+[rbox(.10*n[0]+.02,.012,.10*n[1]+.02,.005,2).tf(T(0,.10,-.10*n[1]/2-.035)@RX(-1.15)).mat(m['pulp'])])
def g_bottle(lb,liq): m=MATS; return join([lathe([[(0,.003),(.040,.003)],[(.040,.003),(.045,.010),(.045,.150),(.038,.176),(.018,.205),(.016,.228)],[(.016,.228),(0,.228)]],44).mat(m[liq]),cyl(.019,.026,.004,28).at(0,.226,0).mat(m['cap_w']),lathe([[(.0458,.045),(.0458,.125)]],44,None,[(0.,1.)]).mat(m['paper']),surf(np.array([[(.0466*math.sin(a),y,.0466*math.cos(a)) for a in np.linspace(-.85,.85,16)] for y in(.128,.048)])).mat(pic(lb,rough=5,f0=.02))])
def g_jar(lb,inn): m=MATS; return join([lathe([[(0,.003),(.046,.003)],[(.046,.003),(.050,.009),(.050,.118),(.043,.130),(.042,.136)],[(.042,.136),(0,.136)]],44).mat(m[inn]),cyl(.045,.024,.004,36).at(0,.134,0).mat(m['brass_b']),surf(np.array([[(.0512*math.sin(a),y,.0512*math.cos(a)) for a in np.linspace(-.80,.80,16)] for y in(.105,.030)])).mat(pic(lb,rough=5,f0=.02))])
def g_choco(): m=MATS; return join([rbox(.20,.010,.110,.003,2).at(0,.006,0).mat(m['choco'])]+[rbox(.028,.008,.030,.004,2).at(-.080+.032*i,.013,-.035+.035*j).mat(m['choco']) for i in range(6) for j in range(3)]+[rbox(.075,.012,.114,.002,1).at(.075,.0085,0).mat(m['red']) if 0 else rbox(.004,.001,.001,.0002,1).at(0,.02,0).mat(m['choco'])])
def g_pack(i,w=.17,h=.235,d=.055): m=MATS; return join([rbox(w,h,d,.003,2).at(0,h/2,0).mat(m[f'pkc{i}']),plane(w*.985,h*.985).at(0,h/2,d/2+.0006).mat(pic(f'pk{i}',rough=4,f0=.03))])
def g_sack(lb,mt_='burlap'):
    m=MATS; q_=bump_(lathe([[(0,0),(.105,.004),(.140,.030),(.156,.10),(.158,.18),(.148,.27),(.115,.345),(.062,.392),(.046,.412),(.060,.440),(.088,.478),(.092,.490)],[(.092,.490),(.075,.478),(.03,.43)]],72),.011,16.,8); th_=np.arctan2(q_.P[:,0],q_.P[:,2]); y_=q_.P[:,1]; w_=np.clip((y_-.16)/.24,0,1); f_=1+(.02+.13*w_)*np.sin(th_*11+3*y_)*np.clip(y_/.05,0,1)+.05*np.sin(th_*3+1)*(1-w_); q_.P[:,0]*=f_*1.08; q_.P[:,2]*=f_*.86
    return join([SF.uvbox(q_,.25).mat(m[mt_])]+[tube([(.052*math.cos(q),.412+.005*math.sin(2*q)+dy,.052*math.sin(q)) for q in np.linspace(0,6.283,30)],.0055,7).mat(m['cream']) for dy in(-.006,.005)]+[surf(np.array([[(.178*math.sin(a),y,.148*math.cos(a)) for a in np.linspace(-.42,.42,10)] for y in(.24,.11)])).mat(pic(lb,rough=5,f0=.02))])
def g_bag(): # an open sack of grain
    m=MATS; q=bump_(lathe([[(0,0),(.105,.004),(.140,.030),(.155,.10),(.150,.20),(.135,.27),(.140,.30)],[(.140,.30),(.152,.285),(.158,.262)],[(.140,.30),(.128,.285)]],72),.008,18.,5); return join([SF.uvbox(q,.25).mat(m['burlap']),heap(.128,.055,700,3,k=.020).at(0,.262,0)])
# ------------------------------------------------ the farm side
def g_flat(): # the first warehouse: a long low wooden house by the track, a platform, a big sliding door. origin on the ground, faces +z
    m=MATS; w,h,d=1.30,.52,.62; g=[box_(w,h,d,'wood_a',.004,.55).at(0,.10+h/2,0),box_(w+.10,.10,d+.30,'wood_c',.004,.6).at(0,.05,.08)]
    g+=[rbox(.012,h,.012,.002,1).at(-w/2+.065*i,.10+h/2,d/2+.002).mat(m['wood_b']) for i in range(21) if abs(-w/2+.065*i)>.19]+[x.at(0,.10+h,0) for x in gable(w,.30,d,.07)]
    g+=[box_(.36,.42,.03,'wood_b',.004,.4).at(.02,.31,d/2+.018),rbox(.80,.022,.024,.003,1).at(.16,.545,d/2+.030).mat(m['iron'])]+[rbox(.34,.018,.012,.002,1).tf(T(.02,.31,d/2+.036)@RZ(a)).mat(m['wood_a']) for a in(.88,-.88)]+[rbox(.06,.012,.02,.003,1).at(.13,.30,d/2+.040).mat(m['iron'])]
    g+=[rbox(.60,.120,.018,.003,1).at(0,.675,d/2+.075).mat(m['wood_b']),plane(.58,.112).at(0,.675,d/2+.0848).mat(pic('sg_store',rough=5,f0=.02))]
    for x in(-.44,.46): g+=[rbox(.15,.17,.014,.003,1).at(x,.40,d/2+.006).mat(m['wood_c']),plane(.12,.14).at(x,.40,d/2+.0145).mat(m['warm_g']),rbox(.010,.14,.008,.001,1).at(x,.40,d/2+.017).mat(m['wood_c']),rbox(.12,.010,.008,.001,1).at(x,.40,d/2+.017).mat(m['wood_c'])]
    g+=[box_(.05,.10,.05,'wood_b').at(x,.0,.44) for x in(-.6,-.2,.2,.6)]+[rbox(.16,.02,.08,.003,1).at(.78,.03+.03*i,.12-.06*i).mat(m['wood_c']) for i in range(3)]
    g+=[cyl(.045,.12,.006,16).at(x,.10,z).mat(m['wood_b']) for x,z in((-.50,.40),(-.40,.43))]+[tube([(x+.046*math.cos(a),.10+y,z+.046*math.sin(a)) for a in np.linspace(0,6.283,18)],.0025,5).mat(m['iron']) for x,z in((-.50,.40),(-.40,.43)) for y in(.03,.09)]
    return join(g)
def g_elev(sg=None,big=False): # a tall wooden grain elevator: tower, cupola, drive-in shed
    m=MATS; g=[box_(.42,.95,.42,'barn',.004,.5).at(0,.475,0)]+[x.at(0,.95,0) for x in gable(.42,.17,.42,.03)]+[box_(.44,.30,.20,'barn',.004,.4).at(0,1.17,0)]+[x.at(0,1.32,0) for x in gable(.44,.09,.20,.03)]
    g+=[box_(.30,.26,.50,'wood_a',.004,.4).at(.36,.13,0)]+[x.at(.36,.26,0) for x in gable(.30,.10,.50,.03)]+[plane(.15,.18).at(.36,.10,.2525).mat(m['dark_g'])]+[rbox(.010,.95,.010,.002,1).at(-.21+.06*i,.475,.212).mat(m['wood_b']) for i in range(8)]
    g+=[plane(.07,.09).at(x,1.18,.1015).mat(m['warm_g']) for x in(-.10,.10)]+[tube([(.21,.86,.10),(.33,.70,.22),(.36,.52,.30)],.016,10).mat(m['steel_d'])]+([rbox(.36,.105,.012,.002,1).at(0,.80,.216).mat(m['wood_b']),plane(.35,.098).at(0,.80,.2228).mat(pic(sg,rough=5,f0=.02))] if sg else [])
    return join(g)
def g_silo(n=4): # a modern row of concrete silos with a head house and a belt gallery
    m=MATS; g=[]
    for i in range(n):
        for j in range(2): g+=[SF.uv(lathe([[(.135,0),(.135,.86)],[(.135,.86),(.125,.875),(0,.90)]],40),2,1.4).at(-.42+.28*i,0,-.14+.28*j).mat(m['silo'])]+[lathe([[(.1365,y),(.1365,y+.006)]],40).at(-.42+.28*i,0,-.14+.28*j).mat(m['steel_d']) for y in(.22,.44,.66)]
    g+=[box_(.26,1.22,.30,'silo',.005,.6).at(-.42+.28*n+.02,.61,0),box_(1.20,.10,.14,'roof_m',.004,.4).at(-.06,.96,0),box_(.28,.08,.32,'roof_m',.004,.3).at(-.42+.28*n+.02,1.25,0)]+[plane(.05,.07).at(-.42+.28*n-.05+.07*i,.30+.24*j,.1515).mat(m['warm_g']) for i in range(3) for j in range(4)]+[plane(.05,.035).at(-.55+.14*i,.965,.0715).mat(m['warm_g']) for i in range(8)]
    g+=[tube([(-.42+.28*n+.02,1.10,.15),(-.42+.28*n+.14,.70,.36),(-.42+.28*n+.16,.40,.42)],.022,12).mat(m['steel_d'])]
    return join(g)
def g_house(seed=0): r=random.Random(seed); m=MATS; w,h,d=r.uniform(.34,.46),r.uniform(.24,.30),r.uniform(.28,.34); c=('house_a','house_b','house_c')[seed%3]; return join([box_(w,h,d,c,.004,.4).at(0,h/2,0)]+[x.at(0,h,0) for x in gable(w,.15,d,.035,mw=c)]+[rbox(.075,.15,.012,.002,1).at(-.06,.075,d/2+.004).mat(m['wood_b'])]+[q for x in(-.14,.09) for q in(plane(.055,.075).at(x,.15,d/2+.0055).mat(m['warm_g']),rbox(.068,.088,.006,.001,1).at(x,.15,d/2+.0015).mat(m['cream']))]+[box_(.05,.12,.05,'brick_o',.003,.2).at(w*.28,h+.14,0)])
def g_track(L_=4.2,stop=True): # rails along x, a buffer at the right end
    m=MATS; r=random.Random(2); n=int(L_/.10); g=[SF.uvbox(rbox(L_,.022,.36,.010,1,.1),.35).at(0,.011,0).mat(m['ballast'])]+[SF.uvbox(rbox(.045,.022,.30,.003,1),.3).tf(T(-L_/2+.05+.10*i,.030,0)@RY(r.uniform(-.03,.03))).mat(m['wood_c']) for i in range(n)]+[rbox(L_,.020,.010,.002,1).at(0,.050,z).mat(m['steel']) for z in(-.085,.085)]+[rbox(L_,.004,.022,.001,1).at(0,.041,z).mat(m['iron']) for z in(-.085,.085)]
    if stop: x=L_/2-.05; g+=[box_(.05,.17,.045,'wood_b').at(x,.10,z) for z in(-.085,.085)]+[box_(.045,.055,.30,'wood_c').at(x-.03,.165,0),rbox(.012,.045,.28,.002,1).at(x-.058,.165,0).mat(m['red'])]+[tube([(x,.16,z),(x+.14,.03,z)],.012,7).mat(m['wood_b']) for z in(-.085,.085)]
    return join(g)
def g_wagon(open_=True): # a wooden goods wagon, along x
    m=MATS; g=[box_(.62,.045,.27,'wood_c').at(0,.115,0)]+([box_(.60,.17,.014,'barn',.002,.3).at(0,.22,z) for z in(-.125,.125)]+[box_(.014,.17,.25,'barn',.002,.3).at(x,.22,0) for x in(-.295,.295)]+[bed(.58,.24,900,6,k=.022,hump=.035).at(0,.29,0)] if open_ else [box_(.60,.30,.26,'barn',.004,.3).at(0,.285,0)]+[x.at(0,.435,0) for x in gable(.62,.05,.26,.01,mw='barn')])
    g+=[rbox(.012,.17,.018,.002,1).at(-.28+.14*i,.22,z).mat(m['iron']) for i in range(5) for z in(-.134,.134)]
    for x in(-.20,.20):
        g+=[tube([(x,.065,-.11),(x,.065,.11)],.008,8).mat(m['iron'])]+[cyl(.050,.016,.003,26).tf(T(x,.065,z-.008)@RX(math.pi/2)).mat(m['steel_d']) for z in(-.085,.085)]
    return join(g+[rbox(.05,.02,.03,.004,1).at(sx*.335,.115,0).mat(m['iron']) for sx in(-1,1)])
def g_engine(): # an old steam engine, faces +x
    m=MATS; wh=lambda x,r:[q for z in(-.088,.088) for q in([lathe([[(r-.012,-.008),(r,-.008)],[(r,-.008),(r,.008)],[(r,.008),(r-.012,.008)],[(r-.012,.008),(r-.012,-.008)]],30).tf(T(x,r+.058,z)@RX(math.pi/2)).mat(m['red']),cyl(.014,.022,.002,12).tf(T(x,r+.058,z-.011)@RX(math.pi/2)).mat(m['iron'])]+[rbox(.006,2*r-.02,.006,.001,1).tf(T(x,r+.058,z)@RZ(a)).mat(m['red']) for a in(0,.785,1.571,2.356)])]
    g=[cyl(.082,.52,.006,36).tf(T(-.10,.255,0)@RZ(-math.pi/2)).mat(m['green_e']),cyl(.086,.10,.006,36).tf(T(.40,.255,0)@RZ(-math.pi/2)).mat(m['iron']),cyl(.060,.008,.003,30).tf(T(.500,.255,0)@RZ(-math.pi/2)).mat(m['steel_d']),box_(.24,.26,.24,'wood_a',.006,.3).at(-.24,.30,0),rbox(.30,.018,.28,.005,1).at(-.24,.44,0).mat(m['iron']),rbox(.80,.035,.17,.005,1).at(.06,.155,0).mat(m['iron'])]
    g+=[lathe([[(.022,0),(.022,.12),(.050,.17),(.054,.20)],[(.054,.20),(.040,.20),(.02,.15)]],26).at(.40,.33,0).mat(m['iron']),lathe([[(.03,0),(.034,.05),(.022,.075),(0,.08)]],24).at(.18,.33,0).mat(m['brass_b']),lathe([[(.024,0),(.026,.03),(.016,.05),(0,.054)]],24).at(.02,.33,0).mat(m['brass_b']),cyl(.028,.035,.004,20).tf(T(.45,.38,0)@RZ(-math.pi/2)).mat(m['brass_b']),sphere(.022,16,10).at(.485,.38,0).mat(m['led_w'])]+[lathe([[(.0835,y),(.0835,y+.008)]],36).tf(T(-.10,.255,0)@RZ(-math.pi/2)).mat(m['brass_b']) for y in(.05,.20,.36)]
    g+=[plane(.10,.09).at(-.24,.35,sz*.1215).tf(np.eye(4) if sz>0 else RY(math.pi)@T(.48,0,0)).mat(m['warm_g']) for sz in(1,)]+wh(-.20,.075)+wh(-.02,.075)+wh(.16,.060)+wh(.36,.036)+wh(.46,.036)
    g+=[tube([(-.20,.12,z),(-.02,.12,z),(.16,.115,z)],.006,8).mat(m['steel']) for z in(-.10,.10)]+[extrude([(np.array([(0,0),(.085,0),(0,.085)]),[])],.008,(m['red'],m['red'])).at(.47,.062,z) for z in np.linspace(-.085,.077,7)]
    return join(g)
def g_pole(h=.95): m=MATS; return join([tube([(0,0,0),(0,h,0)],[.012,.009],10).mat(m['wood_c']),box_(.012,.016,.28,'wood_c').at(0,h-.07,0),box_(.012,.016,.20,'wood_c').at(0,h-.15,0)]+[cyl(.0055,.020,.002,10).at(0,h-.062,z).mat(m['glass_g']) for z in(-.12,-.05,.05,.12)]+[cyl(.0055,.020,.002,10).at(0,h-.142,z).mat(m['glass_g']) for z in(-.08,.08)])
def g_fence(L_=.9): m=MATS; n=int(L_/.15); return join([box_(.016,.13,.016,'wood_c').at(-L_/2+.15*i,.055,0) for i in range(n+1)]+[box_(L_,.014,.010,'wood_c').at(0,y,.012) for y in(.05,.095)])
def g_treep(h=1.,seed=0): return g_tree(h,seed)
def g_oak(h=.8,seed=0,n=420): # a full round tree for the land behind: short trunk, thick crown of real leaves
    r=np.random.RandomState(seed); m=MATS; g=[tube([(0,0,0),(.01*h,h*.22,0),(0,h*.45,.01*h)],[.045*h,.034*h,.020*h],8).mat(m['bark'])]; C=[(r.uniform(-.16,.16)*h,h*r.uniform(.48,.80),r.uniform(-.16,.16)*h) for _ in range(8)]
    g+=[tube([(0,h*.35,0),tuple((np.array(c)+[0,h*.38,0])/2*[1,1,1]),c],[.014*h,.010*h,.004*h],5).mat(m['bark']) for c in C]
    for i in range(n):
        d=r.randn(3); d/=np.linalg.norm(d); c=np.array(C[i%8]); p=c+d*h*.19*r.uniform(.55,1.)**.5; s=h*r.uniform(.045,.075); lf=surf(np.array([[(s*x*math.sin(math.pi*(y+.06)/1.12),s*1.5*y,.22*s*abs(x)) for x in(-1,0,1)] for y in(0,.5,1.)])); q=lf.tf(T(*p)@RY(math.atan2(d[0],d[2]))@RX(1.2-d[1]*1.1+r.uniform(-.5,.5))); q.C=(q.C*(.72+.38*max(0,d[1]+.35))).astype(F32); g.append(q.mat(m[('leaf_a','leaf_b','leaf_c')[i%3]]))
    return join(g)
def g_tuft(seed=0): r=np.random.RandomState(seed); return join([surf(np.array([[(x*.004*(1-k)+.05*math.sin(a)*k*k*q,.085*k*q,.05*math.cos(a)*k*k*q) for x in(-1,1)] for k in(0,.5,1.)])).mat(MATS['grass_b']) for a,q in zip(r.uniform(0,6.3,24),r.uniform(.4,1.2,24))])
# ------------------------------------------------ moving it
def g_truck(load=True,n=300): # a grain lorry, faces +x
    m=MATS; g=[box_(.50,.17,.17,'cream_t',.006,.3).at(-.10,.18,0),plane(.075,.060).at(.245,.180,.0832).mat(m['porth']),rbox(.10,.004,.004,.001,1).at(.245,.135,.083).mat(m['steel_d']),rbox(.02,.045,.012,.002,1).at(.315,.19,.095).mat(m['iron'])]+[rbox(.006,.17,.176,.001,1).at(-.33+.066*i,.18,0).mat(m['steel_d']) for i in range(8)]+([bed(.47,.145,n,7,k=.020,hump=.03).at(-.10,.265,0)] if load else [])
    g+=[rbox(.13,.17,.165,.022,3).at(.245,.145,0).mat(m['green_t']),rbox(.09,.05,.155,.012,2).at(.235,.252,0).mat(m['green_t']),plane(.13,.065).tf(T(.3115,.180,0)@RY(math.pi/2)).mat(m['porth']),rbox(.62,.024,.10,.004,1).at(0,.074,0).mat(m['iron']),SF.grille(.10,.045,5,m['steel_d']).tf(T(.312,.105,0)@RY(math.pi/2))]
    for x in(-.29,-.21,-.13,.22): g+=[q for z in(-.076,.076) for q in(cyl(.040,.030,.006,24).tf(T(x,.040,z-.015)@RX(math.pi/2)).mat(m['rubber']),cyl(.019,.033,.003,14).tf(T(x,.040,z-.0165)@RX(math.pi/2)).mat(m['steel']))]
    return join(g+[sphere(.009,8,6).at(.313,.075,z).mat(m['led_w']) for z in(-.055,.055)]+[tube([(.17,.16,-.09),(.17,.31,-.09)],.007,8).mat(m['steel'])])
def g_barge(load='grain',hull='barge_h',n=0): # an open river barge, along x, water line at y=0
    m=MATS; w,d,h=.98,.30,.11; g=[box_(w,.012,d,hull).at(0,-.04,0)]+[box_(w,h,.012,hull,.003,.4).at(0,.015,sz*(d/2-.006)) for sz in(-1,1)]+[box_(.05,h,d,hull,.010,.4).at(sx*(w/2-.02),.015,0) for sx in(-1,1)]+[rbox(w,.010,.030,.003,1).at(0,.073,sz*(d/2-.012)).mat(m['iron']) for sz in(-1,1)]+[rbox(.030,.010,d,.003,1).at(sx*(w/2-.02),.073,0).mat(m['iron']) for sx in(-1,1)]
    g+=[rbox(.010,.085,.018,.002,1).at(-.42+.12*i,.018,sz*(d/2+.002)).mat(m['steel_d']) for i in range(8) for sz in(-1,1)]+[cyl(.010,.026,.003,10).at(sx*.45,.078,sz*.12).mat(m['steel_d']) for sx in(-1,1) for sz in(-1,1)]
    if load: g+=[bed(w-.11,d-.045,n or (1700 if load=='grain' else 900),11,'grain_s' if load=='grain' else 'salt_s',.040 if n else .024 if load=='grain' else .020,'grain_b' if load=='grain' else 'salt_b',.045).at(0,.050,0)]
    else: g+=[box_(w-.09,.006,d-.024,'barge_i').at(0,.016,0)]+[box_(w-.10,.085,.004,'barge_i').at(0,.02,sz*(d/2-.014)) for sz in(-1,1)]
    return join(g)
def g_tow(): # the pushing boat, along x, bow to +x
    m=MATS; g=[box_(.62,.10,.28,'green_t',.03,.4).at(0,.02,0),box_(.64,.012,.30,'iron',.006).at(0,.074,0)]
    for i,(w,d,h) in enumerate(((.44,.22,.105),(.34,.19,.095),(.17,.15,.09))): y=(.08,.187,.284)[i]; x=(-.03,-.01,.06)[i]; g+=[box_(w,h,d,'cream_t',.006,.3).at(x,y+h/2,0),rbox(w+.03,.008,d+.03,.003,1).at(x,y+h,0).mat(m['iron'])]+[plane(.036,.038).at(x-w/2+.04+.062*k,y+h*.55,d/2+.0008).mat(m['warm_g' if i<2 else 'porth']) for k in range(int(w/.062))]
    g+=[plane(.13,.05).tf(T(.1458,.34,0)@RY(math.pi/2)).mat(m['porth'])]+[cyl(.024,.13,.004,20).at(-.17,.28,z).mat(m['iron']) for z in(-.05,.05)]+[tube([(.05,.38,0),(.05,.50,0)],.004,8).mat(m['steel']),sphere(.007,8,6).at(.05,.505,0).mat(m['led_r'])]+[box_(.03,.14,.05,'rubber',.006).at(.325,.05,z) for z in(-.08,.08)]
    g+=[tube([(x,.08,.146),(x,.115,.146)],.002,5).mat(m['steel']) for x in np.linspace(-.29,.29,12)]+[tube([(-.29,.115,.146),(.29,.115,.146)],.002,5).mat(m['steel'])]
    return join(g)
def g_ship(): # a bulk carrier, bow to +x, water line y=0. 1.9 long
    m=MATS; L_=1.9; u=np.linspace(-1,1,41); hw=lambda x:.142*(1-max(0,(x-.62)/.38)**2.2)*(1-.30*max(0,(-x-.86)/.14)**2); top=lambda x:.125+.028*max(0,(x-.72)/.28)**1.6+.0*x
    side=[]
    for s in(-1,1): side+=[surf(np.array([[(x*L_/2+(.05*q if x>.94 else 0),lerp(-.05,top(x),q),s*hw(x)*(.86+.14*q**.4)) for x in u] for q in np.linspace(0,1,7)]))]
    g=[SF.uvbox(q,.5).mat(m['hull_s']) for q in side]+[surf(np.array([[(x*L_/2,.012 if k else -.05,s*(hw(x)*(.905 if k else .86)+.0012)) for x in u] for k in(0,1)])).mat(m['hull_r']) for s in(-1,1)]+[surf(np.array([[(x*L_/2,top(x)-.012,s*hw(x)) for x in u] for s in(-1,1)])).mat(m['deck']),surf(np.array([[(-L_/2,y,z) for z in(-.10,.10)] for y in(-.05,.125)])).mat(m['hull_s'])]
    for i in range(7): x=-.46+.185*i; g+=[box_(.125,.024,.185,'hatch',.004,.3).at(x,.130,0),rbox(.004,.028,.19,.001,1).at(x,.131,0).mat(m['steel_d'])]
    for i,(w,d,h) in enumerate(((.17,.24,.11),(.15,.22,.10),(.12,.26,.06))): y=(.12,.23,.33)[i]; g+=[box_(w,h,d,'white_s',.005,.3).at(-.80,y+h/2,0)]+[plane(.024,.026).tf(T(-.80+w/2+.0008,y+h*.55,-.085+.034*k)@RY(math.pi/2)).mat(m['porth' if i==2 else 'warm_g']) for k in range(6)]
    g+=[box_(.07,.17,.10,'hero_d',.006,.3).at(-.885,.32,0),cyl(.022,.05,.003,16).at(-.885,.40,0).mat(m['iron']),tube([(-.78,.39,0),(-.78,.50,0)],.005,8).mat(m['steel']),tube([(-.78,.46,-.05),(-.78,.46,.05)],.003,6).mat(m['steel']),tube([(.86,.14,0),(.86,.26,0)],.005,8).mat(m['steel'])]+[box_(.05,.03,.03,'orange_s',.008).at(-.86,.26,z) for z in(-.135,.135)]
    return join(g)
def g_wing(): # one solid sail: three upright foils on a foot. 37.5 m on a 1.9 = 229 m ship -> .311
    m=MATS; f=lambda c,x0:SF.uvbox(extrude([(np.array([(x0+c*t,s*c*.30*(1.48*math.sqrt(t)-.63*t-1.76*t*t+1.42*t**3-.51*t**4)*.9) for s,T_ in((1,np.linspace(0,1,14)),(-1,np.linspace(1,0,14))) for t in T_]),[])],.285,(0,0)).tf(RX(-math.pi/2)),.4)
    g=[f(.082,-.036).at(0,.026,0).mat(m['white_s']),f(.040,-.088).tf(T(0,.026,0)@RY(.18)).mat(m['white_s']),f(.040,.052).tf(T(0,.026,0)@RY(-.18)).mat(m['white_s'])]+[rbox(.19,.008,.030,.003,1).at(0,y,0).mat(m['steel_d']) for y in(.024,.168,.312)]
    return join(g+[cyl(.030,.024,.004,22).at(0,0,0).mat(m['steel_d']),rbox(.080,.030,.0305,.003,1).at(.005,.285,0).mat(m['hero_f'])])
# ------------------------------------------------ salt
def g_mine(): # a block cut out of the earth: lake, rock layers, a lit salt tunnel, a shaft. w 1.7, top of the water at y=0
    m=MATS; r=random.Random(8); w,d=1.70,.62; g=[]; lay=(('soil_c',.05,.0),('rock_a',.13,.0),('rock_b',.12,.0),('rock_c',.14,.0),('rock_a',.12,.0)); y=-.10
    g+=[box_(w,.10,d,'lake',.004,.6).at(0,-.05,0)]
    for i,(n,h,_) in enumerate(lay): g+=[box_(w,h,d,n,.004,.45).at(0,y-h/2,0)]; y-=h
    ys=y; H=.23   # salt band with rooms and pillars, open to the front
    g+=[box_(w,.05,d,'salt_w',.004,.4).at(0,ys-.025,0),box_(w,.045,d,'salt_w',.004,.4).at(0,ys-H+.0225,0),box_(w,H,.05,'salt_w',.004,.4).at(0,ys-H/2,-d/2+.025)]+[box_(.045,H,d,'salt_w',.004,.4).at(sx*(w/2-.0225),ys-H/2,0) for sx in(-1,1)]
    g+=[bump_(box_(.13,H-.08,.14,'salt_w',.012,.3),.010,30,i+j).at(-.60+.40*i+.0*j,ys-H/2,.14-.26*j) for i in range(4) for j in range(2)]
    g+=[sphere(.010,10,8).at(-.80+.20*i,ys-.062,z).mat(m['led_w']) for i in range(9) for z in(.02,-.16)]+[tube([(-.82,ys-.056,z),(.82,ys-.056,z)],.0025,5).mat(m['iron']) for z in(.02,-.16)]
    g+=[box_(w,.10,d,'rock_c',.004,.45).at(0,ys-H-.05,0)]+[rock(r.uniform(.012,.03),i%17,'rock_d').at(r.uniform(-w*.48,w*.48),r.uniform(ys+.03,-.13),d/2-.002) for i in range(26)]
    g+=[box_(.085,-ys+.03,.05,'dark_g',.003).at(.68,(ys)/2,d/2-.020),rbox(.012,-ys+.05,.014,.002,1).at(.632,ys/2,d/2+.004).mat(m['steel_d']),rbox(.012,-ys+.05,.014,.002,1).at(.728,ys/2,d/2+.004).mat(m['steel_d']),rbox(.066,.075,.030,.003,1).at(.68,ys*.42,d/2+.004).mat(m['hero_f'])]+[tube([(.68,0,d/2+.005),(.68,ys*.42+.03,d/2+.005)],.002,5).mat(m['steel'])]
    g+=[box_(.16,.03,.20,'conc').at(.68,.015,d/2-.10),box_(.10,.17,.10,'barn',.003,.3).at(.68,.11,d/2-.09)]+[x.at(.68,.195,d/2-.09) for x in gable(.10,.05,.10,.012)]
    return join(g)
MINE_Y=-.66   # top of the salt band of g_mine
def g_dumper(): # a low mine truck, faces +x
    m=MATS; return join([box_(.30,.12,.17,'yellow_m',.008,.3).at(-.07,.15,0),bed(.27,.14,260,5,'salt_s',.022,'salt_b',.035).at(-.07,.205,0),rbox(.12,.14,.15,.014,2).at(.16,.135,0).mat(m['yellow_m']),plane(.11,.055).tf(T(.2205,.165,0)@RY(math.pi/2)).mat(m['porth']),rbox(.42,.03,.11,.004,1).at(.02,.075,0).mat(m['iron'])]+[q for x in(-.15,.15) for z in(-.075,.075) for q in(cyl(.055,.045,.008,26).tf(T(x,.055,z-.0225)@RX(math.pi/2)).mat(m['rubber']),cyl(.026,.048,.004,16).tf(T(x,.055,z-.024)@RX(math.pi/2)).mat(m['steel']))]+[sphere(.013,10,8).at(.222,.10,z).mat(m['led_w']) for z in(-.05,.05)])
def g_salt(): return heap(.16,.10,1500,9,'salt_s',.020,'salt_b')
# ------------------------------------------------ news and paper
def g_key(): # a telegraph key on its board, a paper tape beside it
    m=MATS; g=[box_(.26,.024,.16,'oak',.006,.4).at(0,.012,0),rbox(.17,.012,.016,.003,2).tf(T(.01,.066,0)@RZ(.05)).mat(m['brass_b']),cyl(.020,.012,.004,26).at(-.080,.066,0).mat(m['rubber']),cyl(.008,.05,.002,16).at(-.052,.024,0).mat(m['brass_b'])]+[cyl(.010,.045,.002,16).at(.03,.024,z).mat(m['brass_b']) for z in(-.022,.022)]+[tube([(.03,.066,-.030),(.03,.066,.030)],.004,10).mat(m['steel']),cyl(.006,.05,.002,12).at(.088,.024,0).mat(m['brass_b'])]+[cyl(.012,.012,.003,18).at(.105,.024,z).mat(m['brass_b']) for z in(-.045,.045)]
    g+=[SF.cable([(.105,.034,z),(.16,.05,z*1.2),(.22,.012,z*1.6),(.34,.006,z*2)],.0035).mat(m['cloth_c']) for z in(-.045,.045)]; return join(g)
def g_reel(): m=MATS; return join([lathe([[(.012,0),(.056,0)],[(.056,0),(.056,.022)],[(.056,.022),(.012,.022)]],40).mat(m['paper']),cyl(.014,.05,.002,16).mat(m['brass_b']),cyl(.062,.004,.001,36).at(0,-.004,0).mat(m['oak'])])
def g_computer(): # a computer of the fifties: three steel cabinets, tape reels, small lamps
    m=MATS; r=random.Random(4); g=[]
    for i in range(3):
        x=-.40+.40*i; g+=[box_(.37,.78,.26,'cab',.010,.5).at(x,.41,0),rbox(.36,.03,.25,.003,1).at(x,.015,0).mat(m['iron']),rbox(.33,.70,.006,.004,1).at(x,.42,.131).mat(m['cab_l'])]
        if i<2: g+=[q for y in(.62,.38) for q in(cyl(.088,.010,.003,40).tf(T(x,y,.134)@RX(math.pi/2)).mat(m['steel_d']),lathe([[(.075,0),(.080,.004),(.075,.008)]],36).tf(T(x,y,.144)@RX(math.pi/2)).mat(m['steel']),cyl(.070,.006,.001,36).tf(T(x,y,.144)@RX(math.pi/2)).mat(m['tape']),cyl(.020,.012,.002,18).tf(T(x,y,.146)@RX(math.pi/2)).mat(m['cream']))]
        else: g+=[rbox(.28,.20,.010,.004,1).at(x,.62,.136).mat(m['iron'])]+[sphere(.0062,8,6).at(x-.115+.0255*a,.555+.026*b,.143).mat(m[r.choice(['led_h','led_w','cab_l','led_h','cab_l'])]) for a in range(10) for b in range(6)]+[rbox(.016,.030,.012,.003,1).at(x-.12+.034*a,.42,.140).mat(m[r.choice(['cream','red','cream'])]) for a in range(8)]+[rbox(.28,.012,.09,.003,1).at(x,.30,.17).mat(m['cab'])]+[rbox(.020,.008,.014,.002,1).at(x-.115+.0255*a,.311,.15+.020*b).mat(m['cream']) for a in range(10) for b in range(3)]
    return join(g)
def g_door(leaf=True): # one heavy wooden door leaf, hinge at x=0, width .92 to +x, height 2.05, front +z
    m=MATS; w,h=.92,2.05; g=[box_(w,h,.05,'door_w',.006,.7).at(w/2,h/2,0)]
    for y,hh in((.36,.50),(1.02,.56),(1.66,.50)):
        for x in(.25,.67): g+=[rbox(.33,hh,.012,.005,2).at(x,y,.026).mat(m['door_d']),SF.uvbox(rbox(.27,hh-.06,.018,.010,3),.4).at(x,y,.030).mat(m['door_w'])]
    return join(g+[lathe([[(.0,0),(.030,0)],[(.030,0),(.030,.008),(.012,.014),(.012,.035),(.030,.046),(.034,.062),(.026,.078),(0,.082)]],32).tf(T(w-.07,1.0,.025)@RX(math.pi/2)).mat(m['brass_b']),rbox(.045,.16,.006,.002,1).at(w-.07,.98,.028).mat(m['brass_b'])]+[cyl(.012,.10,.002,12).at(0,y,.03).mat(m['brass_b']) for y in(.25,1.0,1.75)])
def g_factoryc(): # the corn mill: a white hall, tanks, a pipe bridge, palms outside
    m=MATS; g=[box_(.62,.24,.32,'cream_t',.005,.5).at(-.06,.12,0),rbox(.64,.014,.34,.004,1).at(-.06,.246,0).mat(m['roof_m']),rbox(.40,.075,.010,.002,1).at(-.06,.175,.1645).mat(m['iron']),plane(.385,.068).at(-.06,.175,.1700).mat(pic('sg_arasco',rough=5,f0=.02))]+[plane(.055,.065).at(-.30+.075*i,.075,.1612).mat(m['warm_g']) for i in range(7)]
    g+=[q for i in range(3) for q in(lathe([[(.062,0),(.062,.40)],[(.062,.40),(.055,.42),(0,.435)]],32).at(.36+.0*i,.0,-.13+.14*i).mat(m['steel_t']),lathe([[(.0632,.13),(.0632,.136)],[(.0632,.27),(.0632,.276)]],32).at(.36,0,-.13+.14*i).mat(m['steel_d']))]+[tube([(.36,.44,-.13),(.36,.50,-.13),(.12,.50,-.05),(.12,.25,-.05)],.012,10).mat(m['steel']),tube([(.36,.44,.01),(.36,.47,.01),(.20,.47,.05),(.20,.25,.05)],.009,10).mat(m['steel'])]
    return join(g)
def g_plot(sz=.40,soil='soil_a'): return join([box_(sz,.06,sz,soil,.006,.25).at(0,-.034,0),box_(sz+.004,.012,sz+.004,'turf',.004,.3).at(0,-.004,0)])
# ------------------------------------------------ sets
def hills(z,h,w,seed,m): return ridge(z,h,w,seed,m)
def day(L_=()): return [area((-4.2,5.2,3.6),(0,.2,0),1.6,1.6,'#FFE3B4',64),area((3.8,4.6,4.4),(0,.3,0),2.6,2.2,'#BFD7EE',14)]+list(L_)
DAY=dict(bg=(rgb('#7FAED3',.95),rgb('#F2DDB4',.95)),fog=rgb('#D9CFAE',.80),fogk=.014,fogz=6.,maxr=5)
def field(): # the plain at the end of the line: soil road, grass, far trees. The village stands on it as models
    m=MATS; f=lambda x,z:.018*math.sin(x*1.1+z*.6)+.012*math.sin(x*2.7-z*1.9)-(.018 if abs(z)<1.6 and abs(x)<3 else 0)*0+.10*max(0,-z-3.0)**1.2*.5
    g=[terrain(22,13,-9.5,lambda x,z:f(x,z)*min(1,max(0,(abs(z+.2)-1.0)/.8)) if abs(z+.2)<1.8 else f(x,z),.10,'turf_f',1.4),hills(-10.5,.75,40,3,'hill_a'),hills(-13,1.35,50,8,'hill_b')]; r=random.Random(6)
    for i in range(26): x=r.uniform(-9,9); z=r.uniform(-8.6,-4.6); g+=[g_oak(r.uniform(.55,.95),i%7,260).at(x,f(x,z)-.02,z)]
    TU=[g_tuft(i) for i in range(9)]
    for i in range(620): x,z=r.gauss(0,2.6),r.uniform(-3.6,2.6); abs(z)>.24 and not(-1.3<x<.2 and -1.2<z<-.2) and g.append(TU[i%9].tf(T(x,f(x,z)*(0 if abs(z+.2)<1. else 1)-.004,z)@RY(r.uniform(0,6))@S(r.uniform(.35,.85))))
    return world('field',{'ground':join(g)},day(),('#9CC0DE','#F0DDB8','#7A6A45',.95),box=((-3.5,.05,-3.5),(3.5,2.2,2.6)),res=(10,5,8),envpos=(0,.9,1.))
def water_(w,d,z0,m='water',s=.9,seed=1,k=1.): r=np.random.RandomState(seed); a=r.uniform(-1,1,(7,2)); f=lambda x,z:k*sum(.0055/(1+i*.45)*math.sin((a[i,0]*x*6+a[i,1]*z*9)*(1+i*.55)+i) for i in range(7)); return terrain(w,d,z0,f,.055,m,s)
def river(): # a wide brown-green river between low banks, morning
    m=MATS; bank=lambda x,z:-.16+.24*ss(clamp((-z-1.55)/.5))+.05*math.sin(x*.9)*clamp((-z-1.8)/1.)+.05*math.sin(x*2.1+z)*clamp((-z-2.)/1.)
    g=[water_(18,6.4,-2.2,'water_r',.9,3,.45),terrain(20,6.,-7.6,bank,.11,'turf_f',1.3),hills(-8.6,.8,34,5,'hill_a'),hills(-11,1.5,44,9,'hill_b')]; r=random.Random(9)
    for i in range(46): x=r.uniform(-8,8); z=r.uniform(-7.,-2.3); g+=[g_oak(r.uniform(.45,.85),i%7,240).at(x,bank(x,z)-.02,z)]
    for i in range(60): x=r.uniform(-6,6); z=r.uniform(-2.35,-1.85); g+=[g_tuft(i%9).tf(T(x,bank(x,z)-.005,z)@S(1.1))]
    return world('river',{'w':g[0],'land':join(g[1:])},day(),('#9CC0DE','#EAD9BC','#51604A',.95),box=((-3.5,.03,-1.5),(3.5,2.,2.6)),res=(10,5,7),envpos=(0,.8,1.))
def sea(): # open sea, a low sun
    return world('sea',{'w':water_(26,20,-15,'water_s',1.1,5,.95),'far':hills(-16.5,.30,60,4,'hill_c')},day(),('#8DB5D8','#F0DCC0','#1D3E4C',.95),box=((-3.5,.03,-3.5),(3.5,2.2,2.6)),res=(10,5,8),envpos=(0,.8,1.))
def tunnel(): # inside the salt: white-grey walls, square pillars, lamps on a wire, a hauling road
    m=MATS; r=random.Random(3); g=[bump_(SF.uvbox(floor_(5.0,13,.12),.9),.018,9,2).at(0,0,-4.2).mat(m['salt_f']),bump_(SF.uvbox(floor_(5.0,13,.12),.9),.020,8,4).tf(T(0,1.42,-4.2)@RX(math.pi)).mat(m['salt_w'])]
    for i in range(5):
        for sx in(-1,1): g+=[bump_(SF.uvbox(rbox(1.15,1.5,1.35,.05,3,.10),.7),.035,7,i*2+sx+3).at(sx*1.62,.70,.9-2.2*i).mat(m['salt_w'])]
    g+=[bump_(SF.uvbox(plane(5.4,1.6,.12),.8),.03,8,6).at(0,.7,-10.2).mat(m['salt_w'])]+[q for i in range(9) for q in(sphere(.030,14,10).at(-.55,1.27,1.5-1.2*i).mat(m['led_w']),cyl(.040,.018,.004,18).at(-.55,1.30,1.5-1.2*i).mat(m['iron']))]+[SF.cable([(-.55,1.33,1.5-1.2*i),(-.55,1.29,.9-1.2*i),(-.55,1.33,.3-1.2*i)],.006).mat(m['rubber']) for i in range(8)]
    g+=[rock(r.uniform(.02,.07),i%17,'salt_r').at(sx*r.uniform(.80,1.04),.02,1.6-r.uniform(0,9)) for i in range(60) for sx in(r.choice((-1,1)),)]
    L=[area((-.55,1.22,1.5-1.2*i),(-.2,0,1.3-1.2*i),.16,.16,'#FFE2B4',62) for i in range(9)]+[area((1.2,1.2,3.4),(0,.5,0),.8,.6,'#DCE8F2',30)]
    return world('tunnel',{'rock':join(g)},L,('#2A3036','#3A3E40','#2A2620',.55),box=((-.9,.05,-6),(.9,1.3,2.2)),res=(5,4,12),envpos=(0,.7,.6))
def hall(): # a quiet hall with one heavy door. warm light waits behind it
    interior_mats(); m=MATS; w=6.; h=3.0; X=.46; H=2.05; g=[SF.uv(plane((w/2-X),h,.12),1.9,1.9).at(sx*(X+(w/2-X)/2),h/2,0).mat(m['wall_d']) for sx in(-1,1)]+[SF.uv(plane(2*X,h-H,.1),.6,.6).at(0,H+(h-H)/2,0).mat(m['wall_d']),SF.uv(floor_(w,4.4,.14),3.6,2.6).at(0,0,1.7).mat(m['floor_i'])]
    g+=[SF.uvbox(rbox(.09,H+.09,.10,.008,2,.2),.6).at(sx*(X+.045),(H+.09)/2,.03).mat(m['door_d']) for sx in(-1,1)]+[SF.uvbox(rbox(2*X+.26,.11,.12,.008,2),.6).at(0,H+.10,.035).mat(m['door_d']),SF.uvbox(rbox(2*X,.02,.24,.003,1),.4).at(0,.006,-.02).mat(m['oak_d'])]
    g+=[rbox(w,.10,.02,.004,1).at(sx*(w/2+X+.09),.05,.010).mat(m['door_d']) for sx in(-1,1)]+[rbox(w,.03,.03,.005,1).at(sx*(w/2+X+.09),.98,.014).mat(m['door_d']) for sx in(-1,1)]+[rbox(.62,.66,.012,.004,1).at(sx*(1.05+.74*i),.53,.007).mat(m['wall_e']) for sx in(-1,1) for i in range(3)]
    g+=[q for sx in(-1,1) for q in(cyl(.030,.016,.003,20).tf(T(sx*.92,1.62,0)@RX(math.pi/2)).mat(m['brass_b']),tube([(sx*.92,1.62,.01),(sx*.92,1.60,.10),(sx*.92,1.68,.12)],.008,10).mat(m['brass_b']),lathe([[(.030,0),(.058,.13)],[(.058,.13),(.056,.13),(.028,.002)]],28).at(sx*.92,1.68,.12).mat(m['opal']))]+[plant(1.05,16,5).at(1.62,0,.42)]
    g+=[SF.uv(floor_(1.6,2.6,.1),1,1.6).at(0,.004,1.55).mat(m['rug'])]
    back=[plane(1.6,2.6).at(0,1.2,-.62).mat(m['glow_b']),SF.uv(floor_(1.6,.62),.6,.3).at(0,.0,-.31).mat(m['floor_i'])]+[plane(.62,2.6).tf(T(sx*.80,1.2,-.31)@RY(-sx*math.pi/2)).mat(m['wall_d']) for sx in(-1,1)]
    L=[area((sx*.92,1.86,.16),(sx*.7,.6,.7),.12,.12,'#FFDCA8',22) for sx in(-1,1)]+[area((-1.8,2.8,3.4),(0,.8,0),1.4,1.0,'#F6E6CC',26),area((2.4,2.6,3.),(.3,1.,0),1.4,1.2,'#BCD2E4',11)]
    return world('hall',{'room':join(g),'back':join(back)},L,('#1E282E','#2C373E','#1A1612',.36),box=((-2,.05,.12),(2,2.4,2.6)),res=(8,5,6),envpos=(0,1.2,1.4))
def shelf(): # a clean grocer's shelf: three oak boards, warm light under each, packs with names of their own
    interior_mats(); m=MATS; r=random.Random(5); g=[SF.uv(plane(5,3,.12),3,1.8).at(0,1.2,-.30).mat(m['wall_i'])]+[SF.uvbox(rbox(3.4,.030,.34,.006,2,.12),.6).at(0,y,-.10).mat(m['oak']) for y in(.32,.74,1.16,1.58)]+[rbox(3.3,.006,.012,.002,1).at(0,y-.018,.04).mat(m['led_w']) for y in(.74,1.16,1.58)]+[SF.uvbox(rbox(.035,1.5,.34,.006,2),.6).at(x,.95,-.10).mat(m['oak_d']) for x in(-1.70,0,1.70)]
    L=[area((0,y-.03,.04),(0,y-.30,-.02),3.2,.03,'#FFE0B0',10) for y in(.74,1.16,1.58)]+[area((-1.4,2.6,2.6),(0,.9,0),1.4,1.0,'#FFF0DA',26),area((2.,2.2,2.6),(.2,.9,0),1.2,1.2,'#CFE0F2',10)]
    return world('shelf',{'room':join(g)},L,('#26323C','#37424A','#1E1914',.42),box=((-1.6,.34,-.02),(1.6,1.7,1.4)),res=(9,6,5),envpos=(0,1.,1.1))
BUILD.update(field=field,river=river,sea=sea,tunnel=tunnel,hall=hall,shelf=shelf)
def build_places():
    interior_mats(); city_mats(); m=MATS; k=SF.skin; mt=mat
    for a in (('wood_a','planks','#A67C4E',3,.55),('wood_b','planks','#6E4C2E',5,.5),('wood_c','planks','#8A7454',7,.5),('barn','planks','#A4583C',4,.6),('roof_w','planks','#6B625A',8,.5),('house_a','planks','#D9CDB2',2,.5),('house_b','planks','#B8A070',6,.5),('house_c','planks','#8FA08E',9,.5),('brick_o','tiles','#8E5540',3,1.),('silo','concrete','#CFC4AE',4,1.),('ballast','felt','#9C8E78',5,1.),('burlap','felt','#B08D5C',11,2.),('grain_l','felt','#D9A24A',5,.8),('grain_g','felt','#C08636',6,.8),('turf_f','felt','#74883C',4,.8),('barge_h','panels','#7B4A38',4,.7),('barge_i','panels','#5E564C',6,.7),('hull_s','panels','#2F5E46',4,.6),('hull_r','panels','#9A4A34',5,.6),('deck','panels','#A5604A',7,.6),('hatch','panels','#D9CFB8',3,.5),('white_s','panels','#EFEBDF',2,.5),('salt_w','plaster','#EDEAE0',4,1.),('salt_f','plaster','#CFCABD',7,1.),('rock_a','concrete','#8A7156',2,1.),('rock_b','concrete','#6E6656',4,1.),('rock_c','concrete','#9A8566',6,1.),('soil_c','felt','#5C4630',3,1.),('door_w','planks','#7A4B2C',4,.9),('door_d','planks','#5A351F',6,.8),('wall_d','plaster','#41584E',5,1.),('wall_e','plaster','#4A6358',7,1.),('cab','brushed','#8FA39F',3,1.),('roof_m','brushed','#5A6B6C',5,1.),('rug','quilt','#8E4B38',4,.9),('soil_a','felt','#6A4E35',6,1.),('turf','felt','#6F8443',4,1.)): k(a[0],a[1],a[2],seed=a[3],scale=a[4],rough=5 if a[0] not in('cab','hull_s','white_s','roof_m') else 3,f0=.03,two=1 if a[0] in('hull_s','hull_r','deck','white_s') else 0)
    for a in (('grain_s','#EBBE6C',4),('grain_b','#CB9748',5),('straw','#D8B467',5),('wheat_a','#DDAE55',5),('wheat_b','#C99B45',5),('wheat_s','#C9A95C',5),('corn','#F0BC3C',3),('husk','#9FB05C',4),('soy','#E0C88E',3),('shell','#E3C3A0',4),('white_e','#FBF6EA',3),('yolk','#F2A829',2),('china','#F2EDE0',2),('pulp','#B9A88C',5),('oil_l','#E2B23A',1),('salt_l','#F3F1EA',4),('coco_l','#6B4028',4),('cap_w','#F1ECDF',3),('choco','#5B3521',3),('cream_t','#ECE4D0',3),('green_t','#3F6B50',3),('green_e','#2F5240',2),('salt_s','#F4F2EC',3),('salt_b','#D8D4C8',5),('rock_d','#7C6A52',5),('salt_r','#E4E0D4',4),('yellow_m','#D9A03A',3),('glass_g','#7FB09A',1),('cloth_c','#8E3B34',5),('cab_l','#C7CFC6',4),('tape','#4A3527',3),('hero_d','#E0A63A',3),('orange_s','#D9713A',3),('steel_t','#C3CCCB',2),('grass_b','#8FA050',5),('bread','#D29A55',5),('cheese','#F0B33C',3)): mt(a[0],a[1],rough=a[2],f0=.03 if a[2]>2 else .06,two=1)
    mt('warm_g','#3A2A14',em='#FFD08A',emk=.75,lit=.5,rough=5,f0=.02); mt('dark_g','#14120F',rough=5,f0=.02); mt('lake','#2F6E86',rough=1,f0=.08); mt('water_r','#4A5A44',rough=1,f0=.10); mt('water_s','#1F5468',rough=1,f0=.10); mt('glow_b','#FFFFFF',em='#FFD48C',emk=1.5,lit=.2,rough=5); mt('hill_a','#7F8F6A',lit=0,spec=0,f0=0); mt('hill_b','#9FAFA4',lit=0,spec=0,f0=0); mt('hill_c','#A9BCC2',lit=0,spec=0,f0=0)
    for i,(c) in enumerate(('#C9562F','#E0A83A','#4E7A5B','#EADFC4','#5A3826','#7E9A3E','#3E7690','#B8794A','#D98F6A','#F0C24B')): mt(f'pkc{i}',c,rough=4,f0=.03)
    mk=dict(kernel=g_kernel,ear=g_ear,corn=g_corn,soy=g_soy,egg=g_egg,fried=g_friedegg,breakfast=g_breakfast,plate=g_plate,carton=g_carton,choco=g_choco,bag=g_bag,flat=g_flat,elev=g_elev,silo=g_silo,track=g_track,wagon=g_wagon,wagonc=lambda:g_wagon(False),engine=g_engine,pole=g_pole,fence=g_fence,truck=g_truck,truckl=lambda:g_truck(True,46),barge=g_barge,bargel=lambda:g_barge(n=330),barge_e=lambda:g_barge(None),barge_s=lambda:g_barge('salt'),tow=g_tow,ship=g_ship,wing=g_wing,mine=g_mine,dumper=g_dumper,salt=g_salt,tkey=g_key,reel=g_reel,computer=g_computer,door=g_door,mill=g_factoryc,plotg=g_plot)
    for n,f in mk.items(): m8(n,f())
    m8('ear2',g_ear(.62,3)); m8('oil',g_bottle('lb_oil','oil_l')); m8('saltj',g_jar('lb_salt','salt_l')); m8('coco',g_jar('lb_coco','coco_l')); m8('feed',g_sack('lb_feed')); m8('fert',g_sack('lb_fert','linen')); m8('starch',g_jar('lb_starch','salt_l')); m8('syrup',g_bottle('lb_syrup','oil_l')); [m8(f'pack{i}',g_pack(i)) for i in range(10)]; [m8(f'house{i}m',g_house(i)) for i in range(5)]; [m8(f'wheat{i}',g_wheat(seed=i,m='wheat_a' if i%2 else 'wheat_b')) for i in range(4)]; [m8(f'tree{i}m',g_oak(.80,i+3)) for i in range(3)]
    m8('heap',heap(.22,.12,2400,2)); m8('heap_s',heap(.10,.055,700,4)); m8('elev_c',g_elev('sg_cargill')); m8('board_n',join([box_(.026,.36,.026,'wood_c').at(sx*.16,.17,0) for sx in(-1,1)]+[box_(.44,.115,.018,'wood_b').at(0,.30,.012),plane(.425,.105).at(0,.30,.0218).mat(pic('sg_conover',rough=5,f0=.02))]))
    for n,w,h in (('p_will',.21,.28),('p_debt',.21,.28),('p_order',.21,.28),('p_share',.24,.156),('p_share2',.24,.156),('p_news',.24,.32),('p_msg',.24,.126),('p_sales',.21,.28),('p_profit',.21,.28),('p_pledge',.21,.28),('p_advice',.21,.28),('p_gift',.21,.28)): rich(n,lying(n,w,h),ao=False)
    for c in 'ABCD': rich('cube'+c,join([rbox(.20,.20,.20,.014,3).at(0,.10,0).mat(m['oak' if c!='C' else 'hero_d']),plane(.17,.17).at(0,.10,.1006).mat(pic('lt_'+c,rough=5,f0=.02))]))
    rich('block',join([rbox(.09,.09,.09,.006,2).at(0,.045,0).mat(m['linen'])]))
    mat('coin_g','#C49A4A',rough=2,f0=.35,metal=.35); mat('coin_e','#8F6B2C',rough=3,f0=.2); model('coin',join([lathe([[(0,.002),(.044,.002)],[(.044,.002),(.046,0),(.053,0),(.055,.002),(.055,.012),(.053,.014),(.046,.014)],[(.046,.014),(.044,.0115),(0,.0115)]],40).mat(0)]+[rbox(.0012,.0085,.0016,.0003,1).tf(RY(i*math.pi/20)@T(0,.007,.0548)).mat(1) for i in range(40)]+[rbox(.012,.0008,.040,.0003,1).at(0,.0117,0).mat(1),rbox(.030,.0008,.010,.0003,1).at(0,.0117,-.012).mat(1)]),M('coin_g','coin_e'),ao=False)
def g_road(snow=False): # a stretch of winter road
    m=MATS; r=random.Random(3); g=[box_(1.5,.05,.80,'soil_c',.006,.5).at(0,-.026,0),box_(1.5,.012,.44,'asph',.002,.6).at(0,.004,0)]+[rbox(.10,.002,.012,.0005,1).at(-.66+.19*i,.0112,0).mat(m['cream']) for i in range(8)]+[bump_(rbox(1.5,.05,.17,.02,3,.05),.012,22,i).at(0,.014,sz*.312).mat(m['snow']) for i,sz in enumerate((-1,1))]
    return join(g+[g_oak(.42,2,200).at(x,.02,-.33) for x in(-.55,.52)]) if not snow else bump_(rbox(1.5,.016,.45,.006,3,.05),.006,26,4).at(0,.014,0).mat(m['snow'])
def g_block10(): m=MATS; return join([box_(.17,.33,.15,'silo',.004,.3).at(0,.165,0),rbox(.18,.010,.16,.002,1).at(0,.334,0).mat(m['roof_m'])]+[plane(.030,.020).at(-.055+.0367*i,.018+.0325*j,.0756).mat(m['warm_g' if (i*3+j*5)%4 else 'porth']) for i in range(4) for j in range(10)]+[rbox(.172,.003,.152,.001,1).at(0,.0325*j,0).mat(m['steel_d']) for j in range(1,10)])
def g_drum(): m=MATS; return join([lathe([[(0,0),(.060,0)],[(.060,0),(.062,.004),(.062,.150),(.060,.154)],[(.060,.154),(.056,.150),(0,.150)]],40).mat(m['navy_d'])]+[lathe([[(.0635,y-.004),(.0655,y),(.0635,y+.004)]],40).mat(m['navy_d']) for y in(.052,.102)]+[cyl(.009,.008,.002,14).at(.035,.150,0).mat(m['steel'])])
def g_tag(): m=MATS; return join([extrude([(np.array([(-.055,0),(.055,0),(.055,.12),(.0,.165),(-.055,.12)]),[])],.006,(m['paper'],m['paper'])),lathe([[(.007,0),(.011,.001),(.011,.0075),(.007,.0085)]],18).tf(T(0,.135,-.0012)@RX(math.pi/2)).mat(m['brass_b'])])
def more():
    mat('snow','#F4F7FA',rough=5,f0=.02,two=1); mat('navy_d','#2B5470',rough=3,f0=.05,two=1); m8('road',g_road()); m8('snowm',g_road(True)); m8('block10',g_block10()); m8('drum',g_drum())
