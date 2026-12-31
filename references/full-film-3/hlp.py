"""Places and moves shared by all parts."""
from acts import *
from acts import _add,_soft_
IND_P,TUN_P,YEM_P,MYS_P,KSA,PAK_P,SDN_P,JOR_P=(69.7,22.8),(10.2,36.7),(48.5,15.6),(101.7,3.1),(45.0,24.2),(72.9,33.6),(33.0,17.5),(36.3,32.3)
SEA_R=[(51.2,27.0),(53.5,26.0),(55.6,26.2),(56.6,26.3),(57.3,25.4),(60.5,24.3),(65.0,23.3),(69.3,22.6)]   # starts at sea: no Saudi place is ever shown
def curve(P,n=60):
    P=np.array(P,float); L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; from scipy.interpolate import make_interp_spline as sp; f=sp(L,P,k=min(3,len(P)-1)); return [tuple(q) for q in f(np.linspace(0,L[-1],n))]
def dunes(v): # palms and dunes round the Saudi scenes
    ab(v,'palm1',-2.5,0,-1.7,.3,1.1); ab(v,'palm0',-2.0,0,-2.1,1.2,1.0); ab(v,'palm2',2.6,0,-1.8,2.,1.0); ab(v,'palm0',3.1,0,-2.2,.7,1.1)
def ship4(v,t,x,z=.0,s=1.,n=4,a=None): # the cargo ship and its four tanks
    y=.006*math.sin(t*.9)*s; M_=T(x,y,z)@RZ(.005*math.sin(t*.8))@S(s); put3(v,'ship',M_)
    for i in range(n):
        q=1. if a is None else eio(t,a+.45*i,a+.45*i+.5)
        if q>.01: put3(v,'iso',M_@T(-.27+.255*i,.150+.55*(1-q),0)@S(.40))
def wakes(v,t,x,z,s=1.):
    for i in range(14): u=((t*.35+i/14)%1.); glow_puff(v,(x+s*(-.95-1.0*u),.012,z+s*(.06+.20*u)*(1 if i%2 else -1)),(.05+.10*u)*s,.36*(1-u))
    for i in range(6): u=((t*.6+i/6)%1.); glow_puff(v,(x+s*(.90-.35*u),.012,z+s*(.05+.12*u)*(1 if i%2 else -1)),(.03+.04*u)*s,.40*(1-u))
def harbour(v,crane=True): ab(v,'quayh',-.4,0,-.95); crane and ab(v,'crane',.10,.09,-.75); ab(v,'silo_x',0,0,0) if 'silo_x' in PART else None
def jet(v,x,y,z,ry=0.,s=1.,rz=0.): put3(v,'plane',T(x,y,z)@RY(ry)@RZ(rz)@S(s))
def ward_(t,a,b,e0,e1,a0,a1,psa=0.,mon=True,fov=44,**k):
    v=room('ward',t,a,b,e0,e1,a0,a1,fov,**k); ab(v,'bed',-.35,0,.55+.18,-pi/2,1.45); mon and ab(v,'monitor',.52,0,.32,-.3,1.25); ab(v,'flow',.10,1.32,.05,0,1.1); shadow(v,-.35,.75,.55,.5,0.); psa>.02 and (ab(v,'psa',1.15+.0,-0.+.0,.72,-.35,1.05*psa),shadow(v,1.15,.72,.45*psa,.5,0.)); return v
def wind(v,t,n=12,y0=.5,y1=1.7,k=.42):
    r=np.random.RandomState(3)
    for i in range(n):
        u=((t*.22+r.rand())%1.); y=lerp(y0,y1,r.rand()); z=r.uniform(-1.4,.3); x0=-2.6+4.6*u; P=[on(v,(x0+.07*j,y+.03*math.sin(j*.45+i),z)) for j in range(14)]; P=[p for p in P if p]; len(P)>2 and line(v,P,2.2,PAPER,k*math.sin(math.pi*u),0)
def road(v,t,x,s=.95,z=.42): ab(v,'tanker',x,.006,z,0,s); shadow(v,x,z,.34*s,.55,.004)
def station(v,t,x=-.40,s=1.55,rack=True): ab(v,'psa',x,0,-.15,.10,s); shadow(v,x,-.15,.45*s,.5,0.); rack and [ab(v,'rack',x+1.02,0,-.05,.05,1.55),shadow(v,x+1.02,-.05,.2,.5,0.)]
def mstream(v,t,P,K,n=14,s=1.,sp=.38,j=.02): # little gas grains that travel along a path
    P=np.array(P,float); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
    for i in range(n):
        u=((t*sp+i/n)%1.); p=[np.interp(u*L[-1],L,P[:,q]) for q in range(3)]; q=min(1,u*8,(1-u)*8); _add(v,'mol'+(K if isinstance(K,str) else K(i)),T(p[0]+j*math.sin(i*5.1),p[1]+j*math.cos(i*3.3),p[2]+j*math.sin(i*2.2))@RY(t*2+i)@RZ(i)@S(s*q+1e-4))
