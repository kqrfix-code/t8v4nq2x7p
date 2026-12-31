"""«حين نقص الهواء». Direction, in parts e1..e3. Every time comes from the voice."""
from hlp import *
from explain import build_explain
class _P(dict):
    def get(s,k,d=None): return dict.get(s,k,'room')
PLACE=_P()
def build():
    build_library(); build_gis(); build_data(); build_places(); extra(); title3d('t1','حين نقص الهواء',size=.125)
    dk=dict(tone=.66,names=0,towns=False,roads=False)
    for n,lo,la,w in(('ind',80,25,4200),('sea',66,18,6400),('mena',38,27,6600),('naf',8,29,5600),('gulf',49,26.5,2600),('nga',9,9,2800),('idn',112,-2,5200),('yem',48,16.5,2300)): G[n]=Map(n,lo,la,w,**dk)
    G['ww']=World()
    from gis import UNNAMED,countries; al=[p.get('ADM0_A3') or p.get('adm0_a3') for g,p in countries()]; G['OFF']=[c_ for c_ in al if c_ not in set(CC)|set(UNNAMED)|{'ATA','GRL','ATF','FLK','NCL','SGS','PSX','PRI','KAB','CLP','USG','CNM','WSB','ESB','KAS','SPI','BRI','HMD','IOA','ATC','SCR','SER','PGA','BJN','CSI','UMI','HKG','MAC'}]; print('[off]',len(G['OFF']))
    build_explain(); spread()
from e1 import *
from e2 import *
from e3 import *
def thumb(t):
    v=cam('sea',(1.35,.62,2.35),(.42,.42,-.1),40,**{**DAY,'dof':2,'exposure':1.05}); ship4(v,0.,-.12,-.1); wakes(v,2.,-.12,-.1); scrim(v,'r',.62,.55); put(v,'أربعة خزانات',1850,215,165,halo=.8,wt='k'); put(v,'عبرت البحر',1850,425,185,HERO_T,halo=.8,wt='k'); return v
import inspect,re as _re
_AMB=dict(yard='field',sand='field',sea='sea',ward='room',mill='machine',space='silent')
for _s in SHOTS:
    _src=inspect.getsource(_s['f']); _m=_re.search(r"(?:cam|out|room)\('(\w+)'",_src); PLACE[_s['f'].__name__]=_AMB.get(_m[1] if _m else '','room')
