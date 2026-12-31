"""Small actions used by every part of «الدبوس»."""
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
R0=dict(diner=.62,mixer=.16,burger=.14,sub=.15,shop=.40,shop2=.40,shop_off=.4,shop2_off=.4,shop_food=.4,land=.7,factory=.3,farm=.34,reefer=.24,pump=.12,pylon=.12,p_contract=.13,p_rent=.13,p_name=.13,p_law=.15,p_letter=.17,p_reply=.17,p_bill=.07,p_tuition=.13)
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
NEIGH=('sh_cafe','sh_pizza','sh_books','sh_bakery','sh_flowers','sh_grocery','sh_burger','sh_grill','sh_tailor')
def shops(v,L,z=0.,y=.05): # L=[(model,slot x)]
    for n,x in L: put3(v,n,T(x,y,z))
ROW=[-4.08+1.02*i for i in range(9)]
def rows_(f): return [r for r in csv.DictReader(l for l in open('research/series/'+f,encoding='utf-8-sig') if not l.startswith('#'))]
MCD,SUB,NON=rows_('mcdonalds_by_country.csv'),rows_('subway_by_country.csv'),rows_('neither.csv')
SKIP={'SOL','SAH','KOS','CYN','TWN','ISR','VAT',''}
cc=lambda R_:[r['code'] for r in R_ if r['code'] not in SKIP]
NEB='Natural Earth'; LOC='مواقع صب واي 2024'; CITY='مدينة شيكاغو'
class _P(dict): # no crowd voices anywhere in this film
    def get(s,k,d=None): return dict.get(s,k,'room')
G={}   # maps, charts and models made once in build()
