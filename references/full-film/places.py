"""Objects and places of «الدبوس». No people anywhere: things tell it."""
from data import *
def panel(w,h,pic_,z=0.): return plane(w,h).mat(pic_).at(0,0,z)
def sign(n): return mat('lit_'+n,'#ffffff',n,lit=0,spec=0,f0=0,rough=5)   # a lit box: always bright
def g_shop(sg='sg_sub',on=True,aw=('hero_f','cream'),w=1.,seed=0): # one narrow shop in a street wall. origin: middle of the pavement edge, faces +z
    m=MATS; r=random.Random(seed); g=[SF.uvbox(rbox(w,1.42,.30,.006,1,.12),.55).at(0,.71,-.16).mat(m['bricks' if seed%2==0 else 'stone_w'])]
    gl=m['warm_in'] if on else m['dark_in']; fr=m['iron']; g+=[plane(w*.86,.62,.10).at(0,.42,.0).mat(gl)]
    # inside: counter, shelves with bread and jars, lamps, menu
    if on:
        g+=[rbox(w*.56,.16,.012,.003,1).at(-w*.12,.20,.004).mat(m['planks_d']),rbox(w*.58,.018,.020,.003,1).at(-w*.12,.285,.006).mat(m['steel'])]+[rbox(w*.50,.008,.010,.001,1).at(-w*.12,y,.004).mat(m['planks_d']) for y in(.42,.54)]
        g+=[rbox(.05,.020,.012,.006,2).at(-w*.12-.20+.062*i,.302,.008).mat(m['bread']) for i in range(7)]+[cyl(.011,r.uniform(.03,.05),.002,10).at(-w*.12-.22+.042*i,y+.004,.006).mat(m[r.choice(['cloth_o','green','cream','red','navy'])]) for y in(.42,.54) for i in range(11)]
        g+=[sphere(.016,10,8).at(-w*.12+x,.655,.012).mat(m['led_w']) for x in(-.16,0,.16)]+[tube([(-w*.12+x,.73,.010),(-w*.12+x,.665,.010)],.002,5).mat(m['iron']) for x in(-.16,0,.16)]
    g+=[rbox(.024,.66,.03,.004,1).at(x*w,.42,.012).mat(fr) for x in(-.44,.17,.44)]+[rbox(w*.90,.026,.034,.004,1).at(0,y,.012).mat(fr) for y in(.10,.745)]+[rbox(.026,.10,.016,.003,1).at(w*.22,.40,.030).mat(m['brass_b']),rbox(w*.24,.016,.020,.003,1).at(w*.305,.30,.016).mat(fr)]
    g+=[SF.uvbox(rbox(w*.60,.10,.035,.004,1),.3).at(-w*.135,.05,.010).mat(m['planks_d']),rbox(w*.26,.018,.07,.003,1).at(w*.305,.008,.030).mat(m['conc'])]
    n=9
    for i in range(n): # striped awning, curved lip
        x=(i-(n-1)/2)*w*.94/n; k=m[aw[i%2]] if on else m[('aw_off1','aw_off2')[i%2]]; g+=[rbox(w*.94/n-.002,.008,.22,.002,1).tf(T(x,.835,.115)@RX(.45)).mat(k),rbox(w*.94/n-.002,.045,.006,.002,1).at(x,.765,.212).mat(k)]
    g+=[rbox(w*.92,.20,.05,.006,2).at(0,1.03,.018).mat(m['iron']),plane(w*.86,.155).at(0,1.03,.0445).mat(sign(sg) if on else pic(sg+'',rough=5,f0=.02,lit=.12) if 0 else (sign(sg) if on else m['sign_off']))]
    g+=[SF.uvbox(rbox(w+.03,.05,.36,.006,1),.4).at(0,1.44,-.15).mat(m['stone_t'])]+[rbox(.05,.03,.02,.003,1).at((i-4.5)*w/10,1.405,.0).mat(m['stone_t']) for i in range(10)]
    for sx in(-1,1): g+=[tube([(sx*w*.36,1.13,.02),(sx*w*.36,1.20,.06),(sx*w*.36,1.18,.13)],.006,8).mat(m['brass_b']),lathe([[(.010,.03),(.020,.02),(.034,-.015)],[(.034,-.015),(.031,-.015),(.012,.018)]],18).tf(T(sx*w*.36,1.155,.14)@RX(.5)).mat(m['iron'])]
    return join(g)
def g_diner(sg='sg_mc',lot=True): # a drive-in restaurant on its own plot, real parts: glass front, red-white tile, slanted roof, sign pole, parking lines
    m=MATS; r=random.Random(5); g=[]
    if lot:
        g+=[SF.uvbox(rbox(1.50,.05,1.20,.008,1,.10),.5).at(0,.0,0).mat(m['asph'])]+[rbox(.010,.002,.22,.0005,1).at(-.60+.17*i,.0265,.42).mat(m['cream']) for i in range(8)]+[SF.uvbox(rbox(1.02,.018,.62,.004,1),.3).at(-.06,.034,-.20).mat(m['conc'])]
    y=.043; g+=[SF.uvbox(rbox(.92,.34,.46,.006,1,.08),.32).at(-.06,y+.17,-.24).mat(m['tile_w'])]+[SF.uvbox(rbox(.93,.05,.47,.004,1),.3).at(-.06,y+q,-.24).mat(m['tile_r']) for q in(.055,.295)]
    g+=[plane(.80,.20,.08).at(-.06,y+.185,-.006).mat(m['warm_in'])]+[rbox(.012,.21,.016,.002,1).at(-.46+.133*i,y+.185,.0).mat(m['steel']) for i in range(7)]+[rbox(.82,.012,.018,.002,1).at(-.06,y+q,.0).mat(m['steel']) for q in(.082,.288)]
    g+=[rbox(.70,.06,.02,.003,1).at(-.06,y+.115,-.002).mat(m['steel'])]+[cyl(.012,.028,.002,10).at(-.36+.05*i,y+.147,.004).mat(m[r.choice(['cream','cloth_o','red'])]) for i in range(12)]
    g+=[SF.uvbox(rbox(1.08,.030,.66,.006,2),.4).tf(T(-.06,y+.385,-.20)@RX(.10)).mat(m['roof_m'])]+[rbox(1.09,.014,.010,.002,1).tf(T(-.06,y+.362,.128)).mat(m['led_w'])]+[rbox(.12,.07,.10,.006,1).at(-.30+.34*i,y+.45,-.32).mat(m['iron']) for i in range(2)]+[SF.grille(.10,.05,5,m['steel_d']).at(-.30+.34*i,y+.45,-.268) for i in range(2)]
    g+=[rbox(.66,.13,.045,.006,2).at(-.06,y+.495,.02).mat(m['iron']),plane(.62,.105).at(-.06,y+.495,.0445).mat(sign(sg))]
    g+=[cyl(.016,.78,.003,14).at(.62,.02,.28).mat(m['steel_d']),rbox(.30,.16,.045,.010,2).at(.62,.80,.28).mat(m['iron']),plane(.27,.125).at(.62,.80,.3045).mat(sign(sg))]+[SF.bolts([(.62+a,.045,.28+b) for a in(-.03,.03) for b in(-.03,.03)],.006,.006,m['steel'])]
    g+=[cyl(.045,.05,.006,18).at(x,.05,.10).mat(m['conc']) for x in(-.60,.50)]+[bush(i+3,.11).at(x,.095,.10) for i,x in enumerate((-.60,.50))]+[rbox(.14,.12,.10,.008,2).at(.52,.085,-.36).mat(m['green']),rbox(.15,.015,.11,.004,1).at(.52,.152,-.36).mat(m['iron'])]
    return join(g)
def g_land(w=1.50,d=1.20): # the plot itself: turf edge, two layers, stones, pipes. origin at its top
    m=MATS; r=random.Random(9); g=[SF.uvbox(rbox(w,.05,d,.010,1,.12),.5).at(0,-.03,0).mat(m['turf']),SF.uvbox(rbox(w-.01,.17,d-.01,.010,1,.12),.5).at(0,-.14,0).mat(m['soil_a']),SF.uvbox(rbox(w,.16,d,.010,1,.12),.5).at(0,-.305,0).mat(m['soil_b'])]
    g+=[rock(r.uniform(.018,.045),i%17).at(r.uniform(-w*.48,w*.48),r.uniform(-.36,-.08),d/2-.004) for i in range(34)]+[rock(r.uniform(.018,.04),i%17).at(sx*(w/2-.004),r.uniform(-.36,-.08),r.uniform(-d*.45,d*.45)) for i in range(12) for sx in(-1,1)]
    g+=[tube([(-w*.44,-.20,d/2+.002),(-w*.1,-.21,d/2+.004),(w*.12,-.18,d/2+.002),(w*.44,-.19,d/2+.004)],.012,8).mat(m['steel_d'])]+[rbox(.03,.13,.03,.004,1).at(sx*(w/2-.03),.05,sz*(d/2-.03)).mat(m['hero_f']) for sx in(-1,1) for sz in(-1,1)]
    return join(g)
def g_roots(seed=2): # roots under the heavy pin, downwards from the origin
    r=random.Random(seed); g=[]
    for i in range(11):
        a=i*2*math.pi/11+r.uniform(-.2,.2); L_=r.uniform(.16,.30); P=[(0,0,0)]; x=np.array([0.,0.,0.]); d=np.array([math.sin(a)*.6,-1.,math.cos(a)*.35])
        for j in range(7): d=d+np.array([r.uniform(-.5,.5),r.uniform(-.3,.2),r.uniform(-.25,.25)]); d/=np.linalg.norm(d); x=x+d*L_/7*1.6; P.append(tuple(x))
        g+=[tube(P,np.linspace(.011,.002,8),7)]
        if i%2: q=np.array(P[4]); g+=[tube([tuple(q),tuple(q+[.03*r.choice((-1,1)),-.04,.01]),tuple(q+[.06*r.choice((-1,1)),-.07,.0])],[.004,.003,.0012],5)]
    return join(g).mat(MATS['root'])
def g_mixer(): # a five-spindle milk mixer: enamel body, heads, steel cups
    m=MATS; g=[rbox(.30,.030,.16,.010,3).at(0,.015,0).mat(m['steel_d']),rbox(.27,.30,.055,.018,3).at(0,.17,-.045).mat(m['cream']),rbox(.31,.075,.13,.024,4).at(0,.345,-.005).mat(m['enamel']),rbox(.312,.010,.132,.003,1).at(0,.318,-.005).mat(m['steel'])]
    for i in range(3): x=-.092+.092*i; g+=[lathe([[(.036,.035),(.041,.150)],[(.041,.150),(.044,.153),(.041,.156),(.037,.152)],[(.037,.152),(.033,.045)]],26).at(x,0,.028).mat(m['steel']),cyl(.034,.004,.001,20).at(x,.142,.028).mat(m['milk']),cyl(.0045,.16,.001,8).at(x,.150,.028).mat(m['steel']),cyl(.017,.028,.004,16).at(x,.290,.028).mat(m['steel']),cyl(.010,.012,.003,12).tf(T(x,.352,.062)@RX(math.pi/2)).mat(m['cloth_o'])]
    g+=[SF.cable([(.13,.30,-.07),(.20,.20,-.10),(.22,.05,-.09),(.30,.012,-.05)],.005).mat(m['rubber']),rbox(.10,.022,.004,.001,1).at(0,.245,-.0155).mat(m['brass_b'])]+[SF.screw(.005,.004,m['steel']).tf(T(x,y,-.0165)@RX(math.pi/2)) for x in(-.11,.11) for y in(.10,.27)]
    return join(g)
def bump_(g,k=.01,f=30,seed=1): r=np.random.RandomState(seed); a=r.uniform(-1,1,(4,3))*f; q=g.copy(); d=sum(np.sin(g.P@v+i) for i,v in enumerate(a))/4; q.P=(g.P+g.N*(d*k)[:,None]).astype(F32); return q
def g_burger():
    m=MATS; r=random.Random(3); g=[lathe([[(0,0),(.105,0)],[(.105+.017*math.sin(q),.018-.018*math.cos(q)) for q in np.linspace(0,2.8,10)],[(.116,.036),(0,.036)]],48).mat(m['bread'])]
    a=np.linspace(-math.pi,math.pi,97); g+=[surf(np.array([[((rr+.010*math.sin(q*11+rr*40))*math.sin(q),.040+.009*math.sin(q*13+rr*60)*(rr/.13)**2,(rr+.010*math.sin(q*11+rr*40))*math.cos(q)) for q in a] for rr in(.02,.08,.115,.134)])).mat(m['lettuce'])]
    g+=[bump_(lathe([[(0,.046),(.112,.046)],[(.112,.046),(.124,.056),(.124,.072),(.114,.082)],[(.114,.082),(0,.082)]],64),.003,95).mat(m['patty']),surf(np.array([[(x,.086-.040*max(0,(abs(x)+abs(z))/.17-.62)**1.4,z) for x in np.linspace(-.098,.098,15)] for z in np.linspace(-.098,.098,15)])).mat(m['cheese'])]
    g+=[cyl(.040,.009,.002,24).at(x,.090,z).mat(m['tomato']) for x,z in((.055,.045),(-.055,.04),(0,-.06))]+[lathe([[(0,.100),(.118,.100)],[(.118+.008*math.sin(q*math.pi),.100+.014*q) for q in np.linspace(0,.5,5)]+[(.1262*math.cos(q)**.82,.107+.084*math.sin(q)) for q in np.linspace(.04,math.pi/2,18)]],72).mat(m['bread'])]
    for i in range(70): t=r.uniform(0,.95)**.5*1.05; q=r.uniform(0,6.28); R_=.105*math.sin(t); y=.100+.091*math.cos(t)**.8; g+=[sphere(1,7,5).tf(T(R_*math.sin(q),y+.001,R_*math.cos(q))@RY(q)@RX(t)@S(.0032,.0016,.0052)).mat(m['cream'])]
    return join(g)
def g_sub(L_=.34):
    m=MATS; r=random.Random(4); u=np.linspace(-1,1,25); w=lambda x:(1-abs(x)**5)**.4*.052+.004
    def loaf(y0,h,up): return surf(np.array([[(x*L_/2,y0+(h*math.sin(q) if up else -h*math.sin(q)*.6)*(w(x)/.056),w(x)*math.cos(q)) for x in u] for q in np.linspace(0,math.pi,13)]))
    g=[bump_(loaf(.030,.046,False),.0012,60).mat(m['bread']),plane(.02,.02).at(0,.03,0).mat(m['bread'])]
    g+=[surf(np.array([[(x*L_*.49,.034+.007*math.sin(x*40+z*50),z*(w(x)/.056)*(1.16+.05*math.sin(x*33))) for x in np.linspace(-.97,.97,70)] for z in np.linspace(-.056,.056,7)])).mat(m['lettuce'])]
    g+=[cyl(.027,.007,.002,20).tf(T(-.13+.043*i,.040,.026*(-1)**i)@RX(.12*(-1)**i)).mat(m['tomato']) for i in range(7)]+[rbox(.052,.004,.088,.001,1).tf(T(-.12+.048*i,.049,0)@RZ(.10)).mat(m['cheese']) for i in range(6)]+[cyl(.030,.005,.002,18).tf(T(-.13+.044*i,.055,.012*(-1)**i)@RZ(.16)).mat(m['ham']) for i in range(7)]
    g+=[bump_(loaf(.058,.050,True),.0012,60,2).mat(m['bread'])]+[tube([(x,.058+.0495*math.sin(q)*(w(x*2/L_)/.056)+.0008,w(x*2/L_)*math.cos(q)) for x,q in zip(np.linspace(c-.022,c+.022,6),np.linspace(1.0,2.1,6))],.0032,6).mat(m['cream']) for c in(-.10,-.035,.03,.095)]
    return join(g)
def g_potato(seed=0): r=np.random.RandomState(seed); g=sphere(1,40,26); q=bump_(g,.07,3.0,seed+2); q=bump_(q,.018,11.,seed+5); q.P=(q.P*[.075,.050,.052]).astype(F32); return join([SF.uvbox(q,.12).mat(MATS['potato'])]+[sphere(1,8,6).tf(T(*(q.P[i]*.985))@S(.0045)).mat(MATS['potato_e']) for i in r.choice(len(q.P),14)])
def g_pylon(): # power line tower
    m=MATS; g=[]; H_=.62
    for sx in(-1,1):
        for sz in(-1,1): g+=[tube([(sx*.085,0,sz*.085),(sx*.03,.36,sz*.03),(sx*.018,H_,sz*.018)],.005,6)]
    for i in range(7):
        y0,y1=i*.062,(i+1)*.062; f=lambda y:.085-(.055)*min(1,y/.36); a,b=f(y0),f(y1)
        for q in range(4): A=RY(q*math.pi/2); g+=[tube([(-a,y0,a),(b,y1,b)],.0026,5).tf(A),tube([(a,y0,a),(-b,y1,b)],.0026,5).tf(A)]
    for y,w in((.44,.17),(.53,.13)): g+=[tube([(-w,y,0),(w,y,0)],.005,6),tube([(-w,y,0),(0,y+.06,0),(w,y,0)],.003,5)]+[cyl(.006,.032,.002,8).at(sx*w,y-.032,0).mat(m['cream']) for sx in(-1,1)]
    return join([q if q.M.max()>0 else q.mat(m['steel_d']) for q in g])
def g_factory():
    m=MATS; g=[SF.uvbox(rbox(.62,.22,.34,.006,1,.08),.3).at(0,.11,0).mat(m['bricks'])]+[extrude([(np.array([(0,0),(.155,0),(.155,.02),(.02,.10),(0,.10)]),[])],.34,(m['roof_m'],m['roof_m'])).at(-.31+.155*i,.22,-.17) for i in range(4)]+[plane(.12,.06).tf(T(-.305+.155*i,.27,0)@RY(-math.pi/2)).mat(m['warm_in']) for i in range(4)]
    g+=[plane(.07,.08).at(-.24+.12*i,.12,.1715).mat(m['warm_in']) for i in range(5)]+[rbox(.004,.085,.004,.001,1).at(-.24+.12*i,.12,.173).mat(m['iron']) for i in range(5)]+[SF.uvbox(cyl(.034,.42,.004,20),.2).at(x,.20,-.09).mat(m['bricks']) for x in(.18,.27)]+[cyl(.038,.014,.003,20).at(x,.60,-.09).mat(m['iron']) for x in(.18,.27)]+[rbox(.10,.11,.012,.002,1).at(.26,.055,.176).mat(m['steel_d'])]+SF_rows()
    return join(g)
def SF_rows(): m=MATS; return [rbox(.09,.06,.06,.004,1).at(-.24+.11*i,.03,.24).mat(m['planks']) for i in range(3)]
def g_farm(): # rows of potato plants, soil ridges, a wooden fence
    m=MATS; r=random.Random(2); g=[SF.uvbox(rbox(.74,.05,.52,.008,1,.1),.3).at(0,-.02,0).mat(m['soil_a'])]
    for i in range(6): x=-.30+.12*i; g+=[SF.uvbox(tube([(x,.004,z) for z in np.linspace(-.24,.24,9)],.026,10),.2).mat(m['soil_a'])]+[bush(i*7+j,.055+.02*r.random()).at(x+r.uniform(-.008,.008),.022,-.20+.067*j) for j in range(7)]
    g=[q for q in g]; g+=[rbox(.012,.09,.012,.002,1).at(-.37+.123*i,.04,.255).mat(m['planks']) for i in range(7)]+[rbox(.75,.010,.006,.001,1).at(0,y,.258).mat(m['planks']) for y in(.04,.07)]
    q=join(g); q.M=np.where(q.M==m['shrub'],m['plant'],q.M).astype(I32); return q
def g_reefer(): # refrigerated truck, faces +x
    m=MATS; g=[rbox(.40,.20,.17,.008,2).at(-.07,.17,0).mat(m['cream']),rbox(.13,.15,.165,.020,3).at(.215,.125,0).mat(m['enamel']),plane(.13,.06).tf(T(.2815,.155,0)@RY(math.pi/2)).mat(m['porth']),rbox(.055,.055,.12,.006,2).at(.155,.235,0).mat(m['steel_d']),SF.grille(.05,.045,5,m['iron']).tf(T(.186,.235,0)@RY(math.pi/2)),rbox(.52,.022,.10,.004,1).at(0,.058,0).mat(m['iron'])]
    g+=[rbox(.003,.19,.171,.001,1).at(-.265+.05*i,.17,0).mat(m['steel_d']) for i in range(8)]+[rbox(.36,.012,.172,.002,1).at(-.07,.10,0).mat(m['navy'])]
    for x in(-.20,-.13,.20):
        for z in(-.075,.075): g+=[cyl(.040,.030,.006,22).tf(T(x,.040,z-.015)@RX(math.pi/2)).mat(m['rubber']),cyl(.018,.033,.003,14).tf(T(x,.040,z-.0165)@RX(math.pi/2)).mat(m['steel'])]
    g+=[sphere(.009,8,6).at(.283,.095,z).mat(m['led_w']) for z in(-.055,.055)]; return join(g)
def g_link(): # one steel chain link lying in xy
    a=[(.030*math.cos(q)+(.030 if -math.pi/2<q<math.pi/2 else -.030),.030*math.sin(q),0) for q in np.linspace(-math.pi/2+.001,3*math.pi/2-.001,41)]; return tube(a+[a[0]],.0095,12).mat(MATS['iron'])
def g_pump():
    m=MATS; return join([rbox(.16,.40,.12,.014,3).at(0,.22,0).mat(m['enamel']),rbox(.18,.02,.14,.004,1).at(0,.01,0).mat(m['conc']),rbox(.17,.05,.125,.012,2).at(0,.435,0).mat(m['cream']),plane(.11,.075).at(0,.345,.0615).mat(m['screen_a']),rbox(.12,.085,.004,.002,1).at(0,.345,.0595).mat(m['steel_d']),SF.hose([(.082,.30,0),(.13,.18,.04),(.12,.08,.05),(.088,.22,.05)],.008,m['rubber'],.02),rbox(.018,.07,.018,.004,1).tf(T(.088,.25,.05)@RZ(.3)).mat(m['iron']),SF.hatch(.10,.12,.006,m['cream'],m['steel']).at(0,.17,.062)])
def lying(n,w,h,t=.0035): return join([rbox(w,t,h,.001,1).mat(MATS['paper']),floor_(w*.985,h*.985).at(0,t/2+.0004,0).mat(pic(n,rough=5,f0=.02))])   # a printed sheet, lying
def street(): # night street: a row of ten shop places, wet road, kerb, lamps, wires
    m=MATS; r=random.Random(3); g=[SF.uvbox(floor_(16,3.4,.10),.9).at(0,0,1.95).mat(m['asph']),SF.uvbox(rbox(16,.05,.62,.008,1,.10),.6).at(0,.025,.30-.02).mat(m['conc']),SF.uvbox(rbox(16,.055,.05,.008,1,.15),.4).at(0,.0275,.62).mat(m['stone_t'])]
    g+=[rbox(.34,.003,.045,.0008,1).at(-6+.8*i,.002,1.75).mat(m['cream']) for i in range(16)]+[rbox(.004,.004,.60,.001,1).at(-7.6+.5*i,.051,.28).mat(m['iron']) for i in range(31)]
    for x in(-3.5,-1.5,1.5,3.5): g+=[cyl(.018,1.62,.003,12).at(x,.05,.52).mat(m['iron']),cyl(.045,.05,.006,16).at(x,.05,.52).mat(m['iron']),tube([(x,1.64,.52),(x,1.74,.58),(x,1.72,.72)],.012,8).mat(m['iron']),lathe([[(.018,.05),(.04,.035),(.075,-.02)],[(.075,-.02),(.070,-.02),(.02,.03)]],24).at(x,1.67,.75).mat(m['iron']),sphere(.026,12,8).at(x,1.66,.75).mat(m['led_w'])]
    for i in range(14): # houses behind and at the sides, windows
        x=-7+1.05*i; h=r.uniform(2.0,3.4); g+=[SF.uvbox(rbox(1.0,h,.6,.006,1,.3),.7).at(x,h/2,-1.0).mat(m[r.choice(['bricks','stone_w','stone_t'])])]+[plane(.13,.19).at(x-.33+.22*a,1.72+.34*b,-.698).mat(m['warm_in' if r.random()<.30 else 'dark_in']) for a in range(4) for b in range(int((h-1.7)/.34))]
    g+=[cyl(.05,.16,.008,16).at(-2.5,.05,.50).mat(m['red']),sphere(.05,14,8).at(-2.5,.21,.50).mat(m['red']),rbox(.10,.20,.10,.01,2).at(2.55,.15,.50).mat(m['green'])]
    L=[area((x,1.62,.76),(x,0,.62),.10,.10,'#FFDCA6',46) for x in(-3.5,-1.5,1.5,3.5)]+[area((-3.,4.5,4.),(0,.4,0),2.4,2.4,'#8FAFE0',26),area((2.5,2.6,5.),(0,.6,0),2.4,1.4,'#FFE6C6',20)]
    return world('street',{'street':join(g)},L,('#0E1826','#1C2C42','#15130F',.42),box=((-5,.05,-.1),(5,2.,2.2)),res=(15,5,6),envpos=(0,.8,1.4))
def build_places():
    m=MATS; k=SF.skin; k('bricks','tiles','#7A4536',seed=4,scale=2.2,rough=5,f0=.02); k('stone_w','tiles','#8B8474',seed=6,scale=1.1,rough=5,f0=.02); k('stone_t','plaster','#6D685E',seed=6,rough=5,f0=.02); k('asph','felt','#2A2F35',seed=8,rough=3,f0=.04); k('tile_w','tiles','#D9D2C2',seed=3,scale=1.4,rough=2,f0=.05); k('tile_r','tiles','#A33E2C',seed=3,scale=1.4,rough=2,f0=.05); k('roof_m','brushed','#4A5259',seed=5,rough=3,f0=.05); k('bread','felt','#C48A4A',seed=6,rough=5,f0=.02); k('patty','cork','#5A3624',seed=7,rough=4,f0=.03); k('potato','felt','#B98F58',seed=9,rough=5,f0=.02)
    mt=mat; mt('warm_in','#3A2A14',em='#FFC97E',emk=.95,lit=.5,rough=5,f0=.02); mt('dark_in','#0B0F14',rough=1,f0=.09); mt('sign_off','#2A2D31',rough=4,f0=.03); mt('aw_off1','#4A4438',rough=5,f0=.02); mt('aw_off2','#57534A',rough=5,f0=.02); mt('enamel','#8FA9A6',rough=2,f0=.05); mt('milk','#F6F2E8',rough=3); mt('lettuce','#6F8E3C',rough=4,two=1,f0=.03); mt('cheese','#E8A93A',rough=3,two=1); mt('tomato','#B5402B',rough=2,f0=.05); mt('ham','#C98A7C',rough=3); mt('root','#8A6A45',rough=5,f0=.02); mt('potato_e','#8A6638',rough=5,f0=.02); mt('plant','#5F7F3A',rough=5,f0=.02,two=1); mt('mc_f',RIVAL,rough=4,f0=.03)
    pass
    m8('diner',g_diner()); m8('land',g_land()); model('roots',g_roots(),[m['root']],ao=False); m8('mixer',g_mixer()); m8('burger',g_burger()); m8('sub',g_sub()); [m8(f'potato{i}',g_potato(i)) for i in range(3)]; m8('pylon',g_pylon()); m8('factory',g_factory()); m8('farm',g_farm()); m8('reefer',g_reefer()); m8('link',g_link()); m8('pump',g_pump())
    for n,w,h in (('p_contract',.21,.28),('p_rent',.21,.28),('p_name',.21,.28),('p_law',.24,.32),('p_letter',.32,.24),('p_reply',.32,.24),('p_bill',.16,.08),('p_tuition',.21,.28),('p_price',.10,.0625)): rich(n,lying(n,w,h),ao=False)
    rich('board32',join([SF.uvbox(rbox(.98,.035,.52,.006,2,.1),.5).at(0,.0175,0).mat(m['planks'])]+[cyl(.010,.0012,.0003,14).at(-.42+.12*(i%8),.0352,-.18+.12*(i//8)).mat(m['ink']) for i in range(32)]+[rbox(1.0,.045,.014,.003,1).at(0,.0225,sz*.262).mat(m['planks_d']) for sz in(-1,1)]))
from city import m8,PART
def put3(v,n,M_,**k): [v.add(D[q],M_,**k) for q in PART[n]]
