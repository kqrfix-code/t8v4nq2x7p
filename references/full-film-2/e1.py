from acts import *
# ------------------------------------------------ opening: breakfast
chapter(A(12)-.05,1); chapter(A(29)-.05,2)
@shot(-PRE,c(2))
def a01(t):
    k=eio(t,-PRE-.8,A(2)+.6); v=cam('field',lerp3((-.9,.30,2.62),(-.4,.62,2.75),k),lerp3((-.2,.34,0),(.15,.42,-.4),k),38,**dict(DAY,dof=3.2)); village(v); scrim(v,'r',.45,.5); say(v,t,1,['أهلاً بك','في *سرديةٍ* جديدةٍ','من نوعها'],1800,250,b=A(2)-.45,size=92,big=1.5); return v
@shot(c(2),c(3),'push',.5)
def a02(t):
    v=tb(t,A(2),A(3),(-.35,1.02,.95),(.05,.86,.62),(.10,.70,0),(.10,.70,0),36,dof=5); put_(v,'plate',0,0,1.15); put_(v,'breakfast',0,0,1.15,.4,TT+.010,sh=0); put_(v,'egg',-.30,.12,1.,.0); [put_(v,'egg',-.40-.02*i,-.02-.12*i,1.,.9) for i in range(2)]; put_(v,'saltj',-.52,.10,1.,.3); scrim(v,'r',.6,.5)
    say(v,t,2,['فطورٌ من','ماكدونالدز'],1800,250,b=W(2,'وفيه')-.3,size=88); pop(v,t,W(2,'بيضة'),A(3)-.4,'بيضة',1800,320,190,HERO_T); return v
@shot(c(3),c(4),'cut')
def a03(t): # box after box
    a=W(3,'احتاجت')-.3; v=tb(t,A(3),A(4),(.55,1.20,1.05),(.02,1.62,1.55),(.05,.66,0),(.02,.64,-.02),40); q=0
    for i,(x,z) in enumerate(((0,.18),(-.66,.18),(.66,.18),(0,-.22),(-.66,-.22),(.66,-.22))):
        b=A(3)+.0+(0 if i==0 else a-A(3)+.28*i); fall(v,t,b,'carton',x,z,.92,0,TT,.4,'box') if i else put_(v,'carton',x,z,.92)
        for e in range(12):
            fall(v,t,b+.25+.05*e,'egg',x+((e%6)-2.5)*.092,z+((e//6)-.5)*.092,.80,.0,TT+.022,.28,'box') if t<b+1.2 else ab(v,'egg',x+((e%6)-2.5)*.092,TT+.022,z+((e//6)-.5)*.092,0,.80)
    scrim(v,'t',.55,.45); count(v,t,W(3,'نحو'),W(3,'بيضة')+.2,0,2,1800,200,220,'مليار بيضة',out=A(4)-.22,col=HERO_T); source(v,t,A(3),A(4)-.4,'Tasting Table'); return v
@shot(c(4),c(5),'cut')
def a04(t): v=tb(t,A(4),A(5),(.30,.84,.52),(.10,.82,.44),(.10,.69,0),(.11,.69,0),36,dof=8); put_(v,'egg',0,0,1.3,.3); scrim(v,'r',.6,.5); say(v,t,4,['شركةٌ','*واحدة*'],1800,360,b=A(5)-.22,size=100); return v
@shot(c(5),c(6),'whip',.4)
def a05(t):
    v=tb(t,A(5),A(6),(-.35,1.05,1.20),(.12,1.0,1.12),(-.05,.78,0),(.02,.78,0),40); L=(('oil','الزيت',.48,1.35),('saltj','والملح',.20,1.5),('coco','والكاكاو',-.08,1.5),('feed','وعلف',-.44,.92))
    put_(v,'egg',.345,.06,.8,.3)
    for n,w,x,s in L: fall(v,t,W(5,w),n,x,.02,s,.1,snd='box')
    [(p:=on(v,(x,TT,.27))) and pop(v,t,W(5,w)+.05,A(6)-.22,w.lstrip('و') if w!='وعلف' else 'علف الدجاج',p[0],p[1]+34,54,PAPER,'c','s') for n,w,x,s in L]; source(v,t,A(5),A(6)-.4,CARG); return v
@shot(c(6),c(7),'cut')
def a06(t):
    a=W(6,'بمئةٍ')-.5; v=tb(t,A(6),A(7),(.60,1.35,1.50),(.10,1.28,1.38),(.05,.72,0),(.05,.74,0),40)
    for i in range(16): x,z=.78-.22*(i%8),.14-.26*(i//8); pile(v,x,z,8+(i*5)%6,.85,t=t,a=A(6)+.15+.14*i,dt=.03)
    scrim(v,'t',.6,.48); count(v,t,a,Z(6)-.2,0,164,1800,200,230,'مليار دولار',out=A(7)-.22,col=HERO_T); source(v,t,A(6),A(7)-.4,'World Grain 2026'); return v
@shot(c(7),c(8),'push',.5)
def a07(t): v=room('shelf',t,A(7),A(8),(-.75,1.02,1.32),(.55,.98,1.25),(-.62,.96,0),(.40,.94,0),42,dof=3); rowpacks(v); scrim(v,'b',.75,.5); say(v,t,7,['نادراً ما ترى *اسمها*'],1800,860,b=A(8)-.22,size=92,big=1.3); return v
@shot(c(8),c(9),'dip',.5)
def a08(t): v=room('hall',t,A(8),A(9),(1.0,1.30,3.7),(.55,1.24,3.3),(.35,1.05,0),(.42,1.05,0),40); door(v,-.42); scrim(v,'r',.6,.5); say(v,t,8,['عائلةٌ','*واحدة*'],1800,400,b=A(9)-.22,size=100); return v
@shot(c(9),c(10),'cut')
def a09(t): a=W(9,'لا'); v=room('hall',t,A(9),A(10),(.55,1.24,3.3),(.36,1.18,2.8),(.42,1.05,0),(.36,1.05,0),40); door(v,-.42*(1-ein(t,a-.3,a+.32,2.4))); scrim(v,'r',.6,.5); say(v,t,9,['لا تحب','*الظهور*'],1800,400,b=A(10)-.22,size=96); return v
fx(W(9,'لا')+.32,'thud',2)
@shot(c(10),c(11),'cut')
def a10(t): v=tb(t,A(10),A(11),(-.45,1.45,1.30),(-.18,1.42,1.10),(.12,1.36,0),(.16,1.37,0),36,dof=5); put_(v,'elev_c',0,-.05,1.); q=W(10,'كارغيل'); scrim(v,'r',.62,.5); pop(v,t,q,A(11)-.22,'كارغيل',1800,430,190,HERO_T); return v
@shot(c(11),Z(11)+.25,'whip',.4)
def a11(t):
    m=G['ww']; b=W(11,'ولماذا'); k=eio(t,A(11)-.7,Z(11)+.6); v=m.view(None,None,lerp(3.3,2.95,k),lerp(-6,5,k),58,36); m.glow(v,'cargill',CC,eio(t,A(11)-.1,A(11)+1.0)*(1-.85*eio(t,b+.1,b+.9)),HERO,.80); scrim(v,'r',.45,.42); say(v,t,11,['*كيف* وصلت','إلى طعام العالم'],1800,230,b=b-.2,size=84,big=1.5); say(v,t,11,['لا *نسمع* عنها'],1800,430,b=Z(11)+.15,size=92,big=1.4) if t>=W(11,'لا')-.1 else None; return v
@shot(Z(11)+.25,c(12),'iris',.6,(.5,.55))
def a12(t): # the name: one grain
    a=Z(11)+.55; v=cam('bench',lerp3((-.30,1.02,1.62),(.06,.98,1.42),eio(t,a-.6,A(12)+.6)),(.02,.80,0),36,exposure=1.,dof=5); motes(v,t,n=50); q=drop(t,a,.9,.26,'thud')
    if q is not None: put3(v,'kernel',T(-.46,TT+.138+q,.06)@RY(.45)@RZ(-.05)@S(.60)); shadow(v,-.46,.06,.24,.6*(1-clamp(q*2)),TT); ringp(v,-.46,TT+.006,.06,t,a,.42,.8)
    q=drop(t,a+.62,.7,.24,'box'); q is not None and (v.add(D['t1'],T(.36,.70+q,-.05),tint=(.92,)*3),shadow(v,.36,-.02,.30,.5*(1-clamp(q*2)),TT)); return v
# ------------------------------------------------ 1. one warehouse
@shot(c(12),c(13),'dip',.5)
def b01(t): k=eio(t,A(12)-.6,A(13)+.6); v=cam('field',lerp3((-.55,.24,2.45),(-.35,.30,2.20),k),(-.05,.34,0),36,focus=.92,**dict(DAY,dof=9)); village(v); [put3(v,n,T(x,-.12,z)@RY(r)@S(.95)) for n,x,z,r in(('ear',-.42,1.62,.4),('ear2',-.12,1.48,2.),('ear',-.62,1.30,3.3))]; scrim(v,'r',.5,.5); say(v,t,12,['بحبّة','*قمح*'],1800,330,b=A(13)-.4,size=100); return v
CON=(-91.89472,43.21528)
@shot(c(13),c(14),'push',.5)
def b02(t):
    m=G['us']; a=W(13,'قريةٍ')-.2; k=eio5(t,a-.8,a+1.6); v=m.view(lerp(-96,-92.6,k),lerp(38.5,42.6,k),lerp(2.5,.92,k),lerp(-6,5,k),56,36); m.spot(v,t,a+.4,*CON); m.name(v,t,W(13,'اسمها')-.3,A(14)-.15,*CON,'كونوفر','ولاية آيوا',dx=250,dy=-170,size=76); scrim(v,'r',.35,.4); pop(v,t,W(13,'وثمانمئةٍ')-.2,a-.3,'1865',1800,260,230,HERO_T); source(v,t,A(13),A(14)-.4,'Cargill History'); return v
@shot(c(14),c(15),'cut')
def b03(t): # an engine comes in with one wagon
    k=eio(t,A(14)-.7,A(15)+.5); x=lerp(-2.6,-1.35,eio(t,A(14)-1.,A(15)+1.2)); v=cam('field',lerp3((-.35,.50,1.55),(-.05,.52,1.62),k),lerp3((-.55,.34,-.1),(-.35,.34,-.1),k),40,**dict(DAY,dof=3)); village(v,front=False,wagon=False); ab(v,'engine',x+.62,.0,0); ab(v,'wagonc',x-.06,0,0); steam(v,t,x+1.02,.60,0); wheat(v,[q for q in WH if q[1]<1. and q[0]>-2.4 and 0]); scrim(v,'r',.5,.5); count(v,t,A(14)+.1,W(14,'سنة'),0,20,1800,220,210,'سنة',out=W(14,'واسمه')-.25,col=HERO_T); say(v,t,14,['ويليام','*كارغيل*'],1800,250,b=A(15)-.22,size=88) if t>W(14,'واسمه')-.1 else None; source(v,t,A(14),A(15)-.4,'Cargill History'); return v
@shot(c(15),c(16),'cut')
def b04(t): k=eio(t,A(15)-.6,A(16)+.5); x=lerp(-.1,.62,eout(t,A(15)-1.2,W(15,'محطةٍ')+.3,3)); v=cam('field',lerp3((2.45,.42,1.15),(2.25,.36,.95),k),lerp3((1.2,.18,0),(1.25,.18,0),k),38,**dict(DAY,dof=4)); village(v,front=False,wagon=False); ab(v,'engine',x,0,0); steam(v,t,x+.40,.60,0); scrim(v,'r',.45,.45); say(v,t,15,['آخر *محطةٍ*','للقطار'],1800,240,b=A(16)-.22,size=88,big=1.6); return v
@shot(c(16),c(17),'cut')
def b05(t): k=eio(t,A(16)-.6,A(17)+.5); v=cam('field',lerp3((.55,.72,1.35),(-.05,.60,1.02),k),lerp3((-.25,.42,-.6),(-.40,.42,-.6),k),38,**dict(DAY,dof=4)); village(v,front=False); scrim(v,'r',.5,.46); say(v,t,16,['*المخزن*','له'],1800,300,b=A(17)-.22,size=100) if t>W(16,'المخزن')-.1 else None; return v
@shot(c(17),c(18),'cut')
def b06(t): v=tb(t,A(17),A(18),(.30,1.10,1.05),(.05,1.05,1.0),(.05,.80,0),(.10,.80,0),38); put_(v,'bag',-.22,0,1.,.2); scrim(v,'r',.6,.5); say(v,t,17,['*الفكرة*','سهلة'] if 'الفكرة' in TM.TXT[17] and 0 else ['والفكرة','*سهلة*'],1800,380,b=A(18)-.22,size=100); return v
def market(v,t,g,q,a=0.): # g = how much grain, q = how high the price, both 0..1
    if g>.02: put_(v,'heap',.0,.04,.45+1.55*g,.3)
    pile(v,-.72,.06,max(1,int(round(2+26*q))),.95)
@shot(c(18),c(19),'cut')
def b07(t):
    a=W(18,'تكثر'); b=W(18,'فيرخص'); v=tb(t,A(18),A(19),(-.45,1.30,1.55),(.05,1.25,1.50),(-.10,.78,0),(-.05,.78,0),40); market(v,t,.25+.75*eio(t,a-.3,b),1-.88*eio(t,b-.1,b+1.)); scrim(v,'t',.55,.45); pop(v,t,a,A(19)-.22,'حبوب كثيرة',1800,190,84); pop(v,t,b,A(19)-.22,'سعر رخيص',130,190,84,HERO_T,'l'); return v
@shot(c(19),c(20),'cut')
def b08(t):
    a=W(19,'تقلّ'); b=W(19,'فيرتفع'); v=tb(t,A(19),A(20),(.10,1.25,1.50),(-.35,1.28,1.52),(-.05,.78,0),(-.10,.80,0),40); market(v,t,1-.86*eio(t,a-.3,b),.12+.88*eio(t,b-.1,b+1.)); scrim(v,'t',.55,.45); pop(v,t,a,A(20)-.22,'حبوب قليلة',1800,190,84); pop(v,t,b,A(20)-.22,'سعر مرتفع',130,190,84,HERO_T,'l'); return v
@shot(c(20),c(21),'push',.45)
def b09(t): # days go by behind the closed door
    k=(t-A(20))*.42; v=cam('field',(.35,.95,2.15),(-.35,.42,-.5),38,**dict(DAY,dof=2.5)); d=.62+.38*math.cos(k*6.28*1.2); v.tint=(lerp(.42,1.,d),lerp(.50,1.,d),lerp(.72,1.,d)); v.bg=(tuple(np.array(DAY['bg'][0])*lerp(.18,1,d)),tuple(np.array(DAY['bg'][1])*lerp(.28,1,d))); v.fog=tuple(np.array(DAY['fog'])*lerp(.25,1,d)); village(v,front=False); scrim(v,'r',.5,.45); say(v,t,20,['يستطيع أن','*ينتظر*'],1800,260,b=A(21)-.22,size=88,big=1.7); return v
@shot(c(21),c(22),'cut')
def b10(t):
    a,b=W(21,'يشتري'),W(21,'ويبيع'); v=tb(t,A(21),A(22),(.30,1.45,1.95),(-.10,1.40,1.88),(0,.86,0),(0,.86,0),42); put_(v,'flat',0,-.12,.62)
    for i in range(5): u=eio(t,a+.18*i,a+.18*i+.75); w=eio(t,b+.18*i,b+.18*i+.75); x=lerp(1.0,.10,u) if w<=0 else lerp(-.10,-1.05,w); (u<.97 or w>.03) and ab(v,'bag',x,TT+.18*math.sin(math.pi*(u if w<=0 else w)),.26+.02*i,.3,.42); 
    [coinfly(v,t,b+.35+.16*i,(-.95,.75,.2),(.0,.80,.24),.5,.7) for i in range(7)]; pile(v,.0,.34,min(16,max(0,int((t-b-.7)/.10))) if t>b+.7 else 0,.7); scrim(v,'t',.5,.42); pop(v,t,a,A(22)-.22,'يشتري وقت الحصاد',1800,180,66); pop(v,t,b,A(22)-.22,'يبيع وقت الحاجة',120,180,66,HERO_T,'l'); return v
LINE=[CON,(-92.28,43.45),(-93.36,43.65),(-91.23,43.81),(-93.27,44.98),(-92.10,46.72)]
@shot(c(22),c(23),'whip',.4)
def b11(t): m=G['iowa']; k=eio(t,A(22)-.6,A(23)+.4); v=m.view(-92.6,44.6,lerp(1.55,1.85,k),lerp(-10,4,k),52,36); a=W(22,'امتدت'); [m.route(v,t,a+.55*i,a+.55*i+1.0,great(LINE[max(0,i-1) if i!=4 else 2],LINE[i])) for i in range(1,6)]; [m.spot(v,t,a+.55*i+.6 if i else A(22)-.1,*p) for i,p in enumerate(LINE)]; m.name(v,t,A(22)-.05,A(23)-.4,*CON,'كونوفر',dx=230,dy=130,size=52); scrim(v,'r',.4,.42); say(v,t,22,['وامتدت معها','*المخازن*'],1800,240,b=A(23)-.22,size=80,big=1.6) if t>W(22,'وامتدت')-.1 else None; source(v,t,A(22),A(23)-.4,'Cargill History'); return v
@shot(c(23),c(24),'cut')
def b12(t): # exactly 102
    a=A(23)+.1; v=tb(t,A(23),A(24),(.90,1.45,1.30),(.05,1.95,1.95),(.35,.68,.0),(.0,.66,-.02),40)
    for i in range(102): x,z=1.02-.120*(i%17),.30-.135*(i//17); q=eout(t,a+.028*i,a+.028*i+.35,3); q>.03 and ab(v,'elev' if i%3 else 'flat',x,TT,z,0 if i%3 else .0,(.125 if i%3 else .080)*q)
    scrim(v,'t',.6,.45); count(v,t,a,a+3.2,0,102,1800,190,220,'مبنى',out=A(24)-.22,col=HERO_T); source(v,t,A(23),A(24)-.4,'Cargill History 1885'); return v
@shot(c(24),c(25),'dip',.6)
def b13(t): b=W(24,'ولم'); v=tb(t,A(24),A(25),(-.20,1.15,.95),(.05,1.02,.80),(.10,.64,0),(.12,.64,0),38,dof=5); put_(v,'flat',-.40,-.30,.42,.25); fall(v,t,b,'p_will',-.10,.02,1.2,.10,snd='page'); scrim(v,'r',.65,.52); pop(v,t,W(24,'وتسعمئةٍ'),b-.2,'1909',1800,360,200,HERO_T); say(v,t,24,['ولم يترك','*وصية*'],1800,340,b=A(25)-.22,size=92) if t>b else None; source(v,t,A(24),A(25)-.4,'Minneapolis Fed'); return v
@shot(c(25),c(26),'cut')
def b14(t):
    b=W(25,'وكادت'); v=tb(t,A(25),A(26),(.35,1.35,1.60),(.02,1.25,1.50),(.05,.90,0),(.08,.92,0),40); q=seg(t,b,b+.8); put3(v,'elev_c',T(-.35,TT,-.12)@RZ(.045*math.sin(t*17)*q*(1-seg(t,b+1.2,b+1.8))+.05*eio(t,b,b+1.))@S(.62)); shadow(v,-.35,-.12,.22,.6,TT); [fall(v,t,W(25,'ديوناً')-.1+.16*i,'p_debt',.05+.13*(i%4),.10+.13*(i//4)-.08*(i%2),.62,.3*math.sin(i*2.3),TT+.004*i,.4,'page') for i in range(8)]; scrim(v,'r',.6,.48); say(v,t,25,['ديوناً','*كثيرة*'],1800,260,b=b-.2,size=92); say(v,t,25,['وكادت الشركة','*تنتهي*'],1800,300,b=A(26)-.22,size=80,big=1.7) if t>b-.1 else None; return v
@shot(c(26),c(27),'cut')
def b15(t):
    a=W(26,'أنقذها'); v=tb(t,A(26),A(27),(-.05,1.25,1.50),(.10,1.20,1.42),(.05,.92,0),(.08,.92,0),40); put3(v,'elev_c',T(-.35,TT,-.12)@RZ(.05*(1-back(t,a,a+.6,1.6)))@S(.62)); shadow(v,-.35,-.12,.22,.6,TT); [put_(v,'p_debt',lerp(.05+.13*(i%4),1.6,ein(t,a+.08*i,a+.08*i+.6)),.10+.13*(i//4)-.08*(i%2),.62,.3*math.sin(i*2.3),TT+.004*i) for i in range(8) if t<a+.08*i+.6]; scrim(v,'r',.6,.48); say(v,t,26,['جون','*ماكميلان*'],1800,340,b=A(27)-.22,size=92,big=1.6); return v
@shot(c(27),c(28),'cut')
def b16(t): # two ears, one bundle
    a,b=W(27,'كارغيل'),W(27,'وماكميلان'); v=tb(t,A(27),A(28),(-.25,1.05,1.25),(.10,1.02,1.15),(0,.90,0),(0,.90,0),38,dof=5); q=eio(t,b+.3,b+1.2)
    for n,x,s,a_ in(('ear',-.34,1,A(27)+.15),('ear2',.34,-1,A(27)+.45)): u=eout(t,a_-.25,a_+.35,4); u>.02 and put3(v,n,T(lerp(x*-1,-.035*s*-1*-1,q)*1.,TT-.0+.30*(1-u)*-1*0,0)@RZ(lerp(0,.16*s,q))@RY(0 if s>0 else math.pi)@S(.92*u))
    pop(v,t,a,A(28)-.22,'كارغيل',1520,330,100,HERO_T,'c'); pop(v,t,b,A(28)-.22,'ماكميلان',430,330,100,PAPER,'c'); return v
@shot(c(28),c(29),'push',.5)
def b17(t): # a great elevator stands up in 55 days
    a=W(28,'بنت'); b=W(28,'خمسةٍ'); k=eio(t,A(28)-.7,A(29)+.5); v=cam('field',lerp3((1.5,.55,2.9),(.7,.62,3.1),k),lerp3((.55,.62,-.4),(.72,.70,-.4),k),42,**DAY); q=eio(t,a,Z(28)-.2); [ab(v,n,x,0,z,r,s) for n,x,z,r,s in(('track',-.5,.0,0,1),('tree1m',-1.95,-1.5,0,1),('tree2m',2.7,-1.6,0,1.1),('elev',1.75,-.8,0,.85),('elev',-1.65,-.8,0,.75))]; q>.01 and put3(v,'silo',T(-.1,-1.95*(1-q),-.85)@S(1.45)); q<.98 and [dust(v,t,a+.35*i,-.7+.5*(i%4),.02,-.5,.6,14,i,1.) for i in range(9)]; wheat(v,WH); scrim(v,'r',.55,.46); pop(v,t,W(28,'وتسعمئةٍ'),b-.6,'1930',1800,240,190,HERO_T); count(v,t,b-.4,Z(28),0,55,1800,240,230,'يوماً',out=A(29)-.22,col=HERO_T); source(v,t,A(28),A(29)-.4,'Cargill History'); return v
# ------------------------------------------------ 2. the news first
@shot(c(29),c(30),'dip',.5)
def c01(t): v=out('field',t,A(29),A(30),(-1.2,.9,2.9),(-.8,.8,2.6),(.55,.62,-.5),(.62,.62,-.5),40); [ab(v,n,x,0,z,r,s) for n,x,z,r,s in(('track',-.5,.0,0,1),('tree2m',2.7,-1.6,0,1.1),('silo',-.1,-.85,0,1.45),('pole',-1.4,.4,0,1),('pole',.6,.4,0,1))]; wheat(v,WH); scrim(v,'r',.55,.48); say(v,t,29,['وحده','*لا يكفي*'],1800,260,b=A(30)-.22,size=96,big=1.6); return v
@shot(c(30),c(31),'cut')
def c02(t):
    v=tb(t,A(30),A(31),(.40,1.15,1.35),(.0,1.12,1.28),(.0,.80,0),(.02,.80,0),40)
    for i in range(9): h=.45+.40*math.sin(1.7*i+(t-A(30))*2.6)*math.sin(.6*i+1.); price(v,t,.72-.18*i,.02,h,22,.80)
    scrim(v,'t',.55,.45); say(v,t,30,['يتغير *كل يوم*'],1800,180,b=A(31)-.22,size=88,big=1.35); return v
@shot(c(31),c(32),'cut')
def c03(t): # dry here, dear there
    a,b=W(31,'يتأخر'),W(31,'فيرتفع'); m=G['ww']; k=eio(t,A(31)-.6,A(32)+.4); v=m.view(lerp(-16,-8,k),lerp(12,15,k),lerp(2.45,2.25,k),lerp(-5,4,k),56,36); q=(-58,-34.5); p=(31.2,30.0); m.glow(v,'arg',['ARG'],eio(t,a-.3,a+.4),'#C9763F',.8); m.glow(v,'egyx',['EGY'],eio(t,b-.2,b+.5),HERO,.8); m.route(v,t,a+.5,b+.2,great(q,p),lift=.16,w=5); m.name(v,t,a,A(32)-.4,*q,'مطر متأخر',dx=-250,dy=-120,size=56); m.name(v,t,b,A(32)-.4,*p,'سعر أعلى',dx=250,dy=120,size=60); put(v,'توضيحي',1856,1040,22,PAPER,'r','s',.5); return v
@shot(c(32),c(33),'cut')
def c04(t): v=tb(t,A(32),A(33),(-.35,.95,.85),(-.05,.88,.70),(.02,.66,0),(.06,.66,0),36,dof=6); put_(v,'tkey',-.10,0,1.2,.2); scrim(v,'r',.65,.52); say(v,t,32,['يعرف *الخبر*','أولاً'],1800,340,b=A(33)-.22,size=90,big=1.6); return v
@shot(c(33),c(34),'cut')
def c05(t): v=tb(t,A(33),A(34),(.40,1.05,1.05),(.12,.98,.92),(.05,.68,0),(.10,.68,0),38,dof=5); put_(v,'tkey',-.14,.02,1.2,.12); put_(v,'reel',-.44,-.10,1.4); scrim(v,'r',.65,.52); pop(v,t,W(33,'وتسعمئةٍ'),A(34)-.22,'1923',1800,380,220,HERO_T); source(v,t,A(33),A(34)-.4,'Cargill History'); return v
WR=[(x,.89-.05*math.sin(math.pi*((x+3.2)/1.3%1.)),.38) for x in np.linspace(-3.2,3.3,90)]
@shot(c(34),c(35),'push',.45)
def c06(t):
    k=eio(t,A(34)-.6,A(35)+.5); v=cam('field',lerp3((-1.6,.62,1.9),(-.6,.70,2.0),k),lerp3((-.6,.62,.1),(.3,.64,.1),k),40,**dict(DAY,dof=3.)); [ab(v,'pole',-3.2+1.3*i,0,.38) for i in range(6)]; ab(v,'silo',-.1,0,-1.6,0,1.2); ab(v,'track',-.5,0,-.1); wheat(v,WH[:28]); a=W(34,'خاصٌّ'); line(v,[q for q in(on(v,p) for p in WR) if q],2.2,INK,.75,0); trail(v,t,a,a+1.5,WR,HERO,4.,True); scrim(v,'r',.5,.45); say(v,t,34,['سلكٌ *خاصٌّ*','بها'],1800,250,b=A(35)-.22,size=92,big=1.6); return v
@shot(c(35),W(35,'فتصل')-.1,'cut')
def c07(t): a=W(35,'تُكتب'); v=tb(t,A(35),W(35,'فتصل'),(-.25,.86,.62),(-.10,.84,.56),(-.02,.66,0),(.0,.66,0),36,dof=7); put_(v,'tkey',-.05,0,1.3,.25); put_(v,'p_msg',.36,.12,.75,-.15); [t>=a+.18*i and 0<=t-(a+.18*i)<.04 and ev('key',a+.18*i,0.) for i in range(9)]; [ringp(v,-.15,TT+.10,.05,t,a+.36*i,.055,.4) for i in range(4)]; scrim(v,'r',.5,.45); say(v,t,35,['الرسالة *هنا*'],1800,230,b=W(35,'فتصل')-.15,size=84,big=1.5); return v
NYC,MSP,CHI=(-74.0,40.7),(-93.27,44.98),(-87.65,41.85)
@shot(W(35,'فتصل')-.1,c(36),'whip',.35)
def c08(t): m=G['us']; a=W(35,'فتصل'); k=eio(t,a-.6,A(36)+.4); v=m.view(-85.5,42.0,lerp(1.60,1.42,k),lerp(8,-3,k),52,36); m.spot(v,t,a-.3,*MSP); m.route(v,t,a,a+.5,great(MSP,CHI)); m.route(v,t,a+.45,a+1.1,great(CHI,NYC)); m.spot(v,t,a+.45,*CHI); m.spot(v,t,a+1.1,*NYC); m.name(v,t,a-.1,A(36)-.22,*MSP,'منيابوليس',dx=-230,dy=-130,size=54); m.name(v,t,a+1.1,A(36)-.22,*NYC,'نيويورك',dx=230,dy=-120,size=54); scrim(v,'b',.55,.4); say(v,t,35,['بعد *لحظات*'],1800,890,b=A(36)-.22,size=90,big=1.5) if t>W(35,'بعد')-.1 else None; return v
@shot(c(36),c(37),'cut')
def c09(t): v=tb(t,A(36),A(37),(-.60,1.25,1.60),(-.10,1.18,1.42),(.05,1.0,0),(.12,1.0,0),40); put_(v,'computer',-.20,-.10,.82); u=(t-A(36)); [glow(v,(.03+.021*((i*7)%10),TT+.455+.0215*((i*3)%6),.03),.016,rgb(HERO,1.6),.8 if math.sin(u*(5+i%4)+i*2.1)>.35 else 0) for i in range(16)]; scrim(v,'r',.62,.45); say(v,t,36,['تستعمل','*الحاسوب*'],1800,320,b=A(37)-.22,size=92,big=1.5); source(v,t,A(36),A(37)-.4,'Cargill History 1957'); return v
@shot(c(37),c(38),'cut')
def c10(t):
    b=W(37,'والناس'); v=tb(t,A(37),A(38),(.25,1.42,1.95),(-.05,1.38,1.85),(0,.90,0),(.0,.90,0),42); q=eio(t,b-.2,b+.5); put_(v,'computer',.02,-.16,.62); v.tint=(1-.0*q,)*3; field(v,t,A(37)+.1,A(37)+1.5,100,1800,300,out=None) if 0 else None; scrim(v,'t',.55,.5); say(v,t,37,['تعرف *الكثير*'],1800,190,b=b-.15,size=88,big=1.4); focus(v,t,b-.1,A(38)+.3,.40,12); say(v,t,37,['إلا *القليل*'],1800,480,b=A(38)-.22,size=100,big=1.5) if t>W(37,'إلا')-.1 else None; return v
def farm(v): [put_(v,'plotg',x,z,.98,0,TT+.066) for x in(-.42,0.,.42) for z in(.16,-.24)]; [put3(v,f'wheat{i%4}',T(x,TT+.062,z)@S(.90)) for i,(x,z) in enumerate([(x,z) for x in(-.42,0.,.42) for z in(.16,-.24)])]
@shot(c(38),c(39),'cut')
def c11(t): v=tb(t,A(38),A(39),(-.60,1.20,1.35),(-.20,1.20,1.30),(.0,.74,0),(.08,.74,0),40); farm(v); scrim(v,'r',.65,.5); pop(v,t,W(38,'وتسعمئةٍ'),W(38,'سألت')-.1,'1977',1800,350,220,HERO_T); say(v,t,38,['سألت','*المزارعين*'] if 0 else ['سألت الشركة','*المزارعين*'],1800,320,b=A(39)-.22,size=80,big=1.7) if t>W(38,'سألت')-.1 else None; source(v,t,A(38),A(39)-.4,'Encyclopedia'); return v
@shot(c(39),c(41),'cut')
def c12(t): # one hundred lights
    a=W(39,'سمع'); b=W(40,'عرفوا')-.2; v=tb(t,A(39),A(41),(-.20,1.20,1.30),(.10,1.16,1.24),(.08,.74,0),(.14,.74,0),40); farm(v); focus(v,t,A(39)-9,A(41)+9,.46,12); first=t<b-.27
    if first: field(v,t,a,W(39,'وتسعون')+.4,94,560,240,p=52,r=15,out=b-.55); say(v,t,39,['من كل *مئة*'],1800,440,b=a-.45,size=110,big=1.5); count(v,t,a,W(39,'وتسعون')+.4,0,94,1800,440,260,'سمعوا بالاسم',out=b-.55,col=HERO_T)
    else: field(v,t,b,Z(40),49,560,240,p=52,r=15,out=A(41)-.22); count(v,t,b,Z(40),0,49,1800,440,260,'عرفوا العمل',out=A(41)-.22,col=HERO_T)
    source(v,t,A(39),A(41)-.4,'Encyclopedia 1977'); return v
@shot(c(41),c(42),'whip',.4)
def c13(t): v=tb(t,A(41),A(42),(-.15,1.20,.95),(.08,1.05,.78),(.10,.64,0),(.12,.64,0),38,dof=5); fall(v,t,A(41)+.35,'p_news',-.10,.02,1.2,.12,snd='page'); [put_(v,'p_news',-.42-.02*i,-.05,1.05,.3+.2*i,TT+.005*i) for i in range(2)]; scrim(v,'r',.65,.52); say(v,t,41,['خرج إلى','*العلن*'],1800,340,b=A(42)-.22,size=92,big=1.6); return v
CR=[(.74-.21*i,.06+.05*math.sin(i*2.)) for i in range(8)]
def corns(v,t,m0=None,k0=1.):
    for i,(x,z) in enumerate(CR): u=0. if m0 is None or i>5 else eio(t,m0+.16*i,m0+.16*i+.7); put3(v,'corn',T(lerp(x,-.42+.10*(i%3),u),TT+.055+.12*math.sin(math.pi*u),lerp(z,-.16+.14*(i//3),u))@RY(.2*math.sin(i*3))@RX(-math.pi/2+.12)@S(1.0)); shadow(v,lerp(x,-.42+.10*(i%3),u),lerp(z,-.16+.14*(i//3),u)-.13,.05,.5,TT)
@shot(c(42),c(43),'cut')
def c14(t): m0=W(42,'واشترت'); v=tb(t,A(42),A(43),(.35,1.40,1.55),(-.10,1.36,1.50),(-.02,.74,0),(-.06,.74,0),42); corns(v,t,m0+.2); put_(v,'elev_c',-.80,-.18,.50,.3); scrim(v,'t',.6,.48); pop(v,t,W(42,'وتسعمئةٍ'),m0-.2,'1937',1800,190,180,HERO_T); say(v,t,42,['منها *كمياتٍ* كبيرة'],1800,190,b=A(43)-.22,size=76,big=1.4) if t>m0 else None; source(v,t,A(42),A(43)-.4,'Encyclopedia'); return v
@shot(c(43),c(44),'cut')
def c15(t): m=G['us']; k=eio5(t,A(43)-.22,A(43)+1.8); b=W(43,'تتحكم'); v=m.view(lerp(-92,-88.6,k),lerp(40,41.5,k),lerp(1.9,1.0,k),lerp(-8,3,k),52,36); m.spot(v,t,W(43,'بورصة')-.2,*CHI); m.name(v,t,W(43,'بورصة'),A(44)-.4,*CHI,'بورصة شيكاغو',dx=-240,dy=-160,size=60); scrim(v,'r',.5,.42); say(v,t,43,['*تتحكم*','في الذرة كلها'],1800,560,b=A(44)-.22,size=74,big=1.7) if t>b-.1 else None; return v
@shot(c(44),c(45),'cut')
def c16(t): b=W(44,'فرفضت'); v=tb(t,A(44),A(45),(-.25,1.15,.95),(.08,1.08,.86),(.08,.64,0),(.12,.64,0),38,dof=5); q=ein(t,b,b+.55,2); a=W(44,'تبيع'); [put3(v,'corn',T(-.62+.12*(i%3),TT+.055+.06*(i//3),-.22+.05*(i//3))@RY(.15*i)@RX(-math.pi/2+.12)) for i in range(5)]; shadow(v,-.50,-.32,.25,.5,TT); (fall(v,t,a,'p_order',-.12,.02,1.15,.08,snd='page') if t<b else put_(v,'p_order',-.12+1.5*q,.02,1.15,.08+.6*q)); scrim(v,'r',.65,.52); say(v,t,44,['*تبيع* جزءاً'],1800,340,b=b-.2,size=84,big=1.6); say(v,t,44,['*فرفضت*'],1800,430,b=A(45)-.22,size=110,big=1.4) if t>b-.1 else None; return v
@shot(c(45),c(46),'cut')
def c17(t): a=W(45,'فأوقفتها'); off=eio(t,a+.1,a+.5); v=tb(t,A(45),A(46),(-.40,1.42,1.28),(-.22,1.40,1.12),(.10,1.34,0),(.13,1.34,0),36,dof=5); put_(v,'elev_c',0,-.05,1.,tint=(1-.72*off,)*3); a+.1<=t<a+.14 and ev('key',a+.1,0.); scrim(v,'r',.62,.5); say(v,t,45,['فأوقفتها','*البورصة*'],1800,400,b=A(46)-.22,size=90,big=1.6); return v
@shot(c(46),c(47),'cut')
def c18(t): v=tb(t,A(46),A(47),(-.22,1.40,1.12),(-.05,1.38,1.05),(.13,1.34,0),(.13,1.34,0),36,dof=5); put_(v,'elev_c',0,-.05,1.,tint=(lerp(.28,1.,eio(t,Z(46)-.6,Z(46))),)*3); focus(v,t,A(46)-9,A(47)+9,.48,12); a=W(46,'عام'); years(v,t,A(46)+.1,A(47)-.22,['1938','1945','1954','1962'],0,3,y=640,move=(a-.4,Z(46)-.2)); source(v,t,A(46),A(47)-.4,'Encyclopedia'); return v
fx(W(44,'فرفضت'),'slide',2); fx(W(45,'فأوقفتها')+.1,'powerdown',-2); fx(Z(11)+.55,'impact',-3); fx(W(28,'بنت'),'cart',-4); fx(W(15,'محطةٍ'),'hiss' if 0 else 'slide',0)
