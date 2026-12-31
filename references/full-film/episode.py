"""«الدبوس». Direction, in six parts e1..e3. Every time comes from the voice."""
from acts import *
import acts
from explain import build_explain
PLACE=acts._P(a01='street',a07='street',a09='street',c12='street',d17='street',d22='street',d24='street',d26='street',f12='street',f17='street')
def burger_parts():
    g=g_burger(); mt=MATS; c=g.P[g.T].mean(1)[:,1]; k=np.array([c_ for c_ in c]); U=g.M
    def sub(keep):
        q=g.copy(); q.T=g.T[keep]; q.M=g.M[keep]; u=np.unique(q.T); rm=np.full(len(g.P),-1); rm[u]=np.arange(len(u)); q.P,q.N,q.UV,q.C=g.P[u],g.N[u],g.UV[u],g.C[u]; q.T=rm[q.T].astype(I32); return q
    b=np.isin(U,[mt['bread'],mt['cream']]); m8('bun_a',sub(b&(k<.05))); m8('bun_b',sub(b&(k>=.05))); m8('patty_a',sub(np.isin(U,[mt['patty'],mt['cheese']]))); m8('salad_a',sub(np.isin(U,[mt['lettuce'],mt['tomato']])))
    rich('tray_s',join([rbox(.30,.012,.26,.005,3).at(0,.006,0).mat(mt['steel_d']),rbox(.27,.003,.23,.002,1).at(0,.0125,0).mat(mt['paper'])]+[tube([(sx*.15,.012,-.05),(sx*.172,.018,-.03),(sx*.172,.018,.03),(sx*.15,.012,.05)],.004,6).mat(mt['steel']) for sx in(-1,1)]),ao=False)
def read_us(): # every address, and whether the nearest one of the same name is closer than 500 m
    from pyproj import Transformer; from gis import WGS; from scipy.spatial import cKDTree
    q=[(float(r['longitude']),float(r['latitude'])) for r in csv.DictReader(open('geo/subway_locations.csv',encoding='utf-8-sig'))]; P=np.array(q); x=np.stack(Transformer.from_crs('EPSG:4979','EPSG:4978',always_xy=True).transform(P[:,0],P[:,1],np.zeros(len(P))),1); d=cKDTree(x).query(x,2)[0][:,1]; j=cKDTree(x).query(x,2)[1][:,1]; near=(d<520)&(np.array(WGS.inv(P[:,0],P[:,1],P[j,0],P[j,1])[2])<500); print('[dots]',len(P),'addresses,',int(near.sum()),'with a neighbour under 500 m',flush=True); return P,near
def build():
    build_library(); build_gis(); build_data(); build_places(); build_city([('shop','sg_sub','brand'),('shop2','sg_sub','brand2'),('shop4','sg_sub','brand3')]+[('sh_'+k,'sg_'+k,k) for k in ('cafe','pizza','books','bakery','flowers','grocery','burger','grill','tailor')]); m8('school',g_school()); m8('station',g_station()); burger_parts(); title3d('t1','الدبوس',.30,face='paper')
    mat('coin_g','#C49A4A',rough=2,f0=.35,metal=.35); mat('coin_e','#8F6B2C',rough=3,f0=.2); model('coin',join([lathe([[(0,.002),(.044,.002)],[(.044,.002),(.046,0),(.053,0),(.055,.002),(.055,.012),(.053,.014),(.046,.014)],[(.046,.014),(.044,.0115),(0,.0115)]],40).mat(0)]+[rbox(.0012,.0085,.0016,.0003,1).tf(RY(i*math.pi/20)@T(0,.007,.0548)).mat(1) for i in range(40)]+[rbox(.012,.0008,.040,.0003,1).at(0,.0117,0).mat(1),rbox(.030,.0008,.010,.0003,1).at(0,.0117,-.012).mat(1)]),M('coin_g','coin_e'),ao=False)
    SF.skin('burlap','felt','#9A7B52',seed=11,rough=5,f0=.02,scale=2.); mt=MATS; q_=bump_(lathe([[(0,0),(.105,.004),(.140,.030),(.156,.10),(.158,.18),(.148,.27),(.115,.345),(.062,.392),(.046,.412),(.060,.440),(.088,.478),(.092,.490)],[(.092,.490),(.075,.478),(.03,.43)]],72),.011,16.,8); th_=np.arctan2(q_.P[:,0],q_.P[:,2]); y_=q_.P[:,1]; w_=np.clip((y_-.16)/.24,0,1); f_=1+(.02+.13*w_)*np.sin(th_*11+3*y_)*np.clip(y_/.05,0,1)+.05*np.sin(th_*3+1)*(1-w_); q_.P[:,0]*=f_*1.08; q_.P[:,2]*=f_*.86; rich('sack',join([SF.uvbox(q_,.25).mat(mt['burlap'])]+[tube([(.052*math.cos(q),.412+.005*math.sin(2*q)+dy,.052*math.sin(q)) for q in np.linspace(0,6.283,30)],.0055,7).mat(mt['cream']) for dy in(-.006,.005)]+[plane(.13,.085).at(0,.19,.162).mat(mt['paper'])]),ao=False)
    rich('sheet_s',join([rbox(.15,.003,.20,.001,1).mat(MATS['paper'])]+[rbox(.11*(1 if i%4 else .6),.0006,.005,.0002,1).at(-.02*(0 if i%4 else 1),.0018,-.075+.017*i).mat(MATS['grey']) for i in range(9)]),ao=False)
    G['P']=[(float(p[0]),float(p[1])) for p in places('research/pins.csv').values()]; G['lp']=Site('loop',-87.6262,41.8848,3300,['geo/chicago_loop_buildings.geojson','geo/chicago_loop_streets.geojson'],park=[[(-87.6241,41.8846),(-87.6175,41.8846),(-87.6165,41.8757),(-87.6170,41.8676),(-87.6236,41.8676)]]); dk=dict(tone=.62,names=0,towns=False,roads=False)
    G['us']=Map('us',-96,38.5,4900,**dk)
    G['ne']=Map('ne',-74.2,41.0,900); G['gulf']=Map('gulf',48.6,25.6,1500,hide=('الولايات المتحدة',)); G['eu']=Map('eu',22,53,5200); G['ww']=World(); G['ber']=Map('ber',-68,35,2600); G['bol']=Map('bol',-63,-17,2600,hide=('بوليفيا','البرازيل')); G['atl']=Map('atl',-6,61,3400); us_=read_us(); G['dots']=us_[0]; G['near']=us_[1]
    build_explain(); r=series('research/series/subway_us_units.csv'); G['c3']=Chart('units',{'a':[(q['year'],q['units']) for q in r]},'محال صب واي في أمريكا','محل',r.source)
    r=series('research/series/subway_us_change.csv'); G['c1']=Chart('closed',{'a':[(q['year'],q['change']) for q in r]},'صافي التغيّر في محال صب واي في أمريكا','محل',r.source)
    r=series('research/series/mcdonalds_world.csv'); G['c2']=Chart('mcd',{'a':[(q['year'],q['units']) for q in r]},'مطاعم ماكدونالدز في العالم','مطعم',r.source,xt={y:str(y) for y in (1958,1968,1978,1988,1996,2010,2025)})
from e1 import *
from e2 import *
from e3 import *

def thumb(t): # one restaurant, the ground under it, one question
    v=cam('bench',(.14,1.16,2.15),(.34,1.12,0),41,exposure=1.05,dof=2.5); put3(v,'land',T(-.12,TT+.385,0)); shadow(v,-.12,0,.8,.6,TT); put3(v,'diner',T(-.12,TT+.405,-.06)); scrim(v,'r',.75,.6); put(v,'من يملك',1850,330,215,halo=.8,wt='k'); put(v,'الأرض',1850,620,290,HERO_T,halo=.8,wt='k'); return v
