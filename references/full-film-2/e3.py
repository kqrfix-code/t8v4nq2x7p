from acts import *
from e2 import ship,wakes,BOS,NOLA
chapter(A(79)-.05,5); chapter(A(99)-.05,6)
# ------------------------------------------------ 5. the map of grain
@shot(c(79),c(80),'dip',.5)
def f01(t): v=tb(t,A(79),A(80),(.45,1.42,1.85),(.0,1.36,1.80),(.02,1.00,0),(.02,1.00,0),42); q=W(79,'ليست'); [put_(v,'elev_c' if i==1 else 'elev',.72-.48*i,-.05,.62,tint=(1,1,1) if i==1 else (eio(t,q+.12*i-.1,q+.12*i+.4)*.9+.10,)*3) for i in range(4)]; scrim(v,'b',.6,.42); say(v,t,79,['ليست *وحدها*'],1800,900,b=A(80)-.22,size=88,big=1.4); return v
L4=(('A','إيه',.66,'آرتشر دانيلز'),('B','وبي',.22,'بانغي'),('C','وسي',-.22,'كارغيل'),('D','ودي',-.66,'دريفوس'))
@shot(c(80),c(81),'cut')
def f02(t):
    v=tb(t,A(80),A(81),(-.30,1.15,1.75),(.0,1.10,1.60),(0,.76,0),(0,.76,0),42)
    for i,(ch,w,x,n) in enumerate(L4): a=W(80,w); q=eio(t,a-.15,a+.15); fall(v,t,W(80,'أربع')+.16*i,'cube'+ch,-x,.05*math.sin(math.pi*q),1.25,.0,snd='box',tint=(lerp(.42,1.,q),)*3); t>=a and 0<=t-a<.04 and ev('key',a,0.); p=on(v,(-x,TT,.22)); p and pop(v,t,a+.1,A(81)-.22,n,p[0],p[1]+30,48,PAPER,'c','s')
    scrim(v,'t',.45,.42); say(v,t,80,['أربع *شركاتٍ*'],1800,180,b=W(80,'يعرفها')-.2,size=84,big=1.4); return v
@shot(c(81),c(82),'cut')
def f03(t): v=tb(t,A(81),A(82),(.0,1.10,1.60),(.22,1.05,1.15),(0,.76,0),(.30,.80,0),40); q=back(t,A(81)+.05,A(81)+.6,1.4); [put_(v,'cube'+ch,-x,.16*q if ch=='C' else 0,1.25*(1+.10*q if ch=='C' else 1),0,TT+(.0),tint=(1,1,1) if ch=='C' else (1-.55*min(1,q),)*3) for ch,w,x,n in L4]; scrim(v,'r',.55,.40); say(v,t,81,['*كارغيل*'],1800,330,b=A(82)-.22,size=100,big=1.4); return v
@shot(c(82),c(83),'cut')
def f04(t): v=tb(t,A(82),A(83),(-.45,1.20,1.55),(-.05,1.15,1.45),(.0,.78,0),(.05,.78,0),40); put_(v,'heap',-.22,-.14,2.3,.3); [put_(v,'cube'+ch,-.36+.24*i,.40,.52,.1*(1.5-i)) for i,(ch,*_) in enumerate(L4)] ; scrim(v,'r',.5,.42); say(v,t,82,['*كم* تملك'],1800,300,b=A(83)-.22,size=96,big=1.6); return v
@shot(c(83),c(84),'cut')
def f05(t): v=tb(t,A(83),A(84),(-.05,1.15,1.45),(.05,1.15,1.40),(.05,.78,0),(.05,.78,0),40); put_(v,'heap',-.22,-.14,2.3,.3); focus(v,t,A(83)-9,A(84)+9,.46,14); a,b=W(83,'النصف')-.3,W(83,'تسعين')-.3; gauge(v,t,a,a+1.,50,1330,520,230,'تقدير',col=RIV_T,out=A(84)-.22); gauge(v,t,b,b+1.1,90,600,520,230,'تقدير',out=A(84)-.22); source(v,t,A(83),A(84)-.4,'European Parliament 2024'); return v
@shot(c(84),c(85),'cut')
def f06(t): b=W(84,'لأن'); v=tb(t,A(84),A(85),(.25,1.20,1.0),(-.02,1.12,.92),(.06,.66,0),(.10,.66,0),38,dof=4); [put_(v,'p_sales',-.14+.0*i,.0,1.1,.06) for i in range(1)]; q=eio(t,b+.2,b+1.0); put_(v,'p_profit',-.42,-.02+.02,1.05,-.10,tint=(.62*(1-.72*q),)*3); scrim(v,'r',.62,.5); say(v,t,84,['لا أحد يعرف','*الرقم*'],1800,280,b=b-.2,size=80,big=1.7); say(v,t,84,['لا ينشر','كل *أرقامه*'],1800,280,b=A(85)-.22,size=80,big=1.6) if t>b else None; source(v,t,A(84),A(85)-.4,'European Parliament 2024'); return v
WS='Cargill Worldwide'
@shot(c(85),c(86),'push',.5)
def f07(t): m=G['ww']; k=eio(t,A(85)-.7,A(86)+.5); v=m.view(None,None,lerp(3.3,3.0,k),lerp(-6,4,k),58,36); a=W(85,'تعمل')-.3; [m.glow(v,f'cg{j}',CC[j::6],eio(t,a+.16*j,a+.16*j+.5),HERO,.80) for j in range(6)]; scrim(v,'b',.6,.42); count(v,t,W(85,'سبعين')-.8,W(85,'سبعين')+.3,0,70,1800,880,200,'بلداً',out=A(86)-.22,col=HERO_T); source(v,t,A(85),A(86)-.4,'Cargill 2026'); return v
@shot(c(86),c(87),'cut')
def f08(t): # follow the three names
    m=G['ww']; a,b,d=W(86,'الأرجنتين'),W(86,'أوكرانيا'),W(86,'أستراليا'); kx=[(A(86)-.6,-60,-22),(a+.5,-58,-28),(b-.05,26,34),(b+.5,31,38),(d-.05,118,-14),(d+.9,128,-18)]; lo=keys(t,[(q,x) for q,x,y in kx]); la=keys(t,[(q,y) for q,x,y in kx]); v=m.view(lo,la,1.55,0,56,38); m.glow(v,'cargill',CC,1.,HERO,.80); e=A(87)-.35; m.name(v,t,a-.5,b-.5,-64.,-34.,'الأرجنتين',dx=220,dy=-150,size=60); m.name(v,t,b-.4,d-.5,31.,49.,'أوكرانيا',dx=240,dy=170,size=60); m.name(v,t,d-.35,A(87)-.1,134.,-25.,'أستراليا',dx=-240,dy=-160,size=60); source(v,t,A(86),A(87)-.4,WS); return v
@shot(c(87),c(88),'cut')
def f09(t): m=G['ww']; k=eio(t,A(87)-.7,A(88)+.5); v=m.view(lerp(15,20,k),lerp(15,14,k),lerp(2.9,2.7,k),lerp(4,-4,k),58,36); a=W(87,'البلدان')-.3; m.glow(v,'cargill',CC,1-eio(t,a,a+1.0),HERO,.80); m.glow(v,'off',G['OFF'],eio(t,a+.6,a+1.7),RIVAL,.80); scrim(v,'r',.72,.46); say(v,t,87,['لا يظهر لها','*مكتبٌ*'],1800,250,b=A(88)-.22,size=74,big=1.7); source(v,t,A(87),A(88)-.4,WS); return v
@shot(c(88),c(89),'cut')
def f10(t): m=G['ww']; b=W(88,'وسط'); k=eio5(t,b-.8,b+.4); v=m.view(lerp(20,66,k),lerp(4,42,k),lerp(1.65,1.45,k),lerp(-3,3,k),56,36,dof=1.5); m.glow(v,'off',G['OFF'],1.,RIVAL,.80); m.glow(v,'cargill',CC,.35,HERO,.60); scrim(v,'r',.45,.42); say(v,t,88,['*أفريقيا*'],1800,250,b=b-.5,size=96,big=1.5); say(v,t,88,['وسط *آسيا*'],1800,250,b=A(89)-.22,size=88,big=1.5) if t>b-.3 else None; source(v,t,A(88),A(89)-.4,WS); return v
@shot(c(89),c(90),'cut')
def f11(t): x=lerp(-1.6,-.35,eio(t,A(89)-1.,Z(89))); v=out('sea',t,A(89),A(90),(1.5,.75,2.4),(1.2,.68,2.2),(.15,.3,-.2),(.2,.3,-.2),42); quay(v); ship(v,x,.05,0,.95,None,t); wakes(v,t,x,.05,0,.95) if t<Z(89) else None; scrim(v,'r',.35,.38); say(v,t,89,['سفينةٌ','*وميناء*'],1800,230,b=A(90)-.22,size=88,big=1.6); return v
def quay(v): # a harbour with silos
    put3(v,'quay',T(1.25,0,-.55)); put3(v,'silo',T(1.05,.085,-.70)@S(1.0)); put3(v,'silo',T(2.2,.085,-.95)@S(.85))
ALX=(29.80,31.14); CAI=(31.24,30.04)
@shot(c(90),c(91),'dip',.5)
def f12(t): m=G['mena']; a=W(90,'مصر'); k=eio5(t,A(90)-.2,a+.8); v=m.view(lerp(40,30.6,k),lerp(27,29.4,k),lerp(2.0,.80,k),lerp(-6,5,k),54,36); m.tint(v,'EGY',eio(t,a-.3,a+.4),HERO,.36); m.border(v,t,a,a+1.2,'EGY',w=4); scrim(v,'r',.5,.42); say(v,t,90,['*مصر*'],1800,250,b=W(90,'عام')-.2 if 0 else A(90)+99 if 0 else W(90,'وتسعمئةٍ')-.3,size=120,big=1.3); pop(v,t,W(90,'وتسعمئةٍ')-.1,A(91)-.22,'1994',1800,260,200,HERO_T); source(v,t,A(90),A(91)-.4,'Cargill Egypt'); return v
@shot(c(91),c(92),'cut')
def f13(t): b=W(91,'ومخازن'); v=tb(t,A(91),A(92),(.55,1.18,1.40),(-.10,1.22,1.55),(.12,.80,0),(.0,.86,0),40); [put_(v,'soy',.58,.12,1.5),put_(v,'soy',.44,-.10,1.2)]; fall(v,t,W(91,'يعصر'),'oil',.16,.05,1.6,.1); grow(v,t,b,'silo',-.50,-.12,.62,0,TT); scrim(v,'t',.5,.42); pop(v,t,W(91,'فول'),A(92)-.22,'فول الصويا',1800,180,72); pop(v,t,b+.1,A(92)-.22,'مخازن في الميناء',120,180,72,HERO_T,'l'); source(v,t,A(91),A(92)-.4,'Cargill Egypt'); return v
@shot(c(92),c(93),'push',.5)
def f14(t): m=G['mena']; a=W(92,'السعودية'); b=W(92,'أراسكو')-.3; k=eio5(t,A(92)-.2,a+1.1); v=m.view(lerp(42,47.2,k),lerp(26,24.2,k),lerp(1.7,1.12,k),lerp(-6,3,k),54,36); m.tint(v,'SAU',eio(t,a-.4,a+.3),HERO,.34); m.border(v,t,a-.1,a+1.3,'SAU',w=4); scrim(v,'r',.5,.42); pop(v,t,b,A(93)-.22,'أراسكو',1800,270,150,HERO_T); source(v,t,A(92),A(93)-.4,'Arasco 2013'); return v
@shot(c(93),c(94),'cut')
def f15(t): # corn goes in, starch and syrup come out
    a,b=W(93,'الذرة'),W(93,'النشا'); d=W(93,'وسكرٌ'); v=tb(t,A(93),A(94),(.25,1.25,1.70),(-.05,1.20,1.60),(0,.80,0),(0,.80,0),42); put_(v,'mill',.02,-.12,1.05)
    for i in range(5): u=eio(t,a-.3+.2*i,a+.5+.2*i); u<.98 and put3(v,'corn',T(lerp(1.10-.10*i,.40,u),TT+.10+.10*math.sin(math.pi*u),lerp(.22,0,u))@RZ(-1.3)@S(.62*(1-.5*u)))
    fall(v,t,b,'starch',-.58,.22,1.5,.1); fall(v,t,d,'syrup',-.88,.14,1.3,.1); scrim(v,'t',.45,.42); pop(v,t,a,A(94)-.22,'ذرة',1800,170,72); pop(v,t,d,A(94)-.22,'نشا وسكر سائل',120,170,72,HERO_T,'l'); source(v,t,A(93),A(94)-.4,'Arasco'); return v
@shot(c(94),c(95),'cut')
def f16(t): v=tb(t,A(94),A(95),(.45,1.12,1.20),(.05,1.08,1.12),(.05,.72,0),(.04,.72,0),40); put_(v,'syrup',-.62,-.08,1.15); put_(v,'starch',-.46,-.12,1.2); L=(('الحلوى','choco',.48,1.4),('والعصير','juice',.10,1.35),('والخبز','loaf',-.24,1.15)); [fall(v,t,W(94,w),n,x,.08,s,.25,snd='box') for w,n,x,s in L]; [(p:=on(v,(x,TT,.27))) and pop(v,t,W(94,w)+.05,A(95)-.22,s_,p[0],p[1]+26,54,PAPER,'c','s') for (w,n,x,s),s_ in zip(L,('حلوى','عصير','خبز'))]; return v
@shot(c(95),c(96),'cut')
def f17(t): v=tb(t,A(95),A(96),(-.20,.92,.60),(.05,.88,.52),(.05,.68,0),(.08,.68,0),38,dof=7); put_(v,'choco',-.05,0,1.5,.35); put_(v,'juice',-.36,-.18,1.3); scrim(v,'r',.62,.5); say(v,t,95,['ذقت شيئاً منه','*ولم تعرف*'],1800,320,b=A(96)-.22,size=76,big=1.6); return v
@shot(c(96),c(97),'whip',.4)
def f18(t): m=G['mena']; k=eio(t,A(96)-.6,A(97)+.4); v=m.view(45.2,24.,lerp(1.25,1.05,k),lerp(6,-4,k),54,36); m.tint(v,'SAU',1.,HERO,.38); m.border(v,t,A(96)-9,A(96)-8,'SAU',w=4); scrim(v,'r',.5,.42); pop(v,t,W(96,'أيضاً')-.1,A(97)-.22,'سالك',1800,270,190,HERO_T); source(v,t,A(96),A(97)-.4,'PIF 2026'); return v
@shot(c(97),c(98),'cut')
def f19(t): v=tb(t,A(97),A(98),(.40,1.30,1.80),(.05,1.25,1.70),(.08,.98,0),(.10,.98,0),42); put_(v,'silo',-.36,-.10,.82); scrim(v,'r',.55,.42); a=W(97,'ثمانين')-.3; pop(v,t,A(97)+.05,a-.35,'سالك',1800,400,170,HERO_T); gauge(v,t,a,a+1.1,80,1560,420,200,'بالمئة',out=A(98)-.22); pop(v,t,W(97,'أولام'),A(98)-.22,'أولام أغري',1560,760,62,PAPER,'c','s'); source(v,t,A(97),A(98)-.4,'PIF 2026'); return v
@shot(c(98),c(99),'cut')
def f20(t): k=eio(t,A(98)-.6,A(99)+.5); v=out('sea',t,A(98),A(99),(1.2,.68,2.2),(.9,.75,2.5),(.2,.3,-.2),(.1,.32,-.2),42); quay(v); ship(v,-.35,.05,0,.95,None,t); ship(v,-2.2+.2*k,-1.2,0,.8,None,t); scrim(v,'r',.35,.38); say(v,t,98,['من أكبر','*شركات* الحبوب'],1800,230,b=A(99)-.22,size=70,big=1.5); source(v,t,A(98),A(99)-.4,'Western Producer'); return v
# ------------------------------------------------ 6. the door that stays shut
@shot(c(99),c(100),'dip',.6)
def g01(t): v=room('hall',t,A(99),A(100),(-1.2,1.35,3.9),(-.8,1.28,3.6),(.25,1.08,0),(.3,1.08,0),40); door(v,0); scrim(v,'r',.6,.5); say(v,t,99,['إلى','*العائلة*'],1800,400,b=A(100)-.22,size=96,big=1.6); return v
@shot(c(100),c(101),'cut')
def g02(t): a=W(100,'ثمانيةٍ')-.6; k=eio(t,A(100)-.7,A(101)+.5); v=cam('bench',lerp3((.60,1.70,1.60),(.25,1.52,1.55),k),lerp3((.16,.62,.03),(.20,.62,.03),k),37,exposure=.95,dof=3); hundred(v,t,a,88); scrim(v,'r',.45,.4); count(v,t,a,a+1.9,0,88,1800,220,210,'من كل مئة',out=A(101)-.22,col=HERO_T); source(v,t,A(100),A(101)-.4,'Forbes 2026'); return v
def hundred(v,t,a,n,dt=.018): # one hundred small wooden blocks, n of them take the colour
    for i in range(100): x,z=.62-.115*(i%10),-.315+.075*(i//10); q=eio(t,a+dt*i,a+dt*i+.3) if i<n else 0.; v.add(D['blockh' if q>.5 else 'block'],T(x-.24,TT+.03*math.sin(math.pi*q)+.02*q,z)@S(.72,.55+.55*q,.66)); i<n and a+dt*i<=t<a+dt*i+.034 and i%6==0 and ev('key',a+dt*i,0.)
@shot(c(101),c(102),'cut')
def g03(t): a=W(101,'واحدٌ')-.4; v=tb(t,A(101),A(102),(.55,1.30,1.50),(.05,1.25,1.45),(.05,.74,0),(.04,.76,0),42); [pile(v,.78-.26*(i%7),.24-.27*(i//7),9,.95,t=t,a=a+.07*i,dt=.02) for i in range(21)]; scrim(v,'t',.55,.45); count(v,t,a,a+1.5,0,21,1800,190,210,'مليارديراً',out=A(102)-.22,col=HERO_T); source(v,t,A(101),A(102)-.4,'Forbes 2026'); return v
@shot(c(102),c(103),'cut')
def g04(t): b=W(102,'تركت'); v=room('hall',t,A(102),A(103),(.9,1.30,3.4),(1.25,1.25,3.0),(.35,1.05,0),(.42,1.05,0),40); door(v,0); scrim(v,'r',.62,.5); say(v,t,102,['لا تدير الشركة','*بنفسها*'],1800,330,b=b-.2,size=76,big=1.7); say(v,t,102,['*تركت* الإدارة'],1800,400,b=W(102,'وتسعمئةٍ')-.45,size=100,big=1.4); pop(v,t,W(102,'وتسعمئةٍ')-.1,A(103)-.22,'منذ 1995',1800,400,130,HERO_T) if t>b else None; source(v,t,A(102),A(103)-.4,'Wikipedia'); return v
@shot(c(103),c(104),'cut')
def g05(t): # a hundred coins, eighty stay
    a=W(103,'يبقى')-.2; v=tb(t,A(103),A(104),(.35,1.30,1.45),(-.05,1.25,1.42),(.02,.74,0),(.0,.76,0),42); u=eio(t,a,a+.9)
    for i in range(10): x,z=.62-.24*(i%5),.18-.28*(i//5); st_=i in(4,9); pile(v,x-(.42*u if st_ else -.10*u),z,10,.95)
    scrim(v,'t',.55,.45); say(v,t,103,['يبقى *ثمانون*'] if 0 else ['داخل *الشركة*'],1800,180,b=A(104)-.22,size=80,big=1.4); pop(v,t,a+.5,A(104)-.22,'80',1180,860,120,HERO_T,'c'); pop(v,t,a+.7,A(104)-.22,'20',330,860,90,PAPER,'c'); source(v,t,A(103),A(104)-.4,'Financial Times'); return v
@shot(c(104),c(105),'cut')
def g06(t): v=room('shelf',t,A(104),A(105),(.5,1.02,1.3),(.2,1.0,1.15),(.45,.95,0),(.25,.95,0),42,dof=4); rowpacks(v); focus(v,t,A(104)-.2,A(105)+.3,.42,12); say(v,t,104,['*فلماذا*','لا نسمع عنها'],1500,440,b=A(105)-.22,size=100,big=1.5); return v
@shot(c(105),c(106),'cut')
def g07(t): b=W(105,'وعندها'); v=tb(t,A(105),A(106),(-.45,1.30,1.25),(.10,1.22,1.15),(.05,.66,0),(.08,.66,0),40); [fall(v,t,A(105)-.25+.16*i,'p_share2',.62-.30*(i%4)-.03*(i//4),-.20+.17*(i//4)*1.0,.92,.10*math.sin(i*2.4),TT+.003*i,.35,'page') if t<b+.4 or i<4 else put_(v,'p_share2',.62-.30*(i%4)-.03*(i//4),-.20+.17*(i//4),.92,.10*math.sin(i*2.4),TT+.003*i) for i in range(8)]; [fall(v,t,W(105,w),n,x,.22,.92,r,TT+.03,.4,'page') for w,n,x,r in(('أرباحها','p_profitx',.30,.06),('وأرقامها','p_sales',-.12,-.08))]; scrim(v,'t',.6,.45); say(v,t,105,['تبيع *أسهمها*'],1800,170,b=b-.2,size=80,big=1.45); say(v,t,105,['*تنشر* أرباحها'],1800,170,b=A(106)-.22,size=80,big=1.45) if t>b else None; return v
@shot(c(106),c(107),'cut')
def g08(t): v=tb(t,A(106),A(107),(-.25,1.02,.85),(.05,.96,.72),(.06,.64,0),(.10,.64,0),38,dof=5); put_(v,'p_share',-.12,.0,1.35,.08); fall(v,t,W(106,'لا'),'lock',-.10,.10,1.4,-.2,TT+.008,.4,'latch'); scrim(v,'r',.65,.52); say(v,t,106,['لا تبيع','*أسهمها*'],1800,340,b=A(107)-.22,size=90,big=1.6); return v
@shot(c(107),c(108),'push',.5)
def g09(t): a=W(107,'ثلاث')-.3; j=sum(math.sin(max(0,t-q)*60)*math.exp(-max(0,t-q)*16)*(t>=q) for q in(a,a+.42,a+.84)); v=room('hall',t,A(107),A(108),(.35,1.20,2.6),(.25,1.18,2.2),(.30,1.08,0),(.30,1.08,0),40); put3(v,'door',T(-.46,0,0)@RY(.010*j)); scrim(v,'r',.6,.5); say(v,t,107,['ثلاث','*مرات*'],1800,400,b=A(108)-.22,size=100,big=1.6); return v
KN=W(107,'ثلاث')-.3
[fx(KN+.42*i,'thud',3) for i in range(3)]
def knock(v,t,a,n=1): j=sum(math.sin(max(0,t-a-.35*i)*60)*math.exp(-max(0,t-a-.35*i)*16)*(t>=a+.35*i) for i in range(n)); put3(v,'door',T(-.46,0,0)@RY(.010*j))
def dots3(v,t,n,a,b): # which of the three knocks
    for i in range(3): q=eout(t,a,a+.4,3)*(1-ein(t,b,b+.25,2)); dot(v,1788-52*i,170,11,HERO,q,2.4); i<n and dot(v,1788-52*i,170,11*back(t,a+.2,a+.5,1.6),HERO,q)
@shot(c(108),c(109),'cut')
def g10(t): b=W(108,'فرفضت'); v=tb(t,A(108),A(109),(-.20,1.12,.95),(.08,1.05,.85),(.08,.64,0),(.12,.64,0),38,dof=5); q=ein(t,b,b+.5,2); a=W(108,'نصحها'); (fall(v,t,a,'p_advice',-.12,.02,1.15,.08,snd='page') if t<b else put_(v,'p_advice',-.12-1.5*q,.02,1.15,.08-.6*q)); scrim(v,'r',.65,.52); dots3(v,t,1,A(108),A(109)-.22); pop(v,t,W(108,'وتسعمئةٍ'),a-.1,'1963',1800,360,200,HERO_T); say(v,t,108,['بنكٌ *كبير*'],1800,360,b=b-.2,size=88,big=1.5) if t>a else None; say(v,t,108,['*فرفضت*'],1800,430,b=A(109)-.22,size=110,big=1.4) if t>b-.1 else None; source(v,t,A(108),A(109)-.4,'Star Tribune 2008'); return v
@shot(c(109),c(110),'cut')
def g11(t): v=tb(t,A(109),A(110),(.45,1.25,1.25),(.05,1.18,1.15),(.05,.68,0),(.06,.68,0),40); [put_(v,'p_share',.42-.27*i,.14-.03*(i%2),.85,.12*math.sin(i*2.)) for i in range(4)]; a=W(109,'مالاً'); [pile(v,.42-.27*i,-.20,6,.9,t=t,a=a+.1*i,dt=.04) for i in range(4)]; scrim(v,'t',.6,.46); dots3(v,t,2,A(109),A(110)-.22); say(v,t,109,['مالاً مقابل *أسهمهم*'],1700,220 if 0 else 290,b=A(110)-.22,size=66,big=1.45); source(v,t,A(109),A(110)-.4,'Forbes 2002'); return v
@shot(c(110),W(110,'وبقي')-.2,'cut')
def g12(t): a=A(110)+.05; e=W(110,'وبقي'); v=tb(t,A(110),e,(.55,1.30,1.40),(.10,1.25,1.35),(.05,.74,0),(.05,.76,0),40); [pile(v,.70-.24*(i%7),.18-.26*(i//7),10,.9,t=t,a=a+.12*i,dt=.02) for i in range(14)]; scrim(v,'t',.6,.46); count(v,t,W(110,'سبعمئةٍ')-.5,W(110,'سبعمئةٍ')+.9,0,730,1800,190,210,'مليون دولار',out=e-.35,col=HERO_T); source(v,t,A(110),e-.4,'Forbes 2002'); return v
def shut(t,a,b,v0,q0,i,rows,t0,**k): v=room('hall',t,a,b,(.75,1.22,2.9),(.55,1.18,2.5),(.34,1.06,0),(.34,1.06,0),40); door(v,-q0*(1-ein(t,t0-.35,t0+.12,2.2))); scrim(v,'r',.6,.5); say(v,t,i,rows,1800,400,b=b-.35,size=92,big=1.6); return v
@shot(W(110,'وبقي')-.2,c(111),'cut')
def g13(t): return shut(t,W(110,'وبقي')-.2,A(111),None,.34,110,['الباب','*مغلقاً*'],W(110,'مغلقاً'))
fx(W(110,'مغلقاً')+.12,'door',3); fx(W(119,'مغلقاً')+.12,'door',4)
@shot(c(111),c(112),'cut')
def g14(t): v=room('hall',t,A(111),A(112),(-.7,1.30,3.1),(-.4,1.25,2.7),(.30,1.06,0),(.32,1.06,0),40); knock(v,t,A(111)+.15,2); scrim(v,'r',.6,.5); dots3(v,t,3,A(111),A(112)-.22); say(v,t,111,['*الأصعب*'],1800,430,b=A(112)-.22,size=110,big=1.4); return v
fx(A(111)+.15,'thud',2); fx(A(111)+.5,'thud',2)
@shot(c(112),c(113),'cut')
def g15(t): b=W(112,'سبعة')-.4; v=tb(t,A(112),A(113),(-.30,1.15,1.05),(.05,1.10,.98),(.05,.66,0),(.08,.66,0),40,dof=4); [fall(v,t,W(112,'وكانت')+.14*i,'p_share',-.20-.03*i,.02+.03*i,1.05,.05*i,TT+.004*i,.4,'page') for i in range(5)]; put_(v,'ear',.24,-.16,.0) if 0 else None; scrim(v,'r',.6,.5); say(v,t,112,['مارغريت *كارغيل*'],1800,300,b=W(112,'وكانت')-.2,size=68,big=1.4); gauge(v,t,b,b+.9,17,1590,430,190,'بالمئة',out=A(113)-.22); source(v,t,A(112),A(113)-.4,'Fortune 2011'); return v
@shot(c(113),c(114),'cut')
def g16(t): v=tb(t,A(113),A(114),(.35,1.12,.95),(.05,1.05,.88),(.06,.64,0),(.10,.64,0),38,dof=5); put_(v,'p_share',-.36,-.04,1.05,.14); fall(v,t,W(113,'للأعمال')-.1,'p_gift',-.12,.04,1.10,-.06,TT+.004,snd='page'); scrim(v,'r',.65,.52); say(v,t,113,['للأعمال','*الخيرية*'],1800,350,b=A(114)-.22,size=88,big=1.6); return v
@shot(c(114),c(115),'cut')
def g17(t): b=W(114,'وهذه'); v=tb(t,A(114),A(115),(-.40,1.20,1.20),(.0,1.15,1.12),(.04,.68,0),(.06,.68,0),40); [put_(v,'p_share',-.24+.02*i,.10-.02*i,1.0,.10+.06*i,TT+.004*i) for i in range(3)]; q=1-eio(t,b,b+.7); [pile(v,-.66+.0*i,-.02,max(1,int(9*q)),.95) for i in range(1)]; scrim(v,'r',.6,.5); say(v,t,114,['تحتاج إلى *مال*'],1800,340,b=b-.2,size=80,big=1.6); say(v,t,114,['لا يشتريها *أحدٌ*'],1800,340,b=A(115)-.22,size=74,big=1.5) if t>b else None; return v
@shot(c(115),c(116),'cut')
def g18(t): b=W(115,'ورفضت'); a=W(115,'تبيع'); v=room('hall',t,A(115),A(116),(.8,1.25,3.0),(.55,1.20,2.6),(.32,1.06,0),(.32,1.06,0),40); door(v,-(.30*eio(t,a-.3,a+.9)*(1-ein(t,b-.25,b+.12,2.2)))); scrim(v,'r',.6,.5); say(v,t,115,['*ورفضت*'],1800,430,b=A(116)-.22,size=115,big=1.4) if t>b-.1 else pop(v,t,W(115,'مرةً'),b-.3,'2008',1800,420,190,HERO_T); source(v,t,A(115),A(116)-.4,'Star Tribune 2008'); return v
fx(W(115,'ورفضت')+.12,'door',3)
@shot(c(116),c(117),'cut')
def g19(t): v=tb(t,A(116),A(117),(-.10,1.05,1.10),(.10,1.0,1.02),(.06,.76,0),(.10,.76,0),38,dof=5); fall(v,t,A(116)+.5,'fert',-.16,0,1.1,.1,snd='bagdrop'); scrim(v,'r',.62,.52); say(v,t,116,['حلاً','*آخر*'],1800,360,b=A(117)-.22,size=100,big=1.6); return v
@shot(c(117),c(118),'cut')
def g20(t): b=W(117,'موزاييك'); v=tb(t,A(117),A(118),(.45,1.20,1.45),(.05,1.14,1.35),(.06,.80,0),(.08,.80,0),40); put_(v,'fert',-.16,0,1.1,.1); [fall(v,t,A(117)+.3+.2*i,'fert',-.52+.0*i,-.16+.34*i,.95,.3-.4*i,snd='bagdrop') for i in range(2)]; scrim(v,'r',.6,.46); a=W(117,'أكثر')-.1; gauge(v,t,a,a+.9,64,1590,330,165,'بالمئة',out=A(118)-.22,col=RIV_T); pop(v,t,b,A(118)-.22,'موزاييك',1590,650,76,PAPER,'c'); source(v,t,A(117),A(118)-.4,'Fortune 2011'); return v
@shot(c(118),c(119),'cut')
def g21(t): # the swap
    a,b=W(118,'أسهم')-.3,W(118,'وأخذت')-.1; v=tb(t,A(118),A(119),(.10,1.40,1.30),(-.05,1.35,1.22),(0,.64,0),(0,.64,0),40); u=eio(t,a,a+.9); w=eio(t,b,b+.9); up=lambda q:.10*math.sin(math.pi*q)
    for i in range(3): put_(v,'p_share2',lerp(.56,-.56,u),-.05+.03*i,1.15,.05*i,TT+.004*i+up(u)); put_(v,'p_share',lerp(-.56,.56,w),.16+.03*i,1.15,-.05*i,TT+.004*i+.02+up(w))
    scrim(v,'t',.6,.46); pop(v,t,A(118),A(119)-.22,'كارغيل',1800,170,72,HERO_T); pop(v,t,W(118,'الجمعيات'),A(119)-.22,'الجمعيات الخيرية',120,170,72,PAPER,'l'); source(v,t,A(118),A(119)-.4,'Fortune 2011'); return v
@shot(c(119),c(120),'cut')
def g22(t): return shut(t,A(119),A(120),None,.42,119,['الباب','*مغلقاً*'],W(119,'مغلقاً'))
@shot(c(120),c(121),'whip',.4)
def g23(t): a=W(120,'أرباحها')-.2; q=ein(t,a,a+.7,2); v=tb(t,A(120),A(121),(-.25,1.18,1.02),(.05,1.12,.95),(.05,.64,0),(.08,.64,0),40); put_(v,'p_sales',-.46,.02,1.1,.06); q<1 and put_(v,'p_profitx',-.06-.0*q,.02-.95*q,1.1,-.05-.5*q); scrim(v,'r',.65,.5); pop(v,t,W(120,'وعشرين'),W(120,'نشر')-.1,'2020',1800,360,200,HERO_T); say(v,t,120,['مبيعاتها','*فقط*'],1800,360,b=A(121)-.22,size=90,big=1.6) if t>W(120,'وبقيت') else None; source(v,t,A(120),A(121)-.4,'Bloomberg 2025'); return v
@shot(c(121),c(122),'cut')
def g24(t): v=tb(t,A(121),A(122),(.40,1.05,.95),(.08,.98,.82),(.05,.68,0),(.08,.68,0),38,dof=5); put_(v,'soy',-.10,.04,2.2); put_(v,'soy',-.42,-.10,1.5,1.); scrim(v,'r',.62,.5); say(v,t,121,['يسألها','*الناس*'],1800,350,b=A(122)-.22,size=94,big=1.6); return v
@shot(c(122),W(122,'أراضٍ')-.35,'cut')
def g25(t): m=G['br']; e=W(122,'أراضٍ'); k=eio(t,A(122)-.6,e+.3); v=m.view(-54,lerp(-11,-10,k),lerp(1.95,1.60,k),lerp(-6,4,k),56,36); m.tint(v,'BRA',.9*eio(t,A(122),A(122)+.8),HERO,.35); m.border(v,t,A(122)+.1,A(122)+1.8,'BRA',w=4); scrim(v,'r',.5,.42); say(v,t,122,['منظماتٌ *بيئية*'],1800,250,b=W(122,'جزءاً')-.1,size=70,big=1.4); say(v,t,122,['فول *الصويا*'],1800,250,b=e-.4,size=84,big=1.4) if t>W(122,'فول')-.15 else None; source(v,t,A(122),e-.4,'Mighty Earth وClientEarth'); return v
FT=[(-.72+.24*(i%7)+.05*math.sin(i*3.),.20-.20*(i//7)+.04*math.sin(i*5.)) for i in range(21)]
@shot(W(122,'أراضٍ')-.35,c(123),'cut')
def g26(t): a=W(122,'قُطعت'); v=tb(t,W(122,'أراضٍ'),A(123),(.50,1.35,1.45),(.10,1.32,1.40),(.0,.74,0),(.04,.74,0),40); put3(v,'plotb',T(0,TT+.066,0)); shadow(v,0,0,.75,.5,TT); [ab(v,f'tree{i%3}m',x,TT+.062-.0*0,z,i*1.3,(.40+.05*(i%3))*(1. if i%3==1 else 1-eio(t,a-.2+.07*i,a+.25+.07*i))+1e-4) for i,(x,z) in enumerate(FT) if i%3==1 or t<a+.25+.07*i]; scrim(v,'r',.5,.42); say(v,t,122,['*قُطعت*','غاباتها'],1800,250,b=A(123)-.22,size=88,big=1.5); put(v,'توضيحي',1856,1040,22,PAPER,'r','s',.5); return v
@shot(c(123),c(124),'cut')
def g27(t): v=tb(t,A(123),A(124),(-.35,1.45,1.30),(-.16,1.42,1.14),(.10,1.35,0),(.13,1.35,0),36,dof=5); put_(v,'elev_c',0,-.05,1.); scrim(v,'r',.62,.5); say(v,t,123,['الاتهام','*غير دقيق*'],1800,380,b=A(124)-.22,size=80,big=1.6); source(v,t,A(123),A(124)-.4,'The Guardian 2023'); return v
@shot(c(124),c(125),'cut')
def g28(t): m=G['br']; k=eio(t,A(124)-.6,A(125)+.4); v=m.view(-57,lerp(-20,-22,k),lerp(1.95,1.75,k),lerp(5,-4,k),56,36); a=W(124,'ثلاثة')-.4; [m.glow(v,'pl_'+q,[q],eio(t,a+.25*i,a+.25*i+.5),HERO,.46) for i,q in enumerate(('BRA','ARG','URY'))]; scrim(v,'r',.5,.42); say(v,t,124,['*توقف* الشراء'],1800,250,b=W(124,'بعد')-.2,size=80,big=1.5); pop(v,t,W(124,'وعشرين')-.3 if 0 else W(124,'وخمسةٍ')-.1,A(125)-.4,'2025',1800,260,190,HERO_T); source(v,t,A(124),A(125)-.4,'Cargill 2023'); return v
# ------------------------------------------------ back to the first place
@shot(c(125),c(126),'dip',.7)
def h01(t): k=eio(t,A(125)-.8,A(126)+.6); v=cam('field',lerp3((-1.4,.95,3.3),(-.9,.85,3.1),k),lerp3((-.1,.45,-.4),(-.1,.45,-.4),k),40,**DAY); village(v); scrim(v,'r',.4,.42); say(v,t,125,['إلى أول','*مكان*'],1800,240,b=A(126)-.22,size=88,big=1.6); return v
@shot(c(126),c(127),'cut')
def h02(t): v=out('field',t,A(126),A(127),(.95,.46,.75),(.85,.42,.55),(.50,.24,-.30),(.50,.25,-.30),38,dof=6); village(v,front=False,wagon=False); scrim(v,'r',.4,.42); return v
@shot(c(127),c(128),'cut')
def h03(t): k=eio(t,A(127)-.6,A(128)+.5); v=cam('field',lerp3((-.2,1.0,3.2),(.3,1.10,3.5),k),lerp3((.3,.3,-.4),(.9,.3,-.4),k),42,**DAY); a=W(127,'امتدت'); village(v,t,None,a-.3,front=False); ab(v,'engine',lerp(-1.6,4.6,eio(t,a+.5,A(128)+1.6)),0,0); steam(v,t,lerp(-1.6,4.6,eio(t,a+.5,A(128)+1.6))+.4,.60,0); wheat(v,WH); scrim(v,'t',.4,.40); say(v,t,127,['إلى أماكن *أبعد*'],1800,180,b=A(128)-.22,size=78,big=1.5); source(v,t,A(127),A(128)-.4,'Wikipedia'); return v
@shot(c(128),c(129),'cut')
def h04(t): # the houses go, the wheat comes back
    a=W(128,'ورحل'); b=W(128,'ورجع'); v=out('field',t,A(128),A(129),(.3,1.10,3.5),(.0,1.0,3.4),(.9,.3,-.4),(.5,.3,-.5),42); village(v,t,a-.1,A(127)-9,wagon=False); wheat(v,WH2,[clamp((t-b+.2-.012*i)/.9) for i in range(len(WH2))],1); scrim(v,'t',.4,.40); say(v,t,128,['ورحل *الناس*'],1800,180,b=b-.15,size=80,big=1.5); say(v,t,128,['الأرض *حقولاً*'],1800,180,b=A(129)-.22,size=80,big=1.5) if t>b+.1 else None; source(v,t,A(128),A(129)-.4,'Wikipedia'); return v
def empty(v,flat=True): ab(v,'track1',-.5,0,0); ab(v,'track1',3.7,0,0); [ab(v,'pole',x,0,.38) for x in(-1.9,.2,2.3)]; ab(v,'tree0m',1.2,0,-1.9); ab(v,'tree1m',-1.95,0,-1.5); ab(v,'tree2m',3.1,0,-1.7,.5,1.1); wheat(v,WH); wheat(v,WH2,1.,1); flat and ab(v,'flat',-.55,0,-.75)
@shot(c(129),c(130),'cut')
def h05(t): v=out('field',t,A(129),A(130),(-.6,.62,2.7),(-.3,.70,2.9),(-.1,.40,-.4),(-.1,.42,-.4),40); empty(v,False); put3(v,'board_n',T(.10,-.02,-.05)@RZ(.10)@S(.95)); scrim(v,'r',.45,.45); say(v,t,129,['إلا *القليل*'],1800,250,b=A(130)-.22,size=90,big=1.5); return v
@shot(c(130),c(131),'push',.5)
def h06(t): # one point becomes the world
    m=G['ww']; b=W(130,'فصار'); k=eio5(t,b-.6,b+1.4); v=m.view(lerp(-91.9,10,k),lerp(43.2,12,k),lerp(.62,3.05,k),lerp(-4,4,k),58,36); m.spot(v,t,A(130)-9,*(-91.89,43.2),out=b+.6); [m.glow(v,f'cg{j}',CC[j::6],eio(t,b+.5+.14*j,b+1.0+.14*j),HERO,.80) for j in range(6)]; scrim(v,'b',.55*k,.42); count(v,t,W(130,'سبعين')-.7,W(130,'سبعين')+.2,0,70,1800,880,200,'بلداً',out=A(131)-.22,col=HERO_T); source(v,t,b,A(131)-.4,'Cargill 2026'); return v
@shot(c(131),c(132),'dip',.6)
def h07(t): v=room('shelf',t,A(131),A(132),(.75,1.02,1.30),(.25,.98,1.05),(.55,.95,0),(.30,.94,0),42,dof=4); rowpacks(v,((9,1),)); q=eio5(t,W(131,'علبة')-.3,W(131,'يدك')); pack(v,9*3+7,-1.58+.21*9,.755+.02*q,-.06+.22*q,.10*q,1+.10*q); scrim(v,'r',.45,.42); say(v,t,131,['علبة *الطعام*'],1800,250,b=A(132)-.22,size=80,big=1.5); return v
@shot(c(132),c(133),'cut')
def h08(t): v=tb(t,A(132),A(133),(-.10,.98,.80),(.06,.92,.66),(.08,.74,0),(.10,.74,0),38,dof=5); pack(v,4 if 0 else 0,-.12,TT,0,.18,1.2); shadow(v,-.12,0,.10,.6,TT); scrim(v,'r',.62,.52); say(v,t,132,['من','*صنعها*'],1800,360,b=A(133)-.22,size=96,big=1.6); return v
@shot(c(133),c(134,.3),'cut')
def h09(t): k=eio5(t,A(133)+.1,W(133,'بالحبّة')); v=cam('bench',lerp3((.06,.92,.66),(.16,.74,.42),k),lerp3((.10,.74,0),(.12,.645,.10),k),36,exposure=.95,dof=lerp(5,9,k)); pack(v,0,-.12,TT,0,.18,1.2); shadow(v,-.12,0,.10,.6,TT); put3(v,'kernel',T(.075,TT+.0225,.16)@RY(.5)@S(.095)); shadow(v,.075,.16,.036,.6,TT-.0035); scrim(v,'r',.6,.5); say(v,t,133,['من جاء','*بالحبّة*'],1800,360,b=A(134)-.5,size=96,big=1.6); return v
@shot(c(134,.3),A(135)-.15,'dip',.6)
def h10(t): v=tb(t,A(134),A(135),(-.25,1.05,1.68),(.0,1.0,1.58),(-.02,.78,0),(.0,.78,0),38,dof=5); motes(v,t,n=50); v.add(D['t1'],T(.32,.70,-.12),tint=(.92,)*3); shadow(v,.32,-.10,.30,.5,TT); put3(v,'kernel',T(-.46,TT+.138,.02)@RY(.45)@RZ(-.05)@S(.60)); shadow(v,-.46,.02,.24,.6,TT); return v
@shot(A(135)-.15,Z(135)+1.7,'cut')
def h11(t): k=eio(t,A(135)-.8,Z(135)+1.8); v=cam('field',lerp3((-.4,.62,2.75),(-.2,.95,3.1),k),lerp3((.15,.42,-.4),(.0,.48,-.4),k),38,**dict(DAY,dof=3)); empty(v,False); scrim(v,'r',.45,.5); say(v,t,135,['شكراً','لحسن *متابعتك*'],1800,280,b=Z(135)+.7,size=88,big=1.4); return v
fx(W(127,'امتدت'),'rattle',-3); fx(W(118,'أسهم'),'page',2); fx(W(118,'وأخذت'),'page',2)
