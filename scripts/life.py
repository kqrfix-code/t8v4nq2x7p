"""Life: what fills a world, and where its colours come from.
 make_look(...)   colours from causes (the sun, the air, the one important thing), never from a picture
 things           bicycle cart stall crate barrel sacks bench ac_unit dish tank laundry cable_lamps sign crane container ship bollard truck birds ...
 people at work   worker('carry'|'push'|'ride'|'talk'|'lean'|'sweep')      all are dark cut-outs without a face
 rule of fullness three depths in every picture: something cut by the frame in front, the hero in the middle, at least two layers behind. Small things gather where the light is; a third of the picture stays quiet for the words"""
from looks import *
import looks
from looks import _limb,_polys
_h=lambda c:np.array([int(c.lstrip('#')[i:i+2],16) for i in(0,2,4)],float)/255
_x=lambda a:'%02X%02X%02X'%tuple(int(round(max(0,min(1,q))*255)) for q in a)
LOCAL=dict(black='#23232A',cream='#F2E6CC',yellow='#E8B23A',red='#B4482F',blue='#3C6E9A',green='#5E7F55',orange='#D67A36',sky='#A9C2CC',sand='#D9BC8C',brown='#7A5236',navy='#2A3A58',red2='#7E3326',gold='#C9942E',steel='#7C8894',win='#2A3650',win2='#3A4660',wall='#D8C6A2',ground='#B9A98C',shade='#2A2C38')   # what things are made of, in white light
def make_look(name,sun='#FFD9A0',air='#5A6E9A',accent=('yellow','#F2A92E'),depth=.45,night=0.,sky=None,tone=(.60,.17,.24,0),lit='#FFC95A',**local):
    """sun: colour of the light. air: colour of the shade, what the sky throws back. depth 0..1: how far things sink into the air (evening more, noon less). night 0..1. accent: the ONE thing that keeps its full colour. local: a material of this story, e.g. wall='#A0522D'"""
    s,a=_h(sun),_h(air); s=s/s.max(); c={}
    for k,q in {**LOCAL,**local}.items():
        v=_h(q); l=v@(.3,.59,.11); tint=a*(l/max(a@(.3,.59,.11),.05)); tint=np.clip(tint,0,1); w=depth*(.55 if k not in('black','shade','navy') else .8); warm=max(0.,min(1.,(v[0]-v[2])*2.)); v=(v*(1-w)+tint*w)*(.35+.65*s); v[1]*=1-.27*w*warm; v[0]*=1+.06*w*warm; v=v*(1-.72*night)+a*.10*night; c[k]=_x(v)
    c['shade']=_x(_h('#'+c['ground'])*.30+a*.16); c[accent[0]]=accent[1].lstrip('#')
    for k,sat,top in(('red',.44,.50),('red2',.46,.38),('orange',.50,.64)): # reds stay brick, never signal red: the light and the tone curve still push them up
        if k in c: v=_h('#'+c[k]); m=max(v.max(),1e-3); lo=m*(1-sat); v=np.where(v<lo,lo+(v-lo)*.2,v) if v.min()<lo else v; c[k]=_x(v*min(1.,top/m))
    if night>.3: c['win'],c['win2']=lit.lstrip('#'),_x(_h(lit)*(.95,.68,.45))
    hz=_x(s*(.95,.86,.78)+a*.06); LOOKS[name]=dict(c=c,sky=sky or ((-2,'#'+hz),(5,'#'+_x(_h(hz)*.62+a*.40)),(14,'#'+_x(a*1.18+.05)),(30,'#'+_x(a*.95))),tone=tone,ink=0.,txt=(PAPER,'#F2B53A') if night>.3 or l<.3 else ('#1B1D26','#'+c['red2'])); return LOOKS[name]
# ---------------------------------------------------------------- people doing something
def worker(what='carry',h=.62,k='black',rim=None,flip=False,ph=.8,thobe=False,look=False):
    if what=='carry': S_=so.unary_union([person_shape('walk',ph,coat=False),shapely.affinity.rotate(shapely.affinity.scale(sg.Point(0,0).buffer(1,20),.17,.085,origin=(0,0)),14,origin=(0,0)).buffer(0)]) ; S_=so.unary_union([person_shape('walk',ph,coat=False),shapely.affinity.translate(shapely.affinity.rotate(shapely.affinity.scale(sg.Point(0,0).buffer(1,20),.175,.085,origin=(0,0)),12,origin=(0,0)),-.075,.915),_limb((.0,.775,.034),(.085,.86,.026),(.02,.95,.02))])
    elif what=='push': S_=so.unary_union([shapely.affinity.rotate(person_shape('walk',ph,coat=False),-9,origin=(0,0)),_limb((.10,.75,.034),(.20,.62,.026),(.34,.55,.02))])
    elif what=='ride': a=ph; f=lambda q:(.045*math.sin(q)+.02,.155+.045*math.cos(q)); S_=so.unary_union([_limb((-.10,.43,.052),(.11,.36,.04),(*f(a),.024),(f(a)[0]+.045,f(a)[1]-.01,.016)),_limb((-.10,.43,.052),(.09,.38,.04),(*f(a+math.pi),.024),(f(a+math.pi)[0]+.045,f(a+math.pi)[1]-.01,.016)),sg.Polygon([(-.15,.42),(-.04,.42),(.09,.70),(-.03,.74)]).buffer(.024),_limb((.04,.70,.034),(.12,.58,.026),(.235,.53,.02)),_limb((.05,.73,.036),(.095,.80,.028)),shapely.affinity.translate(shapely.affinity.scale(sg.Point(0,0).buffer(1,20),.050,.062,origin=(0,0)),.115,.845)])
    elif what=='talk': S_=so.unary_union([person_shape('stand',thobe=thobe,coat=False),_limb((.098,.775,.034),(.17,.66,.026),(.26,.72,.02))])
    elif what=='lean': S_=shapely.affinity.rotate(person_shape('stand',thobe=thobe,coat=False),7,origin=(0,0))
    else: S_=so.unary_union([person_shape('stand',coat=False),_limb((.30,.02,.012),(.02,.70,.010)),_limb((.098,.775,.034),(.16,.62,.026),(.07,.60,.02)),sg.Polygon([(.24,.0),(.38,.0),(.33,.07),(.28,.07)])])
    S_=shapely.affinity.scale(S_.buffer(.003).buffer(-.003),-h if flip else h,h,origin=(0,0)); f=lambda q,z,m:[extrude([(np.array(p.exterior.coords)[:-1][::(-1 if not p.exterior.is_ccw else 1)],[np.array(i.coords)[:-1] for i in p.interiors])],.004,(0,0)).at(0,0,z).mat(G(m)) for p in _polys(q) if p.area>1e-5]
    g=f(S_,0,k)
    if rim: g+=f(S_.difference(shapely.affinity.translate(S_,-.012 if not flip else .012,-.004)).buffer(-.0008),.006,rim)
    return join(g)
def bicycle(k='black',rack=True,load=None): # .60 long, faces +x
    R_=.122; w=lambda x:[lathe([[(R_-.009,-.005),(R_,-.005)],[(R_,-.005),(R_,.005)],[(R_,.005),(R_-.009,.005)],[(R_-.009,.005),(R_-.009,-.005)]],30).tf(T(x,R_,0)@RX(math.pi/2)).mat(G('black'))]+[tube([(x-math.cos(a)*R_*.95,R_-math.sin(a)*R_*.95,0),(x+math.cos(a)*R_*.95,R_+math.sin(a)*R_*.95,0)],.0016,4).mat(G('steel')) for a in np.linspace(0,math.pi,7)[:-1]]
    a,b,c,d,e=(-.185,R_),(-.035,.115),(-.085,.275),(.125,.285),(.185,R_); t=lambda p,q,r=.0065:tube([(*p,0),(*q,0)],r,7).mat(G(k)); g=w(-.185)+w(.185)+[t(a,b),t(a,c),t(b,c),t(c,d),t(b,d),t(d,e),t((.125,.285),(.115,.335)),slab(.075,.014,.035,'black').at(-.092,.292,0),tube([(.115,.335,-.06),(.135,.34,0),(.115,.335,.06)],.006,6).mat(G('black')),cyl(.024,.008,.002,14).tf(T(-.035,.115,-.004)@RX(math.pi/2)).mat(G('steel'))]
    if rack: g+=[slab(.15,.007,.07,'black').at(-.20,.265,0),t((-.185,R_),(-.24,.262),.004)]
    if load: g+=[slab(.15,.11,.12,load).at(-.205,.325,0),slab(.155,.012,.125,'cream').at(-.205,.335,0)]
    return join(g)
def cart(load=('orange','green','red'),seed=0): r=random.Random(seed); return join([slab(.62,.035,.34,'brown').at(0,.24,0)]+[slab(.62,.05,.012,'brown').at(0,.28,s*.165) for s in(-1,1)]+[slab(.012,.05,.34,'brown').at(s*.305,.28,0) for s in(-1,1)]+[wheel(.12,'brown',8).at(.10,.12,s*.19) for s in(-1,1)]+[tube([(-.30,.25,s*.12),(-.52,.34,s*.12)],.010,6).mat(G('brown')) for s in(-1,1)]+[slab(.018,.24,.018,'brown').at(-.24,.12,s*.12) for s in(-1,1)]+[sphere(r.uniform(.026,.036),8,6).at(-.26+.058*i+r.uniform(-.01,.01),.285+.04*(j%2==0),-.12+.06*j).mat(G(load[(i*len(load))//10])) for i in range(10) for j in range(5)])
def crate(k='brown',w=.20,h=.15,d=.16): return join([slab(w,h,d,k)]+[slab(w+.006,.018,d+.006,'sand').at(0,y,0) for y in(-h*.36,h*.0,h*.36)]).at(0,h/2,0)
def barrel(k='brown',h=.24): return join([lathe([[(0,0),(.070,0),(.088,h/2),(.070,h),(0,h)]],20).mat(G(k))]+[lathe([[(q+.002,y-.007),(q+.004,y+.007)]],20).mat(G('steel')) for y,q in((h*.18,.079),(h*.82,.079))])
def sacks(n=6,seed=0,k='sand'): r=random.Random(seed); o=[]; [o.append(rbox(.19,.085,.13,.035,3).tf(T(-.21+.20*(i%3)+(.10 if i>=3 and i<5 else 0)+(.20 if i==5 else 0),.045+.082*(0 if i<3 else 1 if i<5 else 2),r.uniform(-.02,.02))@RY(r.uniform(-.25,.25))).mat(G(k if i%3 else 'cream'))) for i in range(min(n,6))]; return join(o)
def stall(w=.95,k='red',goods=('orange','yellow','green','red'),seed=0): # a table of goods under a striped cloth
    r=random.Random(seed); g=[slab(w,.03,.42,'brown').at(0,.27,0),slab(w,.24,.012,'navy').at(0,.14,.19)]+[slab(.018,.92,.018,'black').at(sx*w*.48,.46,sz*.21) for sx in(-1,1) for sz in(-1,1)]; n=8
    g+=[surf(np.array([[(-w*.55+w*1.1*i/n,.98,-.25),(-w*.55+w*1.1*(i+1)/n,.98,-.25)],[(-w*.55+w*1.1*i/n,.84,.36),(-w*.55+w*1.1*(i+1)/n,.84,.36)]])).mat(G(k if i%2 else 'cream')) for i in range(n)]+[slab(w*1.1/n,.05,.008,k if i%2 else 'cream').at(-w*.55+w*1.1*(i+.5)/n,.815,.36) for i in range(n)]
    for b in range(4):
        x=-w*.36+w*.24*b; g.append(slab(w*.21,.05,.30,'sand').tf(T(x,.315,.02)@RX(.22))); g+=[sphere(r.uniform(.022,.030),7,5).at(x-w*.075+w*.05*i,.350+.028*(1-j/3.)-.01,-.09+.065*j).mat(G(goods[b%len(goods)])) for i in range(4) for j in range(4)]
    return join(g)
def bench(k='brown'): return join([slab(.62,.018,.05,k).at(0,.155,z) for z in(-.06,0,.06)]+[slab(.62,.045,.014,k).at(0,y,-.10) for y in(.22,.29)]+[slab(.02,.16,.16,'black').at(s*.26,.08,0) for s in(-1,1)]+[slab(.02,.17,.02,'black').at(s*.26,.23,-.11) for s in(-1,1)])
def ac_unit(k='steel'): return join([slab(.20,.13,.10,k),cyl(.046,.006,.001,18).tf(T(.03,0,.05)@RX(math.pi/2)).mat(G('black'))]+[slab(.045,.006,.004,'black').at(-.065,-.035+.022*i,.052) for i in range(4)])
def dish(k='cream'): return join([lathe([[(0,0),(.05,.008),(.095,.030)]],20).tf(RX(1.0)).at(0,.14,.02).mat(G(k)),slab(.012,.14,.012,'black').at(0,.07,0)])
def tank(k='steel'): return join([cyl(.13,.24,.01,22).at(0,.12,0).mat(G(k)),lathe([[(.13,.36),(.04,.40),(0,.40)]],20).mat(G(k))]+[slab(.02,.12,.02,'black').at(x,.06,z) for x in(-.08,.08) for z in(-.08,.08)])
def laundry(a,b,n=7,seed=0,cols=('cream','blue','red','cream','yellow','steel')): # a line of washing between two points
    r=random.Random(seed); a,b=np.array(a,float),np.array(b,float); f=lambda u:a+(b-a)*u-np.array([0,.16*4*u*(1-u),0]); d=(b-a)/np.linalg.norm(b-a); o=[tube([tuple(f(u)) for u in np.linspace(0,1,12)],.004,5).mat(G('black'))]
    for i in range(n): u=(i+.7)/(n+.4); p=f(u); w,h=r.uniform(.10,.17),r.uniform(.14,.27); q=d*w/2; o.append(surf(np.array([[tuple(p-q),tuple(p+q)],[tuple(p-q*.96-(0,h,0)),tuple(p+q*.96-(0,h*r.uniform(.9,1.),0))]])).mat(G(r.choice(cols))))
    return join(o)
def cable_lamps(a,b,n=9,sag=.25,k='win'): a,b=np.array(a,float),np.array(b,float); f=lambda u:a+(b-a)*u-np.array([0,sag*4*u*(1-u),0]); return join([tube([tuple(f(u)) for u in np.linspace(0,1,16)],.004,5).mat(G('black'))]+[sphere(.024,10,8).at(*(f((i+.5)/n)-(0,.035,0))).mat(G(k)) for i in range(n)])
def sign(word,w=.8,h=.17,k='navy',ink='cream'): # a shop's own name on a board
    g,l=text3d(word,h*.62,.006,wght=700,mats=(0,0)); s=min(1.,w*.86/max(l,1e-3)); g=g.tf(S(s,s,1)); y=(g.P[:,1].max()+g.P[:,1].min())/2; return join([slab(w,h,.02,k),g.at(0,-y,.011).mat(G(ink))])
def container(k='red',L_=1.1): return join([slab(L_,.42,.40,k).at(0,.21,0)]+[slab(.010,.36,.006,'shade').at(-L_/2+.06+(L_-.12)*i/13,.21,.202) for i in range(14)]+[slab(L_+.008,.022,.408,k).at(0,y,0) for y in(.011,.409)])
def crane_(h=4.2,arm=3.4,k='red'): # a dock crane: legs, cabin, lattice arm to +x. The hook hangs from (arm,h)
    g=[slab(.09,h*.62,.09,k).at(x,h*.31,z) for x in(-.42,.42) for z in(-.42,.42)]+[slab(.93,.07,.07,k).at(0,h*y,z) for y in(.22,.62) for z in(-.42,.42)]+[slab(.07,.07,.93,k).at(x,h*y,0) for y in(.22,.62) for x in(-.42,.42)]+[slab(.5,.36,.42,'cream').at(.05,h*.70,0),slab(.012,.16,.30,'navy').at(.306,h*.72,0),slab(.55,.26,.40,'steel').at(-.55,h*.70,0)]
    n=16; f=lambda u,y:(-.1+(arm+.1)*u,h*.76+(h*.24)*u+y*(1-.75*u))
    for z in(-.07,.07): g+=[tube([(*f(0,y),z),(*f(1,y),z)],.014,5).mat(G(k)) for y in(0,.22)]+[tube([(*f(i/n,.22*(i%2)),z),(*f((i+1)/n,.22*((i+1)%2)),z)],.009,4).mat(G(k)) for i in range(n)]
    return join(g+[tube([(-.75,h*.98,0),(-.1,h*.80,0)],.016,6).mat(G(k)),tube([(-.75,h*.98,0),(*f(.9,.05),0)],.006,4).mat(G('black'))])
def cargo_ship(L_=9.,hull='navy',band='red'): # side on, bow to +x, water at y=0
    P=[(-L_/2,.0),(-L_/2-.10,1.0),(L_/2-.9,1.0),(L_/2-.2,1.28),(L_/2+.45,1.32),(L_/2-.05,.0)]; g=[extrude([(np.array(P),[])],1.5,(0,0)).at(0,0,-.75).mat(G(hull)),extrude([(np.array([(-L_/2-.004,.0),(-L_/2-.024,.17),(L_/2+.03,.17),(L_/2-.05,.0)]),[])],1.52,(0,0)).at(0,0,-.76).mat(G(band)),slab(L_*.78,.03,1.5,'cream').at(-.2,1.01,0)]
    x=-L_/2+.75; g+=[slab(1.0,.42*(4-i)/4+.14,1.3-.1*i,'cream').at(x-.03*i,1.14+.30*i,0) for i in range(4)]+[slab(.9,.09,1.34,'navy').at(x+.02,1.22+.30*i,0) for i in range(1,4)]+[lathe([[(.17,0),(.15,.5)],[(.15,.5),(0,.5)]],20).at(x-.35,2.25,0).mat(G('red')),cyl(.02,.8,.002,8).at(x+.2,2.2,0).mat(G('black'))]
    r=random.Random(5); [g.append(container(r.choice(('red','blue','orange','green','steel','yellow'))).at(-1.9+1.14*i,1.03+.43*j,.42)) for i in range(5) for j in range(r.choice((1,2,3)))]; return join(g)
def bollard(): return lathe([[(.07,0),(.05,.03),(.045,.14),(.075,.17),(.07,.21),(0,.22)]],18).mat(G('black'))
def truck_(k='yellow',load=None): # a flat lorry, faces +x, 1.9 long
    g=[slab(1.9,.05,.50,'black').at(0,.19,0),slab(.42,.46,.54,k).at(.72,.44,0),slab(.012,.17,.46,'navy').at(.932,.52,0),slab(.22,.16,.545,'navy').at(.76,.52,0),slab(1.36,.03,.56,'brown').at(-.22,.235,0)]+[cyl(.115,.08,.01,20).tf(T(x,.115,s*.24-.04)@RX(math.pi/2)).mat(G('black')) for x in(-.68,-.42,.68) for s in(-1,1)]+[cyl(.05,.086,.004,14).tf(T(x,.115,s*.24-.043)@RX(math.pi/2)).mat(G('steel')) for x in(-.68,-.42,.68) for s in(-1,1)]+[slab(.012,.05,.09,'win').at(.936,.28,s*.18) for s in(-1,1)]
    if load: g.append(container(load,1.1).tf(T(-.22,.25,0)@S(1.12,1.05,1.2)))
    return join(g)
def bird(ph=0.,s=.10): a=.5*math.sin(ph); return join([surf(np.array([[(-.10*s,0,0),(q*s*.5,abs(q)*s*math.sin(a)*.9+.0,0),(q*s,abs(q)*s*math.sin(a*1.5),0)],[(.10*s,-.05*s,0),(q*s*.5,abs(q)*s*math.sin(a)*.9-.07*s,0),(q*s,abs(q)*s*math.sin(a*1.5)-.01*s,0)]])) for q in(-1,1)])
def flock(name='bird',k='black',n=8): [model(f'{name}{i}',bird(2*math.pi*i/n).mat(0),[G(k)],ao=False) for i in range(n)]
def fly(v,t,name,c,n=9,R=(1.6,.3),speed=.35,s=1.,seed=0): # a loose flock turning round a point
    r=random.Random(seed)
    for i in range(n): a=r.uniform(0,6.28)+t*speed*r.uniform(.8,1.2); q=r.uniform(.5,1.); v.add(D[f'{name}{int(t*9+i*3)%8}'],T(c[0]+R[0]*q*math.cos(a),c[1]+R[1]*math.sin(a*1.7+i),c[2]+.5*q*math.sin(a))@S(s*r.uniform(.8,1.2)))
def roofs(x0,x1,z,seed=0,h=(1.6,3.2),k=('wall','sand','cream')): # a far line of ordinary roofs with their tanks and dishes: no picture stands alone in front of nothing
    r=random.Random(seed); x=x0; o=[]
    while x<x1:
        w,q=r.uniform(.8,1.6),r.uniform(*h); o.append(slab(w,q,.9,r.choice(k)).at(x+w/2,q/2,z)); o+=[slab(.12,.18,.01,'win').at(x+w*(i+.5)/3,q-.32-.42*j,z+.456) for i in range(3) for j in range(int(q/.55)) if r.random()<.8]; a=r.random(); o.append((tank() if a<.4 else dish() if a<.7 else slab(.25,.22,.3,'sand').at(0,.11,0)).at(x+w*r.uniform(.25,.75),q,z)); x+=w+r.choice((0,0,.12))
    return join(o)
# ---------------------------------------------------------------- a whole person as one black shape, for a lit door or window
def sp(P,n=14): # smooth closed line through the points
    P=np.array(P,float); N=len(P); o=[]
    for i in range(N):
        a,b,c,d=P[i-1],P[i],P[(i+1)%N],P[(i+2)%N]
        for t in np.linspace(0,1,n,endpoint=False): o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o)
def el(x,y,a,b,r=0,n=40): u=np.linspace(0,2*np.pi,n,endpoint=False); c,s=math.cos(math.radians(r)),math.sin(math.radians(r)); X,Y=a*np.cos(u),b*np.sin(u); return np.stack([x+X*c-Y*s,y+X*s+Y*c],1)
BODY=dict(
 coat=[sp([(-5,81.5),(-11,78.4),(-13.8,71),(-14.6,59),(-13.8,50),(-11.6,46.6),(-11,37),(-12.8,19.5),(-6,18),(0,17.4),(6,18),(12.8,19.5),(11,37),(11.6,46.6),(13.8,50),(14.6,59),(13.8,71),(11,78.4),(5,81.5)]),
   np.array([(-8.8,21),(-1.2,21),(-2.2,3),(-7.6,3)]),np.array([(1.4,21),(8.8,21),(8.4,3),(3.2,3)]),el(-6.2,2.2,4.3,2.1,8),el(7.2,2.2,4.3,2.1,-8),el(.3,86.6,4.1,5.2),sp([(-5.8,78),(-6.2,83.2),(-2,85),(3,85),(6.4,82.8),(6,78)]),el(.3,90.2,9.,1.65,-5),sp([(-4.9,90),(-4.9,95.4),(-2.6,97.2),(.4,96.1),(3.6,97),(5.3,94.8),(5.2,89.6)])],
 thobe=[sp([(-6,81),(-11.4,77),(-13.8,69),(-14.4,57),(-13.6,45.4),(-11.2,44.4),(-10.4,48),(-10.2,30),(-11.4,3.6),(-5,2.4),(0,2.),(5,2.4),(11.4,3.6),(10.2,30),(10.4,48),(11.2,44.4),(13.6,45.4),(14.4,57),(13.8,69),(11.4,77),(6,81)]),el(-5,1.6,3.9,1.5),el(5.4,1.6,3.9,1.5),
   sp([(0,97.4),(-4,96.2),(-5.8,91.6),(-6.5,85.6),(-8.4,79.8),(-13,72.6),(-6.4,69.6),(0,66.6),(6.4,69.6),(13,72.6),(8.4,79.8),(6.7,85.6),(6.1,91.6),(4.2,96.2)])])
def silhouette(kind='coat',h=.62,k='black',flip=False): # the same drawing as one black shape: against a lit door, a window, a far light. cast(it,d) gives its long shadow
    S_=so.unary_union([sg.Polygon(p).buffer(0) for p in BODY[kind]]).intersection(sg.box(-99,0,99,120)); s=h/100.; S_=shapely.affinity.scale(S_,-s if flip else s,s,origin=(0,0)); return join([extrude([(np.array(p.exterior.coords)[:-1][::(1 if p.exterior.is_ccw else -1)],[np.array(q.coords)[:-1] for q in p.interiors])],.004,(0,0)) for p in _polys(S_) if p.area>1e-6]).mat(G(k))
