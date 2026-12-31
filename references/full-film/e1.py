from acts import *
# ------------------------------------------------ opening
RIVAL_T='#D9775C'
c=lambda i,d=.15:A(i)-d
LP=(-87.6262,41.8848)
@shot(-PRE,c(2))
def a01(t):
    v=st(t,-PRE,A(2),(-.85,.62,3.9),(-.25,.82,3.1),(.35,.74,0),(.30,.80,0),38); shops(v,[('sh_bakery',ROW[2]),('sh_cafe',ROW[3]),('shop',ROW[4]),('sh_pizza',ROW[5]),('sh_books',ROW[6])]); scrim(v,'r',.90,.62)
    say(v,t,1,['أهلاً بك','في *سرديةٍ* جديدةٍ','من نوعها'],1800,300,b=A(2)-.45,size=92,big=1.5); return v
@shot(c(2),c(3),'push',.5)
def a02(t):
    k=eio(t,A(2)-.7,A(3)+.6); v=G['lp'].view(*LP,lerp(2.35,1.75,k),lerp(-34,-16,k),44,36); scrim(v,'r',.5,.5); say(v,t,2,['وسط مدينة','*شيكاغو*'],1800,230,b=A(3)-.4,size=84); pop(v,t,W(2,'ألفين'),A(3)-.4,'2024',1800,560,110,HERO_T); source(v,t,A(2),A(3)-.4,CITY); return v
def pins5(v,t):
    for (lo,la),a in zip(G['P'],(W(3,'محلٌّ'),W(4,'محلٌّ'),W(5,'وثالث'),W(5,'ورابع'),W(5,'وخامس'))): G['lp'].pin(v,t,a,lo,la,1.15)
@shot(c(3),c(4),'cut')
def a03(t): k=eio(t,A(3)-.7,A(4)+.4); P=G['P']; v=G['lp'].view(*P[0],lerp(.80,.62,k),lerp(-20,-8,k),34,40); pins5(v,t); G['lp'].name(v,t,W(3,'اسمه'),A(4)-.4,*P[0],'صب واي',dx=330,dy=-150,size=84); source(v,t,A(3),A(4)-.4,LOC); return v
@shot(c(4),c(5),'whip',.4)
def a04(t): k=eio(t,A(4)-.7,A(5)+.4); P=G['P']; v=G['lp'].view(*P[1],lerp(.78,.62,k),lerp(20,34,k),36,40); pins5(v,t); G['lp'].name(v,t,W(4,'اسمه'),A(5)-.4,*P[1],'صب واي',dx=330,dy=-170,size=84); source(v,t,A(4),A(5)-.4,LOC); return v
@shot(c(5),c(6),'cut')
def a05(t): k=eio5(t,A(5)-.3,A(6)-.1); v=G['lp'].view(*LP,lerp(1.05,1.35,k),lerp(30,14,k),46,38); pins5(v,t); say(v,t,5,['وثالث','ورابع','*وخامس*'],1800,220,b=A(6)-.35,size=80,big=1.3); source(v,t,A(5),A(6)-.4,LOC); return v
@shot(c(6),c(7),'cut')
def a06(t):
    k=eio(t,A(6)-.8,A(7)+.5); P=G['P']; v=G['lp'].view(*P[0],lerp(1.55,2.05,k),lerp(14,-12,k),52,36); pins5(v,t); a=W(6,'تسعة'); [G['lp'].pin(v,t,a+.09*i,lo,la,1.05) for i,(lo,la) in enumerate(P[5:])]; G['lp'].ring(v,t,W(6,'تمشي'),W(6,'أبعدها')+.3,*P[0],1.0,up=.012,w=7); scrim(v,'r',.5,.45); count(v,t,a,a+1.4,5,19,1800,250,250,'محلاً',out=A(7)-.45); pop(v,t,W(6,'ربع'),A(7)-.45,'ربع ساعة مشياً',1800,470,70,HERO_T,wt='s'); source(v,t,A(6),A(7)-.4,LOC); return v
@shot(c(7),c(8),'whip',.4)
def a07(t):
    v=st(t,A(7),A(8),(-3.6,.95,3.3),(1.5,.85,3.0),(-2.4,.72,0),(1.9,.72,0),40); shops(v,[(('shop','shop2','shop4')[i%3],x) for i,x in enumerate(ROW)]); scrim(v,'r',.85,.6); say(v,t,7,['*من يفتح*','كل هذه المحال'],1800,240,b=W(7,'ولماذا')-.35,size=90,big=1.5); pop(v,t,W(7,'ولماذا'),A(8)-.4,'لماذا',1800,300,210,HERO_T); return v
@shot(c(8),c(9),'slab',.7)
def a08(t):
    v=tb(t,A(8),A(9),(-.10,1.02,1.45),(.12,1.0,1.32),(.24,.80,0),(.28,.80,0),36); fall(v,t,A(8)+.5,'sub',.02,.17,1.15,-.35); W8=W(8,'ماكدونالدز'); fall(v,t,A(8)+1.,'burger',-.25,-.10,1.0,.2); scrim(v,'r',.75,.62); pop(v,t,W(8,'ألفين'),A(9)-.45,'2010',1800,200,130,HERO_T); compare(v,t,[('صب واي',33749,'33749',W(8,'أكبر'),HERO),('ماكدونالدز',32737,'32737',W8,RIVAL)],1800,430,880,70,190,out=A(9)-.45); source(v,t,W(8,'أكبر'),A(9)-.4,'CNN Money 2010'); return v
@shot(c(9),c(10),'cut')
def a09(t):
    v=st(t,A(9),A(10),(1.9,.80,3.3),(.9,.80,3.6),(.4,.72,0),(-.1,.72,0),40); a=W(9,'تنطفئ')-.5; L=[]
    for j,i in enumerate((6,2,4,7,3)): L.append((i,a+.24*j))
    off=dict(L); shops(v,[(('shop','shop2','shop4')[i%3]+('_off' if i in off and t>=off[i] else ''),x) for i,x in enumerate(ROW)]); [ev('key',q,0.) for q in off.values()]; return v
@shot(c(10),c(11),'push',.45)
def a10(t):
    k=eio(t,A(10)-.6,A(11)+.4); v=G['c1'].view(None,None,lerp(3.05,2.8,k),lerp(10,-5,k)); G['c1'].cols(v,t,A(10)+.1,'a',.17); scrim(v,'l',.0,.4); pop(v,t,W(10,'ثمانية')-.1,A(11)-.4,'−8345',1740,735,150,HERO_T,halo=.9); return v
@shot(c(11),c(12),'whip',.4)
def a11(t): v=G['c2'].view(2004,24000,lerp(2.5,2.2,eio(t,A(11)-.6,A(12)+.4)),lerp(10,2,eio(t,A(11)-.6,A(12)+.4))); G['c2'].line(v,t,A(11)-.05,Z(11)-.1,'a',col=RIVAL_T,w=12); return v
@shot(c(12),c(13,.2),'cut')
def a12(t): v=tb(t,A(12),A(13),(.35,.92,.78),(.05,.86,.66),(.12,.72,0),(.16,.71,0),36,dof=5); put_(v,'burger',0,0,1.15,.4*math.sin(t*.3)); scrim(v,'r',.6,.5); say(v,t,12,['ليس في','*الطعام*'],1800,400,b=A(13)-.4,size=96); return v
@shot(c(13,.2),Z(13)+.35,'cut')
def a13(t): # the restaurant, then what is under it
    k=eio5(t,W(13,'تحت')-.9,W(13,'المطعم')+.5); v=cam('bench',lerp3((.35,1.62,1.75),(.10,.86,1.30),k),lerp3((.18,1.18,0),(.10,.88,0),k),38,exposure=.95,dof=3); put3(v,'land',T(0,TT+.385,0)@S(1.)) ; put3(v,'diner',T(0,TT+.385+.02,0)); shadow(v,0,0,.8,.6,TT); scrim(v,'r',.45,.42); say(v,t,13,['*تحت*','المطعم'],1800,330,b=Z(13)+.2,size=110,big=1.7); return v
@shot(Z(13)+.35,c(14),'iris',.6,(.42,.62))
def a14(t): # the name
    a=Z(13)+.55; v=cam('bench',lerp3((-.18,1.02,1.75),(.10,.98,1.50),eio(t,a-.6,A(14)+.6)),(0,.80,0),36,exposure=1.,dof=5); motes(v,t,n=50); q=drop(t,a,.8,.24,'box')
    if q is not None: v.add(D['t1'],T(-.08,.70+q,-.05),tint=(.92,)*3); shadow(v,0,-.02,.35,.5*(1-clamp(q*2)),TT)
    q=drop(t,a+.75,.9,.24,'thud'); q is not None and (v.add(D['mappin'],T(.56,TT+q,.0)@S(3.6),M('steel','hero_f','brass_b')),shadow(v,.60,0,.08,.7*(1-clamp(q*2)),TT)); ringp(v,.56,TT+.006,0,t,a+.99,.30,.8); return v
# ------------------------------------------------ 1. the milk machines
@shot(c(14),c(15),'dip',.5)
def b01(t):
    k=eio(t,A(14)-.6,A(15)+.6); v=G['us'].view(None,None,lerp(2.5,2.15,k),lerp(-6,5,k),56,36); G['us'].border(v,t,W(14,'أمريكا')-.2,W(14,'أمريكا')+1.6,'USA',w=6); scrim(v,'r',.5,.45); pop(v,t,W(14,'ألفٍ'),A(15)-.4,'1954',1800,250,240,HERO_T); source(v,t,A(14),A(15)-.4,NEB); return v
@shot(c(15),c(16),'cut')
def b02(t):
    v=tb(t,A(15),A(16),(.45,1.02,1.05),(.20,.98,.92),(.20,.80,0),(.18,.80,0),38,dof=4); fall(v,t,W(15,'يبيع'),'mixer',-.04,0,1.,.15,h=.6); scrim(v,'r',.55,.48); say(v,t,15,['راي *كروك*','يبيع آلاتٍ'],1800,250,b=A(16)-.4,size=84,big=1.5); callout(v,t,W(15,'تخلط'),A(16)-.4,(-.10,.80,.07),'خلاط الحليب',dx=-250,dy=-230); return v
@shot(c(16),c(17),'cut')
def b03(t): v=tb(t,A(16),A(17),(-.35,.95,1.15),(-.15,.95,1.05),(.12,.80,0),(.18,.80,0),38,dof=4); put_(v,'mixer',-.12,0,1.,-.1); scrim(v,'r',.55,.48); say(v,t,16,['آلةٌ','*واحدة*'],1800,360,b=A(17)-.4,size=100); return v
@shot(c(17),c(18),'whip',.4)
def b04(t):
    a=W(17,'ثماني')-.15; v=tb(t,A(17),A(18),(.55,1.25,1.75),(.10,1.35,1.95),(.10,.76,0),(.12,.78,0),38); put_(v,'mixer',-.75,.20,.80,.1)
    for i in range(1,8): fall(v,t,a-1.0+.2*i,'mixer',-.75+.40*(i%4),.20-.36*(i//4),.80,.12*math.sin(i*2.))
    count(v,t,a-1.,a+.5,1,8,1800,220,250,'آلات',out=A(18)-.4,col=HERO_T); return v
@shot(c(18),c(19),'push',.45)
def b05(t):
    m=G['us']; k=eio5(t,A(18)-.2,Z(18)+.2); v=m.view(lerp(-90,-110,k),lerp(39.5,36.5,k),1.45,lerp(6,-6,k),50,36); m.pin(v,t,A(18)-.05,-87.65,41.85); m.route(v,t,W(18,'وسافر'),Z(18)+.15,great((-87.65,41.85),(-117.2898,34.1083)),lift=.12,w=8); m.pin(v,t,Z(18)+.2,-117.2898,34.1083,1.,'mc_f'); m.name(v,t,W(18,'وسافر')+.25,A(19)-.35,-117.2898,34.1083,'سان برناردينو','كاليفورنيا',dx=260,dy=-190); source(v,t,A(18),A(19)-.4,NEB); return v
@shot(c(19),c(20),'cut')
def b06(t):
    v=tb(t,A(19),A(20),(.75,1.12,1.45),(.15,1.02,1.25),(.10,.86,0),(.16,.84,0),38); put_(v,'diner',-.08,-.10,.85,0,TT+.02)
    for i in range(5): grow(v,t,W(19,'وطعاماً')+.28*i,'burger',-.55+.24*i,.40,.34,.3*i,d=.35)
    scrim(v,'r',.5,.42); say(v,t,19,['*بسـرعةٍ*','كبيرة'],1800,260,b=A(20)-.4,size=92,big=1.6); return v
@shot(c(20),W(20,'وكل')-.2,'cut')
def b07(t): # four places, one step each
    v=tb(t,A(20),W(20,'وكل'),(-.30,1.10,1.45),(.08,1.08,1.38),(-.02,.70,0),(.04,.70,0),40); a=W(20,'كان'); L=('bun_a','patty_a','salad_a','bun_b')
    for i in range(4):
        x=-.60+.40*i; b=a+.42*i; put_(v,'tray_s',x,.05,1.)
        for j in range(i+1): (put_(v,L[j],x,.05,.95,0,TT+.012,sh=0) if j<i else fall(v,t,b+.35,L[j],x,.05,.95,0,TT+.012,.30,'bagdrop'))
        p=on(v,(x,TT,.30)); p and pop(v,t,b+.3,W(20,'وكل')-.45,str(i+1),p[0],p[1]+16,76,HERO_T,'c')
    return v
@shot(W(20,'وكل')-.2,c(21),'whip',.35)
def b08(t):
    a=W(20,'وكل')-.2; v=tb(t,a,A(21),(-.55,.88,.75),(.30,.86,.75),(-.25,.72,0),(.10,.72,0),38,dof=5); u=(t-a)*.10
    for i in range(-3,8): put_(v,'tray_s',-1.2+.33*i+u-.6,0,1.); put_(v,'burger',-1.2+.33*i+u-.6,0,.95,0,TT+.012)
    scrim(v,'t',.45,.5); say(v,t,20,['يشبه','الذي *قبله*'],1800,190,b=A(21)-.35,size=80,big=1.4); return v
@shot(c(21),c(22),'cut')
def b09(t): v=tb(t,A(21),A(22),(.95,1.20,1.10),(.60,1.16,.98),(.12,1.02,0),(.16,1.04,0),38,dof=4); put_(v,'diner',-.05,-.08,1.,0,TT+.02); callout(v,t,W(21,'ماكدونالد'),A(22)-.35,(-.11,TT+.58,-.03),'الأخوان ماكدونالد',dx=280,dy=-150); return v
SP=[(-.72,-.22),(-.24,-.22),(.24,-.22),(.72,-.22),(-.50,.24),(0,.24),(.50,.24)]
def seven(v,t,a,dt=.18,n=7,s=.27):
    for i,(x,z) in enumerate(SP[:n]): grow(v,t,a+dt*i,'diner',x,z,s,0,TT+.007)
@shot(c(22),c(23),'cut')
def b10(t): v=tb(t,A(22),A(23),(.05,1.30,1.45),(.30,1.45,1.65),(0,.70,0),(.10,.70,0),38); z=eio(t,W(22,'فتح')-.45,W(22,'فتح')-.02); z<.98 and fall(v,t,W(22,'اتفق'),'p_contract',0,.0,1.-z,.12,snd='page'); seven(v,t,W(22,'فتح')-.1); say(v,t,22,['بالاسم *نفسه*'],1800,170,b=A(23)-.3,size=84,big=1.35); return v
@shot(c(23),c(25),'cut')
def b11(t): # money comes in, a restaurant stands
    a=W(24,'مال'); f=W(24,'فيفتح'); v=tb(t,A(23),A(25),(-.40,1.05,1.40),(.20,1.08,1.50),(.05,.74,0),(.12,.76,0),38); n=12
    for i in range(3): pile(v,.62+.13*i,.20-.02*i,n if t<f else max(0,n-int((t-f)*14)),t=t,a=A(23)-.1+.12*i,dt=.05)
    [coinfly(v,t,f+.10*i,(.70,.76,.18),(-.20,.80,-.05),.45,.7) for i in range(9)]; grow(v,t,f+.45,'diner',-.22,-.04,.62,0,TT+.014,.6); scrim(v,'t',.35,.4); say(v,t,24,['شخصٌ','ومعه *مال*'],1800,200,b=f-.1,size=90,big=1.5); say(v,t,24,['ويديره','*بنفسه*'],1800,200,b=A(25)-.35,size=84,big=1.5) if t>=W(24,'ويديره')-.1 else None; return v
@shot(c(25),c(27),'cut')
def b12(t): # name and method go one way, a small part of the sales comes back
    v=tb(t,A(25),A(27),(.25,1.18,1.42),(.02,1.12,1.32),(.02,.74,0),(.06,.72,0),40); put_(v,'diner',-.42,-.10,.55,.0,TT+.012); fall(v,t,W(25,'الاسم'),'p_name',.42,-.10,.95,-.12,snd='page'); fall(v,t,W(25,'وطريقة'),'p_contract',.68,-.08,.95,.10,snd='page'); k=W(26,'جزءاً')
    [coinfly(v,t,k+.26*i,(-.30,.72,.12),(.52,.70,.26),.5,.6) for i in range(5)]; pile(v,-.30,.30,14); pile(v,.52,.30,min(5,max(0,int((t-k-.5)/.26)+1)) if t>k+.5 else 0); say(v,t,26,['جزءاً *صغيراً*'],1800,180,b=A(27)-.35,size=86,big=1.4); return v
@shot(c(27),c(28),'cut')
def b13(t): v=tb(t,A(27),A(28),(-.25,1.35,1.55),(-.05,1.30,1.45),(0,.70,0),(.04,.72,0),40); seven(v,t,A(27)-9); focus(v,t,A(27)-.1,A(28)+.2,.6,14); say(v,t,27,['*الامتياز*','التجاري'],960,470,b=A(28)-.4,size=130,al='c',big=1.5); return v
@shot(c(28),c(29),'cut')
def b14(t):
    v=tb(t,A(28),A(29),(.55,1.32,1.55),(.15,1.18,1.30),(.05,.70,0),(.14,.68,.05),38); seven(v,t,A(28)-.1,.12); [pile(v,x+.17,z+.10,3,.40) for x,z in SP if t>W(28,'الجزء')]; say(v,t,28,['*لم يكفِ*','الشركة'],1800,190,b=A(29)-.35,size=84,big=1.6); return v
@shot(c(29),c(31),'slab',.7)
def b15(t): # the place comes first
    a=W(30,'تأخذ'); v=tb(t,A(29),A(31),(.55,1.55,1.75),(-.10,1.30,1.60),(.16,.82,0),(.18,.84,0),38); q=eout(t,A(29)-.1,A(29)+.6,4); put3(v,'land',T(-.05,TT+.385*.80,0)@S(.8*max(.01,q))); shadow(v,-.05,0,.62,.6*q,TT); x=-.05
    z=drop(t,W(30,'المكان')-.24,.7,.24,'thud'); z is not None and v.add(D['mappin'],T(x,TT+.30+z,0)@S(3.4),M('steel','mc_f','brass_b')); ringp(v,x,TT+.32,0,t,W(30,'المكان'),.40,.8,rgb(RIVAL,2.4)); scrim(v,'r',.55,.48); say(v,t,29,['*فكرةٍ*','جديدة'],1800,300,b=A(30)-.3,size=96,big=1.6); say(v,t,30,['تأخذ الشركة','*المكـان*'],1800,300,b=A(31)-.35,size=84,big=1.8); return v
@shot(c(31),c(33),'cut')
def b16(t): # bought or rented, then let to the owner of the restaurant
    a=W(32,'تؤجر'); v=tb(t,A(31),A(33),(-.45,1.30,1.60),(.25,1.35,1.55),(.12,.86,0),(.14,.92,0),38); put3(v,'land',T(-.12,TT+.385*.72,0)@S(.72)); shadow(v,-.12,0,.55,.6,TT); fall(v,t,a+.1,'diner',-.12,0,.70,0,TT+.385*.72+.012,.55,'thud'); fall(v,t,W(31,'تستأجرها'),'p_rent',.66,.18,.9,-.15,snd='page'); [pile(v,.62+.12*i,-.18,9,.62,t=t,a=W(31,'تشتري')+.1*i,dt=.04) for i in range(3)]
    scrim(v,'r',.6,.45); steps(v,t,[('تشتري الأرض',W(31,'تشتري')),('أو تستأجرها',W(31,'تستأجرها'))],1800,190,105,58,out=A(32)-.15); say(v,t,32,['ثم *تؤجر*','المكان'],1800,220,b=A(33)-.35,size=86,big=1.5); return v
@shot(c(33),c(34),'cut')
def b17(t): # paid twice
    a,b=W(33,'للاسم'),W(33,'للإيجار'); v=tb(t,A(33),A(34),(.30,1.25,1.40),(0,1.12,1.28),(0,.72,0),(0,.72,0),40); put_(v,'diner',0,-.18,.52,0,TT+.012); put_(v,'p_name',.52,.10,1.,-.10); put_(v,'p_rent',-.56,.10,1.,.10)
    [coinfly(v,t,a+.10*i,(.05,.80,0),(.52,.68,.12),.45,.7) for i in range(4)]; [coinfly(v,t,b+.15*i,(-.05,.80,0),(-.56,.68,.12),.45,.7) for i in range(7)]; pile(v,.52,.16,4,.72,t=t,a=a+.25,dt=.1); [pile(v,-.60+.10*j,.18-.02*j,5,.72,t=t,a=b+.25+.17*j,dt=.15) for j in range(2)]; say(v,t,33,['يدفع *مرتين*'],1800,170,b=a-.2,size=90,big=1.5); pop(v,t,a,A(34)-.3,'للاسم',1470,820,76,HERO_T,'c'); pop(v,t,b,A(34)-.3,'للإيجار',430,820,76,PAPER,'c'); return v
@shot(c(34),c(35),'cut')
def b18(t): # what is seen, and what is not
    k=eio5(t,W(34,'ولا')-.5,W(34,'يملك')+.4); v=cam('bench',lerp3((.12,1.40,.95),(.02,.80,1.35),k),lerp3((.08,1.30,0),(.10,.80,0),k),38,exposure=.95,dof=4); put3(v,'land',T(0,TT+.385,0)); shadow(v,0,0,.8,.6,TT); put3(v,'diner',T(0,TT+.405,-.12)@S(.92)); put_(v,'burger',0,.46,.62,0,TT+.385); scrim(v,'r',.45,.42); say(v,t,34,['يرى *البرغر*'],1800,200,b=W(34,'ولا')-.2,size=84,big=1.4); say(v,t,34,['من يملك','*المكـان*'],1800,360,b=A(35)-.35,size=90,big=1.7) if t>=W(34,'من')-.1 else None; return v
fx(W(9,'تنطفئ')-.4,'relay',2); fx(W(13,'تحت'),'riser',-8); fx(Z(13)+.55+.24,'impact',-2); fx(W(15,'تخلط'),'mixer',2,-.2); fx(W(16,'آلةٌ'),'mixer',1); fx(W(17,'ثماني'),'mixer',4)
