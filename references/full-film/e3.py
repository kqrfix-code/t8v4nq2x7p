from acts import *
from e2 import tens,BH,RIVAL_T
from explain import stack
c=lambda i,d=.15:A(i)-d
chapter(A(80)-.05,5); chapter(A(94)-.05,6)
HAS=sorted({r['code'] for r in MCD if r['restaurants'] not in('0','')}|{r['code'] for r in SUB}); HAS=[q for q in HAS if q not in SKIP]; DARK=cc(NON); AFR=[r['code'] for r in NON if r['continent']=='Africa' and r['code'] not in SKIP]
LISTS='Wikipedia وWorld Population Review وNatural Earth'
# ------------------------------------------------ 5. the dark map
@shot(c(80),c(81),'dip',.5)
def e01(t): # the countries that have one go out, group by group
    m=G['ww']; a=W(80,'أطفئ'); k=eio(t,A(80)-.7,A(81)+.5); v=m.view(None,None,lerp(3.3,3.05,k),lerp(-5,4,k),58,36); m.glow(v,'dark',DARK,1.,HERO,.80)
    for j in range(8): q=a+.35+.32*j; m.glow(v,f'has{j}',HAS[j::8],1-eio(t,q,q+.35),HERO,.80); q<=t<q+.05 and ev('key',q,0.)
    source(v,t,A(80),A(81)-.4,LISTS); return v
@shot(c(81),c(82),'cut')
def e02(t): m=G['ww']; k=eio(t,A(81)-.7,A(82)+.5); v=m.view(None,None,lerp(3.05,2.85,k),lerp(4,-4,k),56,36); m.glow(v,'dark',DARK,1.,HERO,.80); scrim(v,'b',.6,.4); count(v,t,W(81,'نحو'),W(81,'بلداً')+.3,0,90,1800,880,200,'بلداً تقريباً',out=A(82)-.35,col=HERO_T); source(v,t,A(81),A(82)-.4,LISTS); return v
BM=(-64.78,32.30)
@shot(c(82),W(82,'وفيها')-.2,'push',.45)
def e03(t): m=G['ber']; a=W(82,'برمودا'); k=eio(t,A(82)-.6,W(82,'وفيها')+.3); v=m.view(lerp(-68,-65.5,k),lerp(34.5,32.8,k),lerp(1.8,1.05,k),lerp(-8,5,k),50,36); m.pin(v,t,a+.1,*BM,1.1); m.name(v,t,a+.3,W(82,'وفيها')-.45,*BM,'برمودا','المحيط الأطلسي',dx=300,dy=-180,size=80); source(v,t,A(82),W(82,'وفيها')-.4,NEB); return v
@shot(W(82,'وفيها')-.2,c(83),'cut')
def e04(t): a=W(82,'قانونٌ'); b=W(82,'يمنع'); v=tb(t,a,A(83),(.35,1.30,1.05),(.08,1.12,.90),(.14,.68,0),(.16,.70,0),38,dof=4); fall(v,t,a,'p_law',-.10,.02,1.15,.08,snd='page'); q=drop(t,b+.25,.6,.22,'stamp'); q is not None and (put3(v,'burger',T(-.10,TT+.02+q,.06)@S(.55)) if False else None); [fall(v,t,b+.1+.2*i,'link',.02-.10*i,.17,1.0,.0,TT+.012,snd='latch') for i in range(3)]; scrim(v,'r',.6,.5); say(v,t,82,['*قانونٌ*','يمنع سلاسل المطاعم','الأجنبية'] if 'الأجنبية' in TM.TXT[82] else ['*قانونٌ*','يمنع سلاسل المطاعم'],1800,220,b=A(83)-.35,size=68,big=1.7); source(v,t,a,A(83)-.4,'قانون برمودا 1997'); return v
@shot(c(83),c(84),'whip',.4)
def e05(t): m=G['ww']; k=eio5(t,A(83)-.2,A(84)-.4); v=m.view(lerp(-20,14,k),lerp(20,3,k),lerp(2.7,1.45,k),lerp(-6,5,k),54,36); m.glow(v,'dark',DARK,1-.85*eio(t,W(83,'أفريقيا'),W(83,'أفريقيا')+.5),HERO,.8); m.glow(v,'afr',AFR,1.,HERO,.80); scrim(v,'r',.5,.42); say(v,t,83,['*أفريقيا*'],1800,240,b=A(84)-.35,size=110,big=1.3); source(v,t,A(83),A(84)-.4,LISTS); return v
@shot(c(84),c(85),'cut')
def e06(t): m=G['ww']; k=eio(t,A(84)-.7,A(85)+.5); v=m.view(lerp(30,37,k),2,lerp(1.42,1.25,k),lerp(5,-5,k),56,36); m.glow(v,'afr',AFR,1.,HERO,.80); scrim(v,'r',.6,.45); count(v,t,A(84)-.1,Z(84)-3.6,0,48,1800,240,220,'بلداً',out=A(85)-.35,col=HERO_T); pop(v,t,W(84,'مليار')-.2,A(85)-.35,'أكثر من مليار إنسان',1800,460,66,PAPER,'r','s'); source(v,t,A(84),A(85)-.4,LISTS); return v
P0=W(85,'البطاطس')
@shot(c(85),P0-.35,'push',.45)
def e07(t): v=tb(t,A(85),P0,(.25,1.35,1.35),(.05,1.05,1.05),(.10,.68,0),(.14,.68,0),36,dof=4); scrim(v,'r',.55,.48); v.add(D['sack'],T(-.12,TT,-.05)@S(1.)@RZ(.05*bump(t,P0-1.6,P0-1.4,P0-.9,P0-.6)*math.sin(t*16)),tint=(.62,)*3) ; shadow(v,-.12,-.05,.16,.6,TT); say(v,t,85,['شيءٌ','لا يتوقعه','*أحد*'],1800,200,b=P0-.6,size=84,big=1.6); return v
@shot(P0-.35,c(86),'cut')
def e08(t):
    v=tb(t,P0,A(86),(.18,.96,.82),(-.05,.90,.72),(.12,.70,0),(.10,.69,0),38,dof=5); v.add(D['sack'],T(-.40,TT+.13,-.16)@RZ(1.45)@S(.9),tint=(.62,)*3); shadow(v,-.42,-.16,.2,.6,TT)
    for i,(x,z,s) in enumerate(((-.02,.02,1.25),(.18,-.14,.95),(-.16,.14,1.0),(.02,-.20,.9),(.24,.10,1.05),(-.20,-.06,.9),(.10,.22,.95),(-.30,.08,.85))): fall(v,t,P0+.05+.07*i,f'potato{i%3}',x,z,s,i*1.3,TT+.045*s,.35,'bagdrop')
    scrim(v,'t',.5,.45); pop(v,t,P0+.02,A(86)-.35,'البطاطس',1800,200,190,HERO_T); return v
@shot(c(86),c(87),'cut')
def e09(t): # the same potato all year: twelve months, one quality
    v=tb(t,A(86),A(87),(-.45,1.45,1.25),(.20,1.40,1.20),(-.05,.68,0),(.05,.68,0),40); a=W(86,'بطاطس'); 
    for i in range(12): x,z=.66-.25*(i%6),-.24+.44*(i//6); put_(v,'tray_s',x,z,.72); fall(v,t,a+.12*i,'potato0',x,z,.95,.3,TT+.058,.35,'bagdrop'); p=on(v,(x,TT,z+.13)); p and pop(v,t,a+.12*i,A(87)-.3,str(i+1),p[0],p[1]+6,38,PAPER,'c','s')
    scrim(v,'t',.6,.45); say(v,t,86,['بجودةٍ *واحدة*','طوال السنة'],1800,150,b=A(87)-.35,size=74,big=1.35); return v
@shot(c(87),c(88),'cut')
def e10(t): # farm, factory, cold truck
    F=(W(87,'مزارع'),W(87,'ومصانع'),W(87,'وشاحناتٍ')); k=eio5(t,F[0]-.2,F[2]+.3); v=cam('bench',lerp3((.85,1.12,1.25),(-.25,1.12,1.35),k),lerp3((.45,.74,0),(-.20,.76,0),k),40,exposure=.95,dof=3); 
    if t>=F[0]-.6: grow(v,t,F[0]-.2,'farm',.72,.02,.80,0,TT+.034)
    grow(v,t,F[1]-.2,'factory',-.02,-.06,.78,0); u=eio(t,F[2]-.1,F[2]+1.2); t>F[2]-.1 and put_(v,'reefer',lerp(-.30,-.78,u),.16,.80,math.pi)
    [t>a and pop(v,t,a,A(88)-.35,s,1800-430*i,200,72,HERO_T if i==2 else PAPER,'r','s') for i,(s,a) in enumerate((('مزارع',F[0]),('مصانع',F[1]),('شاحنات مبردة',F[2])))]; scrim(v,'t',.5,.45); return v
@shot(c(88),c(89),'cut')
def e11(t): # one link is missing, the restaurant goes dark
    a=W(88,'نقص'); b=W(88,'لا'); v=tb(t,A(88),A(89),(.20,1.15,1.20),(-.05,1.10,1.10),(0,.72,0),(.04,.74,0),40); off=t>=b
    for i in range(6): z=0. if i!=3 else (t-a>0)*min(1.,max(0,t-a)/.35); put3(v,'link',T(.66-.145*i,TT+.05+.0*z,.26+.30*z**2)@RX(math.pi/2*(i%2)+1.2*z)@S(1.25)) if z<.99 else put3(v,'link',T(.66-.145*3,TT+.018,.40)@RX(math.pi/2)@RY(.5)@S(1.25))
    put_(v,'diner',-.42,-.12,.55,0,TT+.012,tint=(.16,.17,.20) if off else (.9,.9,.9)); b<=t<b+.05 and ev('key',b,0.); scrim(v,'r',.5,.42); say(v,t,88,['*لا* يفتح','المطعم'],1800,230,b=A(89)-.35,size=92,big=1.4); return v
@shot(c(89),c(90),'slab',.7)
def e12(t): m=G['ww']; k=eio(t,A(89)-.7,A(90)+.5); v=m.view(lerp(-10,-35,k),lerp(20,18,k),lerp(2.5,2.2,k),lerp(5,-5,k),52,36); L=[(-65.,-17.),(-21.9,64.13)]; q=eio(t,W(89,'خرج'),W(89,'خرج')+1.) ; m.glow(v,'bi_BOL',['BOL'],1.,RIVAL,.8); m.glow(v,'bi_ISL',['ISL'],1.,RIVAL,.8); [m.pin(v,t,A(89)+.1+.25*i,lo,la,1.6,'mc_f') if q<=0 else v.add(D['mappin'],T(*(np.array(m.xyz(lo,la))+[0,.75*q**1.5,0]))@S(1.6),M('steel','mc_f','brass_b')) for i,(lo,la) in enumerate(L)]; scrim(v,'r',.5,.42); say(v,t,89,['دخلها','ثم *خرج* منها'],1800,240,b=A(90)-.35,size=82,big=1.4); source(v,t,A(89),A(90)-.4,'Wikipedia قائمة دول ماكدونالدز'); return v
LPZ=(-68.15,-16.5)
@shot(c(90),c(91),'push',.45)
def e13(t):
    m=G['bol']; o=W(90,'فأغلق'); k=eio(t,A(90)-.6,A(91)+.4); v=m.view(lerp(-59,-61,k),-17,lerp(1.7,1.4,k),lerp(-6,5,k),52,36); m.tint(v,'BOL',1.,RIVAL,.45); m.border(v,t,A(90)-.1,A(90)+1.2,'BOL',w=5); q=eio(t,o,o+.9); q<1 and v.add(D['mappin'],T(*(np.array(m.xyz(*LPZ))+[0,.8*q**1.6,0]))@S(1.5),M('steel','mc_f','brass_b')); scrim(v,'r',.55,.45); pop(v,t,A(90)+.05,A(91)-.35,'بوليفيا',1800,190,120,HERO_T); pop(v,t,W(90,'خمس'),A(91)-.35,'1997 إلى 2002',1800,360,76,PAPER,'r','s'); source(v,t,A(90),A(91)-.4,'Wikipedia'); return v
HAM,REY=(9.99,53.55),(-21.9,64.13)
@shot(c(91),W(91,'ضعفت')-.35,'whip',.4)
def e14(t): m=G['atl']; k=eio(t,A(91)-.6,W(91,'ضعفت')); v=m.view(lerp(-8,-6,k),59,lerp(2.0,1.7,k),lerp(-6,4,k),52,36); m.pin(v,t,A(91)-9,*REY,1.2,'mc_f'); m.tint(v,'ISL',1.,RIVAL,.45); m.name(v,t,W(91,'آيسلندا'),W(91,'ضعفت')-.6,*REY,'آيسلندا',dx=230,dy=-170,size=70); a=W(91,'ألمانيا'); m.name(v,t,a,W(91,'ضعفت')-.6,*HAM,'ألمانيا',dx=230,dy=-120,size=64); m.route(v,t,W(91,'يستورد'),a+.6,great(HAM,REY),lift=.16,w=8); source(v,t,A(91),W(91,'ضعفت')-.5,NEB); return v
@shot(W(91,'ضعفت')-.35,c(92),'cut')
def e15(t): # the same box of food, twice the coins
    a=W(91,'فتضاعفت'); v=tb(t,a-2,A(92),(.35,1.12,1.25),(.05,1.08,1.12),(.10,.76,0),(.14,.76,0),38); put_(v,'burger',-.32,.02,.85,.2); [pile(v,-.02+.13*i,.05,8,.75) for i in range(2)]; [pile(v,-.02+.13*i,-.10,8,.75,t=t,a=a+.12*i,dt=.05) for i in range(2)]; scrim(v,'r',.6,.5); say(v,t,91,['*فتضاعفت*','التكلفة'] if 'التكلفة' in TM.TXT[91] else ['*فتضاعفت*'],1800,260,b=A(92)-.3,size=84,big=1.5); pop(v,t,a+.1,A(92)-.3,'2 ×',1800,560,150,PAPER); source(v,t,a-1,A(92)-.4,'NBC News 2009'); return v
@shot(c(92),c(93),'cut')
def e16(t): m=G['atl']; k=eio(t,A(92)-.6,A(93)+.4); v=m.view(-17,64.3,lerp(.95,.80,k),lerp(8,-4,k),48,36); m.tint(v,'ISL',1.,RIVAL,.45*(1-eio(t,W(92,'فأغلق'),W(92,'فأغلق')+1))); L=[(-21.9,64.13),(-21.75,64.10),(-22.0,64.05)]; q=eio(t,W(92,'فأغلق')+.1,W(92,'فأغلق')+1.1); q<1 and v.add(D['mappin'],T(*(np.array(m.xyz(*REY))+[0,.7*q**1.6,0]))@S(1.2),M('steel','mc_f','brass_b')); scrim(v,'r',.5,.42); pop(v,t,W(92,'ألفين'),A(93)-.35,'2009',1800,260,200,HERO_T); source(v,t,A(92),A(93)-.4,'Wikipedia'); return v
@shot(c(93),c(94,.3),'cut')
def e17(t): m=G['ww']; k=eio(t,A(93)-.7,A(94)+.5); v=m.view(lerp(-35,-30,k),lerp(20,22,k),lerp(2.2,2.35,k),lerp(-4,4,k),52,36); m.glow(v,'by_BOL',['BOL'],1.,HERO,.8); m.glow(v,'by_ISL',['ISL'],1.,HERO,.8); [m.pin(v,t,W(93,'فله')+.25*i,lo,la,1.5) for i,(lo,la) in enumerate(((-65.,-17.),(-21.9,64.13)))]; m.name(v,t,W(93,'محالّ'),A(94)-.45,-65.,-17.,'15 محلاً','بوليفيا',dx=250,dy=-130); m.name(v,t,W(93,'محالّ')+.2,A(94)-.45,-21.9,64.13,'14 محلاً','آيسلندا',dx=250,dy=130); source(v,t,A(93),A(94)-.5,'World Population Review يونيو 2024'); return v
# ------------------------------------------------ 6. under the restaurant
def deep(v,x=0.,z=0.,s=1.): put3(v,'land',T(x,TT+.385*s,z)@S(s)); shadow(v,x,z,.8*s,.6,TT); put3(v,'diner',T(x,TT+.385*s+.02*s,z)@S(s))
@shot(c(94,.3),c(95),'dip',.5)
def f01(t): k=eio5(t,W(94,'تحت')-.6,Z(94)+.1); v=cam('bench',lerp3((-.45,1.75,1.80),(-.05,.84,1.25),k),lerp3((.0,1.22,0),(.08,.84,0),k),38,exposure=.95,dof=3); deep(v); q=seg(t,Z(94)-.4,Z(94)+.2); return v
def pay(v,t,rent=0.,names=False): # sixteen piles, one for every billion
    for i in range(16): x,z=.78-.20*(i%8),.16-.26*(i//8); yield i,x,z
@shot(c(95),c(96),'cut')
def f02(t):
    a=W(95,'ستة')-1.1; v=tb(t,A(95),A(96),(.55,1.32,1.50),(.10,1.26,1.42),(.08,.70,0),(.06,.72,0),40)
    for i,x,z in pay(v,t): pile(v,x,z,8,.80,t=t,a=lerp(A(95)+.35,a+1.9,i/15.),dt=.03)
    scrim(v,'t',.6,.48); pop(v,t,W(95,'وعشرين')-.2,A(96)-.3,'2025',160,180,90,PAPER,'l','s'); count(v,t,a,a+2.,0,16,1800,190,220,'مليار دولار',out=A(96)-.3,col=HERO_T); source(v,t,A(95),A(96)-.4,'McDonalds 10-K 2025'); return v
@shot(c(96),c(97),'cut')
def f03(t): # ten of the sixteen are rent
    a=W(96,'عشرة')-.1; v=tb(t,A(96),A(97),(.10,1.26,1.42),(-.20,1.22,1.36),(.06,.72,0),(.0,.72,0),40)
    for i,x,z in pay(v,t): j=(i//8)+2*(i%8); r=j<10; k=back(t,a+.07*j,a+.07*j+.4,1.4) if r else 0.; r and k>.02 and v.add(D['plot1'],T(x,TT,z)@S(.185*k,.22*k,.23*k)); pile(v,x,z,8,.80,y=TT+(.066*min(1.1,k) if r else 0))
    scrim(v,'t',.6,.48); count(v,t,a-.4,a+.9,0,10,1800,190,220,'مليارات إيجار',out=A(97)-.3,col=HERO_T); source(v,t,A(96),A(97)-.4,'McDonalds 10-K 2025'); return v
@shot(c(97),c(98),'cut')
def f04(t): v=tb(t,A(97),A(98),(-.30,1.18,1.25),(-.05,1.12,1.12),(.10,.72,0),(.14,.72,0),38); put_(v,'p_rent',-.42,-.04,1.1,.1); put_(v,'p_name',-.12,.10,.9,-.1); scrim(v,'r',.75,.6); compare(v,t,[('الإيجار',10442,'10442 مليون',W(97,'الإيجار'),HERO),('الاسم',6018,'6018 مليون',W(97,'الاسم')-.2,PAPER)],1800,300,860,76,210,out=A(98)-.35); source(v,t,A(97),A(98)-.4,'McDonalds 10-K 2025'); return v
@shot(c(98),c(99),'push',.45)
def f05(t): a=W(98,'أكثر')-.6; k=eio(t,A(98)-.7,A(99)+.5); v=cam('bench',lerp3((.60,1.70,1.60),(.25,1.52,1.55),k),lerp3((.16,.62,.03),(.20,.62,.03),k),37,exposure=.95,dof=3); tiles(v,t,a,56,z=.03,size=.98); scrim(v,'r',.45,.4); count(v,t,a,a+1.6,0,56,1800,220,210,'من كل مئة',out=A(99)-.35,col=HERO_T); source(v,t,A(98),A(99)-.4,'McDonalds 10-K 2025'); return v
@shot(c(99),c(100),'cut')
def f06(t): # what people see, and where the money is
    b=W(99,'لكن'); k=eio5(t,b-.4,b+1.4); v=cam('bench',lerp3((.18,1.52,.95),(-.05,.92,1.40),k),lerp3((.10,1.42,.1),(.12,.88,0),k),38,exposure=.95,dof=4); deep(v,0,-.02); put_(v,'burger',0,.42,.75,0,TT+.42); scrim(v,'r',.5,.45); say(v,t,99,['في نظر الناس','شركة *برغر*'],1800,220,b=b-.2,size=76,big=1.5); say(v,t,99,['أكثر ماله','*من المكـان*'] if 'المكان' in TM.TXT[99] else ['أكثر ماله'],1800,260,b=A(100)-.35,size=80,big=1.6) if t>=b else None; source(v,t,b,A(100)-.4,'McDonalds 10-K 2025'); return v
@shot(c(100),c(101),'cut')
def f07(t): a=W(100,'أغلق'); v=tb(t,A(100),A(101),(.45,1.42,1.62),(.05,1.32,1.55),(.02,.70,0),(.06,.72,0),40); L=[(.86-.345*(i%6),-.26+.30*(i//6)) for i in range(18)]; [(grow(v,t,(A(100)+.15+.12*i if i<6 else W(100,'توسّع')+.07*i),'diner',x,z,.205,0,TT+.005,.35) if t<a+.08*i or i%3 else put_(v,'diner',x,z,.205,0,TT+.005,tint=(.13,.14,.17))) for i,(x,z) in enumerate(L)]; [a+.08*i<=t<a+.08*i+.04 and ev('key',a+.08*i,0.) for i in range(0,18,3)]; scrim(v,'t',.6,.48); count(v,t,a,Z(100)-.1,0,700,1800,180,190,'مطعم وأكثر',out=A(101)-.3,col=RIVAL_T); source(v,t,A(100),A(101)-.4,'Company Histories 2002 و2003'); return v
@shot(c(101),c(103),'whip',.4)
def f08(t): m=G['ww']; k=eio(t,A(101)-.7,A(103)+.5); v=m.view(None,None,lerp(3.0,3.2,k),lerp(-5,4,k),58,36); m.glow(v,'mcnow',[r['code'] for r in MCD if r['restaurants'] not in('0','') and r['code'] not in SKIP],eio(t,A(101)-.1,A(101)+.8),RIVAL,.8); scrim(v,'b',.65,.42); count(v,t,W(102,'ستةٍ')-1.,W(102,'مطعم'),32000,46000,1800,880,190,'مطعم',out=A(103)-.3,col=RIVAL_T); pop(v,t,W(102,'ستةٍ')-1.,A(103)-.3,'ماكدونالدز',1800,710,64,PAPER,'r','s'); source(v,t,A(101),A(103)-.4,'Wikipedia وEconomy Insights 2026'); return v
@shot(c(103),c(105),'cut')
def f09(t): m=G['ww']; k=eio(t,A(103)-.7,A(105)+.5); v=m.view(None,None,lerp(3.2,2.95,k),lerp(4,-5,k),58,36); ot=[r['code'] for r in SUB if r['code'] not in SKIP|{'USA'}]; b=W(104,'خارج'); m.glow(v,'sbout',ot,eio(t,A(103)-.1,A(103)+.7),HERO,.8); m.glow(v,'sbus',['USA'],eio(t,A(103)-.1,A(103)+.7)*(1-.75*eio(t,b,b+.5)),HERO,.8); scrim(v,'b',.65,.42); count(v,t,W(103,'خمسةٍ')-.8,Z(103),0,35000,1800,880,190,'محل',out=A(105)-.3,col=HERO_T); pop(v,t,A(103),A(105)-.3,'صب واي',1800,710,64,PAPER,'r','s'); source(v,t,A(103),A(105)-.4,'World Population Review 2024 وSubway'); return v
@shot(c(105),c(107),'push',.45)
def f10(t): m=G['gulf']; a=W(105,'البحرين'); k=eio(t,A(105)-.6,A(107)+.4); v=m.view(BH[0]+.15*(1-k),BH[1],lerp(.95,.44,k),lerp(-14,8,k),46,36); m.tint(v,'BHR',eio(t,a-.4,a)); m.pin(v,t,a,*BH,.7); scrim(v,'r',.45,.42); pop(v,t,W(105,'وثلاثةٍ'),A(106)-.2,'2023',1800,240,180,HERO_T); say(v,t,106,['*بدأ منه*','رحلته إلى العالم'],1800,240,b=A(107)-.4,size=76,big=1.5); source(v,t,A(105),A(107)-.4,'Subway Newsroom 2023'); return v
@shot(c(107),c(108),'dip',.6)
def f11(t): P=G['P']; k=eio(t,A(107)-.8,A(108)+.5); v=G['lp'].view(-87.6262,41.8848,lerp(2.1,1.5,k),lerp(-34,-16,k),44,36); [G['lp'].pin(v,t,A(107)-.2+.06*i,lo,la,1.15) for i,(lo,la) in enumerate(P)]; scrim(v,'r',.5,.45); say(v,t,107,['اسم المطعم','*أولاً*'],1800,240,b=A(108)-.35,size=84,big=1.6); source(v,t,A(107),A(108)-.4,LOC); return v
@shot(c(108),c(109,.3),'push',.5)
def f12(t): # the shop rises from the pavement: the ground under it can be seen
    a=W(108,'الأرض'); k=eio5(t,a-1.2,a+.5); v=cam('street',lerp3((.35,.95,3.1),(.10,.95,3.6),k),lerp3((.22,.82,0),(.52,.86,0),k),40,dof=3); shops(v,[('sh_cafe',ROW[2]),('sh_bakery',ROW[3]),('sh_books',ROW[5]),('sh_flowers',ROW[6])]); y=.05+.42*k; put3(v,'shop',T(0,y,.02*k)); k>.01 and put3(v,'land',T(0,y-.005,-.05+.30*k)@S(.66,1.,.55)); scrim(v,'r',.5,.45); say(v,t,108,['*من يملك*','الأرض'],1800,280,b=A(109)-.5,size=96,big=1.6); return v
@shot(c(109,.3),A(110)-.15,'dip',.6)
def f13(t): v=tb(t,A(109),A(110),(-.25,1.05,1.68),(.0,1.0,1.58),(-.02,.78,0),(.0,.78,0),38,dof=5); motes(v,t,n=50); v.add(D['t1'],T(-.08,.70,-.12),tint=(.92,)*3); shadow(v,0,-.10,.35,.5,TT); v.add(D['mappin'],T(.56,TT,-.05)@S(3.6),M('steel','hero_f','brass_b')); v.add(D['mappin'],T(-.70,TT,-.02)@S(3.3),M('steel','mc_f','brass_b')); shadow(v,.60,-.05,.08,.7,TT); shadow(v,-.66,-.02,.08,.7,TT); put_(v,'burger',-.34,.26,.55,.3); put_(v,'sub',.18,.26,.7,-.2); return v
@shot(A(110)-.15,Z(110)+1.7,'cut')
def f14(t): v=tb(t,A(110),Z(110)+1.6,(.05,1.0,1.42),(.25,.98,1.30),(.10,.78,0),(.14,.78,0),36,dof=5); motes(v,t,n=50); v.add(D['mappin'],T(-.30,TT,-.02)@S(3.6),M('steel','hero_f','brass_b')); shadow(v,-.26,-.02,.08,.7,TT); v.add(D['mappin'],T(-.62,TT,-.12)@S(3.3),M('steel','mc_f','brass_b')); shadow(v,-.58,-.12,.08,.7,TT); scrim(v,'r',.6,.5); say(v,t,110,['شكراً','لحسن *متابعتك*'],1800,300,b=Z(110)+.7,size=88,big=1.4); return v
fx(P0+.03,'impact',-5); fx(P0-1.5,'rattle',-2); fx(W(88,'نقص')+.3,'clunk',2); fx(W(88,'لا'),'powerdown',-2); fx(W(87,'وشاحناتٍ'),'truck',0,-.4); fx(W(108,'الأرض')-.9,'slide',2); fx(W(108,'الأرض')-.3,'thud',0); fx(W(94,'تحت')-.3,'riser',-7); fx(A(110),'pin',4)
