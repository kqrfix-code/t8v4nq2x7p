"""Direction. A finished example: the first 30 seconds of «القطعة الأخيرة». Replace it with your own story; the way of working stays.
Every time comes from the voice: A(line), Z(line), W(line,'word'). Nothing is typed in seconds."""
from data import *
W=TM.W; PLACE=dict(s1='out',s2='out',s3='silent',s4='silent',s5='silent',s6='room',s7='room',s8='room')
WS=(-106.420841,32.943322)   # White Sands Space Harbor. Source: Library of Congress, HAER. In a full film it comes from places('research/places.csv')
def build():
    global nm; build_library(); build_gis(); nm=Map('nm',-106.4,33.4,900,hide=('الولايات المتحدة',)); title3d('t1','القطعة',.17); title3d('t2','الأخيرة',.23,face='hero_f')
    m=MATS; rich('pouch',join([bag(.15,.21,.06,seed=4).mat(m['foil']),cyl(.006,.13,.002,10).tf(T(.03,.20,0)@RZ(-.25)).mat(m['white']),rbox(.09,.05,.004,.001,1).at(0,.10,.034).mat(m['cream'])]),ao=False)
chapter(A(4)-.1,1)
FALL=A(3)+.02   # the moment it touches the ground, on the word هبطت
M0=A(2)-.12
@shot(-PRE,M0)
def s0(t): # the true place first: borders, ground and towns are data
    k=eio(t,-PRE-.5,M0+.5); v=nm.view(*WS,lerp(2.1,1.15,k),lerp(-14,-4,k),46,36); scrim(v,'r',.45,.5); nm.pin(v,t,.25,*WS); nm.name(v,t,.75,M0-.2,*WS,'وايت ساندز','نيومكسيكو، أمريكا',dx=-300,dy=-170); say(v,t,1,['سبتمبر','*2024*'],1800,250,b=M0-.1,size=88,big=2.1); source(v,t,-PRE,M0-.1,'Natural Earth'); return v
@shot(M0,FALL-.28,'push',.45)
def s1(t): # night. something comes down
    k=(t-M0+.6)/(FALL-M0+.6); e=eio(t,M0-.4,FALL); y=lerp(2.45,.62,k**.86); v=cam('desert',(-.55+.35*e,.62,6.1-.6*e),(.45,2.05-.85*e,0),lerp(44,40,e),**dict(NIGHT,dof=2.2,focus=5.5)); x=-.62*(1-k); sw=.05*math.sin(t*1.1)
    capsule(v,x,y,0,.25+t*.05,1.,0.,sw); chutes(v,x,y+CH_+.05,0,t,.74); say(v,t,2,['مركبةٌ فضائية','*تعـود* إلى الأرض'],1790,250,b=FALL-.45,size=88); return v
@shot(FALL-.28,A(5)-.22,'cut')
def s2(t): # it lands on the word, then the hatch opens on the word
    a=FALL; o=W(4,'فُتح'); q=drop(t,a-.26,.55,.26,'thud'); q=.55 if q is None else q; sq=.05*bump(t,a,a+.07,a+.10,a+.42); k=eio(t,a-.3,a+1.5); z=eio5(t,o-.1,A(5)+.45)
    v=cam('desert',lerp3((.95,.80,4.2),(.22,.50,1.55),z),lerp3((.38,.55,0),(.15,.46,0),z),33-3*k,**dict(NIGHT,dof=4)); v.add(D['bags'],T(0,.0,0)@S(1+sq*1.3,1-sq*2.4,1+sq*1.3)); shadow(v,0,0,.62,.75*(1-clamp(q*1.6)),-.045); capsule(v,0,.115+q-sq,0,.12,1.,eio5(t,o,Z(4)+.75)); dust(v,t,a,0,-.03,0,1.05);
    say(v,t,3,['هبطت','*بسـلام*'],1700,120,b=A(4)-.12,size=76,big=1.5); return v
@shot(A(5)-.22,A(6)-.25,'push',.5)
def s3(t): # nobody
    k=eio(t,A(5)-.9,A(6)+.3); v=cam('cabin',(.10+.12*k,.92-.04*k,2.05-.42*k),(.36-.02*k,.56,-.2),37,dof=5,focus=2.0-.42*k); scrim(v,'r',.50,.55); say(v,t,5,['لم يكن فيها','*أحــد*'],1800,430,b=A(6)-.35,size=100,big=2.3); return v
@shot(A(6)-.25,A(7)-.3,'whip',.45)
def s4(t): # they are up here
    k=eio5(t,A(6)-.1,W(6,'زالا')+.6); v=cam('station',lerp3((2.5,.95,5.4),(.42,.10,1.95),k),lerp3((.4,.05,0),(.42,.02,0),k),37,**dict(SPACE,dof=2.5-1.0*(1-k),focus=lerp(5.6,1.75,k))); earth(v,(.6,-7.35,-5.2),6.2,30+t*.8,1.02)
    for x,y,r,ph in ((.10,-.10,-.35,0),(-.16,.06,.42,2)): v.add(D['pouch'],T(x+.03*math.sin(t*.5+ph),y+.03*math.sin(t*.8+ph),.02)@RZ(r+.16*math.sin(t*.45+ph))@RY(.5*math.sin(t*.35+ph))@S(.85),sh=None)   # two drinks float where the two should be: things tell it, never bodies
    scrim(v,'r',.80,.62); say(v,t,6,['الرائدان اللذان ذهبا بها','ما زالا','*في الفضـاء*'],1800,330,b=A(7)-.4,size=74,big=1.55); return v
N8=[W(7,'يغيبا')+.09*i for i in range(8)]; G0,G1=W(8,'286')-.25,W(8,'286')+1.45
def leaf_t(i): return N8[i] if i<8 else G0+(G1-G0)*((i-7)/278)**.62      # the second each leaf appears
@shot(A(7)-.3,A(9)-.25,'slab',.7)
def s5(t): # eight days become 286: one real leaf for every day
    k=eio5(t,A(8)-.1,G1); th=lerp(.30,-.55,eio(t,A(7)-1,A(9))); v=cam('space',lerp3((.55,.50,2.75),(.95,.75,5.6),k),lerp3((.52,.30,.6),(.95,.0,0),k),34,**dict(SPACE,dof=1.6*(1-k)+.4,focus=lerp(1.35,4.6,k))); earth(v,(0,0,0),1.,25-t*1.2,.30)
    for i in range(286):
        a=leaf_t(i)
        if t<a: break
        q=back(t,a,a+.32,1.6); v.add(D['leaf_c'],RX(.20)@RY(.62-i*.0985+th*.55)@T(0,.34-.74*i/286,1.40)@S(.62*max(q,.02)),[page(i+1 if i<8 else '',HERO if i<8 else RIVAL),MATS['cream']],sh=sunlit()); i<8 and ev('drop',a+.05,'page')
    say(v,t,7,['كان يُفترض أن يغيبا','*ثمانية* أيام'],1800,250,b=A(8)-.2,size=80); count(v,t,G0,G1,8,286,1800,300,250,DAYS,out=A(9)-.45,col=HERO_T); compare(v,t,[('الموعد',8,'8',G1-.55,PAPER),('ما حدث',286,'286',G1-.35,HERO)],1800,640,620,34,130,out=A(9)-.45,size=42); return v
def bench(v,t,slot=0.): # what always lies on the table
    motes(v,t)
@shot(A(9)-.25,A(11)-.3,'push',.5)
def s6(t): # the small thing. closed: we do not see what is inside
    a=W(9,'قطعةٌ'); k=eio5(t,A(9)-.2,a+.5); v=cam('workshop',lerp3((.70,1.55,2.05),(-.10,.96,.86),k),lerp3((-.05,.80,-.1),(-.20,.76,.02),k),36,dof=5+2*k,focus=lerp(2.1,.93,k)); bench(v,t); x=SLOTX['seal']; w=.10*bump(t,a+.2,a+.5,Z(9),Z(9)+.2); slot_light(v,'seal',.8*w*10)
    v.add(D['tin'],TR@T(x,.004,0)@RY(.6*math.sin(t*5)*w)@S(1.0)); scrim(v,'r',.55,.55); lasso(v,t,a+.15,Z(10)+.2,(x-.0,.635,.06),215,150,d=.8); say(v,t,9,['قطعةٌ','*أصغـر*','من إصبعك'],1800,170,b=A(10)-.2,size=80,big=1.6); say(v,t,10,['سنصل إليها'],1800,300,b=A(11)-.4,size=92); return v
@shot(A(11)-.3,Z(11)+.15,'whip',.4)
def s7(t): # three places wait
    k=eio(t,A(11)-.6,Z(11)+.4); v=cam('workshop',lerp3((-.05,1.12,1.02),(.42,1.20,1.05),k),lerp3((-.02,.62,.02),(.18,.62,.0),k),38,dof=5,focus=1.12); bench(v,t); v.add(D['tin'],TR@T(SLOTX['seal'],.004,0)); L=[('lock',W(11,'ثلاث')),('needle',W(11,'قطعٍ')),('nut',W(11,'أخرى'))]
    for j,(n,a) in enumerate(L):
        q=eout(t,a-.05,a+.35,3); slot_light(v,n,q*(.75+.25*math.sin(t*3+j))); p=on(v,(SLOTX[n],.63,.06-.0)); ev('key',a,p[0]/960-1); put(v,str(j+1),p[0],p[1]-150-24*(1-q),110,PAPER,'c','k',q,halo=.9); line(v,[(p[0],p[1]-92),(p[0],p[1]-92+56*q)],3.5,PAPER,q)
    say(v,t,11,['لكن قبلها','هناك *ثلاث قطعٍ* أخرى'],1480,140,b=Z(11)+.05,size=70); return v
T0=Z(11)+.15
@shot(T0,Z(11)+2.75,'push',.4)
def s8(t): # the name, as a thing on the table
    k=eout(t,T0,Z(11)+2.0,3); v=cam('workshop',(.02,1.02+.02*k,1.62-.10*k),(.0,.84,-.05),36,dof=9,focus=1.72-.10*k); motes(v,t,n=60)
    for n,s_,a,x,y,z in (('t1',.60,T0+.12,.0,.955,-.20),('t2',.80,T0+.26,.0,.700,-.14)):
        q=drop(t,a,.9,.22,'box'); q is not None and v.add(D[n],T(x,y+q,z),tint=(s_,)*3)
    for n in ('lock','needle','nut'): slot_light(v,n,.55)
    v.add(D['tin'],TR@T(SLOTX['seal'],.004,0)); return v
fx(-1.5,'riser',-8); fx(FALL,'impact',-3); fx(W(4,'فُتح')-.02,'latch',4); fx(W(4,'فُتح')+.12,'creak',2,.2); fx(W(4,'فُتح')+.35,'seal',0); fx(T0+.46,'impact',0); fx(A(10),'latch',2,-.3); fx(W(9,'قطعةٌ')+.45,'rattle',-6,-.3)
def thumb(t): # one question, one strong thing, three or four big words. Must still read at 168 pixels wide: look at prev/thumb_small.jpg
    v=cam('cabin',(.16,.86,1.62),(.40,.60,-.2),37,dof=4,focus=1.6,exposure=1.35); scrim(v,'r',.62,.55); put(v,'أين',1820,330,230,halo=.8,wt='k'); put(v,'الرواد؟',1820,620,250,HERO_T,halo=.8,wt='k'); return v
