from hlp import *
chapter(A(39)-1.45,3); chapter(A(52)-1.45,4)
EAST=[(86.2,22.8),(84.85,22.2),(86.1,23.7),(81.4,21.2),(87.3,23.5),(86.0,21.0)]; NORTH=[(77.2,28.6),(80.95,26.85),(76.8,30.7),(75.8,26.9)]
# ------------------------------------------------ 2. the call
@shot(c(24),c(25),'dip',.5)
def d01(t): m=G['ind']; k=eio(t,A(24)-.6,A(25)+.5); v=m.view(lerp(80,81,k),lerp(23,24,k),lerp(2.1,1.7,k),lerp(-5,4,k),56,36); m.spot(v,t,A(24)+.2,77.2,28.6); scrim(v,'r',.5,.42); say(v,t,24,['إلى','*الهند*'],1800,280,b=A(25)-.22,size=96,big=1.9); return v
@shot(c(25),c(26),'cut')
def d02(t): v=tb(t,A(25),A(26),(-.30,1.40,1.95),(.0,1.36,1.88),(.0,.86,0),(.0,.86,0),42); fall(v,t,W(25,'ألف')-.5,'railt',-.30,-.05,.80,.10,snd='thud'); scrim(v,'r',.55,.42); count(v,t,W(25,'ألف')-.3,Z(25)-.2,0,1000,1800,330,220,'طن في اليوم',out=A(26)-.22); source(v,t,A(25),A(26)-.4,'PubMed Central 2023'); return v
@shot(c(26),c(27),'cut')
def d03(t): a=W(26,'تسعة')-.6; v=tb(t,A(26),A(27),(.0,1.40,1.95),(.0,1.36,1.88),(.0,.86,0),(.0,.86,0),42); [(put_(v,'railt',.42,-.26,.62,.05) if i==0 else fall(v,t,a+.13*i,'railt',.42-.52*(i%3),-.26+.27*(i//3),.62,.05,snd='thud')) for i in range(9)]; scrim(v,'r',.55,.42); count(v,t,a,a+1.3,1000,9000,1800,330,220,'طن في اليوم',out=A(27)-.22,col=HERO_T); source(v,t,A(26),A(27)-.4,'PubMed Central 2023'); return v
@shot(c(27),c(28),'cut')
def d04(t): # a phone on the table, a short message
    v=tb(t,A(27),A(28),(-.18,1.02,.72),(.0,.94,.58),(.03,.74,0),(.03,.74,0),38,dof=6); put_(v,'phone',-.20,.06,1.75,.16); put_(v,'cylw',-.46,-.14,1.5,.3); scrim(v,'r',.65,.52); say(v,t,27,['يكفي','*ساعتين* فقط'],1800,370,b=A(28)-.22,size=84,big=1.9); source(v,t,A(27),A(28)-.4,'Scroll 2021'); return v
@shot(c(28),c(29),'cut')
def d05(t): # a line of empty bottles before the station
    v=out('yard',t,A(28),A(29),(1.5,.62,2.3),(1.2,.58,2.1),(.35,.30,-.2),(.35,.30,-.2),44); scenery(v); ab(v,'fillst',-.45,0,-.65,.05,1.3); [ab(v,'cylw',-1.05+.15*i,0,.02+.16*math.sin(i*.55),i*1.3,1.1,tint=(.60,.63,.66)) for i in range(15)]; scrim(v,'r',.5,.46); say(v,t,28,['أسطواناتٌ','*فارغة*'],1800,300,b=A(29)-.22,size=86,big=1.9); source(v,t,A(28),A(29)-.4,'The Wire 2021'); return v
@shot(c(29),c(30),'push',.5)
def d06(t): m=G['ind']; a,b=W(29,'الشرق')-.3,W(29,'الشمال')-.3; k=eio(t,A(29)-.6,A(30)+.5); v=m.view(lerp(82.5,81,k),lerp(24.0,25.2,k),lerp(1.5,1.35,k),lerp(-5,4,k),56,36); [m.spot(v,t,a+.10*i,*p,r=11) for i,p in enumerate(EAST)]; [m.spot(v,t,b+.10*i,*p,col=RIVAL,r=11) for i,p in enumerate(NORTH)]; scrim(v,'r',.5,.42); say(v,t,29,['المصانع','في *الشرق*'],1800,250,b=b-.15,size=78,big=1.8); say(v,t,29,['والمرضى','في *الشمال*'],1800,250,b=A(30)-.22,size=78,big=1.8,hero=RIV_L) if t>b-.1 else None; source(v,t,A(29),A(30)-.4,'PubMed Central 2023'); return v
@shot(c(30),c(31),'cut')
def d07(t): x=lerp(-.2,1.5,eio(t,A(30),A(31)+1.)); v=out('yard',t,A(30),A(31),(1.5,.80,3.4),(1.2,.75,3.2),(.35,.55,-.5),(.38,.55,-.5),46); scenery(v); ab(v,'works',-.55,0,-.85,.05,1.15); road(v,t,x,.85,.42); road(v,t,x-1.35,.85,.42); scrim(v,'r',.45,.42); say(v,t,30,['من','*أكسجينها*'],1800,260,b=A(31)-.22,size=88,big=1.8); source(v,t,A(30),A(31)-.4,'Ministry of Steel India 2021'); return v
@shot(c(31),W(31,'ونقلت')-.15,'whip',.4)
def d08(t): e=W(31,'ونقلت'); a=W(31,'أربعمئةٍ')-.2; x=lerp(-.6,2.7,seg(t,A(31)-.6,e+.6)); v=out('yard',t,A(31),e,(1.1,.62,2.7),(.8,.58,2.6),(.20,.34,.1),(.25,.34,.1),46,dof=2); scenery(v); ab(v,'rails',-3.,0,.15); ab(v,'rails',3.,0,.15); train(v,x,6,.15); scrim(v,'t',.45,.42); count(v,t,a,W(31,'قطاراً')+.1,0,477,1800,190,220,'قطاراً',out=e-.2,col=HERO_T); source(v,t,A(31),e-.4,'PubMed Central 2023'); return v
@shot(W(31,'ونقلت')-.15,c(32),'cut')
def d09(t): b=W(31,'ونقلت')-.15; a=W(31,'خمسةٍ')-.3; m=G['ind']; k=eio(t,b-.5,A(32)+.5); v=m.view(lerp(81,80.6,k),lerp(24.8,25.3,k),lerp(1.4,1.3,k),lerp(-4,4,k),56,36); [m.route(v,t,b+.05*i,b+.9+.05*i,great(EAST[i%6],NORTH[(i*3)%4]),w=3.5) for i in range(8)]; scrim(v,'r',.62,.45); count(v,t,a,Z(31)-.1,0,35000,1800,330,190,'طن وأكثر',out=A(32)-.22,col=HERO_T); source(v,t,b,A(32)-.4,'PubMed Central 2023'); return v
@shot(c(32),c(33),'cut')
def d10(t): b=W(32,'فجاء'); k=eio(t,A(32)-.6,A(33)+.5); v=cam('sea',lerp3((.6,.55,3.2),(.3,.75,3.6),k),lerp3((.25,.42,-1.),(.30,.38,-1.),k),46,**dict(DAY,dof=1.5)); [ship4(v,t+i,lerp(-2.6,-1.2,k)+2.0*i,-1.4-.9*i,.8,4) for i in range(3)]; [wakes(v,t+i,lerp(-2.6,-1.2,k)+2.0*i,-1.4-.9*i,.8) for i in range(2)]; scrim(v,'t',.45,.42); say(v,t,32,['من وراء *البحر*'],1800,190,b=A(33)-.22,size=86,big=1.5) if t>b-.1 else None; return v
@shot(c(33),c(34),'push',.5)
def d11(t): m=G['sea']; a,b=W(33,'الخليج')-.2,W(33,'بحر')-.2; k=eio(t,A(33)-.6,A(34)+.5); v=m.view(lerp(55,61,k),lerp(24.0,22.4,k),lerp(1.15,1.2,k),lerp(3,-4,k),56,36); m.glow(v,'t_SAU',['SAU'],eio(t,A(33),A(33)+.6),HERO,.48); m.route(v,t,a-.7,Z(33)+.1,curve(SEA_R),w=7); m.spot(v,t,Z(33)-.1,69.7,22.8); scrim(v,'r',.45,.42); say(v,t,33,['*الخليج*'],1800,260,b=b-.15,size=88,big=1.6); say(v,t,33,['بحر *العرب*'],1800,260,b=A(34)-.22,size=84,big=1.7) if t>b-.1 else None; source(v,t,A(33),A(34)-.4,'Saudi Gazette 2021'); return v
@shot(c(34),c(35),'cut')
def d12(t): v=out('sea',t,A(34),A(35),(1.1,.55,1.7),(.9,.52,1.6),(.25,.28,-.05),(.28,.28,-.05),42,dof=3); x=lerp(-.35,-.05,seg(t,A(34)-1,A(35)+1)); ship4(v,t,x,-.05); wakes(v,t,x,-.05); scrim(v,'r',.5,.48); a,b=W(34,'أداني')-.1,W(34,'ولينده')-.1; pop(v,t,a,A(35)-.22,'أداني',1800,300,130); pop(v,t,b,A(35)-.22,'لينده',1800,460,130); source(v,t,A(34),A(35)-.4,'Arab News 2021'); return v
@shot(c(35),c(36),'cut')
def d13(t): m=G['sea']; a,b=W(35,'البحرين')-.2,W(35,'الكويت')-.2; k=eio(t,A(35)-.6,A(36)+.5); v=m.view(lerp(58,59,k),lerp(23,22.6,k),lerp(1.45,1.35,k),lerp(-3,3,k),56,36); m.glow(v,'t_BHR',['BHR'],eio(t,a,a+.5),HERO,.6,em=1.); m.glow(v,'t_KWT',['KWT'],eio(t,b,b+.5),HERO,.6,em=1.); m.route(v,t,a+.2,a+1.6,curve([(50.7,26.6),(52.5,26.2)]+SEA_R[2:6]+[(66,20.5),(71.5,15),(74.3,12.9)]),w=5); m.route(v,t,b+.2,b+1.6,curve([(48.6,29.2),(50.5,28.0)]+SEA_R[1:6]+[(66,19.8),(71.3,14.6),(74.3,12.9)]),w=5); m.spot(v,t,a+1.5,74.8,12.9); scrim(v,'r',.5,.42); say(v,t,35,['*البحرين*'],1800,250,b=b-.35,size=86,big=1.5); say(v,t,35,['*الكويت*'],1800,250,b=A(36)-.22,size=86,big=1.5) if t>b-.1 else None; stat(v,t,W(35,'أربعون')-.1,A(36)-.22,'40','طناً من كل بلد',1800,560,150); source(v,t,A(35),A(36)-.4,'Deccan Herald 2021'); return v
@shot(c(36),c(37),'cut')
def d14(t): a=W(36,'ستين')-.3; v=out('sea',t,A(36),A(37),(1.7,.80,2.5),(1.4,.74,2.3),(.42,.40,-.35),(.42,.40,-.35),44); harbour(v); ship4(v,t,-.10,-.05,1.,3,A(36)+.2); scrim(v,'r',.55,.48); count(v,t,a,W(36,'طناً')+.1,0,60,1800,330,250,'طناً',out=A(37)-.22,col=HERO_T); source(v,t,A(36),A(37)-.4,'Arab News 2021'); return v
@shot(c(37),c(38),'cut')
def d15(t): # one hundred tanks on the quay
    a=W(37,'بمئة')-.4; k=eio(t,A(37)-.6,A(38)+.5); v=cam('sand',lerp3((1.6,1.25,2.9),(1.2,1.65,3.2),k),lerp3((.35,.15,-.5),(.35,.10,-.6),k),46,**DAY); dunes(v)
    for i in range(100): x,z=-2.05+.40*(i%10),.55-.25*(i//10); q=eout(t,a+.010*i-.2,a+.010*i+.1,3); q>.02 and ab(v,'iso',x,.5*(1-q),z,0,.58)
    scrim(v,'r',.55,.45); count(v,t,a,a+1.3,0,100,1800,320,240,'خزان',out=A(38)-.22,col=HERO_T); source(v,t,A(37),A(38)-.4,'Saudi Gazette 2021'); return v
@shot(c(38),W(38,'لكن')-.15,'cut')
def d16(t): e=W(38,'لكن'); a,b=A(38)-.05,W(38,'ستون')-.1; v=out('sea',t,A(38),e,(.6,.9,3.2),(.4,1.1,3.6),(.30,.30,-.6),(.30,.28,-.6),46); ship4(v,t,-.2,-.3,.7); wakes(v,t,-.2,-.3,.7); scrim(v,'r',.55,.48); pop(v,t,a,e-.2,'80',1800,270,180,HERO_T); pop(v,t,b,e-.2,'60',1800,470,180,HERO_T); pop(v,t,W(38,'رقمٌ')-.1,e-.2,'رقم صغير أمام الحاجة',1800,650,58,PAPER,wt='s'); return v
@shot(W(38,'لكن')-.15,c(39),'cut')
def d17(t): b=W(38,'لكن')-.15; v=ward_(t,b,A(39),(.95,1.45,2.5),(.70,1.40,2.1),(.20,.95,.4),(.15,.95,.4)); trail(v,t,b+.2,Z(38),[(-1.9,1.32,.03),(.05,1.32,.03),(.10,1.26,.10),(-.10,.86,.30),(-.25,.78,.38)],HERO,5); scrim(v,'r',.62,.5); say(v,t,38,['كل طنٍّ','كان *يُنتظر*'],1800,370,b=A(39)-.22,size=82,big=1.8); return v
# ------------------------------------------------ 3. from Asia to Jordan
@shot(c(39),c(40),'dip',.5)
def e01(t): m=G['ww']; k=eio(t,A(39)-.7,A(40)+.5); v=m.view(lerp(70,58,k),lerp(16,16,k),lerp(1.7,2.5,k),lerp(-5,4,k),58,36); [m.glow(v,f'q{j}',q,eio(t,A(39)+.2+.18*j,A(39)+.8+.18*j),RIVAL,.7) for j,q in enumerate((['IND'],['BGD','IDN'],['NGA','PAK'],['TUN','MYS','YEM']))]; scrim(v,'r',.45,.42); say(v,t,39,['لم تكن الهند' if 0 else 'ولم تكن الهند','*وحدها*'],1800,280,b=A(40)-.22,size=76,big=1.9); return v
JAM,DHK=(86.2,22.8),(90.4,23.8)
@shot(c(40),c(41),'cut')
def e02(t): m=G['ind']; a=W(40,'مئتا')-.2; k=eio(t,A(40)-.6,A(41)+.5); v=m.view(lerp(87.6,88.4,k),lerp(23.6,23.8,k),lerp(1.05,.90,k),lerp(-5,4,k),56,36); m.glow(v,'t_BGD',['BGD'],eio(t,W(40,'بنغلاديش')-.3,W(40,'بنغلاديش')+.4),HERO,.42); m.route(v,t,W(40,'بالقطار')-.4,a,[JAM,(88.4,22.9),(88.9,23.05),(89.6,23.4),DHK],w=6); m.spot(v,t,a-.1,*DHK); scrim(v,'r',.55,.42); say(v,t,40,['*بنغلاديش*'],1800,250,b=a-.2,size=92,big=1.4); count(v,t,a,a+.9,0,200,1500,925,210,'طن',out=A(41)-.22,col=HERO_T); source(v,t,A(40),A(41)-.4,'The Daily Star 2021'); return v
@shot(c(41),c(42),'cut')
def e03(t): m=G['idn']; a=W(41,'أربعمئة')-.2; b=W(41,'ثم')-.1; k=eio(t,A(41)-.6,A(42)+.5); v=m.view(lerp(113,111.5,k),lerp(-2.0,-2.6,k),lerp(1.85,1.65,k),lerp(-5,4,k),56,36); m.glow(v,'t_IDN',['IDN'],eio(t,A(41)+.1,A(41)+.9),RIVAL,.50); scrim(v,'r',.6,.45); say(v,t,41,['*إندونيسيا*'],1800,250,b=a-.15,size=88,big=1.4); (count(v,t,a,a+.8,0,400,1240,925,190,'طن في اليوم',out=b-.05) if t<b+.25 else count(v,t,b+.25,Z(41)-.1,400,1928,1240,925,190,'طن في اليوم',out=A(42)-.22,col=RIV_L)) if t>a-.1 else None; source(v,t,A(41),A(42)-.4,'ABC News 2021'); return v
@shot(c(42),c(43),'cut')
def e04(t): m=G['ww']; b=W(42,'ترسل')-.3; k=eio(t,A(42)-.6,A(43)+.5); v=m.view(lerp(98,94,k),lerp(8,10,k),lerp(1.25,1.15,k),lerp(4,-3,k),56,36); m.glow(v,'t_IDN',['IDN'],1.,HERO,.48); m.route(v,t,b,Z(42),great((106.8,-6.2),(77.2,28.6)),lift=.08,w=6); m.spot(v,t,Z(42)-.1,77.2,28.6); scrim(v,'r',.5,.42); say(v,t,42,['ترسل الأسطوانات','إلى *الهند*'],1800,270,b=A(43)-.22,size=68,big=1.9); source(v,t,A(42),A(43)-.4,'ABC News 2021'); return v
@shot(c(43),c(44),'cut')
def e05(t): m=G['nga']; a=W(43,'تسعةٌ')-.3; b=W(43,'وصارت')-.1; k=eio(t,A(43)-.6,A(44)+.5); v=m.view(lerp(9.8,10.6,k),lerp(9.0,9.2,k),lerp(1.35,1.20,k),lerp(-5,4,k),56,36); m.glow(v,'t_NGA',['NGA'],eio(t,A(43)+.1,A(43)+.8),HERO,.55,em=.9); m.border(v,t,A(43)+.1,A(43)+1.5,'NGA',w=3.5); scrim(v,'r',.6,.45); count(v,t,a,a+.8,0,39,1800,330,250,'جهازاً',out=b-.1) if t<b+.2 else count(v,t,b+.2,b+1.,39,100,1800,330,250,'جهاز وأكثر',out=A(44)-.22,col=HERO_T); source(v,t,A(43),A(44)-.4,'Stop Pneumonia 2025'); return v
@shot(c(44),c(45),'cut')
def e06(t): a,b=W(44,'سبعاً')-.3,W(44,'واحدٍ')-.3; k=eio(t,A(44)-.6,A(45)+.5); v=cam('yard',lerp3((.6,1.25,3.0),(.3,1.6,3.4),k),lerp3((.15,.2,-.5),(.15,.1,-.7),k),46,**DAY); scenery(v); [ab(v,'psa',-2.3+.93*(i%6),0,.35-.62*(i//6),0,.62) for i in range(30) if t>A(44)+.02*i-.3]; scrim(v,'t',.55,.45); count(v,t,a,a+.8,0,57,1800,190,210,'محطة',out=b-.1) if t<b+.15 else count(v,t,b+.1,b+.8,0,21,1800,190,210,'بلداً',out=A(45)-.22,col=HERO_T); source(v,t,A(44),A(45)-.4,'UNICEF 2024'); return v
@shot(c(45),c(46),'push',.5)
def e07(t): m=G['ww']; a=W(45,'ماليزيا')-.3; k=eio5(t,A(45)-.2,W(45,'جسراً')+.8); v=m.view(lerp(58,86,k),lerp(20,10,k),lerp(1.35,1.45,k),lerp(4,-3,k),56,36); m.glow(v,'t_SAU',['SAU'],1.,HERO,.5); m.glow(v,'t_MYS',['MYS'],eio(t,a,a+.6),HERO,.55); m.route(v,t,W(45,'فتحت')-.1,Z(45),great(KSA,MYS_P),lift=.12,w=6); scrim(v,'r',.5,.42); say(v,t,45,['جسراً','*جوياً*'],1800,280,b=A(46)-.22,size=90,big=1.9); source(v,t,A(45),A(46)-.4,'Arab News 2021'); return v
@shot(c(46),c(47),'cut')
def e08(t): # crates in a warehouse row
    a=A(46)-.05; b=W(46,'ومنها'); k=eio(t,A(46)-.6,A(47)+.5); v=cam('sand',lerp3((1.5,.62,2.3),(1.1,.58,2.1),k),lerp3((.35,.28,-.3),(.35,.28,-.3),k),44,**DAY); dunes(v); jet(v,-1.2,.36,-1.5,.12,1.5)
    for i in range(24): x,y,z=-1.35+.32*(i%6),.20*(i//12),-.15+.30*((i//6)%2); t>A(46)+.04*i-.2 and ab(v,'crateo' if (i*7)%5==0 else 'crate',x,y,z,.04*math.sin(i*3.))
    scrim(v,'t',.5,.45); (pop(v,t,a,b-.2,'4.5 مليون قطعة طبية',1800,180,84,HERO_T) if t<b else say(v,t,46,['أجهزة تنفسٍ وأجهزة *أكسجين*'],1800,180,b=A(47)-.22,size=66,big=1.5)); source(v,t,A(46),A(47)-.4,'Arab News 2021'); return v
@shot(c(47),c(48),'cut')
def e09(t): v=tb(t,A(47),A(48),(-.25,1.05,.85),(.02,.98,.72),(.03,.70,0),(.04,.70,0),38,dof=5); put_(v,'vials',-.24,.0,1.1,.2); scrim(v,'r',.65,.5); say(v,t,47,['مليون' if 0 else 'ومليون','*جرعة*'],1800,370,b=A(48)-.22,size=92,big=1.9); source(v,t,A(47),A(48)-.4,'Arab News 2021'); return v
@shot(c(48),c(49),'cut')
def e10(t): v=out('sand',t,A(48),A(49),(-.4,1.0,3.3),(.0,1.15,3.4),(.30,.25,-.7),(.32,.22,-.7),46); dunes(v); [ab(v,'unit',-2.2+.66*(i%7)+.05*math.sin(i*3.),0,.0-.62*(i//7),.05*math.sin(i*2.)) for i in range(28)]; x=lerp(-1.9,.2,eio(t,A(48)-.4,A(49)+.3)); ab(v,'ambu',x,0,.62,0,.95); scrim(v,'t',.45,.42); say(v,t,48,['مخيم *الزعتري*'],1800,180,b=A(49)-.22,size=84,big=1.5); source(v,t,A(48),A(49)-.4,'Arab News 2021'); return v
@shot(c(49),c(50),'push',.5)
def e11(t): m=G['ww']; a=W(49,'باكستان')-.3; k=eio5(t,A(49)-.2,a+.9); v=m.view(lerp(55,64,k),lerp(25,28,k),lerp(1.3,1.0,k),lerp(4,-3,k),56,36); m.glow(v,'t_SAU',['SAU'],1.,HERO,.48); m.glow(v,'t_PAK',['PAK'],eio(t,a,a+.6),HERO,.55); m.route(v,t,A(49)+.1,a+.9,great(KSA,PAK_P),lift=.07,w=6); scrim(v,'r',.5,.42); say(v,t,49,['*باكستان*'],1800,280,b=A(50)-.22,size=96,big=1.5); return v
@shot(c(50),W(50,'وثلاثمئةٍ')-.15,'cut')
def e12(t):
    e=W(50,'وثلاثمئةٍ'); a=A(50)-.05; k=eio(t,A(50)-.6,e+.5); v=cam('yard',lerp3((.9,.95,2.7),(.6,1.1,2.9),k),lerp3((.30,.22,-.4),(.30,.20,-.4),k),45,**DAY); scenery(v)
    for i in range(18): q=back(t,a+.05*i,a+.05*i+.35,1.2); q>.03 and ab(v,'psa',-1.75+.72*(i%6),0,.45-.62*(i//6),0,.66*q)
    scrim(v,'t',.55,.45); count(v,t,a,a+1.1,0,18,1800,190,220,'محطة تصنع الأكسجين',out=e-.2,col=HERO_T); source(v,t,A(50),e-.4,'Saudi Press Agency 2021'); return v
@shot(W(50,'وثلاثمئةٍ')-.15,c(51),'cut')
def e13(t): b=W(50,'وثلاثمئةٍ')-.15; v=ward_(t,b,A(51),(1.05,1.42,2.8),(.80,1.36,2.5),(.20,.86,.4),(.20,.86,.4),mon=False); scrim(v,'r',.62,.5); count(v,t,b+.1,b+1.1,0,360,1800,150,190,'جهازاً',out=A(51)-.22,col=HERO_T); source(v,t,b,A(51)-.4,'Saudi Press Agency 2021'); return v
@shot(c(51),c(52),'cut')
def e14(t): v=tb(t,A(51),A(52),(.35,1.15,1.35),(.02,1.08,1.22),(.12,.82,0),(.13,.82,0),40,dof=4); put_(v,'psa',-.52,-.10,.80,.12); [fall(v,t,W(51,'لتعبئة')-.1+.13*i,'cylw',-.17+.095*i,.18-.05*(i%2),1.10,i,snd='can') for i in range(4)]; scrim(v,'r',.6,.45); say(v,t,51,['لتعبئة','*الأسطوانات*'],1800,360,b=A(52)-.22,size=80,big=1.6); source(v,t,A(51),A(52)-.4,'Saudi Press Agency 2021'); return v
fx(W(45,'جسراً'),'cart',-3); fx(A(46)+.1,'box',0); fx(A(46)+.5,'box',0,.3)
