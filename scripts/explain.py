"""Pictures that explain. Import after kit: from explain import *. A working example of each one is in episode_explain.py."""
from library import *
def section(g,axis=2,at=0.,keep=-1): # cut a model open: keeps the side `keep` of the plane axis=at. Use on hollow things, with materials that are two=1
    c=g.P[g.T].mean(1)[:,axis]; h=g.copy(); q=(c-at)*keep>=0; h.T=g.T[q]; h.M=g.M[q]; return h
def explode(v,parts,t,a,b,x,y,z,s=1.,ry=0.,gap=1.,hold=99.,dt=.14): # parts: [(model name,(dx,dy,dz))] in order of cause. They fly apart from a to b, one after another, and come back after `hold`
    for i,(n,o) in enumerate(parts): k=eio5(t,a+i*dt,b+i*dt)*(1-eio5(t,a+hold,a+hold+(b-a))); v.add(D[n],T(x,y,z)@RY(ry)@S(s)@T(*(gap*k*q for q in o)))
def stack(v,n,count,t,a,x,y,z,dx=.2,dy=.2,cols=5,dt=.08,s=1.,ry=0.): # a number as real things: `count` pieces drop into rows, right to left
    for i in range(count):
        q=drop(t,a+i*dt,.7,.22)
        if q is not None: v.add(D[n],T(x-(i%cols)*dx,y+(i//cols)*dy+q,z)@RY(ry)@S(s))
def balance(v,x,y,z,t,a,b,tilt0,tilt1,s=1.): # two pans on a beam. tilt in radians, + = right side down. returns the two pan positions
    k=tilt0+(tilt1-tilt0)*back(t,a,b,1.4); v.add(D['bal_post'],T(x,y,z)@S(s)); v.add(D['bal_beam'],T(x,y+.62*s,z)@RZ(-k)@S(s)); r=[]
    for d in (-1,1): px,py=x+d*.46*s*math.cos(k),y+.62*s-d*.46*s*math.sin(k); v.add(D['bal_pan'],T(px,py,z)@S(s)); r.append((px,py-.30*s,z))
    shadow(v,x,z,.2*s,.6,y); return r
def flow(v,pts,t,a,b,r=.018,n=26,speed=.5,narrow=None): # beads run along a pipe path. narrow=(from 0..1, amount 0..1): fewer pass after that point
    P=np.array(pts,float); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; al=bump(t,a,a+.3,b-.3,b)
    for i in range(n):
        u=((t-a)*speed+i/n)%1.
        if narrow and u>narrow[0] and (i*.618)%1.<narrow[1]: continue
        p=[float(np.interp(u*L[-1],L,P[:,j])) for j in range(3)]; v.add(D['bead'],T(*p)@S(r/.05),alpha=al,layer=0 if al>=1 else 1)
def swell(t,a,b,s0=1.,s1=1.5): return s0+(s1-s0)*eio(t,a,b)   # something grows and closes the way: use with flow(narrow=...)
def ghost(k=.28): return dict(alpha=k,layer=1,tint=(.80,.88,1.))   # what did not happen, or used to be: v.add(D[n],M,**ghost()). write the word توضيحي in the shot
def build_explain(): # call after build_library(). Real parts: brass, brushed steel, screws
    m=MATS; mat('fuel','#3A2A08',em=HERO,emk=1.1,rough=2,f0=.06); model('bead',sphere(.05,14,9),M('fuel'),ao=False)
    rich('bal_post',join([lathe([[(0,0),(.17,0)],[(.17,0),(.175,.010),(.165,.026)],[(.165,.026),(.06,.040),(.026,.075),(.018,.12)],[(.018,.12),(.015,.60)],[(.015,.60),(.026,.61),(.026,.63),(0,.645)]],36).mat(m['brass_b']),SF.ring_bolts(.140,8,.028,.009,.006,m['steel']),lathe([[(.019,.30),(.027,.31),(.027,.33),(.019,.34)]],24).mat(m['iron'])]))
    rich('bal_beam',join([extrude([(np.array([(-.47,-.010),(-.06,-.030),(.06,-.030),(.47,-.010),(.47,.010),(.06,.034),(-.06,.034),(-.47,.010)]),[np.array([(x+.018*math.cos(q),.0+.014*math.sin(q)) for q in np.linspace(0,6.283,16,endpoint=False)]) for x in (-.13,.13)])],.022,(m['brass_b'],m['brass_b'])).at(0,0,-.011),cyl(.034,.05,.005,22).tf(T(0,0,-.025)@RX(math.pi/2)).mat(m['iron']),SF.screw(.016,.010,m['steel']).tf(T(0,0,.026)@RX(math.pi/2))]+[SF.screw(.010,.006,m['steel']).tf(T(x,0,.011)@RX(math.pi/2)) for x in (-.46,.46)]))
    rich('bal_pan',join([lathe([[(0,-.325),(.10,-.322),(.150,-.302)],[(.150,-.302),(.155,-.297),(.148,-.297)],[(.148,-.297),(.10,-.315),(0,-.318)]],36).mat(m['brass_b'])]+[tube([(0,0,0),(.148*math.cos(q),-.297,.148*math.sin(q))],.0026,6).mat(m['iron']) for q in (.5,2.6,4.7)]))
def g_valve(L=.62,R=.115): # a fuel valve body along x: tube, two bolted flanges, ribs, a side port. Cut it with section(g,2,0.,-1) to look inside
    m=MATS; X=lambda g:g.tf(RZ(-math.pi/2)).at(-L/2,0,0); fl=lambda x:[X(lathe([[(R*.62,0),(R*1.55,0)],[(R*1.55,0),(R*1.58,.006),(R*1.58,.030),(R*1.55,.036)],[(R*1.55,.036),(R*.62,.036)]],56)).at(x,0,0).mat(m['iron'])]
    return join([X(lathe([[(R,.03),(R,L-.03)]],56)).mat(m['brush']),X(lathe([[(R*.62,L),(R*.62,0)]],56)).mat(m['hull_d'])]+fl(0)+fl(L-.036)+[X(lathe([[(R,x),(R*1.10,x+.006),(R*1.10,x+.020),(R,x+.026)]],48)).mat(m['iron']) for x in (.15,.27,.39,.47)])
def cut_faces(L=.62,R=.115): # the bright flat faces where the saw went: they tell the eye this is a cut
    m=MATS; q=mat('cutface','#D8C9A6',rough=4,f0=.04); g=[]
    for s in (-1,1): g+=[rbox(L,R*.38,.004,.001,1,.05).at(0,s*R*.81,0),*[rbox(.036,R*.96,.005,.001,1,.05).at(x,s*R*1.10,0) for x in (-L/2+.018,L/2-.018)]]
    return join(g).mat(q)
