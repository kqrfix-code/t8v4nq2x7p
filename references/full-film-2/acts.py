"""Small actions used by every part of «الحبّة»."""
import re
from clean import clean
import typo as Y
from places import *
from data import *
from city import *
import csv
W=TM.W; TT=.612
def tb(t,a,b,e0,e1,a0,a1,fov=36,**k): # the table: a slow drift that is already moving at the cut
    q=eio(t,a-.6,b+.6); kw=dict(exposure=.95,dof=3); kw.update(k); return cam('bench',lerp3(e0,e1,q),lerp3(a0,a1,q),fov,**kw)
def st(t,a,b,e0,e1,a0,a1,fov=36,**k): q=eio(t,a-.6,b+.6); kw=dict(dof=3); kw.update(k); return cam('street',lerp3(e0,e1,q),lerp3(a0,a1,q),fov,**kw)
def put_(v,n,x,z,s=1.,ry=0.,y=TT,sh=.55,**k):
    if n[:6]=='potato': k.setdefault('tint',(.70,.68,.64))
    if n[:4]=='shop': k.setdefault('tint',(.70,.70,.72))
    if n[:2]=='p_' and n!='p_price': k.setdefault('tint',(.62,.62,.62))
    M_=T(x,y,z)@RY(ry)@S(s); put3(v,n,M_,**k) if n in PART else v.add(D[n],M_,**k); r=R0.get(n,.12)*s; sh and shadow(v,x,z,r,sh,y)
R0=dict(kernel=.4,ear=.05,corn=.06,soy=.09,egg=.045,breakfast=.11,plate=.15,carton=.3,oil=.05,saltj=.055,coco=.055,feed=.17,fert=.17,bag=.16,choco=.1,flat=.75,elev=.35,silo=.7,wagon=.3,wagonc=.3,engine=.35,truck=.3,barge=.4,barge_e=.4,barge_s=.4,tow=.3,ship=.6,mine=.75,dumper=.2,salt=.17,tkey=.16,reel=.06,computer=.6,mill=.45,plotg=.25,starch=.055,syrup=.05,heap=.22,heap_s=.10,elev_c=.35,diner=.62,mixer=.16,burger=.14,sub=.15,shop=.40,shop2=.40,shop_off=.4,shop2_off=.4,shop_food=.4,land=.7,factory=.3,farm=.34,reefer=.24,pump=.12,pylon=.12,p_will=.13,p_debt=.13,p_order=.13,p_share=.13,p_share2=.13,p_news=.15,p_msg=.12,p_sales=.13,p_profit=.13,p_pledge=.13,p_advice=.13,p_gift=.13)
def fall(v,t,a,n,x,z,s=1.,ry=0.,y=TT,h=.45,snd='box',**k): # lands on the second a
    q=drop(t,a-.22,h,.22,snd)
    if q is None: return False
    if n[:6]=='potato': k.setdefault('tint',(.70,.68,.64))
    if n[:2]=='p_' and n!='p_price': k.setdefault('tint',(.62,.62,.62))
    M_=T(x,y+q,z)@RY(ry)@S(s); put3(v,n,M_,**k) if n in PART else v.add(D[n],M_,**k); shadow(v,x,z,R0.get(n,.12)*s,.55*(1-clamp(q*2.4)),y); return True
def grow(v,t,a,n,x,z,s=1.,ry=0.,y=TT,d=.5,**k):
    q=back(t,a,a+d,1.3)
    if q>.02: ev('drop',a+.12,'box'); put_(v,n,x,z,s*q,ry,y,**k)
def pop(v,t,a,b,s,x,y,z=120,col=PAPER,al='r',wt='k',halo=.6):
    if t<a or t>b+.3: return
    ev('key',a,x/960-1); q=eout(t,a,a+.42,4); o=ein(t,b,b+.26,2); w_=Y.width(clean(s),z,wt); X0=x-{'r':1.,'c':.5,'l':0.}[al]*w_; z>40 and veil(v,X0,y-z*.6,X0+w_,y+z*.6,.40*q*(1-o)); put(v,s,x,y+30*(1-q)-20*o,z,col,al,('n' if wt=='k' and re.fullmatch(r'[−\d ]+',clean(s)) else wt),q*(1-o))
def pile(v,x,z,n,s=.72,y=TT,**k): coins(v,x,y,z,n,s,**k)
G={}   # maps and charts made once in build()
R0.update(road=.7,truckl=.3,snowm=.6,block10=.11,drum=.07)
RIV_T='#8FC3D8'
c=lambda i,d=.15:A(i)-d
CARG='Cargill'; NEB='Natural Earth'
CC='KEN CIV ZAF EGY GHA AUS PAK CHN PHL SGP IND KOR IDN JPN THA MYS VNM NZL AUT NOR BEL POL BGR PRT DNK ROU FIN RUS FRA ESP DEU SWE GRC CHE HUN TUR IRL UKR ITA GBR NLD ARG GTM BOL HND BRA NIC CHL PRY COL PER CRI URY ARE CAN USA MEX SAU'.split()
def ab(v,n,x,y,z,ry=0.,s=1.,**k): put3(v,n,T(x,y,z)@RY(ry)@S(s),**k) if n in PART else v.add(D[n],T(x,y,z)@RY(ry)@S(s),**k)
def out(n,t,a,b,e0,e1,a0,a1,fov=38,**k): q=eio(t,a-.6,b+.6); kw=dict(DAY,dof=2.2); kw.update(k); return cam(n,lerp3(e0,e1,q),lerp3(a0,a1,q),fov,**kw)
def room(n,t,a,b,e0,e1,a0,a1,fov=40,**k): q=eio(t,a-.6,b+.6); kw=dict(dof=2.5); kw.update(k); return cam(n,lerp3(e0,e1,q),lerp3(a0,a1,q),fov,**kw)
WH=[(-3.2+.40*(i%14)+.05*(i//14),.72+.38*(i//14),i*1.57) for i in range(56)]
WH2=[(-2.3+.42*(i%13)+.07*(i//13),-1.35+.40*(i//13),i*1.57+.6) for i in range(65)]
def wheat(v,L,k=1.,n0=0):
    for i,(x,z,r) in enumerate(L): q=k if np.isscalar(k) else k[i]; q>.03 and ab(v,f'wheat{(i+n0)%4}',x,0,z,round(r/1.5708)*1.5708,1.) if q>=1 else q>.03 and put3(v,f'wheat{(i+n0)%4}',T(x,-.17*(1-q),z)@RY(round(r/1.5708)*1.5708))
def village(v,t=0.,go=None,ext=None,flat=True,wagon=True,front=True): # go: second when the people leave. ext: second when the line runs on
    k=[1.]*8 if go is None else [1-eio(t,go+.32*i,go+.32*i+.9) for i in range(8)]; H=(('house0m',.85,-1.0,-.2),('house1m',1.45,-.8,.2),('house2m',2.05,-1.1,-.1),('house3m',2.6,-.75,.15),('house4m',.55,-1.75,.1))
    for i,(n,x,z,r) in enumerate(H): k[i]>.02 and ab(v,n,x,-.62*(1-k[i]),z,r,1.); 
    if go is not None: [dust(v,t,go+.32*i+.1,x,.02,z,.5,14,i,1.2) for i,(n,x,z,r) in enumerate(H)]
    ab(v,'pole',-1.9,0,.38); ab(v,'pole',.25,0,-.30) if 0 else None; ab(v,'pole',2.3,0,.38); ab(v,'tree0m',1.2,0,-1.9); ab(v,'tree1m',-1.95,0,-1.5); ab(v,'tree2m',3.1,0,-1.7,.5,1.1); k[5]>.02 and ab(v,'fence',1.65,-.2*(1-k[5]),-.32); k[6]>.02 and ab(v,'board_n',.52,-.5*(1-k[6]) if go is None else 0,-.30,0,.9)
    if ext is None: ab(v,'track',-.5,0,0)
    else: q=eio5(t,ext,ext+2.4); ab(v,'track1',-.5,0,0); q>.01 and put3(v,'track1',T(-.5+4.2*q,0,.0)); q<.02 and ab(v,'track',-.5,0,0)
    flat and ab(v,'flat',-.55,0,-.75); wagon and ab(v,'wagon',-1.15,0,0); front and wheat(v,WH)
def wire(v,t,a,b,P,n=1): # light runs along a wire
    trail(v,t,a,b,P,HERO,3.4,True)
def price(v,t,x,z,h,n=24,s=.8,**k): pile(v,x,z,int(round(n*h)),s,**k)
def pack(v,i,x,y,z,ry=0.,s=1.): ab(v,f'pack{i%10}',x,y,z,ry,s)
def rowpacks(v,skip=(),y0=.335):
    for j in range(3):
        for i in range(16):
            x=-1.58+.21*i; 
            if abs(x)<.095 or (i,j) in skip: continue
            pack(v,i*3+j*7,x,y0+.42*j,-.06)
def door(v,q,p=0.): put3(v,'door',T(-.46,0,0)@RY(q)) # q = how far it is open, radians
def quiet(v,t,a,b,s,x=960,y=520,z=120,**k): pop(v,t,a,b,s,x,y,z,k.pop('col',HERO_T),'c',**k)
def steam(v,t,x,y,z,n=10): # white steam from the chimney
    for i in range(n): u=((t*.55+i/n)%1.); glow_puff(v,(x-.55*u-.03*math.sin(i*3.),y+.42*u**.8,z+.06*math.sin(i*2.1)*u),.05+.16*u,.42*(1-u)*min(1,u*8))
def glow_puff(v,p,r,a): _soft_(); f=v.eye-np.array(p); v.add(D['quad'],T(*p)@RY(math.atan2(f[0],f[2]))@RX(-math.atan2(f[1],math.hypot(f[0],f[2])))@S(2*r,2*r,1),M('puff'),alpha=a,layer=3)
from library import _soft as _soft_
