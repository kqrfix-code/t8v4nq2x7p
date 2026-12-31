"""The few objects the narration still needs: rail, name tanks, umbrella, sieve, bridge, car, loaf, wafer box."""
from places import *
NAMES=dict(L='لينده',B='بي أو سي',X='براكسير',A='إير ليكيد',G='إيرغاز',P='إير برودكتس')
def g_tk(k,hero): # an upright gas tank with a plain-text name
    m=MATS; return join([vt(.120,.52,'tank_w',52,.5).at(0,.07,0),band(.120,.14,.006,'st_d',52).at(0,.07,0),band(.120,.36,.006,'st_d',52).at(0,.07,0)]+[tube([(.085*math.cos(a),0,.085*math.sin(a)),(.085*math.cos(a),.12,.085*math.sin(a))],.010,8).mat(m['st_d']) for a in(.7,2.4,3.9,5.5)]+[surf(np.array([[(.1215*math.sin(a),y,.1215*math.cos(a)) for a in np.linspace(-1.0,1.0,24)] for y in(.405,.235)])).mat(pic('tk_'+k,rough=4,f0=.03)),pipe([(.05,.08,.0),(.05,.03,.10),(.16,.03,.10)],.008,'steel_t',8),cyl(.020,.03,.003,14).at(0,.585,0).mat(m['steel_t'])])
def g_loco(): # a modern electric engine, faces +x. rail top at .034
    m=MATS; g=[rbox(.86,.20,.165,.022,3).at(0,.175,0).mat(m['hero_d']),rbox(.84,.030,.168,.006,2).at(0,.115,0).mat(m['cream_t']),rbox(.80,.040,.150,.006,2).at(0,.062,0).mat(m['iron']),rbox(.70,.022,.12,.006,2).at(0,.285,0).mat(m['st_d'])]
    g+=[plane(.125,.075).tf(T(sx*.4315,.215,0)@RY(sx*pi/2)).mat(m['porth']) for sx in(-1,1)]+[plane(.075,.055).tf(T(x,.215,sz*.0832)@RY(0 if sz>0 else pi)).mat(m['porth']) for x in(-.36,.36) for sz in(-1,1)]+[SF.grille(.12,.07,5,m['st_d']).at(x,.200,.084) for x in(-.18,0,.18)]
    g+=[cyl(.034,.018,.003,22).tf(T(x,.066,z-.009)@RX(pi/2)).mat(m['st_d']) for x in(-.34,-.25,.25,.34) for z in(-.072,.072)]+[sphere(.010,8,6).at(.432,.150,z).mat(m['led_w']) for z in(-.055,.055)]+[tube([(-.12,.297,0),(.02,.375,0),(-.10,.425,0)],.005,6).mat(m['steel_t']),tube([(-.10,.427,-.07),(-.10,.427,.07)],.005,6).mat(m['steel_t'])]
    return join(g)
def g_railt(): # a flat wagon with a white tank of liquid oxygen
    m=MATS; prof=[[(0,0),(.05,.006),(.078,.03)],[(.078,.03),(.084,.045),(.084,.595)],[(.084,.595),(.078,.610),(.05,.634),(0,.640)]]
    g=[rbox(.78,.026,.150,.004,1).at(0,.098,0).mat(m['iron']),SF.uv(lathe(prof,40),2,1).tf(T(.32,.205,0)@RZ(pi/2)).mat(m['tank_w'])]+[surf(np.array([[(x,.205+.0855*math.sin(a),.0855*math.cos(a)) for x in(-.24,.24)] for a in np.linspace(.12,-.18,6)])).mat(m['hero_d']) for _ in(0,)]
    g+=[rbox(.05,.05,.14,.004,1).at(x,.13,0).mat(m['st_d']) for x in(-.22,.22)]+[cyl(.034,.018,.003,22).tf(T(x,.066,z-.009)@RX(pi/2)).mat(m['st_d']) for x in(-.31,-.22,.22,.31) for z in(-.072,.072)]+[rbox(.06,.012,.02,.002,1).at(sx*.41,.09,0).mat(m['iron']) for sx in(-1,1)]
    return join(g)
def g_umb(): # an open umbrella standing on its stick
    m=MATS; n=8; g=[]
    for i in range(n):
        a0,a1=2*pi*i/n,2*pi*(i+1)/n; g+=[surf(np.array([[(.30*q*math.sin(lerp(a0,a1,u)),.62-.17*q**1.9-.018*q*math.sin(pi*u),.30*q*math.cos(lerp(a0,a1,u))) for u in np.linspace(0,1,9)] for q in np.linspace(.01,1,12)])).mat(m['umb_a' if i%2 else 'umb_b'])]
        g+=[tube([(.02*math.sin(a0),.615,.02*math.cos(a0)),(.16*math.sin(a0),.565,.16*math.cos(a0)),(.297*math.sin(a0),.452,.297*math.cos(a0))],.0022,5).mat(m['steel_t'])]
    return join(g+[tube([(0,.07,0),(0,.645,0)],.0065,10).mat(m['steel_t']),tube([(0,.07,0),(0,.030,0),(.012,.012,0),(.032,.008,0),(.050,.020,0),(.054,.040,0)],.010,10).mat(m['oak_d'])])
def g_sieve(): # a glass tube full of small beads, metal ends
    m=MATS; r=random.Random(3); g=[cyl(.115,.05,.006,44).at(0,0,0).mat(m['steel_t']),cyl(.115,.05,.006,44).at(0,.67,0).mat(m['steel_t']),pipe([(0,.72,0),(0,.80,0),(.20,.80,0)],.014),pipe([(0,.03,.0),(-.26,.03,.0)],.014)]
    for i in range(760): a=r.uniform(0,2*pi); q=.098*math.sqrt(r.uniform(.42,1)); g+=[sphere(.0135,7,5).at(q*math.sin(a),.06+.60*r.random(),q*math.cos(a)).mat(m['bead'])]
    return join(g)
def g_sglass(): return lathe([[(.106,.05),(.106,.67)]],52).mat(MATS['glass_j'])
def g_bridge(): # a steel arch over a valley
    m=MATS; g=[box_(1.9,.030,.20,'yard_c',.004,.4).at(0,.30,0)]; f=lambda x:.30+.30*(1-(x/.72)**2)
    for z in(-.095,.095):
        P=[(x,f(x),z) for x in np.linspace(-.72,.72,25)]; g+=[tube(P,.013,8).mat(m['steel_b'])]+[tube([(x,.30,z),(x,f(x),z)],.005,6).mat(m['steel_b']) for x in np.linspace(-.60,.60,11)]
    return join(g+[tube([(x,f(x),-.095),(x,f(x),.095)],.006,6).mat(m['steel_b']) for x in np.linspace(-.48,.48,7)]+[box_(.10,.30,.22,'yard_c',.004,.4).at(sx*.76,.14,0) for sx in(-1,1)]+[tube([(-.95,.35,z),(.95,.35,z)],.004,5).mat(m['steel_t']) for z in(-.098,.098)])
def g_car(): # a small family car, faces +x
    m=MATS; prof=np.array([(-.20,.045),(.20,.045),(.205,.085),(.19,.105),(.11,.115),(.055,.165),(-.09,.168),(-.155,.115),(-.20,.108),(-.207,.08)]); top=np.array([(-.142,.116),(.098,.116),(.050,.160),(-.086,.163)])
    e=lambda P,d,mm: extrude([(P,[])],d,(mm,mm)).at(0,0,-d/2)
    g=[e(prof,.150,m['car_c']),e(top,.1525,m['porth'])]+[q for x in(-.125,.125) for z in(-.068,.068) for q in(cyl(.034,.022,.005,26).tf(T(x,.034,z-.011)@RX(pi/2)).mat(m['rubber']),cyl(.019,.025,.003,16).tf(T(x,.034,z-.0125)@RX(pi/2)).mat(m['steel_t']))]
    return join(g+[rbox(.006,.016,.035,.002,1).at(.203,.088,z).mat(m['led_w']) for z in(-.050,.050)])
def g_loafp(): # sliced bread in a bag
    m=MATS; f=np.array([(-.055,0),(.055,0),(.058,.075),(.068,.095),(.055,.125),(0,.135),(-.055,.125),(-.068,.095),(-.058,.075)]); g=[]
    for i in range(11): g+=[extrude([(f*(1-.02*(i%2)),[])],.0135,(m['crumb'],m['crust'])).at(0,.004,-.085+.0155*i)]
    return join(g).tf(RY(pi/2))
def g_foup(): # the box that carries the round plates between machines, a thin gas hose at its side
    m=MATS; g=[rbox(.36,.020,.34,.006,2).at(0,.010,0).mat(m['iron']),rbox(.36,.022,.34,.008,2).at(0,.335,0).mat(m['steel_p']),rbox(.014,.32,.33,.004,1).at(-.173,.17,0).mat(m['steel_p']),rbox(.014,.32,.33,.004,1).at(.173,.17,0).mat(m['steel_p']),rbox(.34,.32,.012,.004,1).at(0,.17,-.162).mat(m['steel_p']),rbox(.14,.030,.09,.010,2).at(0,.362,0).mat(m['iron'])]
    g+=[lathe([[(0,0),(.150,0)],[(.150,0),(.151,.002),(.150,.004)],[(.150,.004),(0,.004)]],64).at(0,.045+.032*i,0).mat(m['wafer']) for i in range(9)]
    return join(g+[pipe([(-.18,.03,.05),(-.26,.03,.05),(-.34,.10,.05),(-.46,.10,.05)],.012,'hero_d',10),flange(-.185,.03,.05,.010)])
def g_fert(): # the fertiliser works: a tall white tower, a hall, two tanks, a chimney
    m=MATS; g=[SF.uv(lathe([[(.17,0),(.17,1.05)],[(.17,1.05),(.18,1.06),(.18,1.12)],[(.18,1.12),(0,1.13)]],48),2,1.5).at(-.45,0,-.05).mat(m['tank_w']),box_(.92,.34,.42,'hall_c',.006,.6).at(.25,.17,0),box_(.95,.02,.45,'roof_m',.004,.5).at(.25,.35,0),rbox(.50,.10,.012,.003,1).at(.25,.255,.214).mat(m['green_e']),plane(.48,.090).at(.25,.255,.2206).mat(pic('sg_fert',rough=5,f0=.02))]+[plane(.07,.07).at(-.12+.11*i,.12,.2112).mat(m['warm_g' if i%3 else 'porth']) for i in range(7)]
    g+=[vt(.12,.30,'tank_w',40,.5).at(.95,0,z) for z in(.10,-.20)]+[pipe([(-.28,.85,-.05),(-.10,.85,-.05),(-.10,.36,-.05)],.022),pipe([(.71,.20,.05),(.95,.20,.05)],.016)]+[SF.uv(lathe([[(.045,0),(.034,.86),(.026,.86)]],28),1,2).at(-.80,0,-.12).mat(m['steel_p']),ladder(1.0,-.45,.02,.125,.05),band(.17,.50,.010,'hero_d',48).at(-.45,0,-.05)]
    return join(g)
def g_weld(): # two plates, a bright seam between them
    m=MATS; return join([box_(.34,.022,.40,'steel_p',.003,.3).at(sx*.176,.012,0) for sx in(-1,1)]+[rbox(.008,.010,.40,.003,2).at(0,.020,0).mat(m['st_d'])])
def g_torch(): m=MATS; return join([lathe([[(.0,-.002),(.012,0)],[(.012,0),(.020,.045),(.020,.10)],[(.020,.10),(.013,.115),(.013,.20)]],26).mat(m['copper']),tube([(0,.19,0),(0,.30,0),(.05,.38,0),(.16,.42,0),(.40,.40,0)],.012,12).mat(m['rubber'])])
def g_iso(): # a white cryogenic tank inside the steel frame of a 20-foot container, along x
    m=MATS; L,w,h=.60,.244,.26; x0,z0=L/2-.008,w/2-.008; g=[]
    prof=[[(0,0),(.05,.005),(.092,.025)],[(.092,.025),(.100,.040),(.100,.500)],[(.100,.500),(.092,.515),(.05,.535),(0,.540)]]
    g+=[SF.uv(lathe(prof,44),2,1).tf(T(.27,.135,0)@RZ(pi/2)).mat(m['tank_w']),surf(np.array([[(x,.135+.1015*math.sin(a),.1015*math.cos(a)) for x in(-.20,.20)] for a in np.linspace(.10,-.16,6)])).mat(m['hero_d'])]
    for sx in(-1,1):
        g+=[rbox(.016,h,.016,.002,1).at(sx*x0,h/2,sz*z0).mat(m['steel_b']) for sz in(-1,1)]+[rbox(.016,.016,w,.002,1).at(sx*x0,y,0).mat(m['steel_b']) for y in(.008,h-.008)]+[tube([(sx*x0,.016,-z0),(sx*x0,.10,-.02)],.005,6).mat(m['steel_b']),tube([(sx*x0,.016,z0),(sx*x0,.10,.02)],.005,6).mat(m['steel_b'])]
    g+=[rbox(L,.016,.016,.002,1).at(0,y,sz*z0).mat(m['steel_b']) for y in(.008,h-.008) for sz in(-1,1)]+[rbox(.05,.06,.05,.004,1).at(-.262,.06,0).mat(m['st_d'])]
    return join(g)
def g_plane(): # a white four-engine freighter without marks, nose to +x. 1.5 long
    m=MATS; R=.085; X=[(-.72,.012,.045),(-.60,.045,.030),(-.42,.075,.012),(-.20,R,0),(.50,R,0),(.62,.074,-.006),(.70,.046,-.016),(.745,.010,-.024)]
    P=np.array([[(x,y+r*math.sin(a),r*math.cos(a)) for a in np.linspace(0,2*pi,33)] for x,r,y in X]); g=[surf(P).mat(m['jet_w'])]
    foil=lambda c,t: np.array([(c*(1-q),t*c*1.4*math.sqrt(max(0,q*(1-q)))*(1.25-q*.7)) for q in np.linspace(0,1,14)]+[(c*(1-q),-t*c*.5*math.sqrt(max(0,q*(1-q)))) for q in np.linspace(1,0,14)])
    def wing(rt,tip,c0,c1,t=.10):
        a,b=foil(c0,t),foil(c1,t); A=np.array([(rt[0]+x-c0/2,rt[1]+y,rt[2]) for x,y in a]); B=np.array([(tip[0]+x-c1/2,tip[1]+y,tip[2]) for x,y in b]); return np.array([A,B])
    for s in(-1,1):
        W_=wing((.06,-.03,s*.06),(-.22,.04,s*.74),.30,.09); H_=wing((-.60,.045,s*.02),(-.70,.055,s*.27),.15,.06)
        g+=[surf(q if s<0 else q[::-1]).mat(m['jet_g']) for q in(W_,H_)]
        for x,z in((.10,.27),(-.02,.46)): g+=[lathe([[(0,0),(.026,.004)],[(.026,.004),(.036,.04),(.034,.10),(.022,.150)],[(.022,.150),(0,.155)]],26).tf(T(x+.05,-.048,s*z)@RZ(pi/2)).mat(m['jet_e']),lathe([[(.034,-.002),(.030,.006)]],26).tf(T(x+.05-.10,-.048,s*z)@RZ(pi/2)).mat(m['steel_t'])]
    F=wing((-.58,0,.07),(-.72,0,.33),.20,.10,.07); F=F[...,[0,2,1]]; g+=[surf(F).mat(m['hero_d'])]
    g+=[surf(np.array([[(.655+.03*math.cos(a)*0+.028*k,.030-.010*k,.052*math.sin(a)*(1-.2*k)) for a in np.linspace(-1.1,1.1,9)] for k in(0,1)])).mat(m['porth'])]+[plane(.40,.004).at(.12,.022,R+.0005).mat(m['steel_t'])]
    return join(g)
def g_turb(h=1.25): # a wind turbine, tower only and hub; blades are separate
    m=MATS; return join([lathe([[(.030,0),(.016,h)]],24).mat(m['tank_w']),rbox(.13,.045,.045,.016,2).tf(T(-.02,h+.012,.0)@RY(pi/2)).mat(m['tank_w'])])
def g_blades(r=.52):
    m=MATS; g=[sphere(.024,14,10).mat(m['cream_t'])]
    for i in range(3): g+=[surf(np.array([[(lerp(-.018,.026,u)*(1-.75*q)*(1 if q>.06 else .6),r*q,.006*math.sin(pi*u)) for u in np.linspace(0,1,6)] for q in np.linspace(.02,1,14)])).tf(RZ(2*pi*i/3)).mat(m['jet_w'])]
    return join(g)
def g_solar(): # a row of sun panels on posts
    m=MATS; g=[]
    for i in range(4): g+=[rbox(.30,.008,.19,.002,1).tf(T(-.48+.32*i,.13,0)@RX(.45)).mat(m['steel_t']),plane(.290,.180).tf(T(-.48+.32*i,.1345,.002)@RX(.45-pi/2)).mat(m['sun_p'])]+[tube([(-.48+.32*i,0,0),(-.48+.32*i,.13,0)],.006,6).mat(m['st_d'])]
    return join(g)
def g_quayh(): m=MATS; return join([box_(3.6,.22,1.2,'yard_c',.008,.8).at(.7,-.02,-.25),rbox(3.6,.018,.05,.004,1).at(.7,.10,.335).mat(m['hero_d'])]+[cyl(.022,.05,.005,14).at(-1.+.3*i,.09,.30).mat(m['iron']) for i in range(12)])
def g_crane(): # a harbour gantry, legs over the quay, arm to +z
    m=MATS; f='steel_b'; g=[tube([(sx*.22,0,z),(sx*.22,.95,z)],.014,8).mat(m[f]) for sx in(-1,1) for z in(-.22,.22)]+[tube([(sx*.22,.95,-.55),(sx*.22,.95,.95)],.014,8).mat(m[f]) for sx in(-1,1)]+[tube([(-.22,.95,z),(.22,.95,z)],.010,8).mat(m[f]) for z in(-.55,-.22,.22,.6,.95)]+[tube([(sx*.22,.95,.22),(sx*.05,1.22,0)],.008,6).mat(m[f]) for sx in(-1,1)]+[tube([(0,1.22,0),(0,.96,.95)],.006,6).mat(m['st_d']),tube([(0,1.22,0),(0,.96,-.55)],.006,6).mat(m['st_d'])]+[rbox(.10,.08,.10,.010,2).at(.22,.90,.32).mat(m['cream_t'])]
    return join(g+[tube([(-.22,.45,z),(.22,.45,z)],.009,8).mat(m[f]) for z in(-.22,.22)])
def g_palm(h=.9,seed=0): # a date palm: ringed trunk, a round crown of long bent leaves
    m=MATS; r=random.Random(seed); lean=r.uniform(-.05,.05); g=[]
    P=[(lean*(y/h)**2,y,0) for y in np.linspace(0,h,14)]; g+=[tube(P,np.array([.034-.012*i/13+.003*(i%2) for i in range(14)]),12).mat(m['wood_c'])]
    for i in range(26):
        a=i*2.39996; up=.75-1.35*(i/26); L=r.uniform(.40,.52); pts=[]
        for q in np.linspace(0,1,9): R_=L*q; pts+=[(lean+R_*math.sin(a),h+.02+L*(up*q-.75*q*q),R_*math.cos(a))]
        pts=np.array(pts); sd=np.array([math.cos(a),0,-math.sin(a)]); w=np.array([.012+.060*math.sin(math.pi*min(1,.12+.88*q))**.7 for q in np.linspace(0,1,9)])
        g+=[surf(np.array([pts-sd*w[:,None]-np.array([0,1,0])*w[:,None]*.45,pts,pts+sd*w[:,None]-np.array([0,1,0])*w[:,None]*.45])).mat(m['palm_l'])]
    return join(g)
def sand(): # open desert ground in day light: pale concrete pad, sand, low dunes, a road
    m=MATS; f=lambda x,z:.16*max(0,-z-2.6)**1.1*.42*(1+.35*math.sin(x*.7))+.05*math.sin(x*1.1+z*.8)*clamp((-z-2.4)/1.); r=random.Random(12)
    g=[SF.uv(floor_(16,5.4,.14),7,2.6).at(0,0,.1).mat(m['yard_c']),terrain(24,13,-15.4,f,.11,'sand_d',1.4),ridge(-11.5,1.0,42,3,'dune_a'),ridge(-14.5,1.7,54,8,'dune_b'),SF.uv(floor_(16,.62,.14),8,.4).at(0,.004,1.55).mat(m['asph'] if 'asph' in m else m['iron'])]
    g+=[rbox(.30,.002,.022,.0008,1).at(-6.6+.75*i,.007,1.55).mat(m['cream_t']) for i in range(18)]
    for i in range(46): x=r.uniform(-8,8); z=r.uniform(-7.5,-2.9); g+=[bush(i%9,r.uniform(.07,.15)).at(x,f(x,z)-.004,z)]
    return world('sand',{'ground':join(g)},day(),('#9CC0DE','#F0DDB8','#A08A62',.95),box=((-3.5,.05,-3.),(3.5,2.4,2.6)),res=(10,6,7),envpos=(0,.9,1.))
BUILD.update(sand=sand)
def g_gt(k): m=MATS; return join([vt(.085,.24,'gt'+k,34,.7).at(0,.03,0),band(.085,.08,.005,'st_d',34).at(0,.03,0)]+[tube([(.06*math.cos(a),0,.06*math.sin(a)),(.06*math.cos(a),.05,.06*math.sin(a))],.008,6).mat(m['st_d']) for a in(.8,2.9,5.)])
def g_crate(lb='lb_med'): # a strapped transport box on a small pallet
    m=MATS; g=[box_(.26,.18,.20,'crate_c',.006,.35).at(0,.115,0),plane(.15,.085).at(0,.120,.1008).mat(pic(lb,rough=5,f0=.02))]+[rbox(.262,.012,.004,.001,1).at(0,.05,.1).mat(m['hero_d'])]
    g+=[rbox(.012,.184,.204,.002,1).at(x,.116,0).mat(m['cream_t']) for x in(-.095,.095)]+[rbox(.28,.010,.05,.002,1).at(0,.018,z).mat(m['wood_a']) for z in(-.08,0,.08)]+[rbox(.03,.014,.21,.002,1).at(x,.007,0).mat(m['wood_a']) for x in(-.11,0,.11)]
    return join(g)
def g_vials(): # a white cold box, open, with small glass bottles
    m=MATS; g=[box_(.30,.10,.20,'white_c' if 'white_c' in m else 'cream_t',.010,.3).at(0,.05,0),rbox(.27,.012,.17,.004,1).at(0,.098,0).mat(m['iron'])]
    for i in range(8):
        for j in range(5): x,z=-.115+.033*i,-.064+.032*j; g+=[lathe([[(0,0),(.0105,0)],[(.0105,0),(.0105,.036),(.006,.044),(.006,.050)],[(.006,.050),(0,.050)]],14).at(x,.098,z).mat(m['vial_g']),cyl(.0075,.010,.002,12).at(x,.146,z).mat(m['hero_d'])]
    return join(g)
def g_unit(): # one white shelter unit of a camp: walls, pitched roof, a door, a window
    m=MATS; return join([box_(.44,.20,.26,'white_s',.006,.4).at(0,.10,0),*[q_.at(0,.20,0) for q_ in gable(.44,.09,.26,.02,'roof_m','white_s')],plane(.07,.14).at(-.10,.075,.1308).mat(m['hero_d']),plane(.08,.06).at(.10,.12,.1308).mat(m['porth']),rbox(.10,.012,.05,.002,1).at(-.10,.006,.155).mat(m['wood_a'])])
def g_ambu(): # a white hospital van with a blue band, faces +x
    m=MATS; prof=np.array([(-.26,.05),(.25,.05),(.258,.12),(.225,.165),(.165,.255),(.14,.275),(-.25,.280),(-.262,.26)]); e=lambda P,d,mm: extrude([(P,[])],d,(mm,mm)).at(0,0,-d/2)
    g=[e(prof,.20,m['jet_w']),e(np.array([(.150,.165),(.216,.165),(.168,.240),(.150,.240)]),.2025,m['porth']),rbox(.50,.030,.2025,.002,1).at(-.005,.135,0).mat(m['hero_d']),rbox(.10,.030,.10,.008,2).at(.06,.290,0).mat(m['hero_g'] if 'hero_g' in m else m['hero_d'])]
    g+=[q for x in(-.16,.16) for z in(-.092,.092) for q in(cyl(.045,.028,.006,26).tf(T(x,.045,z-.014)@RX(pi/2)).mat(m['rubber']),cyl(.022,.031,.003,16).tf(T(x,.045,z-.0155)@RX(pi/2)).mat(m['steel_t']))]
    return join(g+[rbox(.006,.022,.040,.002,1).at(.256,.10,z).mat(m['led_w']) for z in(-.070,.070)])
def g_fill(): # a filling station for gas bottles: a shed, a tank, a canopy
    m=MATS; return join([box_(.80,.34,.36,'cream_t',.006,.5).at(0,.17,-.10),box_(.86,.018,.56,'roof_m',.004,.5).at(0,.350,0),rbox(.46,.090,.012,.003,1).at(0,.275,.085).mat(m['hero_d']),plane(.44,.080).at(0,.275,.0918).mat(pic('sg_fill',rough=5,f0=.02)),plane(.22,.20).at(0,.105,.0806).mat(m['iron'])]+[tube([(x,0,.25),(x,.345,.25)],.009,8).mat(m['steel_t']) for x in(-.40,.40)]+[vt(.10,.55).at(.56,.0,-.10),band(.10,.20).at(.56,0,-.10),pipe([(.46,.14,-.10),(.40,.14,-.10)],.012)])
def g_decree(): return lying('p_decree',.30,.40,.004)
def B_bottle(lb,liq): from_=g_bottle(lb,liq); return from_
def B_jar(lb,i): return g_jar(lb,i)
def extra():
    mt=mat; m=MATS
    mt('umb_a','#6FB6DC',rough=4,two=1); mt('umb_b','#F0E9DA',rough=4,two=1); mt('bead','#D9BE8C',rough=4,f0=.03); mt('steel_b','#4F86A6',rough=3,f0=.06); mt('car_c','#C9562F',rough=1,f0=.08); mt('crumb','#EFD9AE',rough=5); mt('crust','#B4743A',rough=4); mt('glass_j','#DFE9EA',rough=1,f0=.10,two=1,alpha=1)
    mt('oil_l','#D9A93A',rough=1,f0=.08); mt('salt_b','#F2F1EC',rough=5); mt('potato_s','#B98F55',rough=5,f0=.02)
    mt('jet_w','#F3F1EA',rough=2,f0=.06,two=1); mt('jet_g','#C9D2D6',rough=3,f0=.06,two=1); mt('jet_e','#8FA6B2',rough=2,f0=.08,two=1); mt('sun_p','#1F3F63',rough=1,f0=.14,two=1)
    mt('palm_l','#5E7F3E',rough=4,f0=.03,two=1); 'sand_d' in m or SF.skin('sand_d','felt','#D8B987',seed=7,rough=5,f0=.01); mt('dune_a','#CFAE7C',rough=5); mt('dune_b','#BFA07A',rough=5); mt('gtN','#E4E6E0',rough=2,f0=.06); mt('gtO','#4FA6D8',rough=2,f0=.06); mt('gtA','#D08A52',rough=2,f0=.06)
    mt('crate_c','#C99B62',rough=5,f0=.02); mt('vial_g','#CFE3E8',rough=1,f0=.12); 'white_c' in m or mt('white_c','#F2F0EA',rough=3,f0=.04)
    'ballast' in m or SF.skin('ballast','plaster','#9A8E7C',seed=4,rough=5,f0=.02); 'wood_c' in m or mt('wood_c','#6A4C33',rough=5); 'burlap' in m or mt('burlap','#E4DBC4',rough=5); 'iron' in m or mt('iron','#3A444A',rough=4,f0=.05)
    mt('mN','#C9D3D6',rough=3,f0=.05); mt('mO','#4FA6D8',rough=3,f0=.05); mt('mA','#D08A52',rough=3,f0=.05); mt('spark','#FFF2D0',em='#FFE0A0',emk=3.,lit=.1,rough=5)
    for n,f in dict(loco=g_loco,railt=g_railt,umb=g_umb,sieve=g_sieve,bridge=g_bridge,car=g_car,loafp=g_loafp,foup=g_foup,fertw=g_fert,weld=g_weld,torch=g_torch,iso=g_iso,plane=g_plane,turb=g_turb,blades=g_blades,solar=g_solar,quayh=g_quayh,crane=g_crane,crate=g_crate,crateo=lambda:g_crate('lb_oxy'),vials=g_vials,unit=g_unit,ambu=g_ambu,fillst=g_fill,decree=g_decree).items(): m8(n,f())
    rich('sglass',g_sglass(),ao=False); m8('rails',g_track(6.0,False)); m8('ferts',g_sack('lb_fert'))
    for k in NAMES: m8('tk'+k,g_tk(k,k=='L'))
    for k in 'NOA': rich('mol'+k,join([sphere(.012,10,8).at(sx*(.009 if k!='A' else 0),0,0).mat(m['m'+k]) for sx in((-1,1) if k!='A' else (0,))]),ao=False)

    for k,cl in dict(N='#DDE3E2',O='#4FA6D8',A='#D08A52').items(): mt('ball'+k,cl,rough=2,f0=.06,two=1); o_=m['balloon']; m['balloon']=m['ball'+k]; m8('bal'+k,g_balloon()); m['balloon']=o_
    m8('oil',B_bottle('lb_oil','oil_l')); m8('saltj',B_jar('lb_salt','salt_b')); m8('potato',bump_(sphere(.055,24,18).tf(S(1.25,.85,.95)),.006,40,3).at(0,.045,0).mat(m['potato_s']))
    [m8(f'palm{i}',g_palm(.75+.18*i,i)) for i in range(3)]; [m8('gt'+k,g_gt(k)) for k in 'NOA']
