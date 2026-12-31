"""EXAMPLE of real maps, a real quarter and real numbers. To see it: copy over episode.py in a working copy, and
cp -r ../example/research . ; mkdir -p geo; cp ../example/geo/* geo/ ; python3 sheet.py data 2 960 1.6 4.6 8 11 14 17 20 22.5"""
from data import *
W=TM.W; PLACE={}
def build():
    global lp,c1,c2,me,us,P,CT; CT=series('research/series/subway_by_city.csv'); build_library(); build_gis(); build_data(); P=list(places('research/pins.csv').values())
    lp=Site('loop',-87.6262,41.8848,3300,['geo/chicago_loop_buildings.geojson','geo/chicago_loop_streets.geojson'],park=[[(-87.6241,41.8846),(-87.6175,41.8846),(-87.6165,41.8757),(-87.6170,41.8676),(-87.6236,41.8676)]]); me=Map('me',45,25,3600); us=Map('us',-96,38.5,4900,tone=.62,names=0,towns=False,roads=False)
    r=series('research/series/subway_us_change.csv'); c1=Chart('closed',{'a':[(q['year'],q['change']) for q in r]},'صافي التغيّر في محال صب واي، أمريكا','محل',r.source)
    r=series('research/series/mcdonalds_world.csv'); c2=Chart('mcd',{'a':[(q['year'],q['units']) for q in r]},'مطاعم ماكدونالدز في العالم','مطعم',r.source,xt={y:str(y) for y in (1958,1968,1978,1988,1996,2010,2025)})
CH='مواقع المحال 2024'; NEB='Natural Earth'; X=[-PRE,3,6,9,12,15,18,21,24]
@shot(X[0],X[1])
def d1(t): # a true radius, true buildings, one pin for every address
    k=eio(t,-1,3.5); v=lp.view(*P[0],lerp(2.0,1.35,k),lerp(-26,-14,k),46,36); lp.ring(v,t,0,1.,*P[0],1.0,up=.012); [lp.pin(v,t,.4+i*.09,*p,.9) for i,p in enumerate(P)]; scrim(v,'r',.5,.5); count(v,t,.4,2.2,0,len(P),1800,250,230,'محلاً'); source(v,t,-1,2.6,CH); return v
@shot(X[1],X[2],'whip',.45)
def d2(t): k=eio(t,2.5,6.5); v=lp.view(*P[0],.62,lerp(30,14,k),26,42); [lp.pin(v,t,3.2+i*.03,*p,.9) for i,p in enumerate(P)]; source(v,t,3.2,5.6,CH); return v
@shot(X[2],X[3],'push',.5)
def d3(t): v=me.view(None,None,2.45,0,56,36); me.tint(v,'BHR',eio(t,7,7.6)); me.border(v,t,6.4,7.8,'SAU',w=4); me.pin(v,t,7.2,50.586,26.2285); me.name(v,t,7.6,8.7,50.586,26.2285,'البحرين','1984',dx=260,dy=-150); source(v,t,6.2,8.6,NEB); return v
@shot(X[3],X[4],'cut')
def d4(t): v=c1.view(None,None,2.95,lerp(-9,3,eio(t,8.5,12.5))); c1.cols(v,t,9.3,'a',.14); return v
@shot(X[4],X[5],'cut')
def d5(t): k=eio(t,11.5,15); v=c2.view(lerp(1985,1996,k),lerp(15000,20000,k),lerp(2.6,2.0,k),lerp(12,4,k)); c2.line(v,t,12.2,14.2,'a'); c2.mark(v,t,13.4,14.8,1996,20000,'عشرون ألفاً','عام 1996',dx=-280,dy=-130); return v
@shot(X[5],X[6],'push',.5)
def d6(t): k=eio(t,14.5,18.5); v=cam('bench',lerp3((.60,1.75,1.75),(.30,1.50,1.60),k),(0,.62,.05),36,dof=4); tiles(v,t,15.6,56,z=.03,size=1.05); count(v,t,15.6,17.2,0,56,1800,200,190,'من كل مئة'); source(v,t,15.3,17.7,'تقرير ماكدونالدز السنوي 2025'); return v
@shot(X[6],X[7],'slab',.7)
def d7(t): g=Globe(lerp(-40,20,eio(t,18,20.6)),30); v=cam('space',(0,.0,3.6),(0,0,0),34,**dict(SPACE,dof=.3)); g.draw(v); g.route(v,t,18.4,20.4,great((-73.195,41.179),(50.586,26.2285)),lift=.10); scrim(v,'r',.4,.4); count(v,t,18.4,20.4,0,10566,1820,250,150,'كم'); source(v,t,18.3,20.7,NEB); return v
@shot(X[7],X[8],'cut')
def d8(t): v=us.view(None,None,2.2,0,62,36); us.bars(v,t,21.4,{(q['lon'],q['lat']):q['stores'] for q in CT}); [us.name(v,t,22.2+.15*i,23.6,q['lon'],q['lat'],q['name'],f"{q['stores']:.0f} محلاً",dx=dx,dy=-120,size=44) for i,(q,dx) in enumerate(zip([z for z in CT if z['name'] in('شيكاغو','هيوستن','لوس أنجلوس')],(200,200,200)))]; source(v,t,21.2,23.7,'مواقع المحال 2024'); return v
