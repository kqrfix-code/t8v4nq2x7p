"""«الحبّة». Direction, in parts e1..e3. Every time comes from the voice."""
from acts import *
import acts
from explain import build_explain
class _P(dict):
    def get(s,k,d=None): return dict.get(s,k,'room')
PLACE=_P()
def g_juice(): m=MATS; return join([lathe([[(0,0),(.034,0)],[(.034,0),(.043,.125)],[(.043,.125),(.040,.125),(.033,.008)]],40).mat(m['glass_j']),lathe([[(0,.006),(.032,.006)],[(.032,.006),(.0395,.105)],[(.0395,.105),(0,.105)]],40).mat(m['juice_o']),tube([(.0,.03,0),(.022,.17,.0)],.004,8).mat(m['red'])])
def g_loaf():
    m=MATS; g=[bump_(surf(np.array([[(x*.13,.004+.085*math.sin(q)*(1-abs(x)**6)**.4,.060*math.cos(q)*(1-abs(x)**6)**.4) for x in np.linspace(-1,1,25)] for q in np.linspace(0,math.pi,15)])),.002,50).mat(m['bread'])]; return join(g+[tube([(x-.02,.070,-.030),(x,.090,0),(x+.02,.070,.030)],.006,8).mat(m['cream']) for x in(-.07,-.01,.05)])
def g_quay(): m=MATS; return join([box_(3.2,.20,1.1,'conc',.008,.8).at(.5,-.01,-.20),rbox(3.2,.018,.05,.004,1).at(.5,.10,.33).mat(m['hero_d'])]+[cyl(.022,.05,.005,14).at(-1.+.3*i,.09,.30).mat(m['iron']) for i in range(11)]+[tube([(-.55,.09,.05),(-.55,.95,.05)],.025,10).mat(m['red']),tube([(-.85,.92,.05),(-.55,1.0,.05),(-.10,.92,.45)],.018,8).mat(m['red']),tube([(-.10,.92,.45),(-.10,.45,.45)],.008,6).mat(m['iron'])])
def build():
    build_library(); build_gis(); build_data(); build_places(); more(); mat('glass_j','#DFE9EA',rough=1,f0=.10,two=1,alpha=1); mat('juice_o','#E8932E',rough=2,two=1); m8('juice',g_juice()); m8('loaf',g_loaf()); m8('quay',g_quay()); title3d('t1','الحبّة',.30,face='paper'); m8('track1',g_track(4.2,False)); rich('blockh',join([rbox(.09,.09,.09,.006,2).at(0,.045,0).mat(MATS['hero_d'])])); m8('plotb',join([box_(1.75,.06,.68,'soil_a',.006,.4).at(0,-.034,0),box_(1.754,.012,.684,'turf',.004,.4).at(0,-.004,0)])); rich('p_profitx',lying('p_profitx',.21,.28),ao=False)
    pieces() if 'lock' not in D else None
    dk=dict(tone=.66,names=0,towns=False,roads=False)
    G['us']=Map('us',-96,38.5,4900,**dk); G['iowa']=Map('iowa',-92.4,44.6,1100,**dk); G['miss']=Map('miss',-90.5,36.6,3800,**dk); G['erie']=Map('erie',-82,42.4,1100,**dk); G['turk']=Map('turk',31,41,2100,**dk); G['mena']=Map('mena',38,27,6200,**dk); G['br']=Map('br',-57,-17,6800,**dk); G['ww']=World()
    from e2 import riverline; from gis import ne,countries
    G['RV']=riverline(); print('[river]',len(G['RV'])); G['PORT']=[tuple(g.coords[0][:2]) for g,p in ne('ports')]; print('[ports]',len(G['PORT']))
    from gis import UNNAMED; al=[p.get('ADM0_A3') or p.get('adm0_a3') for g,p in countries()]; G['OFF']=[c_ for c_ in al if c_ not in set(CC)|set(UNNAMED)|{'ATA','GRL','ATF','FLK','NCL','SGS','PSX','PRI','KAB','CLP','USG','CNM','WSB','ESB','KAS','SPI','BRI','HMD','IOA','ATC','SCR','SER','PGA','BJN','CSI','UMI'}]; print('[off]',len(G['OFF']))
    build_explain()
from e1 import *
from e2 import *
from e3 import *
def thumb(t):
    v=cam('field',(.55,.60,2.75),(.50,.86,-.4),42,**{**DAY,'exposure':DAY.get('exposure',1.)*1.05}); ab(v,'tree1m',-1.9,0,-1.8,0,1); ab(v,'tree2m',2.6,0,-1.9,0,1.1); ab(v,'silo',-.35,0,-1.7,0,1.15); ab(v,'elev',-.62,0,-.30,.12,1.0); wheat(v,WH)
    scrim(v,'r',.62,.55); put(v,'عائلة واحدة',1850,330,170,halo=.8,wt='k'); put(v,'وقمح العالم',1850,570,180,HERO_T,halo=.8,wt='k'); return v

import inspect,re as _re
_AMB=dict(field='field',river='river',sea='sea',tunnel='cold',space='silent')   # what each place sounds like
for _s in SHOTS:
    _m=_re.search(r"(?:cam|out|room)\('(\w+)'",inspect.getsource(_s['f'])); PLACE[_s['f'].__name__]=_AMB.get(_m[1] if _m else '','room')
