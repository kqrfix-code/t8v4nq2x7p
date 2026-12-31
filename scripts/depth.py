"""Depth: why a picture feels large and serious. The geometry of it, as tools.
 one_point(...)   the lens looks straight down the street; the vanishing point is put where the story needs it (vp in the picture, 0..1) by sliding the lens, so uprights stay upright
 two_point(...)   a corner: two faces run away from one near edge
 look_up(...)     three points, from the ground: power          look_down(...)  three points, from above: order
 recede(g,n,step) the same thing again and again to the horizon: the eye measures distance by it
 pen(v)           hatching on every shaded face and a line that is thick near and thin far
 Laws: the eye line sits at a man's eye (.58) unless there is a reason. One thing very near, cut by the frame. One small man for scale. Three values only per block: light face, middle face, hatched dark face. Detail dies with distance."""
from life import *
EYE=.58
def pen(v,hatch=.42,line=.85,col=(12,14,26)): v.hatch=hatch; v.ink=-line; v.inkcol=col; return v
def one_point(st,look,eye,vp=(.5,.45),fov=58,yaw=0.,**k): # eye in metres of the set; looks along -z
    v=lookcam(st,look,eye,(eye[0]+math.sin(yaw),eye[1],eye[2]-math.cos(yaw)),fov,**k); a=16/9; v.shift=((vp[0]-.5)*a,(vp[1]-.5)); return v
def two_point(st,look,eye,at,fov=50,horizon=.5,**k): v=lookcam(st,look,eye,(at[0],eye[1],at[2]),fov,**k); v.shift=(0,horizon-.5); return v
def look_up(st,look,eye,at,fov=74,**k): return lookcam(st,look,eye,at,fov,**k)
look_down=look_up
def vanish(v,d=(0,0,-1)): c=v.cam(); q=c[:3]+np.array(d,float)*1e4; x,y,z=v.project(q); return (x,y) if z>0 else None
def recede(g,n,step,first=(0,0,0)): return join([g.at(first[0]+step[0]*i,first[1]+step[1]*i,first[2]+step[2]*i) for i in range(n)])
# large things
def silo(r=.9,h=6.,k='wall',seg=48): # concrete, with the rings of its casting
    return join([lathe([[(r,0),(r,h)],[(r,h),(r+.03,h),(r+.03,h+.10),(0,h+.10)]],seg).mat(G(k))]+[lathe([[(r+.006,y-.008),(r+.006,y+.008)]],seg).mat(G('steel')) for y in np.arange(.6,h,.6)])
def gallery(L_,w=.9,h=.7,k='steel'): # a covered conveyor bridge along z
    n=int(L_/.8); return join([slab(w,h,L_,k),slab(w+.10,.05,L_,'black').at(0,h/2+.02,0)]+[slab(.012,.26,.42,'win').at(s*(w/2+.004),.05,-L_/2+.5+.8*i) for i in range(n) for s in(-1,1)]+[slab(w+.03,.05,.05,'black').at(0,-h/2,-L_/2+.4+.8*i) for i in range(n)])
def hopper(k='red'): # a grain wagon, along z, 2.3 long
    P=[(-.36,.42),(-.42,.62),(-.42,1.10),(-.24,1.24),(.24,1.24),(.42,1.10),(.42,.62),(.36,.42)]; g=[extrude([(np.array(P),[])],2.1,(0,0)).at(0,0,-1.05).mat(G(k))]+[slab(.02,.62,.045,'shade').at(s*.425,.82,z) for s in(-1,1) for z in np.linspace(-.95,.95,8)]+[slab(.62,.07,2.25,'black').at(0,.33,0)]
    for z in(-.55,.0,.55): g.append(extrude([(np.array([(-.30,.42),(.30,.42),(.09,.20),(-.09,.20)]),[])],.34,(0,0)).at(0,0,z-.17).mat(G('steel')))
    for z in(-.82,-.60,.60,.82):
        for s in(-1,1): g+=[cyl(.115,.05,.006,22).tf(T(s*.25-.025,.135,z)@RZ(-math.pi/2)).mat(G('black')),cyl(.045,.058,.003,14).tf(T(s*.25-.029,.135,z)@RZ(-math.pi/2)).mat(G('steel'))]
    g+=[slab(.05,.80,.03,'black').at(s*.30,.80,1.07) for s in(-1,1)]+[slab(.62,.03,.04,'black').at(0,y,1.08) for y in(.50,.66,.82,.98,1.14)]+[slab(.86,.05,.05,'black').at(0,.42,1.10),slab(.10,.10,.12,'steel').at(0,.33,1.16)]+[cyl(.045,.05,.004,16).tf(T(s*.27,.35,1.13)@RX(math.pi/2)).mat(G('steel')) for s in(-1,1)]+[slab(.30,.17,.012,'cream').at(0,.74,1.092),slab(.09,.05,.012,'win').at(.33,1.12,1.10)]
    return join(g+[slab(.03,.03,2.0,'cream').at(s*.20,1.26,0) for s in(-1,1)]+[slab(.012,.85,.02,'cream').at(s*.44,.80,1.0) for s in(-1,1)])
def rails(x,z0,z1,gauge=.25): n=int((z1-z0)/.26); return join([slab(.030,.045,z1-z0,'steel').at(x+s*gauge,.052,(z0+z1)/2) for s in(-1,1)]+[slab(.80,.045,.11,'brown').at(x,.010,z0+.13+.26*i) for i in range(n)])
def gantry(w=3.,h=2.7,k='black'): return join([slab(.08,h,.08,k).at(s*w/2,h/2,0) for s in(-1,1)]+[slab(w,.06,.06,k).at(0,h,0),slab(w,.04,.04,k).at(0,h-.28,0)]+[tube([(-w/2+w*i/10,h-.28*(i%2),0),(-w/2+w*(i+1)/10,h-.28*((i+1)%2),0)],.012,5).mat(G(k)) for i in range(10)])
def rack(L_=12,h=3.6,d=.9,seed=0): # shelves of a store, along z
    r=random.Random(seed); n=int(L_/1.2); g=[slab(.05,h,.05,'blue').at(x,h/2,-L_/2+1.2*i) for x in(-d/2,d/2) for i in range(n+1)]+[slab(d,.05,L_,'orange').at(0,y,0) for y in(.12,1.0,1.9,2.8)]
    for y in(.145,1.025,1.925,2.825):
        for i in range(n):
            if r.random()<.86: w=r.uniform(.8,1.05); q=r.uniform(.42,.70); g.append(slab(d*.86,q,w,r.choice(('sand','cream','brown','sand','red2'))).at(0,y+q/2,-L_/2+.6+1.2*i)); r.random()<.5 and g.append(slab(d*.87,.05,w*.12,'steel').at(0,y+q*.5,-L_/2+.6+1.2*i))
    return join(g)
def truss_roof(w,z0,z1,h=4.4,step=1.6): n=int((z1-z0)/step); return join([slab(w,.05,.07,'black').at(0,h,z0+step*i) for i in range(n+1)]+[tube([(s*w/2,h,z0+step*i),(0,h+.9,z0+step*i)],.028,5).mat(G('black')) for i in range(n+1) for s in(-1,1)]+[tube([(-w/2+w*j/8,h,z0+step*i),(-w/2+w*(j+.5)/8,h+.9*(1-abs((j+.5)/4-1)),z0+step*i),(-w/2+w*(j+1)/8,h,z0+step*i)],.014,4).mat(G('black')) for i in range(n+1) for j in range(8)])
