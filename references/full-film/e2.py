from acts import *
from explain import balance, stack
RIVAL_T='#D9775C'; c=lambda i,d=.15:A(i)-d
BP=(-73.1952,41.1792); BH=(50.586,26.2285); RY_=(46.7708,24.6428)
chapter(A(14)-.05,1); chapter(A(35)-.05,2); chapter(A(48)-.05,3); chapter(A(61)-.05,4)
# ------------------------------------------------ 2. a thousand dollars
@shot(c(35),c(36),'dip',.5)
def c01(t): m=G['ne']; k=eio(t,A(35)-.7,A(36)+.5); v=m.view(*BP,lerp(1.9,1.2,k),lerp(-14,6,k),48,36); m.pin(v,t,W(35,'صَب'),*BP,1.2); m.name(v,t,W(35,'صَب')+.2,A(36)-.35,*BP,'بريدجبورت','1965',dx=300,dy=-170,size=70); source(v,t,A(35),A(36)-.4,NEB); return v
@shot(c(36),c(37),'cut')
def c02(t): v=tb(t,A(36),A(37),(.40,1.22,.95),(.10,1.12,.86),(.12,.66,0),(.15,.66,0),38,dof=4); fall(v,t,W(36,'مالٍ'),'p_tuition',-.08,.02,1.25,.12,snd='page'); [pile(v,.24+.09*i,.18,n,.55,t=t,a=A(36)+.3+.2*i) for i,n in enumerate((2,1))]; scrim(v,'r',.6,.5); say(v,t,36,['فريد *ديلوكا*'],1800,200,b=W(36,'وكان')-.1,size=90,big=1.4); pop(v,t,W(36,'السابعة'),A(37)-.35,'17 سنة',1800,390,100,HERO_T); return v
@shot(c(37),c(38),'cut')
def c03(t): # ten sheets of one hundred, then a shop
    f=W(37,'وفتحا'); v=tb(t,A(37),A(38),(-.35,1.20,1.25),(.10,1.12,1.42),(.02,.72,0),(.10,.80,0),38)
    for i in range(10):
        a=W(37,'ألف')-.6+.10*i; z=eio(t,f-.2+.03*i,f+.35+.03*i); x=-.50+.17*(i%5); y=.16*(i//5)+.10; q=drop(t,a,.5,.2,'page')
        if q is not None and z<.98: v.add(D['p_bill'],T(lerp(x,-.12,z),TT+.004+q+.30*math.sin(z*math.pi)+.002*i,lerp(y,-.05,z))@RY(.06*math.sin(i*3))@S(1.-.6*z),tint=(.62,.62,.62))
    grow(v,t,f+.35,'shop',-.12,-.08,.42,0); count(v,t,W(37,'ألف')-.5,W(37,'ألف')+.6,0,1000,1800,200,170,'دولار',out=f-.1,col=HERO_T); say(v,t,37,['*محلاً*','للشطائر'],1800,240,b=A(38)-.35,size=88,big=1.5); return v
@shot(c(38),c(39),'cut')
def c04(t):
    v=tb(t,A(38),A(39),(-.20,1.15,1.25),(.25,1.0,1.15),(.06,.80,0),(.12,.80,0),38); put_(v,'shop',-.22,-.20,.42); a=W(38,'ثلاثمئةٍ')-.6
    for i in range(12): fall(v,t,a+.10*i,'sub',-.72+.27*(i%6),.16+.15*(i//6),.58,.3,h=.3,snd='bagdrop')
    scrim(v,'r',.5,.45); count(v,t,a,Z(38)-.2,0,312,1800,230,220,'شطيرة',out=A(39)-.35); source(v,t,A(38),A(39)-.4,'Subway History'); return v
HOLE=lambda i:(-.42+.12*(i%8),-.18+.12*(i//8))
@shot(c(39),c(40),'slab',.7)
def c05(t): v=tb(t,A(39),A(40),(.55,1.55,1.05),(.15,1.42,1.12),(.10,.62,0),(.14,.62,0),38); v.add(D['board32'],T(-.06,TT,0)@S(1.15)); shadow(v,-.06,0,.5,.5,TT); a=W(39,'اثنين')-.4; [ringp(v,-.06+HOLE(i)[0]*1.15,TT+.045,HOLE(i)[1]*1.15,t,a+.03*i,.055,.5) for i in range(32)]; scrim(v,'r',.45,.42); count(v,t,a,a+1.3,0,32,1800,220,220,'محلاً',out=A(40)-.35); source(v,t,A(39),A(40)-.4,'Subway History'); return v
@shot(c(40),c(41),'cut')
def c06(t):
    v=tb(t,A(40),A(41),(.15,1.42,1.30),(-.20,1.24,1.18),(.22,.66,0),(.18,.66,0),38); v.add(D['board32'],T(-.06,TT,0)@S(1.15)); shadow(v,-.06,0,.5,.5,TT); a=W(40,'ستة')-1.2
    for i in range(16):
        x,z=HOLE(i); q=drop(t,a+.09*i,.4,.2,'pin'); q is not None and v.add(D['mappin'],T(-.06+x*1.15,TT+.035+q,z*1.15)@S(1.35),M('steel','hero_f','brass_b'))
    scrim(v,'r',.8,.45); count(v,t,a,a+1.6,0,16,1800,220,220,'محلاً',out=A(41)-.35,col=HERO_T); source(v,t,A(40),A(41)-.4,'Subway History'); return v
@shot(c(41),c(42),'cut')
def c07(t): v=tb(t,A(41),A(42),(.35,.98,.90),(.10,.92,.80),(.12,.74,0),(.16,.74,0),38,dof=4); fall(v,t,W(41,'طريقة'),'p_contract',-.12,.05,1.1,.12,snd='page'); q=drop(t,W(41,'الامتياز'),.5,.22,'pin'); q is not None and v.add(D['mappin'],T(-.12,TT+q,-.02)@S(1.8),M('steel','hero_f','brass_b')); scrim(v,'r',.6,.5); say(v,t,41,['*الامتياز*','التجاري'],1800,320,b=A(42)-.35,size=96,big=1.45); return v
@shot(c(42),c(44),'cut')
def c08(t): # one lives on the place, the other on a share of the sales
    k=eio(t,A(42)-.8,A(44)+.5); a=cam('bench',lerp3((.25,1.15,1.35),(-.1,1.1,1.2),k),(0,.90,0),36,exposure=.95,dof=3); b=cam('street',lerp3((-.2,.92,2.4),(.15,.88,2.1),k),(0,.78,0),36,dof=3); put3(a,'land',T(0,TT+.385*.7,0)@S(.7)); put3(a,'diner',T(0,TT+.385*.7+.014,0)@S(.68)); shadow(a,0,0,.55,.6,TT); shops(b,[('sh_bakery',-1.02),('shop',0),('sh_books',1.02)]); r=Split(a,b,.5); r.ov=[]
    v=r; scrim(v,'b',.75,.55); x=W(43,'الإيجار'); y=W(43,'نسبةٍ'); pop(v,t,W(43,'ماكدونالدز'),A(44)-.35,'ماكدونالدز',1440,800,64,PAPER,'c','s'); pop(v,t,x,A(44)-.35,'الإيجار',1440,915,120,RIVAL_T,'c'); pop(v,t,W(43,'وصَب'),A(44)-.35,'صب واي',480,800,64,PAPER,'c','s'); pop(v,t,y,A(44)-.35,'نسبة من المبيعات',480,915,92,HERO_T,'c'); return v
@shot(c(44),c(46),'whip',.4)
def c10(t):
    v=tb(t,A(44),A(46),(-.55,1.08,1.35),(.10,1.02,1.18),(-.02,.82,0),(.12,.80,0),38); put_(v,'shop',-.26,-.12,.42); a=W(45,'مئةٍ'); [pile(v,.20+.10*i,.16,n,.62,t=t,a=a-.3+.1*i,dt=.05) for i,n in enumerate((6,5))]; scrim(v,'r',.55,.45); say(v,t,44,['*أرخص*','بكثير'],1800,240,b=A(45)-.1,size=92,big=1.5); pop(v,t,W(45,'ألفين'),A(46)-.35,'2018',1800,170,80,PAPER,'r','s'); count(v,t,a-.6,Z(45)-.1,0,105800,1800,310,150,'دولار',out=A(46)-.35,col=HERO_T); source(v,t,A(45),A(46)-.4,'Business Insider عبر AOL 2018'); return v
@shot(c(46),c(47),'cut')
def c11(t):
    v=tb(t,A(46),A(47),(-.10,1.25,1.70),(.10,1.20,1.60),(.14,.86,0),(.18,.86,0),40); put_(v,'diner',-.38,-.12,.62,0,TT+.016); a=W(46,'مليوني'); [pile(v,.22+.105*(i%5),.24-.13*(i//5),20,.62,t=t,a=a-1.1+.05*i,dt=.018) for i in range(10)]; scrim(v,'r',.6,.5); compare(v,t,[('صب واي من',105800,'105800',A(46)+.1,HERO),('ماكدونالدز حتى',2200000,'2200000',a-.3,RIVAL)],1800,190,900,54,160,out=A(47)-.35,size=46); source(v,t,A(46),A(47)-.4,'Business Insider عبر AOL 2018'); return v
@shot(c(47),c(48),'push',.45)
def c12(t): # beside the fuel pumps, beside the school
    f,s=W(47,'الوقود'),W(47,'والمدارس'); k=eio5(t,f-.5,s+.2); v=cam('street',lerp3((-2.7,.95,3.0),(1.35,.90,2.8),k),lerp3((-1.7,.72,0),(1.75,.74,0),k),38,dof=3); put3(v,'station',T(-2.86,.05,-.02)); put3(v,'school',T(3.36,.05,0)); shops(v,[('sh_cafe',.24)])
    for x,a in ((-.80,f-.25),(1.28,s-.35)):
        q=back(t,a,a+.45,1.2); q>.02 and (ev('drop',a+.1,'box'),put3(v,'shop',T(x,.05,0)@S(1,q,1)))
    pop(v,t,f,s-.35,'محطات الوقود',1800,170,96,HERO_T); pop(v,t,s,A(48)-.35,'المدارس',1800,170,110,HERO_T); return v
# ------------------------------------------------ 3. around the world
@shot(c(48),c(49),'dip',.5)
def d01(t): k=eio(t,A(48)-.6,A(49)+.8); g=Globe(lerp(-96,-40,k),lerp(38,30,k)); v=cam('space',(0,.1,lerp(2.6,3.7,k)),(.45*k,0,0),36,**dict(SPACE,dof=.3)); g.draw(v); scrim(v,'r',.4,.4); say(v,t,48,['خرج الاثنان','*من أمريكا*'],1800,300,b=A(49)-.35,size=84,big=1.35); return v
L4=[('CAN','كندا',(-79.4,43.7),'1967',(180,-170)),('JPN','اليابان',(139.75,35.69),'1971',(-150,-190)),('DEU','ألمانيا',(11.57,48.14),'1971',(170,-190)),('BRA','البرازيل',(-43.2,-22.9),'1979',(190,-120))]
@shot(c(49),c(50),'cut')
def d02(t):
    m=G['ww']; k=eio(t,A(49)-.8,A(50)+.5); v=m.view(None,None,lerp(3.35,3.05,k),lerp(-5,5,k),56,36)
    for i,(cd,n,p,y,(dx,dy)) in enumerate(L4): a=W(49,n); m.glow(v,'mc_'+cd,[cd],eio(t,a-.1,a+.4),RIVAL,.75); m.pin(v,t,a,*p,1.2,'mc_f'); m.name(v,t,a+.05,A(50)-.4,*p,n,y,dx=dx,dy=dy)
    m.glow(v,'mc_USA',['USA'],1.,RIVAL,.75); source(v,t,A(49),A(50)-.4,'Wikipedia قائمة دول ماكدونالدز'); return v
@shot(c(50),c(52,.25),'cut')
def d03(t): # not Britain, not Japan
    m=G['ww']; b,j=W(51,'بريطانيا'),W(51,'اليابان'); k=eio5(t,A(50)-.2,b); q=eio5(t,j-.7,j+.1); lo=lerp(lerp(-40,-3,k),139,q); la=lerp(lerp(30,53,k),37,q); v=m.view(lo,la,lerp(2.2,1.0,k)+.45*4*q*(1-q),lerp(-6,6,k),52,36); m.glow(v,'q_GBR',['GBR'],bump(t,b-.4,b-.1,b+.55,b+.9)); m.glow(v,'q_JPN',['JPN'],bump(t,j-.3,j,j+.55,j+.9)); scrim(v,'r',.45,.45); say(v,t,50,['أول بلدٍ','خارج أمريكا الشمالية','*مفاجأة*'],1800,200,b=A(51)-.3,size=74,big=1.6); say(v,t,51,['لم يكن *بريطانيا*'],1800,210,b=j-.55,size=80,big=1.3); say(v,t,51,['ولم يكن *اليابان*'],1800,210,b=A(52)-.7,size=80,big=1.3) if t>=W(51,'ولم')-.1 else None; source(v,t,A(50),A(51)-.4,'Subway History'); return v
@shot(c(52,.25),c(53),'push',.5)
def d04(t): m=G['gulf']; a=W(52,'البحرين'); k=eio(t,A(52)-.6,A(53)+.5); v=m.view(*BH,lerp(1.0,.50,k),lerp(-10,2,k),48,36); m.tint(v,'BHR',eio(t,a,a+.4)); m.pin(v,t,a,*BH,.75); pop(v,t,a+.05,A(53)-.4,'البحرين',1800,330,190,HERO_T); source(v,t,A(52)-.2,A(53)-.4,NEB); return v
@shot(c(53),W(53,'قبل')-.2,'cut')
def d05(t): e=W(53,'وثمانين'); k=eio(t,A(53)-.4,e+.4); g=Globe(lerp(-58,30,k),lerp(38,30,k)); v=cam('space',(0,.0,3.35),(.35,.0,0),34,**dict(SPACE,dof=.3)); g.draw(v); g.route(v,t,A(53)+.1,e,great(BP,BH),lift=.10,w=8); scrim(v,'r',.45,.42); pop(v,t,W(53,'ألفٍ'),W(53,'قبل')-.45,'1984',1810,230,190,HERO_T); count(v,t,A(53)+.1,e,0,10566,1810,440,96,'كم',out=W(53,'قبل')-.45); source(v,t,A(53),W(53,'قبل')-.45,'Subway History وحساب المسافة على NOAA Natural Earth'); return v
@shot(W(53,'قبل')-.2,c(54),'cut')
def d06(t): m=G['gulf']; a=W(53,'قبل'); b=W(53,'بعشر'); k=eio(t,a-.7,A(54)+.4); v=m.view(BH[0],BH[1],lerp(.52,.40,k),lerp(12,-4,k),44,36); m.tint(v,'BHR',1.); m.pin(v,t,a-9,*BH,.6); m.pin(v,t,b+.2,50.52,26.02,.6,'mc_f'); m.name(v,t,a-.1,A(54)-.35,BH[0],BH[1],'صب واي','1984',dx=280,dy=-190); m.name(v,t,b+.35,A(54)-.35,50.52,26.02,'ماكدونالدز','1994',dx=-260,dy=-150,acc=RIVAL_T); source(v,t,a,A(54)-.4,'Wikipedia وSubway History'); return v
@shot(c(54),c(55),'whip',.4)
def d07(t):
    m=G['gulf']; a=W(54,'الرياض'); b=W(54,'ماكدونالدز'); k=eio(t,A(54)-.6,A(55)+.4); v=m.view(RY_[0]+1.0,RY_[1]+.2,lerp(1.25,.92,k),lerp(-10,3,k),48,36); m.border(v,t,A(54)-.1,a+.8,'SAU',w=5); m.pin(v,t,a,*RY_,1.25); m.pin(v,t,b,RY_[0]-.35,RY_[1]-.35,1.25,'mc_f'); m.name(v,t,a+.1,A(55)-.35,*RY_,'صب واي','يناير 1993',dx=-260,dy=-190); m.name(v,t,b+.15,A(55)-.35,RY_[0]-.35,RY_[1]-.35,'ماكدونالدز','ديسمبر 1993',dx=-240,dy=150,acc=RIVAL_T)
    scrim(v,'r',.75,.45); count(v,t,W(54,'بأحد')-.4,Z(54),0,11,1800,240,220,'شهراً',out=A(55)-.35,col=HERO_T); source(v,t,A(54),A(55)-.4,'عكاظ وWikipedia'); return v
MO=(37.6156,55.7522)
@shot(c(55),c(56),'push',.45)
def d08(t): m=G['eu']; a=W(55,'ماكدونالدز'); k=eio(t,A(55)-.7,A(56)+.5); v=m.view(lerp(30,37,k),lerp(52,55.4,k),lerp(1.9,1.15,k),lerp(-8,5,k),50,36); m.pin(v,t,a,*MO,1.3,'mc_f'); m.name(v,t,a+.1,A(56)-.35,*MO,'موسكو',dx=-280,dy=-170,size=76); scrim(v,'r',.45,.4); pop(v,t,W(55,'وتسعين'),A(56)-.35,'1990',1800,240,190,HERO_T); source(v,t,A(55),A(56)-.4,'Wikipedia'); return v
@shot(c(56),c(57),'cut')
def d09(t):
    v=tb(t,A(56),A(57),(-.65,1.10,1.25),(.25,1.25,1.60),(-.05,.76,0),(.08,.78,0),40); a=A(56)+.1
    for i in range(30): fall(v,t,a+.075*i,'burger',-.98+.215*(i%10),.36-.24*(i//10),.62,.7*i,h=.35,snd='bagdrop')
    scrim(v,'t',.55,.5); count(v,t,W(56,'اليوم'),Z(56)-.15,0,30000,1800,170,190,'زبون',out=A(57)-.35,col=HERO_T); pop(v,t,W(56,'ثلاثون')-.2,A(57)-.35,'كل برغر يساوي ألف زبون',1800,320,48,PAPER,'r','s'); source(v,t,A(56),A(57)-.4,'Mental Floss'); return v
N90=sorted([(r['opened'],r['code']) for r in MCD if '1990'<=r['opened'][:4]<='1999' and r['code'] not in SKIP]); OLD=[r['code'] for r in MCD if r['opened'][:4]<'1990' and r['code'] not in SKIP]
@shot(c(57),c(58),'slab',.7)
def d10(t):
    m=G['ww']; k=eio(t,A(57)-.8,A(58)+.5); v=m.view(None,None,lerp(3.2,2.95,k),lerp(6,-6,k),56,36); m.glow(v,'old',OLD,1.,PAPER,.42); a,b=A(57)+.2,W(57,'أكثر')+1.2
    for j in range(10): cs=[q for d,q in N90 if d[:4]==str(1990+j)]; y=a+(b-a)*j/10; cs and m.glow(v,f'y{j}',cs,eio(t,y,y+.35),RIVAL,.85)
    yr=int(clamp((t-a)/(b-a))*9.99)+1990; scrim(v,'b',.55,.4); t>=a-.1 and pop(v,t,a,A(58)-.35,str(yr),120,900,130,PAPER,'l'); count(v,t,a,b,0,67,1800,880,190,'بلداً وإقليماً',out=A(58)-.35,col=HERO_T); source(v,t,A(57),A(58)-.4,'Wikipedia قائمة دول ماكدونالدز'); return v
@shot(c(58),c(59),'cut')
def d11(t): a=W(58,'واحدةً'); v=tb(t,A(58),A(59),(-.35,1.20,1.55),(.15,1.12,1.38),(.02,.98,0),(.10,.98,0),36); L,R_=balance(v,-.16,TT,0,t,a,a+.9,0.,.30,.86); put_(v,'burger',R_[0],R_[2],.55,0,R_[1]-.012,sh=0); put_(v,'sub',L[0],L[2],.55,.2,L[1]-.012,sh=0); scrim(v,'r',.45,.4); say(v,t,58,['لم تكن','*واحدةً*'],1800,260,b=A(59)-.35,size=92,big=1.5); return v
@shot(c(59),c(60),'cut')
def d12(t): # twelve to one
    a=W(59,'اثنا'); v=tb(t,A(59),A(60),(.40,1.45,1.90),(.05,1.36,1.78),(.02,.72,0),(.02,.74,0),42)
    for i in range(12): grow(v,t,a-.1+.12*i,'diner',.92-.36*(i%4),-.28+.29*(i//4),.215,0,TT+.006,.4)
    grow(v,t,W(59,'مقابل'),'shop',-.72,.0,.34,.15); scrim(v,'t',.6,.45); pop(v,t,W(59,'الصين'),A(60)-.35,'الصين',1800,140,110,PAPER); count(v,t,a-.1,a+1.4,0,12,1080,150,170,'',out=A(60)-.35,col=RIVAL_T); pop(v,t,W(59,'مقابل'),A(60)-.35,'مقابل',700,160,64,PAPER,'c','s'); pop(v,t,W(59,'مقابل')+.2,A(60)-.35,'1',420,150,170,HERO_T,'c'); source(v,t,A(59),A(60)-.4,'Wikipedia وWorld Population Review 2024'); return v
L5=[('IND','الهند',(78.5,22.5),'811 مقابل 757',(190,-190)),('GBR','بريطانيا',(-1.5,52.8),'2135 مقابل 1505',(-190,-130)),('BRA','البرازيل',(-51.,-12.),'1559 مقابل 1230',(-200,-150)),('AUS','أستراليا',(134.,-25.),'1221 مقابل 1076',(-170,-150))]
@shot(c(60),c(61),'whip',.4)
def d13(t):
    m=G['ww']; k=eio(t,A(60)-.8,A(61)+.5); v=m.view(None,None,lerp(3.2,3.0,k),lerp(-5,4,k),58,36)
    for cd,n,p,s,(dx,dy) in L5: a=W(60,n); m.glow(v,'su_'+cd,[cd],eio(t,a-.1,a+.4),HERO,.85); m.name(v,t,a,A(61)-.35,*p,n,s,dx=dx,dy=dy,size=50)
    pop(v,t,W(60,'الأكثر')-.3,A(61)-.35,'صب واي مقابل ماكدونالدز',1800,960,50,HERO_T,'r','s'); source(v,t,A(60),A(61)-.4,'World Population Review 2024 وWikipedia'); return v
# ------------------------------------------------ 4. two shops next door
@shot(c(61),c(62),'dip',.5)
def d14(t): m=G['us']; k=eio(t,A(61)-.7,A(62)+.5); v=m.view(None,None,lerp(2.4,2.15,k),lerp(-5,4,k),58,36); m.dots(v,t,A(61)+.1,A(62)-.9,G['dots'],r=2.3); scrim(v,'t',.5,.4); count(v,t,A(61)+.1,A(62)-.8,0,21229,1800,250,130,'محلاً',out=A(62)-.35,col=HERO_T); source(v,t,A(61),A(62)-.4,LOC); return v
@shot(c(62),c(63),'push',.45)
def d15(t): P=G['P']; k=eio(t,A(62)-.7,A(63)+.4); v=G['lp'].view(-87.6262,41.8848,lerp(.95,.74,k),lerp(-30,-10,k),30,40); [G['lp'].pin(v,t,A(62)-.05+.05*i,lo,la,1.2) for i,(lo,la) in enumerate(P)]; scrim(v,'t',.5,.4); say(v,t,62,['*قريبةً* جداً'],1800,170,b=A(63)-.3,size=96,big=1.4); source(v,t,A(62),A(63)-.35,LOC); return v
@shot(c(63),c(65),'whip',.4)
def d16(t):
    m=G['us']; a=W(64,'بجوار')-.1; k=eio(t,A(63)-.6,A(65)+.5); v=m.view(lerp(-96,-88,k),38.5,lerp(2.25,1.95,k),lerp(-6,6,k),56,36); m.dots(v,t,A(63)-9,A(63)-8,G['dots'],r=2.4,keep=G['near'],at=a,dim=.10); t>a and m.dots(v,t,a,a+.9,G['dots'][G['near']],r=3.6); scrim(v,'t',.55,.45); say(v,t,63,['ليس في شيكاغو','*وحدها*'],1800,150,b=A(64)-.1,size=70,big=1.4); count(v,t,a-.2,a+1.4,0,984,1800,170,190,'محلاً',out=A(65)-.35,col=HERO_T); source(v,t,A(63),A(65)-.4,'حساب المسافات من '+LOC); return v
@shot(c(65),c(66),'cut')
def d17(t): v=st(t,A(65),A(66),(-1.1,1.0,4.0),(-.2,.95,3.6),(0,.82,0),(.05,.82,0),38); shops(v,[('sh_cafe',ROW[2]),('shop',ROW[3]),('sh_bakery',ROW[4]),('shop2',ROW[5]),('sh_books',ROW[6])]); measure(v,t,W(65,'أقل')-.2,A(66)-.35,(ROW[3],1.62,.2),(ROW[5],1.62,.2),'أقل من نصف كيلومتر',off=-20,size=66); pop(v,t,W(65,'أقل'),A(66)-.35,'توضيحي',1800,1000,26,PAPER,'r','r'); return v
S1,S2=(-.62,-.14),(.30,-.14)
def two(v,t,second,n1,n2,sh=.40): put_(v,'shop',*S1,sh,tint=(.55,)*3); second and grow(v,t,second,'shop2',*S2,sh); [pile(v,S1[0]+.12*(i%4)-.18,.20+.10*(i//4),n,.60) for i,n in enumerate(tens(n1))]; [pile(v,S2[0]+.12*(i%4)-.18,.20+.10*(i//4),n,.60) for i,n in enumerate(tens(n2))]
def tens(n): return [min(5,n//5-5*i) for i in range(4) if n//5-5*i>0]   # one coin = five dollars
def lab2(v,t,a,b,s,x,col=HERO_T): p=on(v,(x,TT+.62,-.1)); p and pop(v,t,a,b,s,p[0],p[1]-30,84,col,'c')
@shot(c(66),c(67),'cut')
def d18(t):
    v=tb(t,A(66),A(67),(-.50,1.18,1.55),(-.30,1.18,1.62),(-.16,.92,0),(-.06,.92,0),40); put_(v,'shop',*S1,.40,tint=(.55,)*3); a=W(66,'بمئة')-.5; [pile(v,S1[0]+.12*i-.18,.20,5,.60,t=t,a=a+.12*i,dt=.05) for i in range(4)]; lab2(v,t,a+.4,A(67)-.05,'100 دولار',S1[0]); pop(v,t,A(66),A(67)-.3,'توضيحي',1800,1000,26,PAPER,'r','r'); return v
@shot(c(67),c(69),'cut')
def d19(t):
    v=tb(t,A(67),A(69),(-.30,1.18,1.62),(-.05,1.18,1.70),(-.06,.92,0),(-.04,.92,0),40); a,b=W(67,'فتقاسما')+.2,W(68,'بسبعين'); m=clamp((t-a)/1.6); n1=int(100-30*m)//5*5; n2=int(70*clamp((t-a)/1.6))//5*5; two(v,t,W(67,'ثانٍ'),n1,n2); [coinfly(v,t,a+.22*i,(S1[0],.75,.2),(S2[0],.70,.2),.45,.6) for i in range(6)]; lab2(v,t,b,A(69)-.05,'70',S1[0]); lab2(v,t,b+.15,A(69)-.05,'70',S2[0]); pop(v,t,A(67)-9,A(69)-.3,'توضيحي',1800,1000,26,PAPER,'r','r'); return v
@shot(c(69),c(70),'cut')
def d20(t): v=tb(t,A(69),A(70),(-.62,1.08,1.25),(-.55,1.05,1.12),(-.34,.80,0),(-.32,.80,0),38); put_(v,'shop',*S1,.40,tint=(.55,)*3); [pile(v,S1[0]+.12*i-.18,.20,n,.60) for i,n in enumerate(tens(70))]; a=W(69,'خسر'); scrim(v,'r',.6,.5); [coinfly(v,t,a+.1*i,(S1[0]+.1,.72,.2),(S1[0]-.1,1.5,.5),.6,.6) for i in range(6)]; pop(v,t,W(69,'ثلاثين')-.1,A(70)-.35,'−30',1800,330,260,RIVAL_T); pop(v,t,A(69)-9,A(70)-.3,'توضيحي',1800,1000,26,PAPER,'r','r'); return v
@shot(c(70),c(72),'cut')
def d21(t): # the sum grows, so the company's share grows
    v=tb(t,A(70),A(72),(.10,1.22,1.75),(.45,1.24,1.78),(-.02,.94,0),(.20,.94,0),40); two(v,t,A(70)-9,70,70); a=W(71,'نسبتها'); n=11 if t>W(71,'فزاد') else 8; q=eout(t,a-.5,a,3); put_(v,'p_name',.98,-.02,1.05,-.12,sh=.5*q) if q>.02 else None; pile(v,.98,.18,n if t>a+.9 else 0,.62); [coinfly(v,t,a+.12*i,((S1 if i%2 else S2)[0],.74,.2),(.98,.70,.18),.6,.6) for i in range(8)]; p=on(v,(-.16,TT+.72,-.1)); count(v,t,W(70,'مئةً')-.4,Z(70),70,140,1010,170,170,'دولاراً',out=W(71,'فزاد')-.35,al='c',col=HERO_T); say(v,t,71,['فزاد *دخلها*'],1800,190,b=A(72)-.3,size=84,big=1.4); pop(v,t,A(70)-9,A(72)-.3,'توضيحي',1800,1000,26,PAPER,'r','r'); return v
@shot(c(72),c(73),'slab',.7)
def d22_(t): a=W(72,'حين'); v=tb(t,A(72),A(73),(-.35,1.22,1.60),(.05,1.16,1.45),(.02,1.0,0),(.12,1.0,0),36); L,R_=balance(v,-.24,TT,0,t,W(72,'تربح'),a+.7,0.,-.32,.86); pile(v,L[0],L[2],3,.5,L[1]-.01); put_(v,'p_name',R_[0],R_[2],.62,.2,R_[1]-.008,sh=0); pile(v,R_[0],R_[2],9 if t>W(72,'تربح') else 3,.5,R_[1]-.004); scrim(v,'r',.45,.4); say(v,t,72,['قد *تربح*','الشركة'],1800,230,b=a-.1,size=88,big=1.5); say(v,t,72,['*يخسر*','صاحب المحل'],1800,230,b=A(73)-.35,size=88,big=1.5) if t>=W(72,'يخسر')-.1 else None; return v
@shot(c(73),c(74),'cut')
def d23(t): v=tb(t,A(73),A(74),(.42,1.28,.98),(.12,1.12,.80),(.12,.64,0),(.10,.64,0),38,dof=4); fall(v,t,W(73,'رسالةً')-.1,'p_letter',-.06,.02,1.35,.08,snd='page'); [fall(v,t,A(73)+.45+.45*i,'p_reply' if False else 'sheet_s',-.62+.21*(i%6),-.24+.04*(i//6),.8,.1*math.sin(i*5),h=.4,snd='page') for i in range(6)]; scrim(v,'r',.55,.45); pop(v,t,W(73,'وعشرين')-.2,W(73,'كتب')-.1,'2021',1800,220,170,HERO_T); say(v,t,73,['أكثر من مئة','*صاحب* محلٍّ'],1800,230,b=A(74)-.35,size=74,big=1.35); source(v,t,A(73),A(74)-.4,'QSR Magazine 2021'); return v
@shot(c(74),c(75),'cut')
def d24(t): a=W(74,'متقاربة'); k=eio5(t,W(74,'أُجبروا'),a+.2); v=st(t,A(74),A(75),(.4,.95,3.6),(-.1,.92,3.2),(.1,.76,0),(0,.76,0),38); shops(v,[('sh_cafe',ROW[2]),('shop',ROW[3]),('sh_books',ROW[4]) if k<.02 else ('shop2',ROW[4]),('sh_flowers',ROW[6])]); q=back(t,a,a+.5,1.2); q>.02 and put3(v,'shop',T(ROW[5],.05,0)@S(1,q,1)); q>.02 and ev('drop',a+.1,'box'); scrim(v,'t',.5,.42); say(v,t,74,['محالّ *متقاربة*'],1800,170,b=A(75)-.35,size=80,big=1.4); return v
@shot(c(75),c(76),'cut')
def d25(t): v=tb(t,A(75),A(76),(-.25,1.18,.98),(.20,1.12,.86),(.02,.64,0),(.10,.64,0),38,dof=4); put_(v,'p_letter',.34,-.10,1.0,.2); fall(v,t,W(75,'وردّت')+.1,'p_reply',-.14,.06,1.30,-.06,snd='page'); scrim(v,'r',.55,.45); say(v,t,75,['*لا تمثّل*','أغلب أصحاب المحال'],1800,230,b=A(76)-.35,size=66,big=1.6); source(v,t,A(75),A(76)-.4,'QSR Magazine 2021'); return v
@shot(c(76),c(77),'cut')
def d26(t):
    a=W(76,'أُغلقت')-.1; off={2:a,5:a+.22,3:a+.42,6:a+.60,4:a+.85}; v=st(t,A(76),A(77),(-1.7,.82,3.4),(-.6,.82,3.8),(-.3,.74,0),(.0,.74,0),40); shops(v,[(('shop','shop2','shop4')[i%3]+('_off' if i in off and t>=off[i] else ''),x) for i,x in enumerate(ROW)]); [ev('key',q,0.) for q in off.values()]; return v
@shot(c(77),c(78),'push',.45)
def d27(t): m=G['c3']; k=eio(t,A(77)-.6,A(78)+.4); v=m.view(None,None,lerp(3.05,2.75,k),lerp(-8,4,k)); m.line(v,t,W(77,'سبعةٌ'),W(77,'أقل')+.4,'a',w=12); m.mark(v,t,W(77,'سبعةٌ')+.2,A(78)-.35,2015,27118,'27118','2015',dx=210,dy=150,size=66); m.mark(v,t,W(77,'تسعة'),A(78)-.35,2025,18773,'18773','2025',dx=-300,dy=120,size=66); return v
@shot(c(78),W(79,'وباعت')-.2,'whip',.4)
def d28(t): v=st(t,A(78),W(79,'وباعت'),(1.6,.95,3.7),(.5,.92,3.9),(.5,.80,0),(.2,.80,0),40); shops(v,[('shop',ROW[4])]); [(q:=back(t,a,a+.45,1.2))>.02 and (ev('drop',a+.1,'box'),put3(v,NEIGH[(2*i)%9],T(ROW[i],.05,0)@S(1,q,1))) for i,a in ((3,A(78)+.2),(5,A(78)+.6),(2,W(79,'زاد')),(6,W(79,'المنافسون')-.1),(7,W(79,'المنافسون')+.3))]; scrim(v,'t',.5,.42); say(v,t,79,['زاد *المنافسون*'],1800,170,b=W(79,'وباعت')-.4,size=84,big=1.4); return v
@shot(W(79,'وباعت')-.2,c(80),'cut')
def d29(t): a=W(79,'بسعرٍ'); v=tb(t,W(79,'وباعت'),A(80),(.30,.95,.85),(.05,.90,.75),(.12,.70,0),(.14,.70,0),36,dof=5); [put_(v,'sub',-.30+.32*i,-.20+.03*i,.9,.2) for i in range(3)]; put_(v,'sub',-.06,.10,1.2,-.25); fall(v,t,a,'p_price',.02,.24,1.9,.15,snd='page'); scrim(v,'r',.5,.42); say(v,t,79,['بسعرٍ *منخفضٍ*','جداً'],1800,230,b=A(80)-.35,size=80,big=1.4); return v
for q in (W(47,'الوقود'),W(47,'والمدارس')): fx(q,'sign',-2)
fx(A(48),'whooshup',-4); fx(W(52,'البحرين')+.02,'impact',-4); fx(W(58,'واحدةً')+.3,'creak',0); fx(W(72,'حين'),'creak',0); fx(W(76,'أُغلقت'),'powerdown',-2); fx(W(76,'أُغلقت')+.85,'shutter',0)
