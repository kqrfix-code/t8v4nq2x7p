"""Small actions used by every part of «من يبيع الهواء»."""
import re
from clean import clean
import typo as Y
from places import *
from extra import *
from data import *
W=TM.W; TT=.612
G={}; RIV_L='#EBA878'
R0=dict(asu=1.0,tower=.26,coil=.08,linde=.30,flask=.085,tanker=.34,cylw=.03,rack=.14,pipe=.5,psa=.40,crisps=.09,crispf=.10,bed=.42,monitor=.15,ladle=.24,works=.9,hosp=.48,snack=.55,wafer=.15,phone=.04,can=.034,balloon=.07,mri=.36,pylon=.14,meat=.10,ship=.6,loco=.36,railt=.32,umb=.10,sieve=.13,bridge=.6,car=.18,loafp=.10,foup=.18,fertw=.75,weld=.18,torch=.03,ferts=.15,chips=.11,block=.05,blockh=.05,glass=.045,**{'tk'+k:.13 for k in NAMES})
c=lambda i,d=None:A(i)-(d if d is not None else 1.5 if i in(24,39,52,63,81) else .15)
NEB='Natural Earth'
def _add(v,n,M_,**k): put3(v,n,M_,**k) if n in PART else v.add(D[n],M_,**k)
def ab(v,n,x,y,z,ry=0.,s=1.,**k): _add(v,n,T(x,y,z)@RY(ry)@S(s),**k)
def tb(t,a,b,e0,e1,a0,a1,fov=38,**k): q=eio(t,a-.6,b+.6); kw=dict(exposure=.98,dof=3); kw.update(k); return cam('bench',lerp3(e0,e1,q),lerp3(a0,a1,q),fov,**kw)
def out(n,t,a,b,e0,e1,a0,a1,fov=40,**k): q=eio(t,a-.6,b+.6); kw=dict(DAY,dof=2.2); kw.update(k); return cam(n,lerp3(e0,e1,q),lerp3(a0,a1,q),fov,**kw)
def room(n,t,a,b,e0,e1,a0,a1,fov=42,**k): q=eio(t,a-.6,b+.6); kw=dict(dof=2.5); kw.update(k); return cam(n,lerp3(e0,e1,q),lerp3(a0,a1,q),fov,**kw)
def put_(v,n,x,z,s=1.,ry=0.,y=TT,sh=.55,**k): _add(v,n,T(x,y,z)@RY(ry)@S(s),**k); sh and shadow(v,x,z,R0.get(n,.12)*s,sh,y)
def fall(v,t,a,n,x,z,s=1.,ry=0.,y=TT,h=.45,snd='box',**k): # lands on the second a
    q=drop(t,a-.22,h,.22,snd)
    if q is None: return False
    _add(v,n,T(x,y+q,z)@RY(ry)@S(s),**k); shadow(v,x,z,R0.get(n,.12)*s,.55*(1-clamp(q*2.4)),y); return True
def grow(v,t,a,n,x,z,s=1.,ry=0.,y=TT,d=.5,**k):
    q=back(t,a,a+d,1.3)
    if q>.02: ev('drop',a+.12,'box'); put_(v,n,x,z,s*q,ry,y,**k)
def pop(v,t,a,b,s,x,y,z=120,col=PAPER,al='r',wt='k',halo=.6):
    if t<a or t>b+.3: return
    ev('key',a,x/960-1); q=eout(t,a,a+.42,4); o=ein(t,b,b+.26,2); w_=Y.width(clean(s),z,wt); X0=x-{'r':1.,'c':.5,'l':0.}[al]*w_; z>40 and veil(v,X0,y-z*.6,X0+w_,y+z*.6,.40*q*(1-o)); put(v,s,x,y+30*(1-q)-20*o,z,col,al,('n' if wt=='k' and re.fullmatch(r'[−\d ]+',s) else wt),q*(1-o),halo=halo)
def tag(v,t,a,b,p,s,z=54,col=PAPER,dy=36): q=on(v,p); q and pop(v,t,a,b,s,q[0],q[1]+dy,z,col,'c','s')
def glow_puff(v,p,r,a): _soft_(); f=v.eye-np.array(p); v.add(D['quad'],T(*p)@RY(math.atan2(f[0],f[2]))@RX(-math.atan2(f[1],math.hypot(f[0],f[2])))@S(2*r,2*r,1),M('puff'),alpha=a,layer=3)
from library import _soft as _soft_
def steam(v,t,x,y,z,n=12,s=1.,k=1.,dx=-.5): # white vapour that rises and drifts
    for i in range(n): u=((t*.42+i/n)%1.); glow_puff(v,(x+dx*s*u-.03*s*math.sin(i*3.),y+.46*s*u**.8,z+.06*s*math.sin(i*2.1)*u),(.05+.17*u)*s,.42*k*(1-u)*min(1,u*8))
def cold(v,t,x,y,z,r=.10,n=16,k=1.): # cold vapour: creeps outward and sinks
    for i in range(n): u=((t*.30+i/n)%1.); a=i*2.39996; glow_puff(v,(x+(r+.30*u)*math.cos(a),y-.02*u+.015,z+(r+.22*u)*math.sin(a)),.035+.07*u,.40*k*(1-u)*min(1,u*6))
def lox(v,x,z,q,s=1.6,y=TT,ry=0.): # a glass; q = how full, 0..1
    q>.02 and _add(v,"lox",T(x,y,z)@S(s,s*q,s)); _add(v,"glass",T(x,y,z)@S(s),alpha=.24,layer=3); shadow(v,x,z,.045*s,.5,y)
def scenery(v,trees=True): # the land around an outdoor place
    if trees: ab(v,'tree0m',-2.6,0,-1.9); ab(v,'tree1m',2.7,0,-1.9,0,1.1); ab(v,'tree2m',-1.9,0,-2.3,1.,.9); ab(v,'tree1m',1.9,0,-2.4,2.,.9)
def plant(v,t,x=0.,z=-.7,s=1.,ry=0.): ab(v,'asu',x,0,z,ry,s); steam(v,t,x-.60*s,.50*s,z-.52*s,9,.7*s)
def mols(v,t,n,box,f,seed=1,s=1.,frozen=0.): # n little gas grains in a box; f(i)->kind; they wander
    r=np.random.RandomState(seed); p=r.rand(n,3); w=r.uniform(-1,1,(n,3)); (x0,y0,z0),(x1,y1,z1)=box
    for i in range(n): q=p[i]+.16*np.sin(t*(.5+.5*abs(w[i]))*(1-frozen)+6*w[i]); q=np.abs((q+2)%2-1); D and _add(v,'mol'+f(i),T(lerp(x0,x1,q[0]),lerp(y0,y1,q[1]),lerp(z0,z1,q[2]))@RY(t*w[i][0]+i)@RZ(i+t*.4*w[i][1])@S(s))
AIR='NNNNONNNNO'*2
def kind(i): return 'A' if i==37 else 'O' if i%5==1 else 'N'
def rowpacks(v,skip=(),only=None): # the grocer's shelf
    for j in range(3):
        for i in range(16):
            x=-1.58+.21*i
            if abs(x)<.095 or (i,j) in skip: continue
            ab(v,f'pack{(i*3+j*7)%10}',x,.335+.42*j,-.06)
def track(v,x0=0.): ab(v,'rails',x0-3,0,.30); ab(v,'rails',x0+3,0,.30)
def train(v,x,n=5,z=.30): ab(v,'loco',x,.028,z); [ab(v,'railt',x-.90*(i+1)+.02,.028,z) for i in range(n)]
def fire(v,t,x,y,z,s=1.,k=1.): # a breathing light, not a flame drawing
    for i in range(9): u=((t*.9+i/9)%1.); glow_puff(v,(x+.06*s*math.sin(i*2.4+t*2),y+.40*s*u,z+.03*math.sin(i)),(.09-.05*u)*s,0.)
LIN='CAN CRI DOM MEX PAN USA ARG BOL BRA CHL COL ECU PRY PER URY VEN AUT BEL BGR CYP CZE DNK EST FIN FRA DEU GRC HUN ISL IRL ITA LVA LTU NLD NOR POL PRT ROU SRB SVK ESP SWE CHE TUR UKR GBR DZA BWA KEN MWI MOZ NAM ZAF TUN ZMB ZWE BGD CHN IND IDN KAZ KWT MYS PHL QAT SAU SGP KOR LKA THA ARE VNM AUS NZL'.split()
ALQ='AUT BEL BGR DNK FIN FRA DEU IRL ITA LUX NLD NOR POL PRT ROU ESP SWE CHE TUR UKR GBR AUS BRN IND IDN JPN KAZ KOR CHN MYS NZL PHL SGP THA VNM ARG BRA CAN CHL COL DOM MEX PRY USA URY BWA EGY SWZ KWT MAR MOZ NAM OMN QAT SAU ZAF TUN ARE'.split()
CC=sorted(set(LIN)|set(ALQ))
