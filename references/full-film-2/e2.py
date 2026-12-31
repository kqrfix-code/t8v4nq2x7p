from acts import *
chapter(A(47)-.05,3); chapter(A(66)-.05,4)
NOLA=(-90.07,29.95)
# ------------------------------------------------ 3. the river and the salt
def globe_(t,a,b,l0,l1,ey=.0,z=3.1,tilt=22): k=eio(t,a-.6,b+.6); v=cam('space',(0,ey,z),(-.0,0,0),38,exposure=1.05,dof=1); g=Globe(lerp(l0,l1,k),tilt,c=(-.52,0,0)); g.draw(v); return v,g
@shot(c(47),c(48),'dip',.5)
def d01(t): b=W(47,'كيف'); v,g=globe_(t,A(47),A(48),-100,-30); g.route(v,t,b,Z(47)-.1,great(NOLA,(-10,36)),lift=.10,w=4); g.route(v,t,b+.4,Z(47),great((-10,36),(31,31)),lift=.05,w=4); g.spot(v,t,b-.2,*NOLA); scrim(v,'r',.4,.45); say(v,t,47,['*كيف* تصل الحبوب','إلى آخر العالم'],1800,400,b=A(48)-.4,size=78,big=1.6); return v
@shot(c(48),c(49),'cut')
def d02(t): # one grain, then a mountain of it
    b=W(48,'لكن'); k=eio5(t,b-.3,b+.9); v=cam('bench',lerp3((-.05,.70,.34),(.05,1.30,1.75),k),lerp3((.02,.63,.02),(.02,.76,0),k),38,exposure=.95,dof=lerp(9,3,k)); put3(v,'kernel',T(.0,TT+.0105,.16)@RY(.5)@S(.042)); shadow(v,.0,.16,.016,.6,TT); q=eio(t,b,Z(48)-.6); q>.02 and put_(v,'heap',-.15,-.12,.3+3.0*q,.3); scrim(v,'r',.6,.5); say(v,t,48,['خفيفةٌ','*ورخيصة*'],1800,330,b=b-.2,size=88,big=1.5); say(v,t,48,['مليون طنٍّ','*ثقيلٌ* جداً'] if 0 else ['منها *ثقيلٌ*','جداً'],1800,300,b=A(49)-.22,size=92,big=1.5) if t>b else None; return v
@shot(c(49),c(50),'push',.5)
def d03(t): v=out('river',t,A(49),A(50),(1.4,.55,2.6),(.6,.50,2.4),(.2,.22,-.4),(0,.22,-.4),42); x=lerp(1.2,.2,seg(t,A(49)-1,A(50)+1)); [ab(v,'barge',x-1.0*i,0,-.35) for i in range(3)]; ab(v,'tow',x-2.85,0,-.35); scrim(v,'r',.5,.45); say(v,t,49,['بأرخص','*ثمن*'],1800,280,b=A(50)-.22,size=96,big=1.6); return v
def riverline(): # the real course of the Mississippi, one line from north to south
    L=[]
    for layer in('rivers_lake_centerlines',):
        for g,p in ne(layer):
            if (p.get('name') or p.get('NAME') or '')=='Mississippi': L+=[np.array(q.coords)[:,:2] for q in gis_lines(g)]
    P=sorted(np.concatenate(L).tolist(),key=lambda q:-q[1]) if L else []; o=[]
    for x,y in P:
        if not o or abs(o[-1][1]-y)>.12: o.append((x,y))
    return o
from gis import _lines as gis_lines, ne
def riv(v,t,a,b): # the river lights up from north to south
    k=eio5(t,a,b); Q=[on(v,p) for p in part(G['miss'].path(G['RV']),max(.002,k))]; run=[]; ev('ink',a,0.) if t>=a else None
    for q in Q+[None]:
        if q is None: len(run)>1 and (line(v,run,9,'#7CCBE8',.95),line(v,run,3,'#E6F7FC',.8,0)); run=[]
        else: run.append(q)
@shot(c(50),c(51),'cut')
def d04(t): m=G['miss']; k=eio(t,A(50)-.6,A(51)+.5); v=m.view(-90.8,38.4,lerp(1.85,1.65,k),lerp(-6,4,k),58,38); riv(v,t,A(50)+.05,Z(50)+.1); m.name(v,t,W(50,'المسيسيبي')-.1,A(51)-.22,-90.2,38.7,'المسيسيبي',dx=260,dy=-150,size=66); m.spot(v,t,Z(50),*NOLA); source(v,t,A(50),A(51)-.4,NEB); return v
@shot(c(51),c(52),'cut')
def d05(t): v=out('river',t,A(51),A(52),(.75,.62,1.15),(.35,.50,1.0),(.0,.02,-.15),(-.05,.03,-.15),40,dof=3); ab(v,'barge',-.05+.02*math.sin(t*.7),.004*math.sin(t*1.3),-.15,.04); scrim(v,'r',.5,.45); say(v,t,51,['*صندوقٌ*','حديديٌّ كبير'],1800,240,b=A(52)-.22,size=84,big=1.7); return v
@shot(c(52),c(53),'whip',.4)
def d06(t): # exactly seventy
    a=W(52,'يحمل')-.4; v=tb(t,A(52),A(53),(.95,1.35,1.25),(.05,1.72,1.78),(.25,.68,0),(.0,.66,.0),40); L=[(.98-.215*(i%10),.36-.125*(i//10)) for i in range(70)]
    for i,(x,z) in enumerate(L): q=eout(t,a+.028*i,a+.028*i+.4,3); q>.03 and ab(v,'truckl',x+.5*(1-q),TT+.001,z,math.pi,.27)
    scrim(v,'t',.6,.45); count(v,t,a,a+2.4,0,70,1800,180,220,'شاحنة',out=A(53)-.22,col=HERO_T); source(v,t,A(52),A(53)-.4,'Iowa DOT'); return v
TOWX=[(-1.06+1.0*i,-.72+.315*j) for i in range(5) for j in range(3)]
def convoy(v,x,t,n=15,a=None): [ab(v,'bargel',x+px-1.0-(0 if a is None else 1.6*(1-eout(t,a+.10*i,a+.10*i+.7,3))),0,pz+.05) for i,(px,pz) in enumerate(TOWX[:n]) if a is None or t>a+.10*i]; ab(v,'tow',x-2.95,0,-.355,0,1.25)
@shot(c(53),c(54),'cut')
def d07(t): a=W(53,'خمسة')-.7; k=eio(t,A(53)-.6,A(54)+.5); v=cam('river',lerp3((1.2,2.2,3.4),(.4,2.7,3.9),k),lerp3((-.75,0,-.35),(-.75,0,-.45),k),46,**DAY); convoy(v,0,t,15,a); scrim(v,'t',.35,.35); count(v,t,a,a+1.9,0,15,1800,180,210,'صندوقاً',out=A(54)-.22,col=HERO_T); source(v,t,A(53),A(54)-.4,'Iowa DOT'); return v
@shot(c(54),c(55),'cut')
def d08(t): x=lerp(.0,1.0,seg(t,A(54)-1,A(55)+1)); v=out('river',t,A(54),A(55),(3.1,.95,2.1),(2.9,.85,2.3),(-.5,.0,-.45),(-.3,.02,-.45),46); convoy(v,x,t); wake(v,t,x-3.4,-.355); scrim(v,'r',.35,.42); a=W(54,'ألفٍ')-.8; count(v,t,a,Z(54)-.1,0,1050,1800,220,220,'شاحنة',out=A(55)-.22,col=HERO_T); source(v,t,A(54),A(55)-.4,'Iowa DOT'); return v
@shot(c(55),c(56),'push',.45)
def d09(t): m=G['miss']; k=eio5(t,A(55)-.22,W(55,'نصف')); v=m.view(lerp(-90.8,-89.8,k),lerp(38.4,30.6,k),lerp(1.7,.85,k),lerp(-5,5,k),54,36); riv(v,t,A(55)-9,A(55)-8); m.spot(v,t,A(55)+.1,*NOLA); [m.route(v,t,W(55,'يخرج')+.15*i,W(55,'يخرج')+1.2+.15*i,[(lerp(-89.2,-87+2.2*i,q)+.5*math.sin(q*3.1)*(i-1),lerp(29.0,26.4,q)) for q in np.linspace(0,1,24)],w=5) for i in range(3)]; scrim(v,'r',.5,.42); gauge(v,t,W(55,'نصف')-.3,W(55,'نصف')+.7,50,1560,340,170,'بالمئة',out=A(56)-.22); source(v,t,A(55),A(56)-.4,'USDA 2023'); return v
@shot(c(56),c(57),'cut')
def d10(t): v=out('river',t,A(56),A(57),(-.5,.42,1.6),(-.3,.40,1.45),(0,.1,-.3),(.05,.1,-.3),40); ab(v,'barge_e',-.1,0,-.3,.06); scrim(v,'r',.5,.45); say(v,t,56,['*مشكلة*'],1800,330,b=A(57)-.22,size=110,big=1.3); return v
@shot(c(57),c(58),'cut')
def d11(t): b=W(57,'ترجع')-.2; v=out('river',t,A(57),A(58),(.2,1.7,2.5),(-.1,1.6,2.45),(0,.05,-.45),(0,.05,-.45),46); x=lerp(-1.5,1.7,eio(t,A(57)-.5,b+.3)); ab(v,'barge',x,0,-.05); ab(v,'tow',x-.86,0,-.05); y=lerp(3.0,-.7,eio(t,b-.6,A(58)+.5)); ab(v,'barge_e',y,0,-1.0,math.pi); ab(v,'tow',y+.86,0,-1.0,math.pi); scrim(v,'t',.45,.4); pop(v,t,W(57,'ممتلئة')-.1,A(58)-.22,'تنزل ممتلئة',1800,170,72,HERO_T); pop(v,t,W(57,'فارغة')-.1,A(58)-.22,'ترجع فارغة',120,170,72,PAPER,'l'); return v
@shot(c(58),c(59),'cut')
def d12(t): v=out('river',t,A(58),A(59),(.60,.62,.42),(.20,.72,.35),(.0,0,-.3),(-.1,0,-.3),44,dof=5); ab(v,'barge_e',-.05,0,-.3,.05); scrim(v,'r',.5,.45); say(v,t,58,['شيءٍ *تملؤها* به'],1800,300,b=A(59)-.22,size=76,big=1.5); return v
@shot(c(59),c(60),'cut')
def d13(t): # salt falls in
    s=W(59,'الملح'); v=out('river',t,A(59),A(60),(.55,.60,.95),(.25,.52,.85),(-.02,.04,-.2),(-.05,.05,-.2),42,dof=4); ab(v,'barge_e' if t<s else 'barge_s',-.05,0,-.2,.05); r=np.random.RandomState(5); q=t-(s-.9)
    if 0<q<1.5:
        for i in range(90): u=(q*1.6+r.rand())%1.; q2=min(1,q*2)*(1 if q<1.1 else (1.5-q)/.4); r.rand()<q2 and v.add(D['heap_s~0'] if 0 else D['unitbar'],T(-.05+r.uniform(-.36,.36),.06+.75*(1-u*u),-.2+r.uniform(-.10,.10))@RY(r.uniform(0,3))@S(.011,.011,.011),[MATS['salt_s']])
    scrim(v,'r',.55,.46); pop(v,t,W(59,'وتسعمئةٍ'),s-.35,'1954',1800,280,190,PAPER); pop(v,t,s-.02,A(60)-.22,'الملح',1800,300,200,HERO_T); source(v,t,A(59),A(60)-.4,'Cargill History'); return v
@shot(c(60),c(61),'cut')
def d14(t): v=out('river',t,A(60),A(61),(-2.1,.7,2.3),(-1.5,.62,2.2),(-.1,.12,-.4),(-.2,.12,-.4),42); x=lerp(.9,-.4,seg(t,A(60)-1,A(61)+1)); [ab(v,'barge_s',x-1.0*i,0,-.35,math.pi) for i in range(2)]; ab(v,'tow',x+.86,0,-.35,math.pi); wake(v,t,x+1.3,-.35,-1); scrim(v,'r',.5,.45); say(v,t,60,['تجارةٌ','*جديدة*'],1800,260,b=A(61)-.22,size=92,big=1.6); return v
def wake(v,t,x,z,s=1): # white water behind the pushing boat
    for i in range(16): u=((t*.5+i/16)%1.); glow_puff(v,(x-s*1.2*u,.015,z+(.05+.16*u)*(1 if i%2 else -1)),.05+.09*u,.38*(1-u))
CLE=(-81.70,41.50)
@shot(c(61),c(62),'dip',.5)
def d15(t): m=G['erie']; a=W(61,'بحيرةٍ'); k=eio(t,A(61)-.6,A(62)+.4); v=m.view(lerp(-83.5,-81.7,k),lerp(42.8,41.95,k),lerp(1.85,1.0,k),lerp(-8,5,k),54,36); m.spot(v,t,W(61,'منجم'),*CLE); m.name(v,t,W(61,'منجم')+.2,A(62)-.4,*CLE,'منجم الملح','كليفلاند',dx=250,dy=150,size=60); m.name(v,t,a,A(62)-.4,-81.2,42.2,'بحيرة إيري',dx=-240,dy=-140,size=54); source(v,t,A(61),A(62)-.4,'AP 2026'); return v
MY=TT+1.03
def mine(v,t=0.,lift=None): put3(v,'mine',T(0,MY,0)); shadow(v,0,0,.8,.6,TT)
@shot(c(62),c(63),'cut')
def d16(t): v=tb(t,A(62),A(63),(-.20,1.62,2.45),(.05,1.45,2.32),(.42,1.18,0),(.46,1.16,0),42); mine(v); ab(v,'ship',-.25,MY+.004,.05,0,.30); a=W(62,'خمسمئةٍ')-.3; q=eio(t,a,Z(62)); v.add(D['unitbar'],T(.68,lerp(MY-.02,MY-.60,q),.345)@S(.062,.07,.03),M('hero_f')); measure(v,t,a,A(63)-.22,(-.83,MY,.33),(-.83,MY+MINE_Y+.02,.33),'العمق',off=-46 if 0 else 46,size=48); scrim(v,'r',.45,.36); count(v,t,a,Z(62),0,550,1830,200,190,'متراً',out=A(63)-.22,col=HERO_T); source(v,t,A(62),A(63)-.4,'AP 2026'); return v
@shot(c(63),W(63,'تمشي',1)-.4,'cut')
def d17(t): b=W(63,'وتحتها'); k=eio5(t,b-.5,b+.9); v=cam('bench',lerp3((-.25,1.95,1.35),(-.10,1.12,1.15),k),lerp3((-.10,1.64,0),(-.10,.88,0),k),40,exposure=.95,dof=3); mine(v); x=lerp(-.55,.15,seg(t,A(63)-1,A(64))); ab(v,'ship',x,MY+.004,.05,0,.36); [ab(v,'dumper',((-.5+.75*i+.16*(t-A(63)))%1.5)-.78,MY+MINE_Y-.185,.255,0,.26) for i in range(2)]; scrim(v,'r',.45,.42); say(v,t,63,['سفنٌ *تمشي*'],1800,220,b=b-.15,size=76,big=1.5); say(v,t,63,['أنفاقٌ من *الملح*'],1800,240,b=W(63,'تمشي',1)-.45,size=76,big=1.5) if t>b+.1 else None; return v
@shot(W(63,'تمشي',1)-.4,c(64),'push',.4)
def d18(t): a=W(63,'تمشي',1)-.4; v=room('tunnel',t,a,A(64),(.62,.40,1.7),(.55,.38,1.3),(.05,.34,-1.),(.0,.32,-1.),48,dof=3); z=lerp(-4.2,-.3,seg(t,a-.4,A(64)+.3)); ab(v,'dumper',-.15,0,z,-math.pi/2,1.55); shadow(v,-.15,z,.26,.5,0.); return v
@shot(c(64),c(65),'cut')
def d19(t): z=lerp(1.6,-1.6,seg(t,A(64)-.6,A(65)+.6)); v=cam('tunnel',(.10,.62,z),(.0,.58,z-3.),52,dof=2,focus=2.4); scrim(v,'r',.45,.45); count(v,t,W(64,'أكثر')-.2,Z(64),0,6,1800,300,240,'كيلومترات',out=A(65)-.22,col=HERO_T); source(v,t,A(64),A(65)-.4,'AP 2026'); return v
@shot(c(65),c(66),'cut')
def d20(t): # salt melts the snow on a road
    b=W(65,'يُرشّ'); m0=W(65,'فيذوب')-.5; v=tb(t,A(65),A(66),(.75,1.15,1.15),(.05,1.18,1.25),(.0,.68,0),(.0,.68,0),40); put_(v,'road',0,0,1.); x=lerp(-1.0,.95,eio(t,b-.2,m0+.7)); q=1-eio(t,m0,m0+1.4); q>.02 and put3(v,'snowm',T(0,TT-.014*(1-q),0),alpha=q,layer=1); b-.3<t and ab(v,'truck',x,TT+.012,.02,0,.72); r=np.random.RandomState(2)
    if t>b: [v.add(D['unitbar'],T(q_,TT+.016+.05*max(0,1-(t-b-(q_+.9)/1.6*(m0+.6-b))*4)*r.rand(),r.uniform(-.16,.20))@S(.008,.008,.008),[MATS['salt_s']]) for q_ in r.uniform(-.70,.70,150) if q_<x-.25 and q>.05]
    scrim(v,'t',.55,.45); say(v,t,65,['ليس *للطعام*'],1800,180,b=b-.2,size=84,big=1.45); say(v,t,65,['فيذوب *الثلج*'],1800,180,b=A(66)-.22,size=84,big=1.45) if t>m0+.3 else None; return v
# ------------------------------------------------ 4. ships and narrow ways
def ship(v,x,z,ry=0.,s=1.,w=(1.,1.),t=0.,wt=1.): # w = how far each wing stands up, 0..1
    y=.006*math.sin(t*.9+x)*s; M_=T(x,y,z)@RY(ry)@RZ(.006*math.sin(t*.8+x))@S(s); put3(v,'ship',M_)
    for q,px in zip(w or (),(-.28,.465)): q>.0 and put3(v,'wing',M_@T(px,.142,0)@RZ((1-q)*1.52)@RY(.35)@S(1))
def wakes(v,t,x,z,ry=0.,s=1.):
    M_=T(x,0,z)@RY(ry)@S(s)
    for i in range(14): u=((t*.35+i/14)%1.); p=(M_@np.array([-.95-1.0*u,.012,(.06+.20*u)*(1 if i%2 else -1),1]))[:3]; glow_puff(v,tuple(p),(.05+.10*u)*s,.36*(1-u))
    for i in range(6): u=((t*.6+i/6)%1.); p=(M_@np.array([.90-.35*u,.012,(.05+.12*u)*(1 if i%2 else -1),1]))[:3]; glow_puff(v,tuple(p),(.03+.04*u)*s,.40*(1-u))
@shot(c(66),c(67),'dip',.5)
def e01(t): x=lerp(-.9,.2,seg(t,A(66)-1,A(67)+1)); v=out('sea',t,A(66),A(67),(1.9,.42,2.0),(1.7,.55,2.2),(.1,.20,0),(.0,.22,0),40); ship(v,x,-.1,0,1.,None,t); wakes(v,t,x,-.1); scrim(v,'r',.45,.45); say(v,t,66,['إلى','*البحر*'],1800,260,b=A(67)-.22,size=96,big=1.7); return v
@shot(c(67),c(68),'cut')
def e02(t): # a sea full of ships
    k=eio(t,A(67)-.7,A(68)+.5); v=cam('sea',lerp3((.6,1.1,3.0),(.0,2.0,4.2),k),lerp3((0,.1,-1.),(0,0,-2.2),k),46,**dict(DAY,dof=1.5)); r=random.Random(4)
    for i in range(34): x=-4.6+1.55*(i%7)+r.uniform(-.3,.3)+.10*(t-A(67)); z=.6-1.35*(i//7)+r.uniform(-.25,.25); ship(v,x,z,0,.62,None,t); i<14 and wakes(v,t,x,z,0,.62)
    scrim(v,'t',.45,.42); count(v,t,W(67,'أكثر')-.2,W(67,'سفينة')+.1,0,600,1800,190,220,'سفينة وأكثر',out=A(68)-.22,col=HERO_T); source(v,t,A(67),A(68)-.4,'Cargill Ocean'); return v
@shot(c(68),c(69),'push',.45)
def e03(t): m=G['ww']; k=eio(t,A(68)-.7,A(69)+.5); v=m.view(None,None,lerp(3.15,2.95,k),lerp(-5,5,k),58,36); m.dots(v,t,A(68)-.1,Z(68),G['PORT'],r=4.6); scrim(v,'b',.6,.42); count(v,t,A(68)+.1,Z(68)-.1,0,1000,1800,870,200,'ميناء',out=A(69)-.22,col=HERO_T); source(v,t,A(68),A(69)-.4,'Natural Earth موانئ العالم'); return v
@shot(c(69),c(70),'cut')
def e04(t): v=tb(t,A(69),A(70),(.50,1.45,1.95),(-.05,1.35,1.80),(.05,.86,0),(.05,.88,0),42); a=W(69,'مئةٍ')-.6; q=eio(t,A(69)-.1,Z(69)); [put_(v,'heap',x,z,s*max(.05,min(1,q*3-i*.6))) for i,(x,z,s) in enumerate(((-.12,-.02,2.6),(.62,.08,1.8),(-.86,.10,1.7)))]; scrim(v,'t',.55,.45); count(v,t,a,Z(69),0,180,1800,190,220,'مليون طن',out=A(70)-.22,col=HERO_T); source(v,t,A(69),A(70)-.4,'Cargill Ocean'); return v
@shot(c(70),c(71),'cut')
def e05(t): x=lerp(-.4,.15,seg(t,A(70)-1,A(71)+1)); v=out('sea',t,A(70),A(71),(1.5,.36,1.5),(1.2,.38,1.6),(.05,.18,0),(.05,.2,0),40); ship(v,x,-.05,0,1.,None,t); wakes(v,t,x,-.05); scrim(v,'r',.45,.45); pop(v,t,W(70,'وثلاثةٍ')-.2,W(70,'فكرةً')-.2,'2023',1800,260,200,HERO_T); say(v,t,70,['بشكلٍ','*جديد*'],1800,260,b=A(71)-.22,size=92,big=1.6) if t>W(70,'فكرةً') else None; return v
@shot(c(71),c(72),'cut')
def e06(t): # two solid sails stand up
    a=W(71,'شراعين')-.3; x=lerp(.0,.25,seg(t,A(71)-1,A(72)+1)); v=out('sea',t,A(71),A(72),(-1.25,.42,1.45),(-.75,.50,1.75),(.02,.26,0),(.08,.27,0),40); ship(v,x,-.05,0,1.,(eio(t,a,a+1.3),eio(t,a+.35,a+1.65)),t); wakes(v,t,x,-.05); scrim(v,'r',.45,.45); b=W(71,'لكنهما'); say(v,t,71,['*شراعين*','كبيرين'],1800,240,b=b-.15,size=88,big=1.5); say(v,t,71,['ليسا من','*القماش*'],1800,240,b=A(72)-.22,size=88,big=1.5) if t>b else None; source(v,t,A(71),A(72)-.4,'Bloomberg 2023'); return v
@shot(c(72),c(73),'cut')
def e07(t): b=W(72,'بنايةٍ')-.4; v=tb(t,A(72),A(73),(-.25,1.05,1.75),(.05,1.05,1.65),(.05,.96,0),(.05,.96,0),40); put_(v,'wing',-.42,0,1.95,.5); fall(v,t,b,'block10',.16,0,1.80,-.35,snd='thud'); measure(v,t,W(72,'سبعةٌ')-.2,A(73)-.22,(-.62,TT+.02,.0),(-.62,TT+.63,.0),'',off=50,size=52); pop(v,t,W(72,'سبعةٌ')-.2,A(73)-.22,'37 متراً',1800,260,120,HERO_T); [(p:=on(v,(.16,TT,.22))) and pop(v,t,b+.3,A(73)-.22,'10 طوابق',p[0],p[1]+30,56,PAPER,'c','s')]; scrim(v,'r',.55,.42); return v
@shot(c(73),c(74),'cut')
def e08(t): # the wind pushes
    x=lerp(-.5,.4,seg(t,A(73)-1,A(74)+1)); v=out('sea',t,A(73),A(74),(.35,.72,2.05),(.15,.66,1.95),(.05,.26,0),(.05,.26,0),40); ship(v,x,-.05,0,1.,(1,1),t); wakes(v,t,x,-.05); r=np.random.RandomState(3)
    for i in range(12): u=((t*.45+r.rand())%1.); y=.24+.40*r.rand(); z=r.uniform(-.25,.35); x0=-1.9+3.6*u; P=[on(v,(x0+.045*j,y+.012*math.sin(j*.5+i),z)) for j in range(12)]; P=[p for p in P if p]; len(P)>2 and line(v,P,2.2,PAPER,.42*math.sin(math.pi*u),0)
    scrim(v,'t',.35,.38); say(v,t,73,['وقودٍ *أقل*'],1800,190,b=A(74)-.22,size=90,big=1.5); return v
@shot(c(74),c(75),'cut')
def e09(t): a=W(74,'اليوم')-.35; v=tb(t,A(74),A(75),(-.35,1.15,1.35),(.05,1.10,1.25),(.0,.76,0),(.05,.76,0),40); [fall(v,t,a+.28*i,'drum',.20-.42*i,.02-.06*(i%2),1.9,.3*i,snd='can') for i in range(3)]; scrim(v,'r',.5,.42); count(v,t,a,W(74,'ثلاثة')+.3,0,3,1800,230,230,'أطنان في اليوم',out=A(75)-.22,col=HERO_T); source(v,t,A(74),A(75)-.4,'Bloomberg 2023'); return v
BOS,DAR=(29.07,41.12),(26.4,40.2)
@shot(c(75),c(76),'whip',.4)
def e10(t): m=G['turk']; k=eio5(t,A(75)-.22,Z(75)); v=m.view(lerp(33,28.9,k),lerp(42.5,41.0,k),lerp(1.9,.80,k),lerp(-10,4,k),54,36); m.spot(v,t,W(75,'ضيقٍ')-.2,*BOS); scrim(v,'r',.45,.42); say(v,t,75,['طريقٍ *ضيقٍ*','جداً'],1800,240,b=A(76)-.22,size=84,big=1.6); source(v,t,A(75),A(76)-.4,NEB); return v
@shot(c(76),c(77),'cut')
def e11(t): m=G['turk']; k=eio(t,A(76)-.6,A(77)+.5); v=m.view(28.6,40.9,lerp(.85,1.05,k),lerp(4,-5,k),54,36); m.spot(v,t,A(76)-1,*BOS); m.spot(v,t,W(76,'مضيقين')-.1,*DAR); m.name(v,t,W(76,'مضيقين'),A(77)-.22,*BOS,'البوسفور',dx=-220,dy=-170,size=54); m.name(v,t,W(76,'مضيقين')+.3,A(77)-.22,*DAR,'الدردنيل',dx=-200,dy=130,size=54); m.route(v,t,A(76)+.1,Z(76),[(31.5,43.6),(29.2,41.3),(29.0,41.0),(28.2,40.75),(27.0,40.45),(26.3,40.1),(25.6,39.8),(25.0,38.4)],w=6); scrim(v,'r',.80,.42); gauge(v,t,A(76)+.05,A(76)+1.0,20,1590,330,160,'بالمئة',out=A(77)-.22); source(v,t,A(76),A(77)-.4,'Chatham House 2017'); return v
MENA='SAU ARE QAT BHR KWT OMN YEM IRQ IRN JOR SYR LBN EGY LBY TUN DZA MAR SDN'.split()
@shot(c(77),c(78),'push',.45)
def e12(t): m=G['mena']; b=W(77,'مضيقٍ'); k=eio(t,A(77)-.7,A(78)+.5); v=m.view(lerp(36,41,k),lerp(27,27.5,k),lerp(2.15,1.85,k),lerp(-5,5,k),56,36); m.glow(v,'mena',MENA,eio(t,W(77,'منطقتنا')-1.4,W(77,'منطقتنا')),HERO,.50); m.spot(v,t,b-.1,56.4,26.6,r=11); m.spot(v,t,b+.15,*BOS,r=11); scrim(v,'t',.95,.44); say(v,t,77,['ليس له *طريقٌ* بديل'],1800,170,b=A(78)-.22,size=76,big=1.4) if t>b else pop(v,t,W(77,'ثلث')-.1,b-.35,'أكثر من الثلث',1800,170,100,HERO_T); source(v,t,A(77),A(78)-.4,'Chatham House 2017'); return v
@shot(c(78),c(79),'cut')
def e13(t): x=lerp(-.6,-.1,eout(t,A(78)-1.4,W(78,'المضيق')+.3,3)); v=out('sea',t,A(78),A(79),(1.7,.55,1.9),(1.45,.50,1.8),(.0,.2,0),(.0,.2,0),40); ship(v,x,-.05,0,1.,None,t); [ship(v,x-1.9*(i+1),-.05-.5*i,0,.9,None,t) for i in range(2)]; scrim(v,'r',.45,.45); say(v,t,78,['تأخر','*القمح*'],1800,260,b=A(79)-.22,size=92,big=1.7); return v
fx(W(59,'الملح')-.8,'sugar',2); fx(W(59,'الملح')-.4,'sugar',2); fx(W(65,'يُرشّ'),'truck',-3); fx(W(63,'تمشي',1)-.2,'truck',-3); fx(W(71,'شراعين')-.3,'servo',0,-.2); fx(W(71,'شراعين')+.05,'servo',0,.2); fx(W(48,'لكن'),'cart',-4)
