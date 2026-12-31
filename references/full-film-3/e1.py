from hlp import *
chapter(A(9)-.05,1); chapter(A(24)-1.45,2)
# ------------------------------------------------ opening: a call, and four tanks at sea
@shot(-PRE,c(2))
def a01(t):
    k=eio(t,-PRE-.8,A(2)+.6); x=lerp(-1.3,-.35,seg(t,-PRE-1,A(2)+1)); v=cam('sea',lerp3((1.5,.62,2.9),(1.25,.80,2.7),k),lerp3((.40,.42,-.1),(.45,.45,-.1),k),42,**DAY); ship4(v,t,x,-.1); wakes(v,t,x,-.1); scrim(v,'r',.5,.52); say(v,t,1,['أهلاً بك','في *سرديةٍ* جديدةٍ','من نوعها'],1800,250,b=A(2)-.45,size=92,big=1.5); return v
@shot(c(2),W(2,'أرسل')-.15,'dip',.5)
def a02(t):
    m=G['ind']; e=W(2,'أرسل'); k=eio(t,A(2)-.6,e+.6); v=m.view(lerp(79,77.8,k),lerp(25.5,28.0,k),lerp(1.7,1.0,k),lerp(-5,4,k),56,36); m.spot(v,t,A(2)+.9,77.2,28.6); scrim(v,'r',.5,.42); pop(v,t,W(2,'أبريل')-.1,e-.2,'أبريل 2021',1800,280,120,HERO_T); return v
@shot(W(2,'أرسل')-.15,c(3),'cut')
def a03(t):
    a=W(2,'أرسل')-.15; v=out('yard',t,a,A(3),(1.5,.80,3.1),(1.2,.78,2.9),(.45,.52,-.5),(.45,.52,-.5),44); scenery(v); ab(v,'hosp',-.45,0,-.6,.12,1.25); [ab(v,'ambu',lerp(-2.2,-.9,eio(t,a-.4,A(3)+.3))+.95*i,0,.42-.0*i,0,.9) for i in range(2)]; v.tint=(.84,.88,.98); scrim(v,'r',.5,.46); say(v,t,2,['نداء','*استغاثة*'],1800,330,b=A(3)-.22,size=92,big=1.7); return v
@shot(c(3),W(3,'والأكسجين')-.15,'cut')
def a04(t): # beds in rows, all empty of people
    e=W(3,'والأكسجين'); v=room('ward',t,A(3),e,(1.35,1.55,3.3),(1.1,1.50,3.1),(.20,.62,.6),(.20,.62,.6),46); [ab(v,'bed',-1.75+.82*i,0,.72,-pi/2,1.12) for i in range(5)]; [ab(v,'cylw',-1.32+.82*i,0,.25,i,1.9) for i in range(4)]; scrim(v,'t',.55,.45); count(v,t,A(3)+.1,W(3,'مريض')+.1,0,700,1800,200,230,'مريض',out=e-.2,col=HERO_T); source(v,t,A(3),e-.4,'Manorama 2021'); return v
@shot(W(3,'والأكسجين')-.15,c(4),'cut')
def a05(t): # the gauge falls
    a=W(3,'والأكسجين')-.15; v=tb(t,a,A(4),(-.10,1.02,.92),(.02,.96,.80),(.03,.80,0),(.03,.80,0),38,dof=5); [put_(v,'cylw',-.42+.15*i,.03*(i%2)-.06,1.10,i) for i in range(3)]; scrim(v,'r',.62,.5); q=eio(t,a+.1,Z(3)); X,Y_,R_=1560,430,190; L=lambda u:[(X+R_*math.cos(z),Y_-R_*math.sin(z)) for z in np.linspace(pi*1.2,pi*1.2-pi*1.4*u,60)]; line(v,L(1.),DS.THIN,PAPER,.35,0); line(v,L(lerp(.62,.05,q)),8,RIV_L if q>.6 else HERO,.95,0); z=pi*1.2-pi*1.4*lerp(.62,.05,q); line(v,[(X,Y_),(X+R_*.78*math.cos(z),Y_-R_*.78*math.sin(z))],5,PAPER,.95,0); dot(v,X,Y_,10,PAPER); pop(v,t,W(3,'أقل')-.05,A(4)-.22,'أقل من ساعة',1800,720,86,RIV_L); source(v,t,a,A(4)-.4,'Manorama 2021'); return v
@shot(c(4),c(5),'push',.5)
def a06(t): a=W(4,'أربعة')-.5; k=eio(t,A(4)-.6,A(5)+.4); v=cam('sea',lerp3((1.7,.85,2.5),(1.35,.75,2.2),k),lerp3((.45,.42,-.35),(.42,.40,-.35),k),44,**DAY); harbour(v); ship4(v,t,-.10,-.05,1.,4,a-.3); scrim(v,'r',.5,.48); say(v,t,4,['أربعة','*خزاناتٍ*'],1800,300,b=A(5)-.22,size=92,big=1.8); source(v,t,A(4),A(5)-.4,'Arab News 2021'); return v
@shot(c(5),c(6),'cut')
def a07(t): v=out('sea',t,A(5),A(6),(.75,.50,.95),(.60,.46,.85),(.16,.26,-.05),(.18,.26,-.05),40,dof=4); ship4(v,t,-.10,-.05); scrim(v,'r',.6,.5); count(v,t,W(5,'ثمانون')-.4,W(5,'طناً')+.1,0,80,1800,340,260,'طناً',out=A(6)-.22,col=HERO_T); source(v,t,A(5),A(6)-.4,'Arab News 2021'); return v
@shot(c(6),c(7),'cut')
def a08(t): # one line, then many
    m=G['ww']; b=W(6,'وجاءت')-.1; k=eio(t,A(6)-.6,A(7)+.4); v=m.view(lerp(60,54,k),lerp(20,20,k),lerp(1.35,1.75,k),lerp(-4,3,k),58,36); m.glow(v,'t_SAU',['SAU'],1.,HERO,.5); m.route(v,t,A(6)+.1,A(6)+1.2,curve(SEA_R),w=8)
    for i,p in enumerate((PAK_P,TUN_P,YEM_P,MYS_P,SDN_P,JOR_P)): m.route(v,t,b+.16*i,b+1.+.16*i,great(KSA,p),lift=.10 if i in(1,3) else .05,w=7); m.spot(v,t,b+.9+.16*i,*p,r=5)
    scrim(v,'t',.4,.38); say(v,t,6,['رحلاتٌ *كثيرة*'],1800,180,b=A(7)-.22,size=80,big=1.5) if t>b else None; return v
@shot(c(7),c(8),'push',.5)
def a09(t): m=G['mena']; k=eio(t,A(7)-.6,A(8)+.6); v=m.view(lerp(47,48.5,k),lerp(23.8,23.6,k),lerp(1.35,1.12,k),lerp(5,-4,k),54,36); m.glow(v,'t_SAU',['SAU'],1.,HERO,.48); m.border(v,t,A(7)-.1,A(7)+1.4,'SAU',w=4.5); scrim(v,'r',.58,.46); say(v,t,7,['فماذا فعلت','*السعودية*','حين نقص الأكسجين'],1800,735,b=A(8)-.22,size=62,big=1.45); return v
@shot(c(8),Z(8)+.25,'cut')
def a10(t): v=ward_(t,A(8),Z(8)+.4,(1.05,1.42,2.9),(.80,1.36,2.6),(.18,.88,.4),(.18,.88,.4)); scrim(v,'r',.62,.52); say(v,t,8,['وماذا','*بقي*'],1800,380,b=Z(8)+.0,size=100,big=2.0); return v
@shot(Z(8)+.25,c(9),'iris',.6,(.5,.55))
def a11(t): # the name, and one white tank
    a=Z(8)+.55; v=cam('bench',lerp3((-.30,1.10,1.95),(.06,1.05,1.72),eio(t,a-.6,A(9)+.6)),(.04,.82,0),36,exposure=1.,dof=5); motes(v,t,n=50); fall(v,t,a,'iso',-.62,.04,.92,.35,snd='thud'); ringp(v,-.62,TT+.006,.05,t,a,.42,.8)
    q=drop(t,a+.55,.7,.24,'box'); q is not None and (v.add(D['t1'],T(.40,.70+q,-.05),tint=(.92,)*3),shadow(v,.38,-.02,.36,.5*(1-clamp(q*2)),TT)); return v
# ------------------------------------------------ 1. the year before
@shot(c(9),c(10),'dip',.5)
def b01(t): k=eio(t,A(9)-.6,A(10)+.6); v=cam('space',(0,0,3.1),(0,0,0),38,exposure=1.05,dof=1); g=Globe(lerp(70,20,k),18,c=(-.52,0,0)); g.draw(v); scrim(v,'r',.4,.45); say(v,t,9,['سنةً إلى','*الوراء*'],1800,400,b=A(10)-.25,size=88,big=1.8); return v
@shot(c(10),c(11),'cut')
def b02(t):
    m=G['ww']; k=eio(t,A(10)-.7,A(11)+.5); v=m.view(None,None,lerp(3.3,3.0,k),lerp(-6,4,k),58,36); a=W(10,'كان')-.2; [m.dots(v,t,a+.1,Z(10)+.2,SPREAD,col=RIV_L,r=11) for _ in(0,)]; scrim(v,'b',.6,.42); pop(v,t,W(10,'مارس')-.1,A(11)-.22,'مارس 2020',1800,900,120,PAPER); return v
from gis import ne
SPREAD=[]
def spread():
    SPREAD.extend([tuple(g.coords[0][:2]) for g,p in ne('populated_places') if (p.get('POP_MAX') or p.get('pop_max') or 0)>1.5e6 and (p.get('ADM0_A3') or p.get('adm0_a3') or '') not in('ISR','TWN')]) if not SPREAD else None
@shot(c(11),c(12),'cut')
def b03(t): m=G['mena']; k=eio5(t,A(11)-.3,Z(11)); v=m.view(lerp(40,47.5,k),lerp(27,24,k),lerp(2.0,1.15,k),lerp(-5,4,k),54,36); m.glow(v,'t_SAU',['SAU'],eio(t,W(11,'السعودية')-.4,W(11,'السعودية')+.3),HERO,.48); scrim(v,'r',.5,.42); pop(v,t,A(11)+.1,A(12)-.22,'30 مارس 2020',1800,280,96,PAPER); say(v,t,11,['*قراراً*'],1800,430,b=A(12)-.22,size=90,big=1.8); source(v,t,A(11),A(12)-.4,'Saudi Press Agency 2020'); return v
@shot(c(12),W(12,'المواطن')-.15,'cut')
def b04(t): e=W(12,'المواطن'); v=tb(t,A(12),e,(.05,1.18,.72),(.02,1.10,.58),(.05,.63,.0),(.05,.63,.0),40,dof=5); fall(v,t,A(12)+.15,'decree',-.20,.02,1.05,.10,TT+.003,.35,'page'); scrim(v,'r',.62,.5); say(v,t,12,['يُعالَج','*مجاناً*'],1800,360,b=e-.2,size=92,big=2.0); source(v,t,A(12),e-.4,'Saudi Press Agency 2020'); return v
@shot(W(12,'المواطن')-.15,c(13),'cut')
def b05(t):
    a=W(12,'المواطن')-.15; v=room('ward',t,a,A(13),(1.25,1.5,3.2),(1.0,1.45,3.0),(.35,.72,.6),(.35,.72,.6),46); L=(('المواطن',-1.45),('والمقيم',-.55),('مخالف',.35))
    for w,x in L: q=back(t,W(12,w)-.15,W(12,w)+.4,1.1); q>.03 and ab(v,'bed',x,-.25*(1-q),.72,-pi/2,1.15)
    scrim(v,'r',.62,.48); steps(v,t,[('المواطن',W(12,'المواطن')-.1),('المقيم',W(12,'والمقيم')-.1),('مخالف الإقامة',W(12,'مخالف')-.1)],1800,330,120,62,out=A(13)-.22); source(v,t,a,A(13)-.4,'Saudi Press Agency 2020'); return v
@shot(c(13),c(14),'cut')
def b06(t): m=G['ww']; b=W(13,'ودعا')-.1; k=eio(t,A(13)-.6,A(14)+.5); v=m.view(lerp(20,24,k),lerp(20,18,k),lerp(2.4,2.7,k),lerp(-4,4,k),58,36); m.glow(v,'t_SAU',['SAU'],1.,HERO,.55); [m.glow(v,f'cc{j}',CC[j::4],eio(t,b+.2*j,b+.6+.2*j),HERO,.42) for j in range(4)]; scrim(v,'r',.62,.45); pop(v,t,W(13,'منظمة')-.1,A(14)-.22,'منظمة الصحة العالمية',1800,280,70); say(v,t,13,['ودعا الدول','إلى *مثله*'],1800,430,b=A(14)-.22,size=72,big=1.8) if t>b-.1 else None; source(v,t,A(13),A(14)-.4,'Argaam 2020'); return v
@shot(c(14),c(15),'cut')
def b07(t): a=W(14,'بخمسمئة')-.4; v=tb(t,A(14),A(15),(.55,1.35,1.55),(.08,1.28,1.45),(.05,.74,0),(.05,.76,0),40); [coins(v,.78-.22*(i%8),TT,.14-.26*(i//8),8+(i*5)%6,.85,t=t,a=A(14)+.3+.12*i,dt=.03) for i in range(16)]; scrim(v,'t',.6,.48); money(v,t,a,W(14,'دولار')+.1,500,1800,190,220,'مليون',out=A(15)-.22,col=HERO_T,sar='1.875 مليار'); source(v,t,A(14),A(15)-.4,'Gavi 2020'); return v
@shot(c(15),c(16),'cut')
def b08(t): a=W(15,'ثلاثمئة')-.3; v=tb(t,A(15),A(16),(-.30,1.10,.92),(.02,1.02,.80),(.08,.70,0),(.09,.70,0),38,dof=5); put_(v,'vials',-.17,.06,.95,.2); scrim(v,'r',.65,.5); money(v,t,a,Z(15)-.3,300,1800,320,210,'مليون للقاحات',out=A(16)-.22,col=HERO_T,sar='1.125 مليار'); source(v,t,A(15),A(16)-.4,'Asharq Al Awsat 2020'); return v
G20='ARG AUS BRA CAN CHN FRA DEU IND IDN ITA JPN MEX RUS SAU ZAF KOR TUR GBR USA'.split()
@shot(c(16),c(17),'push',.5)
def b09(t): m=G['ww']; a=W(16,'العشرين')-.3; b=W(16,'واحدٍ')-.4; k=eio(t,A(16)-.7,A(17)+.5); v=m.view(None,None,lerp(3.2,3.0,k),lerp(5,-4,k),58,36); m.glow(v,'g20',[q for q in G20 if q!='SAU'],eio(t,a,a+.8),RIVAL,.7); m.glow(v,'t_SAU',['SAU'],eio(t,A(16),A(16)+.6),HERO,.7); scrim(v,'b',.66,.46); say(v,t,16,['مجموعة *العشرين*'],1800,900,b=b-.15,size=80,big=1.4) if t<b else money(v,t,b,b+1.1,21,1800,800,210,'مليار',out=A(17)-.22,col=HERO_T,sar='78.75 مليار',more=' وأكثر'); source(v,t,A(16),A(17)-.4,'Reuters 2020'); return v
@shot(c(17),c(18),'cut')
def b10(t): b=W(17,'لا'); v=tb(t,A(17),A(18),(-.35,1.15,1.15),(.02,1.08,1.05),(.03,.76,0),(.04,.76,0),40,dof=4); [coins(v,-.66+.17*(i%4),TT,-.10+.20*(i//4),14,.95) for i in range(8)]; put_(v,'cylw',.10,.12,1.7,.4,tint=(.55,.58,.62)); scrim(v,'r',.62,.5); say(v,t,17,['لا يحلها','المال *وحده*'],1800,370,b=A(18)-.22,size=80,big=1.9); return v
@shot(c(18),c(19),'cut')
def b11(t): b=W(18,'والمريض'); v=ward_(t,A(18),A(19),(1.0,1.50,2.7),(.75,1.45,2.4),(.12,.98,.3),(.12,.98,.3),mon=False); trail(v,t,b,Z(18),[(-1.9,1.32,.03),(.05,1.32,.03),(.10,1.26,.10),(-.10,.86,.30),(-.25,.78,.38)],HERO,5.5); scrim(v,'r',.6,.48); say(v,t,18,['يحتاج إلى','*الأكسجين*'],1800,370,b=A(19)-.22,size=80,big=1.8); return v
@shot(c(19),c(20),'cut')
def b12(t): v=out('sand',t,A(19),A(20),(.9,.75,3.4),(1.1,.95,3.8),(.35,.88,-.7),(.42,.90,-.7),44); dunes(v); plant(v,t,-.45); scrim(v,'r',.5,.45); say(v,t,19,['لا يُصنع','في *كل* بلد'],1800,300,b=A(20)-.22,size=80,big=1.9); return v
SRC='Air Liquide and Linde 2026'
@shot(c(20),c(21),'push',.5)
def b13(t): m=G['ww']; k=eio(t,A(20)-.7,A(21)+.5); v=m.view(None,None,lerp(3.3,3.0,k),lerp(-6,4,k),58,36); a,b=W(20,'لينده')-.1,W(20,'وإير')-.1; [m.glow(v,f'li{j}',LIN[j::4],eio(t,A(20)+.2+.2*j,A(20)+.8+.2*j),HERO,.80) for j in range(4)]; m.glow(v,'al',[q for q in ALQ if q not in LIN],eio(t,b,b+.7),HERO,.80); scrim(v,'b',.6,.42); pop(v,t,a,A(21)-.22,'لينده',1800,890,76,PAPER); pop(v,t,b,A(21)-.22,'إير ليكيد',1800,990,76,PAPER); source(v,t,A(20),A(21)-.4,SRC); return v
@shot(c(21),c(22),'cut')
def b14(t):
    m=G['ww']; a=A(21)+.1; f=W(21,'وسط')-.5; b=W(21,'ووسط'); lo=keys(t,[(A(21)-.6,14),(f-.1,14),(f+.8,16),(b-.6,16),(b+.4,66)]); la=keys(t,[(A(21)-.6,14),(f-.1,14),(f+.8,6),(b-.6,6),(b+.4,42)]); d=keys(t,[(A(21)-.6,3.0),(f-.1,2.95),(f+.8,1.65),(b-.6,1.65),(b+.4,1.45)]); v=m.view(lo,la,d,0,57,36,dof=1.5); m.glow(v,'cc',CC,1-.75*eio(t,a,a+.8),HERO,.80); m.glow(v,'off',G['OFF'],eio(t,a+.2,a+1.),RIVAL,.80); scrim(v,'r',.45,.42); say(v,t,21,['وسط *أفريقيا*','وغربها'],1800,250,b=b-.5,size=80,big=1.6) if t<b-.2 and t>f else say(v,t,21,['ووسط *آسيا*'],1800,250,b=A(22)-.22,size=86,big=1.6) if t>b-.1 else None; source(v,t,A(21),A(22)-.4,SRC); return v
@shot(c(22),c(23),'cut')
def b15(t): m=G['ww']; a,b=W(22,'وعشر')-.1,W(22,'ثمانين')-.5; k=eio(t,A(22)-.7,A(23)+.5); v=m.view(None,None,lerp(3.0,3.2,k),lerp(-5,4,k),58,36); m.glow(v,'cc',CC,.45,HERO,.70); scrim(v,'r',.72,.5); count(v,t,a,a+.8,0,10,1800,260,230,'دول',out=A(23)-.22,col=HERO_T); gauge(v,t,b,b+1.,80,1600,690,185,'بالمئة',out=A(23)-.22); source(v,t,A(22),A(23)-.4,'Global Health Science and Practice'); return v
@shot(c(23),c(24),'cut')
def b16(t): v=out('yard',t,A(23),A(24),(-.7,.72,2.6),(-.4,.66,2.4),(.30,.32,-.2),(.32,.32,-.2),44); scenery(v); ab(v,'fillst',-.25,0,-.75,0,1.3); [ab(v,'cylw',-1.25+.13*i,0,.12+.05*math.sin(i*2.),i,1.05,tint=(.62,.64,.66)) for i in range(16)]; scrim(v,'t',.45,.42); say(v,t,23,['بلدانٌ كاملة *تنتظر*'],1800,170,b=A(24)-.22,size=78,big=1.5); return v
