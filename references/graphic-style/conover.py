"""Sample: Conover 1865. The warehouse at the end of the line. Built from plain shapes, one light, few colours."""
from data import *
from gfx import *
import gfx
CON=(-91.90,43.20)
BX,BZ=-.35,-.62; TZ=.42   # warehouse, track
def town():
    m=MATS; r=random.Random(3); g=[dryground()]
    far=[stars(620,30,4,.02)]
    far+=[ridge(-8.6,1.15,46,4,'gx_blk'),ridge(-6.6,.62,42,9,'gx_blk')]
    for q,(x_,z_,k_) in enumerate(((-6.2,-5.2,1.5),(-4.9,-4.6,1.1),(-3.7,-3.6,1.0),(3.1,-3.4,1.0),(4.4,-4.4,1.4),(6.0,-5.2,1.6),(.9,-4.2,1.2))): far+=[house(.52,.34,.40,'black','black').tf(T(x_,0,z_)@RY(.2*(-1)**q)@S(k_))]+[plane(.07,.08).at(x_+d_*k_,.20*k_,z_+.215*k_).mat(G('win')) for d_ in(-.10,.12)]
    PL=[(-6.4,-1.9),(-3.2,-1.75),(3.5,-1.5),(7.5,-1.4)]; far+=[pole().at(x_,0,z_) for x_,z_ in PL]+[wires(PL)]+[tree_(k_,q).at(x_,0,z_) for q,(x_,z_,k_) in enumerate(((-4.6,-3.2,1.5),(4.4,-3.0,1.7),(2.6,-3.9,1.3),(-7.2,-3.6,1.9)))]+[grass(-9,9,-1.45,1500,.13,3),grass(-7,7,.80,520,.055,4)]
    th=[bx(12,.016,.018,'black').at(0,.030,TZ+s*.11) for s in(-1,1)]+[bx(.055,.018,.40,'brown').at(x,.010,TZ) for x in np.arange(-5.9,2.9,.15)]+[bx(.10,.26,.36,'red').at(1.98,.13,TZ),bx(.03,.07,.40,'yellow').at(1.92,.20,TZ)]
    th+=[bx(1.9,.07,.30,'brown').at(BX,.035,.02)]+[bx(.05,.055,.32,'black').at(x,.027,.02) for x in(BX-.9,BX,BX+.9)]
    th+=[house(*q).tf(T(x,0,z)@RY(a)) for q,x,z,a in (((.44,.30,.34,'blue','black'),1.25,-.75,-.12),((.38,.26,.32,'orange','brown'),1.86,-1.00,-.2),((.40,.30,.34,'steel','red2'),-2.05,-1.05,.2),((.34,.24,.30,'orange','black'),-2.62,-.80,.3))]
    x=.95; th+=[tube([(x+a*.13,0,-.28+b*.13),(x+a*.09,.62,-.28+b*.09)],.012,6).mat(G('black')) for a in(-1,1) for b in(-1,1)]+[cyl(.15,.24,.006,28).at(x,.62,-.28).mat(G('steel')),lathe([[(.18,0),(0,.13)]],28).at(x,.86,-.28).mat(G('red'))]+[cyl(.153,.018,.002,28).at(x,y,-.28).mat(G('yellow')) for y in(.67,.80)]
    th+=[tube([(1.62,0,.02),(1.62,.62,.02),(1.62,.66,.06),(1.62,.66,.16)],.014,8).mat(G('black')),lathe([[(.055,0),(.02,.05),(0,.055)]],20).at(1.62,.61,.16).mat(G('black')),sphere(.026,16,10).at(1.62,.605,.16).mat(G('lamp'))]
    W2=[plane(.17,.17).at(BX+x_,.40,BZ+BD/2+.036).mat(G('win')) for x_ in(-.56,.56)]
    th+=[bx(2.3,.03,.55,'black').at(BX,.80,-.02),plane(2.2,.5).tf(RX(math.pi/2)).at(BX,.782,-.02).mat(G('win'))]+[bx(.03,.78,.03,'black').at(BX+q,.39,.22) for q in(-1.1,-.37,.37,1.1)]
    for x_ in(-2.9,2.35): th+=[tube([(x_,0,.05),(x_,.95,.05),(x_+.03,1.05,.09),(x_+.12,1.09,.2)],.013,8).mat(G('black')),sphere(.035,14,8).at(x_+.13,1.07,.21).mat(G('win'))]
    b,f=barn(); L=[area((BX,.76,.0),(BX,0,.05),2.0,.4,'#FFC060',9),area((-2.77,1.05,.21),(-2.7,0,.3),.12,.12,'#FFC060',26),area((2.48,1.05,.21),(2.4,0,.3),.12,.12,'#FFC060',26),area((7.5,1.3,-1.2),(0,.5,-.2),.8,1.6,'#FF5A3C',150),area((-3,6,3),(0,0,-1),4,4,'#6E8CFF',4)]
    LX_=[area((-6.2,2.7,3.6),(0,.2,0),.7,.7,'#FFE2B0',215),area((3.5,5.,3.),(0,.3,0),3,3,'#BFD7FF',13)]
    return world('conover',{'ground':g[0],'sky':sky_('dusk'),'far':join(far),'things':join(th),'barn':b.at(BX,0,BZ),'front':join([f.at(BX,0,BZ)]+W2)},L,('#16306A','#1C4C94','#05070C',.05),box=((-3,.05,-2),(3,1.8,2)),res=(10,5,8),envpos=(0,.9,1.4))
def build():
    global mp,ch; build_library(); build_gis(); gx(); night(); BUILD['conover']=town; build_data(); ch=Chart('evac',{'a':[(22,157),(24,356),(26,2351),(29,4879),(42,8455)]},'العنوان','','مثال',hi=9000,xt={22:'22',42:'42'},w=2.9,h=1.45); mp=Map('iowa',-91.9,42.6,1500,names=1.15,hide=('الولايات المتحدة',))
    model('loco',loco(),M('gx_blue','gx_yellow','gx_black','gx_red','gx_lamp')) if False else rich('loco',loco()); rich('wagon',wagon()); rich('sack',sack()); rich('wh',wheel(.098,'red',12),ao=False); rich('whs',wheel(.052,'black',8),ao=False)
    n=33; xs=np.linspace(-1,1,n); zs=np.linspace(-1,1,17); X,Z=np.meshgrid(xs,zs); Y=1+.16*(1-X*X)*(1-Z*Z*.5)+.012*np.sin(X*31+Z*9)
    side=surf(np.stack([np.stack([xs,np.zeros(n),np.ones(n)],-1),np.stack([xs,Y[-1],np.ones(n)],-1)])); rich('pile',join([fixw(surf(np.stack([X,Y,Z],-1))),side]).mat(G('grain')),ao=False)
    rich('kern',sphere(.013,8,6).mat(G('gold')),ao=False); rich('puff',disc(1,'smk'),ao=False); rich('puffk',disc(1,'smk2'),ao=False); rich('ring',disc(1.42,'f_black',r0=1.34),ao=False); rich('moon_',disc(1,'moon'),ao=False); rich('sunf',disc(1,'f_red'),ao=False); rich('sun',sphere(1,40,24).mat(G('sun')),ao=False); rich('snow',sphere(.012,8,6).mat(mat('gx_snow','#EDE3CD',lit=0)),ao=False)
DAY_=dict(bg=((.0015,.002,.006),(.030,.30,.74)),fogk=0,mirror=None,exposure=1.0,dof=0)
def tx(v,t,a,b,s,x,y,z,col=PAPER,wt='k',al='r'): # a word lands: quick, one small overshoot
    if a<=t<b+.25: k=eout(t,a,a+.45,4); put(v,s,x,y+14*(1-min(1,k)),z,col,al,wt,min(1,seg(t,a,a+.12))*(1-seg(t,b,b+.22)),scale=.96+.04*k,halo=(0 if col in('#121212',HERO_T) else DS.HALO))
def train(v,x,load=0):
    v.add(D['loco'],T(x,.038,TZ))
    for q in(-.15,.07): v.add(D['wh'],T(x+q,.038+.098,TZ+.17)@RZ(-x/.105))
    v.add(D['whs'],T(x+.46,.038+.052,TZ+.17)@RZ(-x/.065))
    for i in range(2):
        c=x-.90-.80*i; v.add(D['wagon'],T(c,.038,TZ)); [v.add(D['whs'],T(c+q,.038+.052,TZ+.165)@RZ(-x/.065)) for q in(-.2,.2)]
def smoke(v,t,xf,t1): # smoke as rhythm: flat circles, each larger than the last
    for i in range(0,int(max(0,t)/.07)+1):
        a=i*.07; u=t-a
        if u<0 or u>3.0 or a>t1: continue
        e=1-(1-u/3.0)**2; r=(.022+.105*e)*(1-seg(u,2.5,3.0)); [v.add(D[q_],T(xf(a)+.47-.12*u+.02*math.sin(i*2.3),.735+.22*e+.05*e*math.sin(i*1.7)+o_*r,TZ-.10+.004*(i%40))@S(max(r*k_,.002))) for q_,k_,o_ in(('puff',1.,0.),)]
MX=-6.0
def sun(v,x,y,r=.62): v.add(D['moon_'],T(MX,2.75,-9)@S(.42))
A0,A1,A2,A3=0.,3.7,8.6,14.0; END_=19.4
@shot(-PRE,A1)
def a(t): # where: the light finds one small place
    k=eio(t,-PRE,A1+.6); v=mp.view(*CON,lerp(2.0,1.25,k),lerp(-10,-2,k),50,36,dof=0); mp.light(v,t,.35,*CON,km_=95); mp.spot(v,t,1.0,*CON,r=9)
    mp.name(v,t,1.15,A1-.15,*CON,'كونوفر','آيوا أمريكا',dx=-300,dy=-170); tx(v,t,.75,A1-.15,'1865',1800,300,210,HERO_T); source(v,t,.2,A1-.1,'Natural Earth'); return v
XT=lambda t:lerp(-5.2,.55,eout(t,A1-.5,A1+2.7,2.4))
@shot(A1,A2,'push',.4)
def b(t): # the train comes to the end of the line and stops
    k=eio5(t,A1+2.2,A2-.5); v=cam('conover',lerp3((2.3,.78,3.9),(.35,.70,2.75),k),lerp3((-.05,.62,-.2),(-.20,.56,-.5),k),36,**DAY_); sun(v,-6.6,1.75,.55); x=XT(t); train(v,x); smoke(v,t,XT,A1+3.2)
    tx(v,t,A1+1.0,A1+2.9,'آخر محطة',1800,150,120,PAPER); tx(v,t,A1+1.25,A1+2.9,'للقطار',1800,290,120,HERO_T)
    a_=A1+3.35
    if t>a_-.1: p=on(v,(BX,.98,BZ+.2)); tx(v,t,a_,A2-.2,'صار المخزن له',960,105,112,HERO_T,al='c')
    return v
def grain(v,h): 
    if h>.004: v.add(D['pile'],T(BX,.022,BZ)@S(BW/2-.03,h,BD/2-.03))
def pour(v,t,a,b,h):
    if not a<t<b+.4: return
    for i in range(110):
        u=((t*1.9+i/110)%1.); y=1.0-u*u*1.0; ph=i*2.399; r=.045+.03*u
        if y>.022+h*1.1 and t-u/1.9>a and t-u/1.9<b: v.add(D['kern'],T(BX+r*math.sin(ph),y,BZ+.12+r*math.cos(ph))@S(1.25))
H=lambda t:.46*eio(t,A2+.7,A2+3.0)
CX0,CX1,CY0,CY1=1270,1790,390,150
def price(v,t,k,out): # the idea as one line: low at harvest, high later
    al=seg(t,A2+.9,A2+1.2)*(1-seg(t,out,out+.25)); u=np.linspace(0,1,60); P=np.c_[CX1-(CX1-CX0)*u,CY0-(CY0-CY1)*(u**1.7)]
    if al<=0: return
    box(v,1200,70,660,590,'#0A0A0C',al,10); line(v,[(CX1,CY0+34),(CX0,CY0+34)],4,PAPER,al*.5); q=P[:max(2,int(60*k))]; line(v,q,13,HERO_T,al); dot(v,*q[-1],17,HERO_T,al)
@shot(A2,A3,'whip',.35)
def c(t): # the wall is gone: harvest pours in, then months pass and it waits
    k=eio(t,A2-.4,A2+2.2); q=seg(t,A2+3.2,A3-.35); n=.5-.5*math.cos(q*3*2*math.pi); kw=dict(DAY_); kw['exposure']=1-.45*n; kw['bg']=tuple(tuple(c_*1 for c_ in p) for p in DAY_['bg'])
    v=cam('conover',lerp3((.55,.72,2.9),(.55,.74,2.55),k),(.28,.60,-.5),37,hide=('front',),**kw); h=H(t); grain(v,h); pour(v,t,A2+.45,A2+2.8,h); s=(q*3+.5)%1; sun(v,lerp(-6.2,6.2,s),.6+2.3*math.sin(math.pi*s),.42)
    if q>0:
        for i in range(150): u=(t*.42+i*.6180)%1; w=seg(q,.34,.5)*(1-seg(q,.86,1.)); w>.02 and v.add(D['snow'],T(-3+6.4*((i*.7548)%1)+.05*math.sin(t*2+i),2.2-2.2*u,-.1+.95*((i*.5698)%1))@S(1.3*w))
    price(v,t,.03+.97*eio(t,A2+3.2,A3-.4),A3+9); tx(v,t,A2+1.1,A2+3.1,'وقت الحصاد',1790,492,64,PAPER); tx(v,t,A2+1.4,A2+3.1,'السعر رخيص',1790,573,74,HERO_T)
    tx(v,t,A2+3.35,A3-.1,'بعد شهور',1790,492,64,PAPER); tx(v,t,A2+3.7,A3-.1,'يرتفع السعر',1790,573,74,HERO_T); return v
NS=10; SA=[A3+.35+.17*i for i in range(NS)]; GO=A3+3.1
XD=lambda t:.95+3.4*ein(t,GO,GO+2.6,2.0)
@shot(A3,END_,'cut')
def d(t): # the grain leaves by the way the train came
    k=eio(t,A3-.2,A3+3.4); v=cam('conover',lerp3((.55,.74,2.55),(-.10,.95,3.7),k),lerp3((.28,.60,-.5),(-.15,.50,-.2),k),37,hide=('front',),**DAY_); sun(v,-5.6,1.7,.55); grain(v,.46*(1-.80*eio(t,A3+.2,A3+2.3))); x=-XD(t)+.95-.05
    # the engine now pulls the other way: it stands at the left and the wagons follow
    M_=T(x-.75,0,0); v.add(D['loco'],M_@T(0,.038,TZ)@RY(math.pi)); [v.add(D['wh'],M_@T(q_,.136,TZ+.17)@RZ(-x/.105)) for q_ in(.15,-.07)]; v.add(D['whs'],M_@T(-.46,.090,TZ+.17)@RZ(-x/.065))
    W_=[x+.15,x+.95]
    for c_ in W_: v.add(D['wagon'],T(c_,.038,TZ)); [v.add(D['whs'],T(c_+q_,.090,TZ+.165)@RZ(-x/.065)) for q_ in(-.2,.2)]
    for i,a_ in enumerate(SA):
        e=seg(t,a_,a_+.55); c_=W_[i%2]; j=i//2; tgt=(c_-.22+.11*j,.225,TZ+.02*(j%2)); src=(BX+.1*math.sin(i*2.2),.30,BZ+.2)
        if e>0: p=lerp3(src,tgt,e*e*(3-2*e)); v.add(D['sack'],T(p[0],p[1]+.55*4*e*(1-e)*.6,p[2])@RZ(-5.2*(1-e)*0)@S(1.12*min(1,e*5)*(1+.10*bump(t,a_+.55,a_+.60,a_+.62,a_+.8))))
    smoke(v,t-GO+.2,lambda a_:-XD(a_+GO-.2)+.90-.75-.86,9)
    tx(v,t,A3+.3,END_-.5,'يشتري وقت الحصاد',1800,105,74,PAPER); tx(v,t,A3+1.6,END_-.5,'ويبيع وقت الحاجة',1800,215,96,HERO_T); return v

def city(): # any modern city: an invented skyline over wet ground, one red light from the right
    r=random.Random(12); g=[]; sp=((-5.6,1.1,3.2,-4.6),(-4.5,.8,4.3,-5.2),(-3.5,1.1,2.3,-4.2),(-2.5,.75,3.1,-5.0),(-1.55,1.0,1.7,-3.9),(-.55,.85,2.7,-4.8),(.6,.7,1.5,-4.0),(1.75,.95,5.0,-5.4),(2.75,.9,4.1,-5.0),(3.7,.8,2.4,-4.2),(4.7,1.1,3.3,-4.9),(5.9,1.1,2.1,-4.4))
    for i,(x,w,h,z) in enumerate(sp): g.append(tower(w,h,.8,20+i,(int(w*9),int(h*7)),.42).at(x,0,z))
    for x,y,z in ((1.75,5.0,-5.4),(-4.5,4.3,-5.2)): g.append(tube([(x,y,z),(x,y+.9,z)],.014,5).mat(G('steel')))
    for i in range(14): g.append(tower(r.uniform(.4,.7),r.uniform(.35,.8),.4,60+i,(5,4),.5).at(-6.4+i*.98,0,-3.1+r.uniform(-.2,.2)))
    g+=[bx(9,.10,1.1,'black').at(1.2,.05,-.9)]
    g+=[bx(2.6,.05,1.0,'black').at(2.3,1.02,-.75),plane(2.5,.9).tf(RX(math.pi/2)).at(2.3,.993,-.75).mat(G('win'))]+[bx(.035,1.0,.035,'black').at(2.3+q,.5,-.30) for q in(-1.2,-.4,.4,1.2)]+[bx(2.4,.95,.06,'black').at(2.3,.5,-1.2)]+[plane(.62,.46).at(2.3+q,.56,-1.165).mat(G(k)) for q,k in((-.72,'win'),(0,'win2'),(.72,'win'))]
    for x in(-2.6,-.4): g+=[tube([(x,0,-.45),(x,1.35,-.45),(x+.05,1.5,-.42),(x+.22,1.55,-.35)],.016,8).mat(G('black')),sphere(.045,14,8).at(x+.24,1.53,-.34).mat(G('win'))]
    L=[area((2.3,.96,-.75),(2.3,0,-.6),2.4,.8,'#FFC060',10),area((9.5,2.6,.5),(0,1.2,-4.6),.8,2.4,'#FF2A12',560),area((-3,7,3),(0,0,-2),4,4,'#5C8CFF',5)]+[area((x+.24,1.5,-.34),(x+.3,0,-.2),.12,.12,'#FFC060',30) for x in(-2.6,-.4)]
    return world('city',{'ground':terrain(30,11,-3.2,lambda x,z:0.,m='gx_wet'),'sky':sky_('dusk'),'far':join([stars(620,30,4,.02)]+g)},L,('#16306A','#1C4C94','#05070C',.05),box=((-3,.05,-2),(3,1.8,2)),res=(10,5,8),envpos=(0,.9,1.4))
BUILD['city']=city
@shot(END_,END_+4)
def z(t): v=cam('city',(.1,.62,5.2),(.1,1.55,-2),40,**dict(DAY_,mirror=.001)); v.add(D['moon_'],T(-2.6,5.6,-12)@S(.62)); return v

@shot(END_+4,END_+8)
def y(t): g=Globe(40,20); v=cam('space',(.55,.25,3.6),(.42,.05,0),34,**dict(SPACE,dof=0,focus=3)); g.draw(v); g.light(v,t,END_+4.6,45,24.2,.20); g.name(v,t,END_+5.2,END_+8,45,24.2,'السعودية','',dx=330,dy=-190); return v
import press
@shot(END_+8,END_+12)
def w_(t): return ch.view(dist=5.7,turn=-6,up=.4,fov=36,dof=0)
