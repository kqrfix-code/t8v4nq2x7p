"""Nine finished pictures, one per idea: angle + look + hard light. Copy the way of working, not the picture."""
from data import *
from looks import *
import looks
def reg(n,fn): BUILD[n]=fn
def flat(name,parts,look,key=(-5,6,6),kp=260,fill=30,amb=.5): # simple light for flat faces: one side brighter than the other
    g=flatworld(name,parts,[area(key,(0,.8,0),1.5,1.5,'#FFF6E8',kp),area((6,5,6),(0,.5,0),3,3,'#FFF6E8',fill)],amb); done(); return g
def ground(k='ground',w=60,z0=-32,z1=9,x=0): return floor_(w,z1-z0).at(x,0,(z0+z1)/2).mat(G(k))
# 1 a wall of windows, straight on
def s_wall():
    use('teal'); g=[]; x=-3.4
    for i,(w,c,b,win_,fh,tr) in enumerate(((1.5,3,.5,(.30,.42),.66,'steel'),(1.25,2,.2,(.40,.40),.62,None),(1.7,3,.7,(.36,.44),.70,'steel'),(1.2,3,.1,(.24,.46),.68,None),(1.5,3,.5,(.34,.40),.64,'steel'))): g.append(facade(w,7,c,40+i,'black' if i%2 else 'navy',fh,.62,'blue',b,win_,(3,2) if i%2 else (2,2),trim=tr,off='green').at(x+w/2,-.5,0)); x+=w+.03
    return flat('wall_',{'a':join(g)},'teal',kp=300)
# 2 noon from above: the sun cuts the corner in two
def s_noon():
    use('noon'); m=facade(2.6,4,5,3,'wall',.66,0,'black',.55,(.24,.44),(2,2),1.8,'cream','win',False); r=facade(3.0,4,6,8,'wall',.66,0,'black',.5,(.24,.44),(2,2),1.8,'cream','win',False).tf(RY(-math.pi/2)); l=facade(3.4,5,6,9,'cream',.66,0,'black',.6,(.24,.44),(2,2),1.5,'cream','win',False).tf(RY(math.pi/2))
    g=[r.at(3.15,0,.3),m.at(.9,0,-2.1),l.at(-2.5,0,.2),slab(2.7,.16,1.9,'steel').at(.9,2.95,-3.0),slab(2.3,.30,1.5,'navy').at(.9,3.15,-3.0)]+[slab(.16,.42,.16,'cream').at(q,3.4,-2.9) for q in(.0,.8,1.7)]+[cyl(.03,.12,.004,8).at(q+d_,3.6,-2.9).mat(G('red')) for q in(.0,.8,1.7) for d_ in(-.04,.04)]
    g+=[awning(1.9,.55,.26,'yellow',8).at(.95,.82,-2.08),slab(1.9,.62,.02,'navy').at(.95,.33,-2.085),awning(1.7,.5,.24,'red',7).tf(RY(math.pi/2)).at(-2.48,.80,.5)]
    g+=[floor_(3.6,1.0).at(1.1,.012,-1.62).mat(G('cream')),floor_(.95,4.6).at(-2.0,.012,.6).mat(G('cream'))]+[floor_(.12,.8).at(-1.0+.24*i,.010,-.55).mat(G('cream')) for i in range(7)]
    T_=[(.35,-1.35),(1.0,-1.32),(1.65,-1.36),(2.3,-1.33),(-1.85,-.3),(-1.9,.35),(-1.84,1.0),(-1.9,1.65)]; o=[]
    for i,(x,z) in enumerate(T_): o+=[cafe().at(x,.012,z)]+[chair('orange').tf(T(x+.21*math.cos(a),.012,z+.21*math.sin(a))@RY(-a+math.pi)) for a in(i*.9,i*.9+2.6)]
    o+=[streetlamp(1.25,'black','win').at(x,0,z) for x,z in((-1.35,1.5),(-.05,-1.1))]; tr=[tube([(0,0,0),(.02,.55,0),(-.02,1.0,.02)],[.035,.026,.012],8).mat(G('black'))]; rr=np.random.RandomState(3)
    for _ in range(170): a,b=rr.uniform(0,2*math.pi),math.acos(rr.uniform(-1,1)); q=rr.uniform(.6,1.); tr.append(rbox(.09,.012,.075,.004,1).tf(T(.42*q*math.sin(b)*math.cos(a),1.12+.38*q*math.cos(b),.42*q*math.sin(b)*math.sin(a))@RY(a)@RX(rr.uniform(-1,1))).mat(G('yellow' if rr.uniform()<.75 else 'gold')))
    o.append(join(tr).at(-.75,0,-1.25)); P=[person(.36,k,pose=p,umbrella=u,hat=h,flip=f).tf(T(x,.012,z)@RY(.25)) for k,p,u,h,f,x,z in(('black','walk',True,False,False,-.2,-.1),('black','stand',False,True,False,-1.25,.45),('navy','walk',False,False,True,.9,.35),('black','stand',False,False,False,-1.1,.55),('black','walk',False,True,False,.55,1.0))]
    sd=(1.,-.95,.55); q=join(o+P); done(); use('noon'); sh=cast(q,sd,.016); return flat('noon_',{'ground':ground('ground'),'b':join(g),'o':q,'sh':sh},'noon',key=(-6,7,5),kp=420)
# 3 one lamp, two empty chairs, a corner
def s_lamp():
    use('lamp'); g=[slab(3.2,4.2,.1,'green').at(-1.72,2.1,-1.0),slab(3.4,4.2,.1,'red').tf(T(-.12,2.1,-1.0)@RY(.62)@T(1.7,0,0)),slab(2.6,4.2,1.2,'navy').at(-3.6,2.1,-.5)]; R_=T(-.12,0,-1.0)@RY(.62)
    g+=[window(.42,.62,'blue',1,(2,2),'navy',thing=False).tf(R_@T(1.0,2.65,.055)),slab(.52,1.35,.03,'navy').tf(R_@T(1.35,.68,.05)),slab(.40,.5,.02,'blue').tf(R_@T(1.35,1.0,.07)),slab(3.4,.05,.09,'cream').tf(R_@T(1.7,1.72,.05))]+[slab(.07,.9,.05,'red2').at(-2.31,.45,-.3)]
    g+=[floor_(5.4,1.35).at(-.2,.02,-.25).mat(G('sand'))]; o=[cafe('orange').at(-.95,.02,-.35),chair('yellow').tf(T(-1.24,.02,-.33)),chair('yellow').tf(T(-.66,.02,-.33)@RY(math.pi)),streetlamp(1.75,'navy').at(-.32,.02,.05)]
    P=[person(.62,'navy','orange',pose='sit',hat=True).at(-1.25,-.0,-.32),person(.62,'navy','orange',pose='sit',flip=True).at(-.64,-.0,-.32)]; q=join(o+P); sh=cast(q,(-.35,-1.,-.10),.026); return flat('lamp_',{'ground':ground('ground').at(0,-.001,0),'b':join(g),'o':q,'sh':sh},'lamp',key=(1.5,4,5),kp=300)
# 4 sunset walk by the water, one vanishing point
def s_ember():
    use('ember'); g=[]; z=2.2
    for i,(d,h) in enumerate(((3.6,4),(3.0,3),(3.8,4),(3.0,3),(4.0,3),(5.0,3))): g.append(facade(d,h,int(d*1.6),i,'wall',.74,0,'navy',0,(.26,.44),(1,1),2.4,'red','navy',False).tf(T(2.35,0,z-d/2)@RY(-math.pi/2))); z-=d+.8
    g+=[slab(.12,.95,34,'sand').at(1.75,.47,-13),slab(.22,.09,34,'red').at(1.75,.98,-13)]+[slab(.02,.95,.05,'navy').at(1.68,.47,1.5-1.5*i) for i in range(18)]
    L_=[streetlamp(2.1,'black','cream').at(-.75,0,1.0-2.5*i) for i in range(11)]; f=[slab(.012,.42,.012,'black').at(-1.75,.21,2-.16*i) for i in range(150)]+[slab(.03,.03,26,'black').at(-1.75,y,-10) for y in(.08,.42)]
    P=[person(.60,'black',pose='walk',umbrella=False,ph=2.4).tf(T(.85,0,-4.2)@RY(.35))]; sh=cast(join(L_+P),(1.,-.62,-.04),.004); done(); use('ember'); w=floor_(60,60).at(-31.75,-.12,-25).mat(G('steel')); hill=ridge(-31,.9,60,5,'gx_ember_navy'); return flat('ember_',{'ground':ground('ground',4.0,-30,8,0),'w':w,'hill':hill,'b':join(g),'o':join(L_+f+P),'sh':sh},'ember',key=(-8,3.2,3),kp=520)
# 5 a flat yellow evening, seen from the roof across
def s_saf():
    use('saffron'); g=[facade(2.6,6,3,6,'wall',.72,.42,'navy',0,(.34,.46),(1,2),2.6,'steel','navy').tf(T(1.55,0,.6)@RY(-math.pi/2)),facade(3.4,6,4,11,'navy',.72,.5,'black',0,(.34,.46),(1,2),2.4,'steel','navy').at(3.3,0,-.7)]+[awning(1.1,.5,.2,'navy',5).tf(T(1.53,.80,.75)@RY(-math.pi/2)),plane(.85,.5).tf(T(1.535,.38,.75)@RY(-math.pi/2)).mat(G('win2'))]
    c=car('yellow').tf(T(-1.15,0,.75)@RY(-1.05)); o=[streetlamp(1.5,'navy').at(-1.55,0,-.75),c]+[slab(.012,.30,.012,'black').tf(T(-.35+.10*i,.15,1.95-.13*i)) for i in range(15)]+[tube([(-.35,.30,1.95),(1.05,.30,.13)],.009,6).mat(G('black'))]
    P=[person(.62,'navy','orange',pose='walk',umbrella=True,ph=.9).tf(T(-.35,0,-.35)@RY(-.5)),person(.62,'navy',pose='stand',hat=True).tf(T(1.25,0,1.15)@RY(-.7))]; q=join(o+P); sh=cast(q,(.9,-.8,.75),.004); road=join([floor_(60,60).at(0,.0,0).mat(G('ground'))]); dark=surf(np.array([[(-9,.002,4.2),(9,.002,-1.2)],[(-9,.002,9),(9,.002,9)]])).mat(G('wall')); return flat('saf_',{'ground':road,'dark':dark,'b':join(g),'o':q,'sh':sh},'saffron',key=(-6,6,2),kp=420)
# 6 blue hour on an empty road
def s_blue():
    use('bluehour'); g=[slab(1.5,.95,7.4,'wall').at(-2.05,.52,-2.6),slab(2.3,.05,7.9,'cream').at(-1.95,1.02,-2.6),extrude([(np.array([(-1.05,0),(1.05,0),(.0,.62)]),[])],7.8,(0,0)).at(-1.95,1.045,-6.5).mat(G('red')),slab(1.9,.07,7.8,'cream').at(-1.95,.035,-2.6)]
    for i in range(6): z=.55-1.2*i; g+=[window(.34,.46,'win',i,(2,1),'navy',thing=False).tf(T(-1.295,.60,z)@RY(math.pi/2)),slab(.02,.72,.28,'navy').at(-1.29,.43,z-.52),slab(.05,.12,.24,'steel').at(-1.27,.24,z)]
    ln=[floor_(.05,30).at(x,.004,-12).mat(G('cream')) for x in(.55,)]+[floor_(.035,30).at(1.9,.004,-12).mat(G('red'))]+[floor_(.62,.03).at(-.55,.004,.4-1.2*i).mat(G('blue')) for i in range(6)]; PL=[(3.4,-4),(3.5,-9),(3.6,-14),(3.7,-20),(3.8,-27)]
    s_=[slab(.05,1.5,.05,'navy').at(.35,.75,-7.4),slab(1.05,.40,.06,'navy').at(.35,1.60,-7.4)]; c=car('navy').tf(T(1.25,0,-.9)@RY(math.pi/2)); P=person(.60,'black','win',pose='stand',hat=True).tf(T(-.75,.0,-1.1)@RY(.5)); hill=ridge(-30,1.0,70,6,'gx_bluehour_blue'); sh=cast(join([c,P]),(-1.,-.5,.35),.006); pp=[pole(2.2).at(x,0,z) for x,z in PL]+[wires(PL,2.2)]; return flat('blue_',{'ground':ground('ground'),'b':join(g),'l':join(ln),'o':join(s_+pp+[c,P]),'hill':hill,'sh':sh},'bluehour',key=(5,5,5),kp=380)
# 7 the room: the evening comes in through the blind
def s_room():
    use('room'); g=[slab(7.0,3.0,.06,'wall').at(1.5,1.5,-1.7),slab(7.0,.06,6,'wall').at(1.5,3.0,1.2),floor_(9,7).at(0,0,0).mat(G('ground'))]; W0_=-1.0 # window wall on the left, seen at an angle
    g+=[slab(.06,.82,4.0,'wall').at(W0_-1.0,.41,.1),slab(.06,.55,4.0,'wall').at(W0_-1.0,2.72,.1),slab(.06,1.7,1.0,'wall').at(W0_-1.0,1.6,-1.35),slab(.06,1.7,1.2,'wall').at(W0_-1.0,1.6,1.5)]+[slab(.12,.07,1.9,'brown').at(W0_-.97,y,.03) for y in(.82,2.44)]+[slab(.12,1.7,.07,'brown').at(W0_-.97,1.63,z) for z in(-.86,.03,.90)]
    g+=[slab(.02,.028,1.72,'black').at(W0_-.90,2.38-.055*i,.03) for i in range(13)]+[slab(1.5,.06,.62,'brown').at(.95,.74,-.9)]+[slab(.06,.74,.5,'black').at(x,.37,-.9) for x in(.28,1.62)]
    o=[slab(.30,.015,.21,'cream').tf(T(.8,.78,-.85)@RY(.2)),slab(.26,.012,.19,'cream').tf(T(1.0,.79,-.95)@RY(-.3)),cyl(.045,.10,.004,16).at(1.42,.77,-.78).mat(G('red')),tube([(.50,.77,-1.0),(.50,1.02,-1.0),(.60,1.10,-1.0)],.010,8).mat(G('black')),lathe([[(.085,0),(.03,.07),(0,.075)]],18).at(.62,1.03,-1.0).mat(G('yellow'))]; P=person(1.28,'black','orange',pose='sit',hat=True,flip=True).at(2.02,.06,-.80); ch=[slab(.42,.05,.42,'black').at(2.0,.38,-.82),slab(.05,.55,.40,'black').at(2.22,.66,-.82)]
    ot=[palm(2.6,i,'black').tf(T(x,-.2,z)@RY(math.pi/2)) for i,(x,z) in enumerate(((-6,-1.6),(-7.4,.4),(-9,-3.),(-6.6,1.5)))]+[slab(.2,.9,20,'black').at(-10,.35,0)]; sk=sky_of('room',0).tf(RY(math.pi/2)).at(-34,0,0); return flat('room_',{'b':join(g),'o':join(o+ch+[P]),'out':join(ot),'sky2':sk},'room',key=(-1,4,5),kp=260)
# 8 the far city through the haze
def s_haze():
    use('teal'); g=[]; r=random.Random(4)
    for l,(z,n,h0,h1) in enumerate(((-6,9,1.6,3.4),(-10,12,2.8,6.2),(-15,14,4.,9.),(-22,16,5.,13.))):
        for i in range(n): w=r.uniform(.9,1.7)*(1+l*.35); h=r.uniform(h0,h1)+2; g.append(tower(w,h,.8,900+l*50+i,(int(w*(7-l)),int(h*(4.6-l*.8))),.30).at((i-(n-1)/2)*(1.15+l*.62)+r.uniform(-.3,.3),-3.6,z))
    a=facade(2.6,6,2,77,'black',.95,.0,'navy',0,(.55,.72),(2,2),1.2,None,'navy',False).at(-3.0,-1.6,.6); w_=window(.72,.98,'win2',3,(2,2),'red',thing=False).at(-2.32,1.30,.63); P=person(.86,'black',pose='sit').at(-2.36,.80,.66); g.append(slab(80,2.2,.2,'black').at(0,-3.2,-5.3)); return flat('haze_',{'g':join(g),'a':a,'w':join([w_,P])},'teal',kp=160)
# 9 a stair, a door left open
def s_door():
    use('lamp'); g=[facade(5.6,3,5,21,'blue',1.5,.0,'navy',0,(.55,.9),(1,2),.6,'steel','navy',False).at(1.0,0,-1.2),slab(.95,1.62,.10,'black').at(-.55,1.22,-1.17),plane(.72,1.38).at(-.55,1.14,-1.115).mat(G('win')),slab(.38,1.38,.03,'red').tf(T(-.91,1.14,-1.10)@RY(-1.0)@T(.19,0,0)),slab(1.15,.10,.16,'steel').at(-.55,2.10,-1.12)]+[slab(.13,1.62,.16,'steel').at(x,1.22,-1.12) for x in(-1.09,-.01)]+[slab(1.4+.24*i,.15,.30,'steel').at(-.55,.375-.15*i+.0,-.95+.30*i) for i in range(3)]
    P=person(.95,'black','win',pose='bowed',bag=True).tf(T(-.45,.12,-.45)@RY(-.35)); bag_=slab(.30,.22,.10,'brown').at(.28,.115,-.15); sh=cast(join([P,bag_]),(.45,-1.,.85),.006); return flat('door_',{'ground':ground('ground'),'b':join(g),'o':join([P,bag_]),'sh':sh},'lamp',key=(-1,4,6),kp=260)
def build():
    build_library(); build_gis(); build_data(); gx(); night(); [reg(n,f) for n,f in(('wall',s_wall),('noon',s_noon),('lamp',s_lamp),('ember',s_ember),('saf',s_saf),('blue',s_blue),('room',s_room),('haze',s_haze),('door',s_door))]
    use('ember'); walkers('gent',.62,hat=True); done()
    for q,n in(('noon','noon'),('ember','ember'),('saffron','saf'),('bluehour','blue'),('teal','haze')): use(q); model('sky_'+q,sky_of(q).mat(0),[MATS['gx_sky_'+q]],ao=False); done()
def skyd(v,q): v.add(D['sky_'+q],np.eye(4))
def P1(t): v=lookcam('wall','teal',(.1,1.75,5.6),(.1,1.75,0),36); return v
def P2(t): v=lookcam('noon','noon',(-.25,3.7,3.3),(.0,.62,-1.0),50); skyd(v,'noon'); sun_cut(v,(-.25,0,.62),(-.42,.50,-.76),dim=(.20,.23,.36)); return v
def P3(t): v=lookcam('lamp','lamp',(-.2,1.15,4.9),(-.1,1.45,0),38); lamp_cone(v,(-.32,1.72,.05),(-.55,0,-.55),56); return v
def P4(t): v=lookcam('ember','ember',(.15,1.05,3.9),(.30,1.05,-3),48); skyd(v,'ember'); q=t-SHOTS[3]['t0']; M_=T(-.25+q*.62*.92*.55,0,-1.2)@RY(.12); n_=walk('gent',q,.55); v.add(D[n_],M_); shade_of(v,n_,M_,(1.,-.62,-.04),look='ember'); return v
def P5(t): v=lookcam('saf','saffron',(-3.2,4.4,4.6),(.15,.75,.1),40); return v
def P6(t): v=lookcam('blue','bluehour',(.15,.95,3.4),(-.05,.95,-3),50); skyd(v,'bluehour'); return v
def P7(t): v=lookcam('room','room',(.55,1.45,3.7),(.25,1.32,-1),50); window_light(v,(-1.95,1.63,.03),(0,0,.85),(0,.78,0),(1.,-.30,-.62),blind=.115,warm=(2.0,1.5,.8),dim=(.13,.32,.95),zmax=7.6); return v
def P8(t): v=lookcam('haze','teal',(-.2,1.5,5.2),(.35,1.75,-4),46,haze=.085,hz=8.); skyd(v,'teal'); return v
def P9(t): v=lookcam('door','lamp',(1.0,1.15,4.3),(.0,1.0,-1),42); window_light(v,(-.55,1.14,-1.11),(.36,0,0),(0,.69,0),(.45,-.62,.85),dim=(.24,.36,.62),warm=(1.2,1.1,.85),zmax=30.); return v
MOVE=((0,.35,0),(.25,-.15,-.2),(.25,0,-.25),(0,0,-.5),(.3,.2,0),(0,0,-.55),(.2,0,-.45),(.0,.25,-.3),(-.3,0,-.3))   # a slow drift of the lens in every shot
def moving(f,i,t0,d):
    def g(t): v=f(t); k=eio(t,t0-.3,t0+d+.3)-.5; m=np.array(MOVE[i]); v.eye=v.eye+m*k; v.at=v.at+m*k*(1. if i in(0,3,5) else .25); return v
    return g
L_=2.
for i,f in enumerate((P1,P2,P3,P4,P5,P6,P7,P8,P9)): SHOTS.append(dict(t0=i*L_-PRE,t1=i*L_+L_-PRE,f=moving(f,i,i*L_-PRE,L_),tr='cut',d=0,c=None))
