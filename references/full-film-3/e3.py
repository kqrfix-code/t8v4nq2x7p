from hlp import *
chapter(A(63)-1.45,5); chapter(A(81)-1.45,6)
def tun(t,a,b,l0,l1,d0,d1,k0=1.): m=G['naf']; k=eio(t,a-.6,b+.5); v=m.view(lerp(l0[0],l1[0],k),lerp(l0[1],l1[1],k),lerp(d0,d1,k),lerp(-4,4,k),56,36); return m,v
# ------------------------------------------------ 4. a summer in Tunisia
@shot(c(52),c(53),'dip',.5)
def f01(t):
    m,v=tun(t,A(52),A(53),(10,30.5),(10,33.0),1.6,1.05); a=W(52,'تونس')-.3; m.glow(v,'t_TUN',['TUN'],eio(t,a,a+.6),HERO,.52); m.border(v,t,a,a+1.3,'TUN',w=4); scrim(v,'r',.5,.42); say(v,t,52,['*تونس*'],1800,280,b=A(53)-.22,size=105,big=1.6); return v
@shot(c(53),c(54),'cut')
def f02(t): a=W(53,'ثلاثين')-.4; v=tb(t,A(53),A(54),(-.30,1.12,1.35),(.02,1.06,1.25),(.03,.82,0),(.04,.82,0),40); put_(v,'gtO',-.50,.0,1.35); scrim(v,'r',.6,.48); count(v,t,a,Z(53)-.4,0,30000,1800,360,170,'لتر في اليوم وأقل',out=A(54)-.22); source(v,t,A(53),A(54)-.4,'Associated Press 2021'); return v
@shot(c(54),c(55),'cut')
def f03(t): a=W(54,'مئتين')-.5; v=tb(t,A(54),A(55),(.0,1.30,1.75),(.0,1.26,1.66),(.0,.84,0),(.0,.84,0),42); [(put_(v,'gtO',.50-.28*(i%5),.16-.30*(i//5),1.0) if i==0 else fall(v,t,a+.12*i,'gtO',.50-.28*(i%5),.16-.30*(i//5),1.0,snd='can')) for i in range(8)]; scrim(v,'t',.55,.45); count(v,t,a,Z(54),30000,230000,1800,190,210,'لتر في اليوم وأكثر',out=A(55)-.22,col=RIV_L); source(v,t,A(54),A(55)-.4,'Associated Press 2021'); return v
@shot(c(55),c(56),'cut')
def f04(t): # eight wanted, a little over three made
    a=W(55,'مئة')-.3; q=eio(t,A(55)+.2,a+.6); v=tb(t,A(55),A(56),(.0,1.26,1.66),(.0,1.22,1.58),(.0,.84,0),(.0,.84,0),42); [put_(v,'gtO' if i<3 else 'gtN',.50-.28*(i%5),.16-.30*(i//5),1.0,tint=(1,1,1) if i<3 else (lerp(1,.30,q),)*3) for i in range(8)]; scrim(v,'t',.55,.45); count(v,t,a,a+.8,0,100000,1800,190,210,'لتر تعطيها المصانع',out=A(56)-.22,col=HERO_T); source(v,t,A(55),A(56)-.4,'Associated Press 2021'); return v
@shot(c(56),c(57),'push',.5)
def f05(t):
    m=G['ww']; k=eio(t,A(56)-.6,A(57)+.5); v=m.view(lerp(23,24,k),lerp(27,28,k),lerp(1.15,1.05,k),lerp(-4,4,k),58,36); m.glow(v,'t_TUN',['TUN'],1.,HERO,.6)
    for w,q,p in (('مصر','EGY',(29,27)),('والجزائر','DZA',(3.5,30)),('والمغرب','MAR',(-6,32)),('وقطر','QAT',(51.2,25.3))): a=W(56,w)-.15; m.glow(v,'t_'+q,[q],eio(t,a,a+.5),RIVAL,.50); m.route(v,t,a+.1,a+.9,great(p,TUN_P),lift=.06,w=4,col=RIVAL)
    scrim(v,'t',.45,.4); say(v,t,56,['مصر والجزائر والمغرب وقطر'],1800,170,b=A(57)-.22,size=60,big=1.); source(v,t,A(56),A(57)-.4,'Reuters 2021'); return v
@shot(c(57),W(57,'فيها')-.15,'cut')
def f06(t): e=W(57,'فيها'); b=W(57,'طائرةٌ')-.2; m=G['mena']; k=eio(t,A(57)-.6,e+.4); v=m.view(lerp(30,24,k),lerp(29.5,32,k),lerp(1.9,1.65,k),lerp(4,-3,k),56,36); m.glow(v,'t_SAU',['SAU'],1.,HERO,.46); m.glow(v,'t_TUN',['TUN'],1.,HERO,.5); m.route(v,t,A(57)+.3,e,great(KSA,TUN_P),lift=.14,w=6); scrim(v,'t',.5,.4); pop(v,t,A(57)+.05,e-.2,'1 سبتمبر 2021',1800,180,96,HERO_T); source(v,t,A(57),e-.4,'Arab News 2021'); return v
@shot(W(57,'فيها')-.15,c(58),'cut')
def f07(t): b=W(57,'فيها')-.15; a=W(57,'ألفا')-.2; k=eout(t,b-.6,A(58)+.6,2.); x=lerp(-3.2,.1,k); v=cam('sand',lerp3((1.5,.66,3.0),(1.2,.60,2.9),k),lerp3((.35,.55,-.3),(.35,.50,-.3),k),46,**DAY); dunes(v); jet(v,x,lerp(.75,.36,min(1,k*1.3)),-.5,0,1.35,lerp(.05,0,k)); shadow(v,x,-.5,.5,.5*k,0.); scrim(v,'t',.45,.42); count(v,t,a,W(57,'أسطوانة')+.1,0,2000,1800,200,220,'أسطوانة أكسجين',out=A(58)-.22,col=HERO_T); source(v,t,b,A(58)-.4,'Arab News 2021'); return v
def isos(v,t,times): # tanks of twenty tonnes, twelve of them would not fit: ten
    for i in range(10):
        x,z=.62-.41*(i%4),.24-.24*(i//4)
        if times[i] is None: put_(v,'iso',x,z,.62,.03*math.sin(i*2.))
        else: fall(v,t,times[i],'iso',x,z,.62,.03*math.sin(i*2.),snd='thud')
IV=dict(e0=(.30,1.45,1.90),e1=(.0,1.40,1.80),a0=(.02,.86,0),a1=(.02,.86,0),fov=42)
@shot(c(58),c(59),'cut')
def f08(t): a=W(58,'أربعون')-.2; v=tb(t,A(58),A(59),**IV); isos(v,t,[a+.25*i if i<2 else 1e9 for i in range(10)]); scrim(v,'r',.6,.42); pop(v,t,A(58)+.05,a-.1,'ديسمبر 2021',1800,320,92); count(v,t,a,a+.7,0,40,1800,320,250,'طناً',out=A(59)-.22,col=HERO_T); source(v,t,A(58),A(59)-.4,'Arab News 2021'); return v
@shot(c(59),c(60),'cut')
def f09(t): a=W(59,'مئةٌ')-.2; v=tb(t,A(59),A(60),(.05,1.40,1.80),(-.10,1.38,1.74),(.02,.86,0),(.02,.86,0),42); isos(v,t,[None if i<2 else a+.13*(i-2) for i in range(10)]); scrim(v,'r',.6,.42); pop(v,t,A(59)+.05,a-.1,'يناير 2022',1800,320,92); count(v,t,a,a+1.1,0,160,1800,320,250,'طناً',out=A(60)-.22,col=HERO_T); source(v,t,A(59),A(60)-.4,'KSrelief 2022'); return v
@shot(c(60),c(61),'cut')
def f10(t): b=W(60,'وُعدت')-.2; v=tb(t,A(60),A(61),(-.10,1.38,1.74),(-.25,1.45,1.85),(.02,.92,0),(.02,.98,0),42); isos(v,t,[None]*10); scrim(v,'r',.62,.45); pop(v,t,A(60)-.02,A(61)-.22,'200 طن',1800,260,160,HERO_T); say(v,t,60,['وُعدت به تونس','منذ *البداية*'],1800,470,b=A(61)-.22,size=62,big=1.6) if t>b else None; source(v,t,A(60),A(61)-.4,'Gulf News 2021'); return v
@shot(c(61),c(62),'cut')
def f11(t):
    a=W(61,'خمسة')-.1; v=out('sand',t,A(61),A(62),(1.3,.80,3.3),(1.0,.76,3.1),(.35,.40,-.5),(.35,.40,-.5),46); dunes(v); ab(v,'hosp',.2,0,-1.75,.05,1.1)
    for i in range(5): q=back(t,a+.18*i,a+.18*i+.4,1.2); q>.03 and (ab(v,'psa',-1.75+.78*i,0,.10,0,.72*q),shadow(v,-1.75+.78*i,.10,.30*q,.5,0.))
    scrim(v,'t',.5,.44); say(v,t,61,['خمسة *مولدات* أكسجين'],1800,180,b=A(62)-.22,size=80,big=1.5); source(v,t,A(61),A(62)-.4,'Gulf News 2021'); return v
@shot(c(62),c(63),'cut')
def f12(t): b=W(62,'لن')-.2; v=ward_(t,A(62),A(63),(1.0,1.45,2.8),(.75,1.40,2.5),(.18,.88,.4),(.18,.88,.4)); scrim(v,'r',.66,.54); say(v,t,62,['الصحة العسكرية','*التونسية*'],1800,360,b=b-.15,size=70,big=1.6); say(v,t,62,['لن ينسى','هذا *الموقف*'],1800,360,b=A(63)-.22,size=78,big=1.8) if t>b-.1 else None; source(v,t,A(62),A(63)-.4,'Al Eqtisadiah 2021'); return v
# ------------------------------------------------ 5. what stays
@shot(c(63),c(64),'dip',.6)
def g01(t): v=tb(t,A(63),A(64),(-.45,1.10,1.35),(.0,1.04,1.22),(.04,.80,0),(.05,.80,0),40,dof=4); put_(v,'iso',-.34,-.05,.85,.35); put_(v,'cylw',.10,.16,1.45,.4); scrim(v,'r',.62,.5); say(v,t,63,['سؤالٌ','*أصعب*'],1800,370,b=A(64)-.22,size=100,big=1.9); return v
@shot(c(64),c(65),'cut')
def g02(t): b=W(64,'والخزان'); d=W(64,'فماذا'); v=tb(t,A(64),A(65),(.0,1.08,1.30),(.05,1.03,1.20),(.05,.80,0),(.05,.80,0),40,dof=4); q1,q2=eio(t,W(64,'تفرغ')-.2,W(64,'تفرغ')+.5),eio(t,b+.3,b+1.0); put_(v,'iso',-.34,-.05,.85,.35,tint=(1-.68*q2,)*3); put_(v,'cylw',.10,.16,1.45,.4,tint=(1-.68*q1,)*3); scrim(v,'r',.64,.5); say(v,t,64,['الأسطوانة *تفرغ*','والخزان يفرغ'],1800,350,b=d-.15,size=70,big=1.6); say(v,t,64,['فماذا','بعد *ذلك*'],1800,360,b=A(65)-.22,size=88,big=1.9) if t>d-.1 else None; return v
@shot(c(65),c(66),'cut')
def g03(t): # thirty beds lit of one hundred
    a=W(65,'ثلاثون')-.5; k=eio(t,A(65)-.6,A(66)+.5); v=cam('yard',lerp3((.9,2.0,3.0),(.6,2.15,3.2),k),lerp3((.35,.05,-.7),(.35,.05,-.7),k),46,**dict(DAY,dof=1.2))
    for i in range(100): q=eio(t,a+.03*i,a+.03*i+.3) if i<30 else 0.; f=lerp(.24,1.,q) if t>W(65,'يحصل')-.6 or i<30 else .7; ab(v,'bed',-1.75+.36*(i%10),.0,.65-.27*(i//10),0,.30,tint=(f,)*3)
    scrim(v,'r',.58,.42); count(v,t,W(65,'مئة')-.3,W(65,'مئة')+.5,0,100,1800,300,210,'مريض',out=a-.05) if t<a+.2 else count(v,t,a+.1,a+1.,0,30,1800,300,250,'من كل مئة',out=A(66)-.22,col=HERO_T); source(v,t,A(65),A(66)-.4,'Lancet Global Health Commission 2025'); return v
@shot(c(66),c(67),'push',.5)
def g04(t): b=W(66,'أسطواناتٍ'); v=out('sand',t,A(66),A(67),(-.9,.80,2.9),(-.6,.74,2.7),(.30,.42,-.5),(.32,.42,-.5),46); dunes(v); ab(v,'hosp',-.35,0,-1.2,.10,1.15); [ab(v,'cylw',-1.0+.17*i,0,.15+.06*(i%2),i,1.25,tint=(.66,.68,.70)) for i in range(8)]; scrim(v,'r',.52,.46); say(v,t,66,['*اليمن*'],1800,280,b=b-.4,size=100,big=1.6); say(v,t,66,['أسطواناتٍ','*متبرَّعٍ* بها'],1800,290,b=A(67)-.22,size=80,big=1.8) if t>b-.3 else None; source(v,t,A(66),A(67)-.4,'WHO 2024'); return v
@shot(c(67),c(68),'cut')
def g05(t): k=seg(t,A(67)-.8,A(68)+.8); x=lerp(-1.6,1.5,k); v=out('sand',t,A(67),A(68),(.2,.75,4.2),(.5,.80,4.0),(.30,.45,.2),(.40,.45,.2),44); dunes(v); ab(v,'ambu',x,.006,1.55,0,1.0); shadow(v,x,1.55,.3,.5,.006); [dust(v,t,A(67)+.5*i,lerp(-1.6,1.5,seg(A(67)+.5*i,A(67)-.8,A(68)+.8))-.3,.02,1.55,.35,8,i,1.6) for i in range(12)]; scrim(v,'r',.45,.42); say(v,t,67,['بحثاً عن','*الأكسجين*'],1800,270,b=A(68)-.22,size=78,big=1.8); source(v,t,A(67),A(68)-.4,'WHO 2024'); return v
@shot(c(68),c(69),'cut')
def g06(t): a=W(68,'تكن')-.4; v=out('sand',t,A(68),A(69),(1.0,.72,2.5),(.8,.68,2.3),(.35,.45,-.2),(.35,.45,-.2),44); dunes(v); ab(v,'hosp',.1,0,-1.75,.05,1.1); q=back(t,a,a+.6,1.1); q>.03 and ab(v,'psa',-.40,0,-.15,.10,1.55*q); q>.5 and shadow(v,-.40,-.15,.70,.5,0.); [dust(v,t,a+.2,-.4,.02,-.05,.8,20,3,1.3)]; ev('drop',a+.3,'thud'); scrim(v,'r',.5,.46); say(v,t,68,['لم تكن','المساعدة *شحنة*'],1800,290,b=A(69)-.22,size=72,big=1.8); return v
YST=[(46.35,13.9),(52.2,16.2),(48.9,15.9),(45.3,15.45),(46.8,14.55)]
@shot(c(69),c(70),'push',.5)
def g07(t): e=W(69,'ونفّذتها')-.15; m=G['yem']; a=W(69,'خمس')-.2; k=eio(t,A(69)-.6,A(70)+.4); v=m.view(lerp(47.6,48.6,k),lerp(17.5,16.4,k),lerp(1.45,1.15,k),lerp(-4,3,k),56,36); m.glow(v,'t_YEM',['YEM'],eio(t,A(69),A(69)+.7),HERO,.5,em=.9); [m.spot(v,t,a+.18*i,*p) for i,p in enumerate(YST)]; scrim(v,'r',.55,.44); say(v,t,69,['خمس','*محطاتٍ*'],1800,270,b=e-.1,size=90,big=1.8); pop(v,t,e+.1,A(70)-.22,'منظمة الصحة العالمية',1800,300,72); source(v,t,A(69),A(70)-.4,'WHO 2024'); return v
@shot(c(70),c(71),'cut')
def g08(t): v=out('sand',t,A(70),A(71),(1.0,.72,2.5),(.7,.66,2.3),(.35,.45,-.2),(.35,.45,-.2),44); dunes(v); station(v,t); ab(v,'hosp',.1,0,-1.75,.05,1.1); mstream(v,t,[(-.05,.45,.05),(.30,.30,.10),(.62,.42,.05)],'O',10,1.6,.45,.015); scrim(v,'r',.5,.46); say(v,t,70,['داخل','*المستشفى* نفسه'],1800,290,b=A(71)-.22,size=78,big=1.8); return v
@shot(c(71),c(72),'cut')
def g09(t):
    a=W(71,'اثنتين')-.3; v=out('sand',t,A(71),A(72),(.9,.95,2.3),(.7,1.05,2.5),(.35,.32,-.3),(.35,.30,-.3),44); dunes(v); station(v,t,-.95,1.3,False)
    for i in range(72): q=back(t,a+.018*i,a+.018*i+.3,1.2); q>.03 and ab(v,'cylw',-.22+.105*(i%12),.0,.42-.16*(i//12),i,1.0*q)
    scrim(v,'t',.5,.44); count(v,t,a,Z(71)-.5,0,72,1800,200,240,'أسطوانة كل يوم',out=A(72)-.22,col=HERO_T); source(v,t,A(71),A(72)-.4,'Arab News 2023'); return v
@shot(c(72),c(73),'cut')
def g10(t): m=G['yem']; b=W(72,'وكثيراً')-.1; q=eio(t,W(72,'ينقطع')-.2,W(72,'ينقطع')+.4); k=eio(t,A(72)-.6,A(73)+.5); v=m.view(lerp(46.6,46.4,k),lerp(14.8,14.7,k),lerp(.80,.72,k),lerp(4,-3,k),54,36); m.spot(v,t,W(72,'شبوة')-.2,45.7,14.8); [m.route(v,t,W(72,'يُنقل')-.3+.2*i,W(72,'المجاورة')+.2*i,[p,(45.72,14.82)],w=5,out=W(72,'ينقطع')-.1) for i,p in enumerate(((46.8,14.5),(45.3,15.4),(45.4,14.1)))]; m.name(v,t,W(72,'شبوة'),b-.2,45.7,14.8,'شبوة',dx=230,dy=-140,size=70); scrim(v,'r',.45,.42); say(v,t,72,['كان','*ينقطع*'],1800,300,b=A(73)-.22,size=88,big=1.9,hero=RIV_L) if t>b else None; source(v,t,A(72),A(73)-.4,'WHO 2024'); return v
@shot(c(73),c(74),'cut')
def g11(t): a=W(73,'المحافظة')-.4; m=G['yem']; k=eio(t,A(73)-.6,A(74)+.5); v=m.view(lerp(46.4,46.7,k),lerp(14.7,14.8,k),lerp(.78,.92,k),lerp(-3,4,k),54,36); m.spot(v,t,A(73)-9,45.7,14.8); [m.route(v,t,a-.5+.08*i,a+.6+.08*i,[(45.7,14.8),p],w=4) for i,p in enumerate(((46.8,14.5),(47.4,14.4),(46.9,15.4),(46.2,15.0),(47.8,14.9)))]; scrim(v,'r',.5,.42); say(v,t,73,['المحافظة','*كلها*'],1800,290,b=A(74)-.22,size=86,big=1.9); source(v,t,A(73),A(74)-.4,'WHO 2024'); return v
@shot(c(74),c(75),'cut')
def g12(t): a=W(74,'واحدٌ')-.2; v=out('sand',t,A(74),A(75),(.35,.62,1.6),(.20,.58,1.45),(.15,.42,-.15),(.15,.42,-.15),42,dof=3); dunes(v); station(v,t,-.35,1.5); scrim(v,'r',.6,.5); count(v,t,a,a+.8,0,21,1800,340,250,'فنياً',out=A(75)-.22,col=HERO_T); source(v,t,A(74),A(75)-.4,'WHO 2024'); return v
@shot(c(75),c(76),'cut')
def g13(t): a=W(75,'مئتين')-.4; m=G['yem']; k=eio(t,A(75)-.6,A(76)+.5); v=m.view(lerp(48.6,48.8,k),lerp(16.4,16.2,k),lerp(1.15,1.05,k),lerp(3,-4,k),56,36); m.glow(v,'t_YEM',['YEM'],1.,HERO,.5,em=.9); [(m.spot(v,t,A(75)-9,*p),m.ring(v,t,A(75)+.15*i,A(75)+1.+.15*i,*p,60,w=2.5)) for i,p in enumerate(YST)]; scrim(v,'r',.68,.48); count(v,t,a,W(75,'إنسان')+.1,0,235943,1800,940,170,'إنسان',out=A(76)-.22,col=HERO_T); source(v,t,A(75),A(76)-.4,'WHO 2024'); return v
@shot(c(76),c(77),'cut')
def g14(t): a=W(76,'خمسةٌ')-.2; v=ward_(t,A(76),A(77),(1.0,1.50,2.7),(.75,1.45,2.4),(.12,.98,.3),(.12,.98,.3),mon=False); trail(v,t,A(76)+.1,Z(76),[(-1.9,1.32,.03),(.05,1.32,.03),(.10,1.26,.10),(-.10,.86,.30),(-.25,.78,.38)],HERO,5.5); scrim(v,'r',.62,.5); count(v,t,a,Z(76)-.4,0,85454,1800,165,190,'تلقوا الأكسجين',out=A(77)-.22,col=HERO_T); source(v,t,A(76),A(77)-.4,'WHO 2024'); return v
@shot(c(77),W(77,'تكفي')-.15,'push',.5)
def g15(t): e=W(77,'تكفي'); m=G['mena']; a=W(77,'السودان')-.3; k=eio5(t,a-.4,a+1.); v=m.view(lerp(42,32,k),lerp(20,16.5,k),lerp(1.6,1.15,k),lerp(4,-3,k),56,36); m.glow(v,'t_SAU',['SAU'],1.,HERO,.42); m.glow(v,'t_SDN',['SDN'],eio(t,a,a+.6),HERO,.55); m.route(v,t,a,a+1.1,great(KSA,SDN_P),lift=.05,w=5); scrim(v,'r',.5,.42); say(v,t,77,['*السودان*'],1800,900,b=e-.2,size=92,big=1.5); return v
@shot(W(77,'تكفي')-.15,c(78),'cut')
def g16(t):
    b=W(77,'تكفي')-.15; a=W(77,'مئةٍ')-.3; v=out('sand',t,b,A(78),(1.1,1.05,2.5),(.9,1.15,2.7),(.35,.28,-.4),(.35,.26,-.4),45); dunes(v); station(v,t,-1.0,1.3,False)
    for i in range(120): q=back(t,a+.010*i,a+.010*i+.3,1.2); q>.03 and ab(v,'cylw',-.28+.10*(i%15),.0,.45-.15*(i//15),i,.92*q)
    scrim(v,'t',.5,.44); count(v,t,a,Z(77)-.5,0,120,1800,200,240,'أسطوانة كل يوم',out=A(78)-.22,col=HERO_T); source(v,t,b,A(78)-.4,'Riyadh Daily 2026'); return v
@shot(c(78),c(79),'cut')
def g17(t):
    a,b=W(78,'ثلاث')-.2,W(78,'ستة')-.2; v=out('sand',t,A(78),A(79),(1.4,1.15,3.7),(1.1,1.05,3.5),(.35,.40,-.9),(.35,.40,-.9),46); dunes(v)
    for i in range(6): q=back(t,b+.12*i,b+.12*i+.4,1.1); q>.03 and ab(v,'hosp',-1.9+1.15*(i%3)+.5*(i//3),0,-1.0-1.0*(i//3),0,.85*q)
    for i in range(3): q=back(t,a+.2*i,a+.2*i+.4,1.2); q>.03 and ab(v,'psa',-1.35+.95*i,0,.35,0,.85*q)
    scrim(v,'t',.45,.42); say(v,t,78,['ثلاث *وحداتٍ* جديدة'],1800,180,b=b-.15,size=78,big=1.5); say(v,t,78,['ستة *مستشفيات*'],1800,180,b=A(79)-.22,size=84,big=1.5) if t>b-.1 else None; source(v,t,A(78),A(79)-.4,'Arab News 2026'); return v
@shot(c(79),c(80),'cut')
def g18(t): b=W(79,'وبقيت')-.1; u=eio(t,A(79)+.1,b+1.6); v=out('sand',t,A(79),A(80),(1.0,.75,2.9),(.7,.78,2.8),(.35,.55,-.3),(.35,.55,-.3),46); dunes(v); station(v,t,-.55,1.5); jet(v,lerp(-.4,4.8,u),lerp(1.15,2.6,u),-2.2,0,.8,.18); scrim(v,'r',.5,.46); say(v,t,79,['وبقيت','*المحطات*'],1800,290,b=A(80)-.22,size=90,big=1.9) if t>b else None; return v
@shot(c(80),c(81),'cut')
def g19(t): x=lerp(-2.2,1.9,seg(t,A(80)-1.,A(81)+1.)); v=out('sand',t,A(80),A(81),(.4,.78,4.4),(.7,.82,4.3),(.30,.42,-.2),(.35,.42,-.2),46); dunes(v); ab(v,'hosp',.0,0,-1.5,.05,1.2); station(v,t,-.9,1.1,False); ab(v,'car',x,.006,1.55,0,1.15); shadow(v,x,1.55,.2,.5,.006); scrim(v,'r',.48,.46); say(v,t,80,['لا يعرف','من أين *جاءت*'],1800,280,b=A(81)-.22,size=78,big=1.8) if t>W(80,'ولا')-.2 else None; return v
# ------------------------------------------------ 6. the answer
@shot(c(81),c(82),'dip',.6)
def h01(t):
    m=G['ww']; L=(('الهند',IND_P,'IND'),('ماليزيا',MYS_P,'MYS'),('باكستان',PAK_P,'PAK'),('تونس',TUN_P,'TUN'),('اليمن',YEM_P,'YEM'),('السودان',SDN_P,'SDN')); k=eio(t,A(81)-.6,A(82)+.5); v=m.view(lerp(58,52,k),lerp(20,19,k),lerp(1.8,1.75,k),lerp(-4,4,k),58,36); m.glow(v,'t_SAU',['SAU'],1.,HERO,.55)
    for w,p,q in L: a=W(81,w)-.2; m.glow(v,'t_'+q,[q],eio(t,a,a+.5),HERO,.45); m.route(v,t,a-.2,a+.7,great(KSA,p),lift=.08,w=5)
    scrim(v,'t',.35,.32); return v
@shot(c(82),c(83),'cut')
def h02(t): a=W(82,'ثلاثين')-.5; k=eio(t,A(82)-.6,A(83)+.5); v=cam('space',(0,0,3.1),(0,0,0),38,exposure=1.05,dof=1); g=Globe(lerp(35,62,k),20,c=(-.52,0,0)); g.draw(v); [g.route(v,t,A(82)+.1*i,A(82)+1.+.1*i,great(KSA,p),lift=.10,w=3.5) for i,p in enumerate((IND_P,MYS_P,PAK_P,TUN_P,YEM_P,SDN_P,JOR_P))]; scrim(v,'r',.4,.45); count(v,t,a,Z(82),0,30,1800,420,270,'بلداً وأكثر',out=A(83)-.22,col=HERO_T); source(v,t,A(82),A(83)-.4,'Arab News 2021'); return v
@shot(c(83),c(84),'cut')
def h03(t): v=ward_(t,A(83),A(84),(-.7,1.45,2.9),(-.4,1.40,2.6),(.30,.88,.4),(.30,.88,.4)); scrim(v,'r',.62,.5); say(v,t,83,['تواجه الوباء','*نفسه*'],1800,370,b=A(84)-.22,size=78,big=1.9); return v
@shot(c(84),c(85),'dip',.5)
def h04(t): x=lerp(-.9,-.4,seg(t,A(84)-1,A(85)+1)); v=out('sea',t,A(84),A(85),(1.9,.75,3.0),(1.7,.80,3.1),(.40,.42,-.1),(.42,.42,-.1),42); ship4(v,t,x,-.1); wakes(v,t,x,-.1); scrim(v,'r',.5,.48); say(v,t,84,['إلى','*السؤال*'],1800,300,b=A(85)-.22,size=92,big=1.9); return v
@shot(c(85),c(86),'cut')
def h05(t): m=G['mena']; k=eio(t,A(85)-.6,A(86)+.5); v=m.view(lerp(48,48.6,k),lerp(23.8,23.6,k),lerp(1.25,1.10,k),lerp(4,-3,k),54,36); m.glow(v,'t_SAU',['SAU'],1.,HERO,.48); m.border(v,t,A(85)-.1,A(85)+1.5,'SAU',w=4.5); scrim(v,'r',.58,.46); say(v,t,85,['ماذا فعلت','*السعودية*'],1800,800,b=A(86)-.22,size=76,big=1.6); return v
@shot(c(86),c(87),'cut')
def h06(t): v=room('ward',t,A(86),A(87),(1.35,1.5,3.2),(1.15,1.46,3.0),(.25,.66,.6),(.25,.66,.6),46); [ab(v,'bed',-1.75+.82*i,0,.72,-pi/2,1.12) for i in range(4)]; scrim(v,'r',.62,.5); say(v,t,86,['*عالجت*'],1800,400,b=A(87)-.22,size=110,big=1.6); return v
@shot(c(87),c(88),'cut')
def h07(t): x=lerp(-.7,.2,seg(t,A(87)-1,A(88)+1)); v=out('sea',t,A(87),A(88),(1.5,.62,2.6),(1.2,.58,2.4),(.38,.38,-.1),(.40,.38,-.1),42); ship4(v,t,x,-.1); wakes(v,t,x,-.1); scrim(v,'r',.5,.48); say(v,t,87,['وأرسلت','ما *ينفد*'],1800,300,b=A(88)-.22,size=90,big=1.9); return v
@shot(c(88),c(89),'cut')
def h08(t): v=out('sand',t,A(88),A(89),(1.0,.72,2.5),(.7,.66,2.3),(.35,.45,-.2),(.35,.45,-.2),44); dunes(v); station(v,t); ab(v,'hosp',.1,0,-1.75,.05,1.1); scrim(v,'r',.5,.46); say(v,t,88,['بناء','ما *يبقى*'],1800,300,b=A(89)-.22,size=90,big=1.9); return v
@shot(c(89),c(90),'dip',.6)
def h09(t): b=W(89,'بلا')-.1; v=out('sand',t,A(89),A(90),(-.6,.70,3.4),(-.2,.95,3.5),(.35,1.15,-1.8),(.38,1.25,-1.8),48); dunes(v); wind(v,t,16); scrim(v,'r',.42,.46); say(v,t,89,['نعمةٌ','من *الله*'],1800,300,b=b-.15,size=92,big=1.9); say(v,t,89,['بلا','*ثمن*'],1800,300,b=A(90)-.22,size=96,big=1.9) if t>b-.05 else None; return v
@shot(c(90),c(91),'cut')
def h10(t): # a plant, a road, an order
    v=tb(t,A(90),A(91),(-.45,1.32,1.90),(.0,1.26,1.78),(.0,.92,0),(.0,.92,0),42); q0=1-eio(t,W(90,'يحتاج')-.1,W(90,'يحتاج')+.5); q0>.03 and put_(v,'bed',.0,.0,.95*q0,.5,y=TT); say(v,t,90,['إلى *سرير* المريض'],1800,170,b=W(90,'يحتاج')-.2,size=72,big=1.5); w=(W(90,'مصنعٍ')-.1,W(90,'وطريقٍ')-.1,W(90,'وقرار')-.1); fall(v,t,w[0],'asu',.60,-.12,.20,0,snd='thud'); fall(v,t,w[1],'tanker',.0,.06,.52,.25,snd='box'); fall(v,t,w[2],'iso',-.60,.0,.70,.3,snd='thud')
    [tag(v,t,a,A(91)-.22,(x,TT,.30),s,64,cl) for a,x,s,cl in((w[0],.60,'مصنع',PAPER),(w[1],.0,'طريق',PAPER),(w[2],-.60,'قرار',HERO_T))]; scrim(v,'b',.35,.35); return v
@shot(c(91),c(92),'push',.6)
def h11(t): x=lerp(-1.2,.5,seg(t,A(91)-1,A(92)+1)); k=eio(t,A(91)-.8,A(92)+.8); v=cam('sea',lerp3((1.7,.50,2.6),(1.3,.95,3.4),k),lerp3((.45,.38,-.1),(.45,.45,-.1),k),42,**dict(DAY,dof=2)); ship4(v,t,x,-.1); wakes(v,t,x,-.1); scrim(v,'r',.5,.5); say(v,t,91,['الخزانات','في *الطريق*'],1800,300,b=A(92)-.22,size=84,big=2.0) if t>W(91,'كانت')-.1 else say(v,t,91,['وبفضل *الله*'],1800,340,b=W(91,'كانت')-.3,size=84,big=1.6); return v
@shot(c(92),A(93)-.15,'dip',.6)
def h12(t): v=tb(t,A(92),A(93),(-.25,1.12,1.90),(.0,1.08,1.78),(.02,.82,0),(.04,.82,0),38,dof=5); motes(v,t,n=50); v.add(D['t1'],T(.40,.70,-.05),tint=(.92,)*3); shadow(v,.40,-.02,.36,.5,TT); put_(v,'iso',-.62,.04,.92,.35); return v
@shot(A(93)-.15,Z(93)+2.4,'cut')
def h13(t): k=eio(t,A(93)-.8,Z(93)+2.5); x=lerp(.0,.9,seg(t,A(93)-1,Z(93)+3)); v=cam('sea',lerp3((1.9,.75,3.1),(1.5,1.35,4.4),k),lerp3((.45,.42,-.3),(.45,.50,-.6),k),44,**dict(DAY,dof=2)); ship4(v,t,x,-.3); wakes(v,t,x,-.3); scrim(v,'r',.5,.5); say(v,t,93,['شكراً','لحسن *متابعتك*'],1800,280,b=Z(93)+1.3,size=88,big=1.4); return v
fx(W(79,'انتهى'),'cart',-3); fx(W(57,'هبطت'),'cart',-2)
