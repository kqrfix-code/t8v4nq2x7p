"""Two places that stand in no reference picture: a market street in the afternoon and a harbour at first light. Everything in them comes from what happens there."""
from data import *
from life import *
def lights(key,kp=380,fill=40): return [area(key,(0,.8,0),1.5,1.5,'#FFF6E8',kp),area((-key[0],5,6),(0,.5,0),3,3,'#FFF6E8',fill)]
def W3(name,parts,key,kp=380): g=flatworld(name,parts,lights(key,kp)); done(); return g
SUNM=(.9,-.62,-.28)
def market():
    use('asr'); r=random.Random(8); g=[]; o=[]
    F=lambda w,f,c,s,wall,tr:facade(w,f,c,s,wall,.66,0,'brown',.35,(.24,.40),(2,2),1.4,tr,'win',False)
    R_=[F(1.7,3,3,1,'wall','cream'),F(1.4,4,2,2,'sand','brown'),F(1.9,3,4,3,'cream','sand'),F(1.6,4,3,4,'wall','cream'),F(2.,3,4,5,'sand','cream')]; z=2.6
    for q,w in zip(R_,(1.7,1.4,1.9,1.6,2.)): g.append(q.tf(T(1.75,0,z-w/2)@RY(-math.pi/2))); z-=w+.02
    z=2.4
    for q,w in zip([F(1.6,4,3,11,'sand','brown'),F(1.8,3,3,12,'cream','sand'),F(1.5,4,2,13,'wall','cream'),F(1.8,3,3,14,'sand','cream'),F(1.7,4,3,15,'cream','brown')],(1.6,1.8,1.5,1.8,1.7)): g.append(q.tf(T(-1.75,0,z-w/2)@RY(math.pi/2))); z-=w+.02
    RT,LT=lambda y,z:T(1.70,y,z)@RY(-math.pi/2),lambda y,z:T(-1.70,y,z)@RY(math.pi/2)
    for i,(z,k,n) in enumerate(((1.75,'red','عطارة النخيل'),(.15,'green','مقهى الضحى'),(-1.6,'orange','مخبز السنابل'),(-3.4,'blue','أقمشة الدانة'))): g+=[awning(1.2,.42,.20,k,6).tf(RT(.80,z)),sign(n,1.15,.19,'navy').tf(RT(1.10,z)),slab(1.05,.72,.02,'shade').tf(RT(.38,z))]
    for i,(z,k,n) in enumerate(((1.0,'yellow','ساعات الواحة'),(-.9,'red','خياط الريم'),(-2.8,'green','دراجات السهم'))): g+=[awning(1.15,.42,.20,k,6).tf(LT(.80,z)),sign(n,1.10,.19,'red2').tf(LT(1.10,z)),slab(1.0,.72,.02,'shade').tf(LT(.38,z))]
    g+=[ac_unit().tf((RT if q>0 else LT)(y,z)) for q,y,z in((1,1.62,.75),(1,2.25,-.9),(-1,1.60,.05),(-1,2.3,-1.9),(1,1.6,-2.6))]+[laundry((-1.7,2.35,-.5),(1.7,2.5,-.8),9,3),laundry((-1.7,2.1,-2.6),(1.7,2.2,-2.5),8,5),cable_lamps((-1.7,1.75,.9),(1.7,1.85,.7),11,.28,'cream'),cable_lamps((-1.7,1.70,-1.6),(1.7,1.75,-1.7),11,.25,'cream')]
    g+=[roofs(-3.4,3.4,-7.4,3,(1.9,3.6)),roofs(-6,6,-10.,4,(2.8,4.6)),ground('ground')]+[floor_(.42,9.5).at(s*1.52,.010,-2.1).mat(G('cream')) for s in(-1,1)]+[floor_(.012,.0+9.5).at(x,.004,-2.1).mat(G('sand')) for x in(-.8,0,.8)]+[floor_(2.6,.012).at(0,.004,2-.55*i).mat(G('sand')) for i in range(16)]
    o+=[stall(.95,'red',seed=1).tf(T(1.18,0,.95)@RY(-1.25)),stall(.95,'blue',('yellow','cream','orange','green'),2).tf(T(-1.15,0,-.15)@RY(1.2)),stall(.9,'green',seed=4).tf(T(1.2,0,-2.3)@RY(-1.3)),sacks(6,1).tf(T(-1.25,0,1.25)@RY(.9)),crate().at(-1.05,0,.85),crate('orange').at(-1.0,.15,.86),barrel().at(1.25,0,1.75),barrel('red2').at(1.05,0,1.82),bicycle('red').tf(T(-1.30,0,-1.9)@RY(1.3)@RX(.14)),bicycle('blue',load='orange').tf(T(-1.18,0,-2.3)@RY(1.45)@RX(.12)),bench().tf(T(1.30,0,-.65)@RY(-1.45)),cart(('red','orange','yellow'),3).tf(T(.25,0,-1.35)@RY(.35))]
    P=[worker('push',thobe=False).tf(T(-.45,0,-1.13)@RY(.35)),worker('talk',thobe=True).tf(T(.82,0,.35)),person(.62,'black',pose='stand',thobe=True).tf(T(1.12,0,.38)),person(.58,'black',pose='sit',flip=True).tf(T(1.28,-.03,-.62)),worker('sweep').tf(T(-.75,0,-3.1)),person(.62,'black',pose='walk',ph=2.,bag=True).tf(T(.45,0,-3.6)@RY(.2)),person(.36,'black',pose='walk',ph=.7,coat=False).tf(T(-.15,0,-.35)@RY(.2)),worker('lean',thobe=True).tf(T(-1.36,0,.25)),person(.62,'black',pose='stand',thobe=True).tf(T(-.2,0,-4.6)),person(.62,'black',pose='walk',ph=2.6,thobe=False,flip=True).tf(T(.1,0,-5.4))]
    q=join(o+P); return W3('market',{'g':join(g),'o':q,'sh':cast(q,SUNM,.014)},(-6,6,4),420)
def harbour():
    use('fajr'); r=random.Random(3); g=[floor_(90,40).at(0,-.55,-24).mat(G('blue')),slab(30,.6,7.2,'steel').at(0,-.3,1.4),slab(30,.10,.22,'yellow').at(0,.04,-2.12)]
    for i in range(80): w=r.uniform(.3,2.6); z=-3-r.random()**1.5*28; g.append(floor_(w,.035+.004*-z).at(r.gauss(3.2,1.5+.10*-z),-.54,z).mat(G('cream' if r.random()<.5 else 'orange')))
    g+=[cargo_ship(9.).at(-1.2,-.52,-4.1),crane_(4.3,3.2,'red').at(-4.6,0,-1.0),crane_(4.0,3.0,'orange').tf(T(3.7,0,-1.1)@RY(math.pi)),roofs(-26,26,-30,6,(1.2,4.),('steel','navy')).at(0,-.6,0),ridge(-31,2.4,80,3,'gx_fajr_steel')]
    g+=[cargo_ship(6.,'steel','red').tf(T(13,-.54,-17)@S(.8)),cargo_ship(7.,'navy','orange').tf(T(-15,-.54,-20)@S(.8)@RY(math.pi))]
    for i,(x,n,k) in enumerate(((-3.3,2,'blue'),(-2.1,1,'orange'),(2.5,3,'red'),(3.7,2,'green'),(4.9,3,'yellow'),(-4.6,3,'steel'))): g+=[container((k,'red','blue','orange')[(j*2+i)%4] if j else k).at(x,.42*j,.15) for j in range(n)]
    o=[truck_('yellow','blue').tf(T(.55,0,.55)@RY(math.pi)),sacks(6,2).at(-1.55,0,1.7),sacks(5,3).at(-.95,0,1.85),crate().at(1.7,0,1.9),crate('red').at(1.93,0,1.95),crate().at(1.8,.15,1.9),barrel().at(2.3,0,1.6),barrel('red2').at(2.5,0,1.72)]+[bollard().at(x,0,-1.75) for x in(-3.,-.8,1.4,3.2)]
    g+=[tube([(x,.16,-1.75),(x+.3,.05,-2.2),(x+.7,.45,-3.35)],.012,6).mat(G('sand')) for x in(-3.,-.8,1.4)]
    P=[worker('carry').tf(T(-.55,0,1.25)),worker('carry',ph=2.4).tf(T(-1.9,0,1.05)),worker('talk').tf(T(2.0,0,1.2)),person(.62,'black',pose='stand',thobe=True).tf(T(2.33,0,1.15)),person(.62,'black',pose='stand',hat=True).tf(T(-3.4,0,1.3)),worker('push').tf(T(-2.75,0,.75)),cart(('sand','cream','sand'),6).tf(T(-2.05,0,.75)),person(.6,'black',pose='sit').tf(T(1.55,-.02,1.75))]
    q=join(o+P); return W3('harbour',{'g':join(g),'o':q,'sh':cast(q,(-.95,-.5,.42),.006)},(6,3.6,4),420)
def ground(k='ground',w=60,z0=-32,z1=9): return floor_(w,z1-z0).at(0,0,(z0+z1)/2).mat(G(k))
DD=(.34,-.52,1.02)
def doorway(): # who he is, only the light behind him tells
    use('door'); g=[floor_(16,12).at(0,0,2).mat(G('gold')),slab(5.,4.,.1,'wall').at(-3.28,2.,-1.6),slab(7.,4.,.1,'wall').at(4.05,2.,-1.6),slab(1.4,2.,.1,'wall').at(-.12,3.1,-1.6),plane(1.35,2.1).at(-.12,1.05,-1.75).mat(G('win'))]+[slab(.05,2.14,.14,'black').at(x,1.07,-1.58) for x in(-.80,.57)]+[slab(1.42,.05,.14,'black').at(-.12,2.12,-1.58)]
    g+=[plane(1.75,.050).at(2.15,1.02+.115*i,-1.54).mat(G('yellow')) for i in range(9)]+[surf(np.array([[(1.15+.16*i,.006,.10+.36*i),(3.0+.16*i,.006,.10+.36*i)],[(1.22+.16*i,.006,.26+.36*i),(3.07+.16*i,.006,.26+.36*i)]])).mat(G('yellow')) for i in range(6)]
    g+=[slab(.9,.05,.5,'black').at(2.5,.62,-1.05),slab(.05,.62,.4,'black').at(2.12,.31,-1.05),slab(.05,.62,.4,'black').at(2.88,.31,-1.05),chair('black').tf(T(1.95,0,-.75)@S(1.9)),cyl(.05,.14,.004,14).at(2.7,.645,-1.0).mat(G('black'))]
    P=silhouette('coat',1.5).at(-.10,0,-1.05); sh=cast(P,DD,.008,'shade'); return W3('doorway',{'g':join(g),'p':P,'sh':sh},(1,4,5),160)
def build():
    build_library(); build_gis(); build_data(); gx(); night()
    LOOKS['door']=dict(c=dict(LOOKS['lamp']['c'],gold='6B4A14',yellow='C48A1E',wall='14161E',shade='1A1408',win='905418',black='08080C'),sky=LOOKS['lamp']['sky'],tone=(.86,.07,.09,0),ink=0.,txt=(PAPER,'#F2B632')); BUILD['doorway']=doorway
    make_look('asr',sun='#FFC98A',air='#4E5E92',accent=('red','#C2502F'),depth=.38,tone=(.66,.14,.24,0))                    # afternoon: warm light, violet-blue shade, red is what is for sale
    make_look('fajr',sun='#FFB59A',air='#3E5C8C',accent=('yellow','#F2B23A'),depth=.55,night=.12,tone=(.60,.16,.26,0))      # first light: everything sinks into the blue, only the lorry keeps its yellow
    BUILD.update(market=market,harbour=harbour)
    for q in('asr','fajr'): use(q); model('sky_'+q,sky_of(q).mat(0),[MATS['gx_sky_'+q]],ao=False); done()
    use('asr'); flock('gull','black')
    for i in range(8): rich(f'rider{i}',join([worker('ride',ph=2*math.pi*i/8),bicycle('red2',load='yellow')]),ao=False)
    walkers('man',.62,thobe=False,bag=True); done(); use('fajr'); rich('load',join([container('orange').at(0,-.42,0),tube([(-.4,0,0),(0,.35,0),(.4,0,0)],.008,5).mat(G('black'))]),ao=False); rich('rope',cyl(.008,1.,.001,6).mat(G('black')),ao=False); done()
def m1(t,t0):
    q=t-t0; v=lookcam('market','asr',(.25+.10*q,.92,3.35-.16*q),(-.02,.93,-2),52,haze=.035,hz=5.); v.add(D['sky_asr'],np.eye(4)); sun_cut(v,(-.15,0,0),(.62,.60,.28),dim=(.40,.44,.68),warm=(1.06,1.02,.94),zmax=16.)
    M_=T(-1.15+.42*q,0,.75-.10*q)@RY(.16); n=f'rider{int(q*7)%8}'; v.add(D[n],M_); shade_of(v,n,M_,SUNM,.018,look='asr'); M_=T(.95-.30*q,0,-.35)@RY(math.pi); n=walk('man',q,.9); v.add(D[n],M_); shade_of(v,n,M_,SUNM,.018,look='asr'); fly(v,t,'gull',(.1,2.9,-4.5),9,(1.5,.25)); return v
def m2(t,t0):
    q=t-t0; v=lookcam('harbour','fajr',(-.55+.14*q,1.25,6.4-.12*q),(-.15,1.45,-2),46,haze=.045,hz=8.); v.add(D['sky_fajr'],np.eye(4)); fly(v,t,'gull',(1.3,3.1,-1.5),12,(2.6,.45),s=1.5); x=-1.45+.06*math.sin(q*1.3); y=2.35-.16*q; v.add(D['load'],T(x,y,-1.0)@RZ(.02*math.sin(q*1.3))); v.add(D['rope'],T(x,y+.35,-1.0)@S(1,4.28-y-.35,1)); M_=T(-.6+.35*q,0,2.35); n=walk('man',q,.8); return v
def m3(t,t0):
    q=t-t0; v=lookcam('doorway','door',(.75-.10*q,2.75-.05*q,4.6-.12*q),(.62,.72,-.35),46); window_light(v,(-.12,1.05,-1.6),(.675,0,0),(0,1.05,0),DD,dim=(.42,.42,.55),warm=(2.3,2.35,2.2),zmax=30.); return v
for i,f in enumerate((m1,m3,m2)): SHOTS.append(dict(t0=i*4.-PRE,t1=i*4.+4-PRE,f=(lambda t,f=f,i=i:f(t,i*4.-PRE)),tr='cut',d=0,c=None))
