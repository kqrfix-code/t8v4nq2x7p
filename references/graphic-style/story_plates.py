"""Six plates. Flat, square-on, cut open: every picture says one sentence, and one colour is followed through it."""
from data import *
from plate import *
from shade import *
import shade
P={}
WALL,WOOD,WOOD2,CREAM,BRICK,OCHRE,GLOW='FFEFC9','0B9A8D','075A63','FFE9AE','E8502F','FFA81C','FFC81E'
def rawshan(k,x,y,w,h,n=3): # a wooden bay: cornice, lattice, panels, brackets. Hijazi houses breathe through these
    k.fill([(x+w,y+20),(x+w+34,y+50),(x+w+34,y+h+30),(x+w,y+h)],'141A1D',.55)
    for i in range(n+1): bx=x+14+i*(w-28)/n; k.shape([(bx-9,y+h),(bx+9,y+h),(bx+5,y+h+34),(bx-5,y+h+40)],WOOD2,2.2)
    k.box(x,y,w,h,WOOD,3.2); k.shape([(x-16,y-6),(x+w+16,y-6),(x+w+6,y+16),(x-6,y+16)],WOOD2); m=9; q=w/m; cr=[]
    for i in range(m): cr+=[(x-10+i*(w+20)/m,y-8),(x-10+(i+.5)*(w+20)/m,y-34)]
    k.shape([(x-14,y-6)]+cr+[(x+w+14,y-6)],WOOD,2.4); cw=(w-16)/n
    for i in range(n):
        cx=x+8+i*cw; ph=h*.20; k.box(cx+5,y+24,cw-10,ph,GLOW if (i+int(x))%3 else 'FFD75A',2.2)
        for j in range(1,3): k.line([(cx+5+j*(cw-10)/3,y+24),(cx+5+j*(cw-10)/3,y+24+ph)],2)
        gy=y+34+ph; gh=h*.42; k.box(cx+5,gy,cw-10,gh,WOOD2,2.4); g=11
        k.c.save(); k.c.clipRect(skia.Rect.MakeXYWH(cx+7,gy+2,cw-14,gh-4))
        for u in np.arange(-gh,cw+gh,g): k.line([(cx+u,gy),(cx+u+gh,gy+gh)],1.7,'5FE0C6'); k.line([(cx+u,gy+gh),(cx+u+gh,gy)],1.7,'5FE0C6')
        k.c.restore(); py=gy+gh+10; k.box(cx+5,py,cw-10,y+h-py-10,WOOD,2.2); k.box(cx+15,py+9,cw-30,y+h-py-28,WOOD2,1.8); k.line([(cx+cw/2,py+13),(cx+cw/2-10,(py+y+h-10)/2),(cx+cw/2,y+h-22),(cx+cw/2+10,(py+y+h-10)/2)],1.8,'5FE0C6',True)
    k.hatch([(x+w*.72,y),(x+w,y),(x+w,y+h),(x+w*.80,y+h)],74,8,1.7,a=.7)
def crest(k,x,w,y,c): # stepped parapet
    n=max(3,int(w/56)); s=w/n
    for i in range(n): a=x+i*s; k.shape([(a+3,y),(a+3,y-14),(a+s*.25,y-14),(a+s*.25,y-28),(a+s*.5,y-44),(a+s*.75,y-28),(a+s*.75,y-14),(a+s-3,y-14),(a+s-3,y)],c,2.2)
def shutter(k,x,y,w,h,c,open_=0): k.box(x-8,y-10,w+16,10,CREAM,2.2); k.box(x,y,w,h,GLOW if open_ else c,2.6); k.line([(x+w/2,y),(x+w/2,y+h)],2.4); [k.line([(x+5,y+u),(x+w-5,y+u)],1.5) for u in range(12,int(h)-4,11)] if not open_ else [k.line([(x,y+h*q),(x+w,y+h*q)],2.2) for q in(.33,.66)]; k.box(x-12,y+h,w+24,9,CREAM,2.2)
def house(k,x,y,w,g,c,seed=0): r=random.Random(seed); k.box(x,y,w,g-y,c,3.); k.stones(x,y,w,g-y,c=k.K,a=.45,keep=.4); crest(k,x,w,y,c)
def alley():
    W,H=2300,1320; G_=1100; r=random.Random(4)
    b=Ink(W,H,2); b.c.clear(C('2FB6C6')) # far town, two values
    for i in range(26): x=i*96-40; h=r.randint(330,640); b.box(x,G_-h,r.randint(90,170),h,'1D7FA6',0); [b.box(x+18+34*j,G_-h+40+70*q,14,24,'9BE8E0' if r.random()<.7 else GLOW,0) for j in range(3) for q in range(3) if r.random()<.55]
    b.shape([(1560,G_),(1560,330),(1575,300),(1640,300),(1655,330),(1655,G_)],'16648C',0); P['a_back']=b.done(.09,.7)
    m=Ink(W,H,7) # the street front
    house(m,-60,250,610,G_,'FFE3A0',1); house(m,1735,330,640,G_,'FFDCA0',2)
    rawshan(m,60,420,210,300,2); shutter(m,350,440,100,150,WOOD); shutter(m,350,660,100,150,WOOD); shutter(m,1800,470,110,160,WOOD,1); rawshan(m,1990,450,210,310,2); shutter(m,1800,720,110,150,WOOD)
    m.shape([(80,G_),(80,860),(150,810),(220,860),(220,G_)],WOOD2); m.line([(150,820),(150,G_)],2.6); m.box(330,870,170,230,WOOD2); [m.line([(330,880+18*i),(500,880+18*i)],2) for i in range(12)]
    m.shape([(1800,G_),(1800,900),(1862,850),(1925,900),(1925,G_)],WOOD2); m.line([(1862,860),(1862,G_)],2.6); m.box(2010,880,190,220,WOOD2); [m.line([(2010,890+18*i),(2200,890+18*i)],2) for i in range(12)]
    X=640; Wd=1010; m.box(X,190,Wd,G_-190,WALL,3.4); m.stones(X,190,Wd,560,c='C9922E',keep=.5,a=.8); crest(m,X,Wd,190,WALL); m.box(X-12,186,Wd+24,20,CREAM); m.box(X-10,742,Wd+20,22,CREAM)
    m.hatch([(X+Wd-90,206),(X+Wd,206),(X+Wd,742),(X+Wd-60,742)],80,9,1.8,a=.55); rawshan(m,X+330,300,350,400,3); shutter(m,X+110,290,120,150,WOOD,1); shutter(m,X+110,530,120,150,WOOD); shutter(m,X+790,290,120,150,WOOD); shutter(m,X+790,530,120,150,WOOD,1)
    for i in range(7): x=X+30+i*8; m.line([(x,650+i*9),(x+r.randint(20,60),668+i*11)],1.8,'C9922E')
    # door
    m.box(X+40,770,300,330,CREAM,2.6); m.stones(X+40,770,300,330,c='C9922E',keep=.4); m.shape([(X+100,G_),(X+100,860)]+[(X+190-90*math.cos(a),860-72*math.sin(a)) for a in np.linspace(0,math.pi,18)]+[(X+280,860),(X+280,G_)],WOOD2,3); m.box(X+114,872,72,222,WOOD); m.box(X+194,872,72,222,WOOD)
    for q in(0,80): [m.box(X+124+q,886+66*i,52,52,WOOD2,2) for i in range(3)]
    for a in np.linspace(.15,math.pi-.15,8): m.line([(X+190,860),(X+190-78*math.cos(a),860-60*math.sin(a))],2.2,GLOW)
    m.box(X+84,1086,212,16,CREAM)
    # the shop
    x0=X+390; w=560; m.box(x0,790,w,G_-790,'5A1230',3.2); m.fill([(x0+8,900),(x0+w-8,900),(x0+w-8,G_-6),(x0+8,G_-6)],'C2351F'); 
    for j in range(3):
        m.box(x0+20,930+44*j,w-40,7,WOOD2,1.8); u=x0+34
        while u<x0+w-60: q=r.randint(24,38); m.box(u,930+44*j-q,r.randint(20,30),q,r.choice((OCHRE,CREAM,BRICK,WOOD,'F79A1C')),1.9); u+=r.randint(30,42)
    for i in range(5): # sacks standing open, beans heaped
        cx=x0+58+i*112; sy=G_-4; c=('FFCF6B','F79A1C','FFCF6B','FFE08A','F79A1C')[i]; m.shape([(cx-46,sy),(cx-52,sy-40),(cx-40,sy-84),(cx+40,sy-84),(cx+52,sy-40),(cx+46,sy)],c,2.8); m.shape([(cx-40,sy-84)]+[(cx-40*math.cos(a),sy-84-26*math.sin(a)) for a in np.linspace(.1,math.pi-.1,12)]+[(cx+40,sy-84)],('7A1E1A','35B36A','5A1020','F0A020','7A1E1A')[i],2.4); m.shape([(cx-46,sy-90),(cx+46,sy-90),(cx+42,sy-76),(cx-42,sy-76)],c,2.2); m.hatch([(cx+14,sy-74),(cx+48,sy-74),(cx+48,sy),(cx+18,sy)],70,7,1.5,a=.6)
    bx=x0+w/2; m.line([(bx,905),(bx,960)],2.4); m.line([(bx-60,962),(bx+60,956)],4,OCHRE); [m.line([(bx+s*60,959),(bx+s*78,1000)],1.6) or m.line([(bx+s*60,959),(bx+s*42,1000)],1.6) or m.shape([(bx+s*60-22,1000),(bx+s*60+22,1000),(bx+s*60+12,1012),(bx+s*60-12,1012)],OCHRE,2) for s in(-1,1)]
    m.box(x0-6,790,w+12,56,WOOD2,3); m.text('بُـنٌّ وهَيْـل',x0+w/2,832,44,CREAM,'k') ; n=10; s=w/n
    for i in range(n): a=x0-14+i*(w+28)/n; s=(w+28)/n; m.shape([(a,850),(a+s,850),(a+s*1.0+(i+1-n/2)*3,905),(a+(i-n/2)*3,905)],CREAM if i%2 else BRICK,2.2); m.shape([(a+(i-n/2)*3,905)]+[(a+(i-n/2)*3+(s+3)*(1-math.cos(q))/2,905+16*math.sin(q)) for q in np.linspace(0,math.pi,8)],CREAM if i%2 else BRICK,2)
    # street
    m.fill([(-20,G_),(W+20,G_),(W+20,H+20),(-20,H+20)],'FFC65A'); m.line([(-10,G_),(W+10,G_)],4)
    for j,yy in enumerate((G_+26,G_+62,G_+112,G_+178)):
        m.line([(-10,yy),(W+10,yy)],2.2,'C26A12'); st=60+34*j; [m.line([(u,yy),(u+(u-W/2)*.035,yy+(26,36,50,66)[j]*.95)],1.8,'C26A12',a=.8) for u in np.arange(-20+(st/2 if j%2 else 0),W+40,st)]
    for cx,cy in((560,G_-4),(600,G_-2)): m.shape([(cx-22,cy),(cx-30,cy-46),(cx-14,cy-78),(cx-16,cy-92),(cx+16,cy-92),(cx+14,cy-78),(cx+30,cy-46),(cx+22,cy)],'F07A2A',2.6); m.hatch([(cx+4,cy-80),(cx+30,cy-80),(cx+30,cy),(cx+4,cy)],75,6,1.4,a=.6)
    # handcart
    hx,hy=1660,G_+30; m.disc(hx+60,hy-34,50,None,6); m.disc(hx+60,hy-34,10,BRICK); [m.line([(hx+60,hy-34),(hx+60+46*math.cos(a),hy-34+46*math.sin(a))],3) for a in np.arange(0,6.2,math.pi/4)]; m.shape([(hx-60,hy-96),(hx+190,hy-96),(hx+176,hy-66),(hx-46,hy-66)],BRICK,3); m.line([(hx+186,hy-90),(hx+290,hy-124)],7,WOOD2); m.line([(hx-40,hy-66),(hx-46,hy)],6)
    for a,bb in((0,0),(74,0),(37,-46)): m.shape([(hx-40+a,hy-98+bb),(hx-48+a,hy-124+bb),(hx-30+a,hy-146+bb),(hx+24+a,hy-146+bb),(hx+38+a,hy-122+bb),(hx+30+a,hy-98+bb)],'FFCF6B',2.6)
    # roofs: washing, a cat, wires
    for i,(c,h) in enumerate(((CREAM,70),(BRICK,54),('5FE0C6',80),(CREAM,60))): x=1790+i*92; m.shape([(x,238),(x+60,241),(x+58,238+h),(x+30,244+h),(x+2,236+h)],c,2.2)
    m.line([(1760,286),(1760,226),(1762,232),(2180,240),(2180,286)],2.4); m.shape([(790,146),(784,112),(796,92),(794,72),(802,82),(814,82),(822,72),(820,94),(832,118),(836,146)],'14181C',0); m.line([(834,142),(858,132),(862,106)],5)
    [m.line([(-10,y),(320,y+42),(640,y+34),(1200,y+62),(1650,y+30),(W+10,y+20)],2.2) for y in(150,)]
    P['a_mid']=m.done(.075,.55)
    l=Ink(400,300,3); l.line([(200,0),(200,120)],4); l.shape([(176,118),(224,118),(228,140),(172,140)],'22282B',2.4); l.shape([(172,140),(228,140),(292,206),(108,206)],WOOD2,3.4); l.hatch([(214,140),(230,140),(292,206),(236,206)],50,7,1.7); l.shape([(104,206),(296,206),(290,216),(110,216)],CREAM,2.6); l.disc(200,222,22,'FFF3CF',2.4); P['a_lamp']=l.done(.05,0)
    f=Ink(W,H,9); P['mask']=None
    for n in('a_back','a_mid'): P[n+'_n']=img(night(P[n],'0E1A20' if n=='a_mid' else '2C4A4E','6F9A90' if n=='a_mid' else '6E968D')) if n=='x' else None
    b=P['a_mid'].copy(); d=np.ones((H,W,1),np.float32); d[:,:636]=.74; d[:,1722:]=.74; d[G_:]=.86; b[...,:3]=(b[...,:3]*cv2.GaussianBlur(d,(0,0),1.2)[...,None]).astype(np.uint8); P['a_mid_n']=img(night(b,'04263A','1C9AA6',.14)); P['a_back_n']=img(night(P['a_back'],'052038','0E5E86',.18))

    y=P['a_back'].copy(); y[...,:3]=np.clip(y[...,:3]*.10+np.array([255,186,30])*.92*(.9+.1*(y[...,:3].mean(2,keepdims=True)/150)),0,255); P['a_back']=img(y); q=P['a_mid'].astype(np.float32); q[G_:,:,:3]=np.minimum(q[G_:,:,:3]*[1.12,.86,.42],255); P['a_mid']=img(q.astype(np.uint8))
    P['walk']=[person(cast(walker(i/12),(-1.7,-.05,1.7,7.9),520,-90,2,((-2.2,3.2,1.6,0),)),{'*':'FFB01E',SHIRT:'F8E7BE'}) for i in range(12)]
LX,LY=1180,60
def f1(t,q): # a lamp over an old street. It swings, it catches; the house wakes in colour
    on=0 if q<.9 or .98<q<1.10 or 1.16<q<1.26 else 1; sw=.16*math.exp(-q*.42)*math.sin(q*2.3+.6); k=.86+.05*ss(q/5.5); cx,cy=1150-10*q,690
    def paint(c):
        c.save(); c.translate(960,540); c.scale(k,k); c.translate(-cx,-cy)
        put(c,P['a_back_n'],-20+cx*.12-138,0); put(c,P['a_mid_n']); bx=LX+math.sin(sw)*330; by=LY+math.cos(sw)*250-20; gx=1180+math.sin(sw)*1500; co=beam(bx,by+4,gx,1168,640,64,60)
        wx=2080-175*q; wy=1206; i=int(q*1.75*12)%12; blk,lt,cov=P['walk'][i]; h=cov.shape[0]; z=.62; ww=cov.shape[1]
        def shadow():
            d=(wx-gx)/640; c.save(); c.translate(wx,wy-4); m=skia.Matrix(); m.setAll(z,-d*.95*z,0,0,-.34*z,0,0,0,1); c.concat(m); c.translate(-ww/2,-h); c.drawImage(blk,0,0,_S,skia.Paint(Alphaf=.62)); c.restore()
        if on:
            with lit(c,co): put(c,P['a_back'],-20+cx*.12-138,0); put(c,P['a_mid']); shadow()
            c.drawPath(co,skia.Paint(Color=C('FFD98A',.07),AntiAlias=True))
        put(c,blk,wx-ww*z/2,wy-h*z,z)
        if on:
            with lit(c,co): put(c,lt,wx-ww*z/2,wy-h*z,z)
        c.save(); c.translate(LX,LY-260); c.rotate(-math.degrees(sw)); c.translate(0,260+20); c.drawPath(poly([(-2,-300),(2,-300),(2,40),(-2,40)]),skia.Paint(Color=C('0C1014'),AntiAlias=True)); put(c,P['a_lamp'] if on else P['a_lamp_n'],-200,30); c.restore(); c.restore()
    return Plate(paint)
from plate import _S
L_=(-12,(3.0,1.8,.95,0))
def office(): # a man on the telephone. Evening sun comes through the lattice behind the camera and lands on him and on the wall
    W,H=2100,1200; b=Ink(W,H,21); b.c.clear(C('10181C')); b.fill([(-20,-20),(W+20,-20),(W+20,H),(-20,H)],'0A2A5A'); b.line([(-10,860),(W+10,860)],3,'1C56A8'); [b.line([(-10,870+14*j),(W+10,870+14*j)],1.4,'123F84') for j in range(12)]
    b.box(1560,250,330,470,'0C3570',3,'2A74D0'); [b.box(1582,290+110*j,286,8,'2A74D0',0) for j in range(1,4)]; r=random.Random(3)
    for j in range(4):
        u=1590
        while u<1840: q=r.randint(14,26); z=r.randint(60,88); b.box(u,290+110*(j+1)-z if j<3 else 716-z,q,z,r.choice(('12A08F','2F7DE1','E8502F','FFA81C')),1.6,'0D1417'); u+=q+r.randint(0,5)
    P['o_wall']=img(b.done(.08,.4))
    sh=[(230,150),(980,60),(1130,800),(380,890)]; g=Ink(W,H,22,1.); A_=np.array(sh,float); at=lambda u,v:tuple((A_[0]*(1-u)+A_[1]*u)*(1-v)+(A_[3]*(1-u)+A_[2]*u)*v)
    n=6 # the lattice, thrown on the wall: light squares between dark wood
    for i in range(3):
        for j in range(3):
            u0,v0=i/3+.012,j/3+.014; du,dv=1/3-.024,1/3-.028
            if j==0: g.fill([at(u0,v0),at(u0+du,v0),at(u0+du,v0+dv),at(u0,v0+dv)],OCHRE,off=(0,0)); continue
            for a in range(n):
                for e in range(n): cu,cv=u0+du*(a+.5)/n,v0+dv*(e+.5)/n; h=.40; g.fill([at(cu-du*h/n,cv),at(cu,cv-dv*h/n),at(cu+du*h/n,cv),at(cu,cv+dv*h/n)],OCHRE,off=(0,0)); 
    P['o_light']=img(g.done(.10,.8))
    P['o_man']=person(cast(bisht_phone(),(-2.4,3.4,2.4,8.1),1150,L_[0],5,(L_[1],)),{'*':'C4283A',SHIRT:'FFF0C4',shade.THING:'FFC21A',TRIM:'0B9A8D',TIE:'05080A'},black='05080A',thr={SHIRT:.22,CLOTH:.5,shade.THING:.25})[:2]
    d=Ink(W,520,23); d.shape([(-20,120),(W+20,120),(W+20,540),(-20,540)],'0A0F12',0); d.line([(-10,120),(W+10,120)],5,OCHRE); d.line([(-10,136),(W+10,136)],1.8,'B8741A')
    x,y=560,118; d.shape([(x-150,y),(x-138,y-40),(x-84,y-120),(x+84,y-120),(x+138,y-40),(x+150,y)],'0C1114',3,'FFB01E'); d.shape([(x-150,y),(x-138,y-40),(x-84,y-120),(x-40,y-120),(x-84,y-40),(x-92,y)],'FFB01E',0); d.shape([(x-96,y-120),(x-90,y-146),(x-66,y-146),(x-60,y-124),(x+60,y-124),(x+66,y-146),(x+90,y-146),(x+96,y-120)],'0C1114',3,'FFB01E')
    # a cup, two ledgers, a pen in its stand
    x=1050; d.shape([(x-34,58),(x+34,58),(x+24,112),(x-24,112)],'FFE08A',2.6); d.hatch([(x+4,58),(x+34,58),(x+24,112),(x+8,112)],80,5,1.8); d.shape([(x-52,112),(x+52,112),(x+38,121),(x-38,121)],'FFA81C',2.4)
    d.shape([(170,118),(370,118),(370,88),(170,88)],'C4283A',2.6); d.shape([(190,88),(356,88),(356,62),(190,62)],'0B9A8D',2.6); d.line([(200,75),(350,75)],1.6,'FFE08A'); d.line([(180,104),(362,104)],1.6,'FFE08A'); P['o_desk']=img(d.done(.07,.5))
    k=Ink(170,170,24); k.disc(85,85,76,'FFC21A',3); k.disc(85,85,30,'F6E3B4',2.4)
    for i in range(10): a=math.radians(-60-i*28); k.disc(85+55*math.cos(a),85+55*math.sin(a),10.5,'0C1114',1.8)
    P['o_dial']=img(k.done(.06,.3))
def f2(t,q):
    k=1.0+.018*q; back=250*(1-ss(clamp((q-.15)/1.5)))-0; back=back if q<1.7 else 190*(1-ss(clamp((q-2.35)/1.15))) if q>2.35 else 190*ss(clamp((q-1.75)/.5))
    def paint(c):
        c.save(); c.translate(960,540); c.scale(k,k); c.translate(-960,-540); put(c,P['o_wall'],-90+4*q,-40); put(c,P['o_light'],-90+7*q,-40)
        for im in P['o_man']: put(c,im,760-5*q,-30)
        put(c,P['o_desk'],-80-9*q,836); X,Y=560-80-9*q,836+58; c.save(); c.translate(X,Y); c.scale(1,.86); c.rotate(back); c.translate(-85,-85); put(c,P['o_dial']); c.restore()
        px,py=1096-9*q,820; K_=skia.Paint(Color=C('05080A'),AntiAlias=True) # the cord, and the steam of the cup
        for s in range(3): 
            z=(q*.28+s/3)%1; w=[(1050-80-9*q+math.sin(z*5+s*2+u*3)*9*(u+.2)+(s-1)*9,836+52-u*110) for u in np.linspace(max(0,z-.35),z,40)]; c.drawPath(poly(w,False),skia.Paint(Color=C('FFE08A',.55*math.sin(math.pi*z)),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=4,StrokeCap=skia.Paint.kRound_Cap))
        c.restore()
    return Plate(paint)
LINE='كم يبقى للمزارع من ثمن الفنجان؟'
def machine(): # an Arabic typewriter, square on. The carriage carries the paper; the word is struck at the middle
    W,H=2000,1160; b=Ink(W,H,31); b.c.clear(C(OCHRE)); b.fill([(-20,940),(W+20,940),(W+20,H+20),(-20,H+20)],'F2751A'); b.line([(-10,940),(W+10,940)],3); P['t_back']=img(b.done(.10,.9))
    p=Ink(1240,900,32); p.shape([(20,20),(1220,14),(1224,890),(16,890)],'F4E8CB',3); [p.line([(60,y),(1180,y)],1.2,'D8C69C',a=.5) for y in range(120,880,74)]; P['t_paper']=img(p.done(.05,.25))
    r=Ink(1720,190,33); r.shape([(60,50),(1660,50),(1660,140),(60,140)],'0B2A4A',3.4); r.hatch([(60,96),(1660,96),(1660,140),(60,140)],90,9,2,a=.8); [r.shape([(a,62),(a+44,56),(a+44,134),(a,128)],'2F7DE1',2.6) for a in(14,1662)]; [r.line([(a+4+7*j,60),(a+4+7*j,130)],1.6) for a in(14,1662) for j in range(6)]
    P['t_roll']=img(r.done(.05,.4)); g=Ink(1720,60,34); g.box(80,20,1560,16,'FFE3A0',2.6); [g.line([(100+15.2*i,20),(100+15.2*i,28 if i%5 else 34)],1.5) for i in range(101)]; [g.box(a,8,64,40,'14181C',2.4) for a in(420,1240)]; P['t_bar']=img(g.done(.04,.2))
    m=Ink(W,760,35); T='0B9A8D'; D_='075A63' # the body
    m.shape([(330,120),(640,120),(700,210),(800,262),(1000,280),(1200,262),(1300,210),(1360,120),(1670,120),(1720,210),(1740,430),(1800,740),(200,740),(260,430),(280,210)],T,4); m.shape([(640,120),(700,210),(800,262),(1000,280),(1200,262),(1300,210),(1360,120),(1290,96),(710,96)],'14181C',3.2)
    for i in range(41): a=math.radians(180*(i+.5)/41); ca,sa=math.cos(a),math.sin(a); m.line([(1000-128*ca,112+62*sa),(1000-306*ca,104+158*sa)],3.6,'E9FBFF' if i%2 else '7FD4E8')
    m.shape([(1000-126*math.cos(a),110+60*math.sin(a)) for a in np.linspace(0,math.pi,24)],'FFE3A0',2.8); [m.disc(x,y,6,'7FD4E8',1.8) for x,y in((910,126),(1090,126),(1000,156))]
    m.hatch([(1560,130),(1668,130),(1716,210),(1738,430),(1790,730),(1640,730)],76,9,2.1,a=.75); m.hatch([(262,430),(330,430),(300,735),(204,735)],100,10,1.8,a=.5); m.line([(300,300),(330,180),(420,150),(590,150)],6,'5FE0C6',a=.9)
    m.box(800,300,400,54,D_,2.6); m.text('سرديّـة',1000,338,34,'FFE9AE','k'); m.shape([(300,392),(1700,392),(1752,716),(248,716)],'14181C',3)
    P['t_body']=img(m.done(.07,.7)); s=Ink(170,170,36); s.disc(85,85,74,'E8502F',3.4); s.disc(85,85,56,'FF7A4A',2); s.disc(85,85,17,'FFE3A0',2.6); [s.line([(85+24*math.cos(a),85+24*math.sin(a)),(85+50*math.cos(a),85+50*math.sin(a))],3) for a in np.arange(0,6.2,math.pi/3)]; P['t_spool']=img(s.done(.06,.3))
    rows=('ضصثقفغعهخحج','شسيبلاتنمكط','ئءؤرىةوزظدذ'); K_={}
    for j,row in enumerate(rows):
        for i,ch in enumerate(reversed(row)): K_[ch]=(1000+(i-(len(row)-1)/2)*(112+7*j)+(-18,8,24)[j],452+78*j)
    P['t_keys']={}; P['t_pos']=K_
    for n,ch in enumerate(K_): o=Ink(96,100,40+n); o.disc(48,54,38,'0A0D0F',0,34); o.disc(48,46,38,'FFE3A0',2.4,34); o.disc(48,44,31,'F6E9C8' if n%7 else '5FE0C6',2,27); o.text(ch,48,54,30,'14181C','k'); P['t_keys'][ch]=img(o.done(.04,.2))
    o=Ink(760,60,90); o.shape([(20,8),(740,8),(752,46),(8,46)],'F6E9C8',2.8); P['t_space']=img(o.done(.05,.2)); P['t_text'],P['t_w']=text_path(LINE,0,0,58,'s',1.)
    base=[]; w=0 # where the carriage stands after each letter
    for i in range(len(LINE)+1): base.append(typo.width(LINE[:i],58,'s') if i else 0)
    P['t_adv']=base
def f3(t,q):
    a0,rate=.35,9.6; n=(q-a0)*rate; i=int(clamp(n,0,len(LINE))); fr_=n-i if 0<=n<len(LINE) else 1.; ch=LINE[min(i,len(LINE)-1)]; adv=P['t_adv']; hit=0<=n<len(LINE); e=ss(clamp((fr_-.45)/.5)); done_=i+(1 if hit and fr_>.45 else 0); x=adv[min(i,len(LINE))]*(1-e)+adv[min(i+1,len(LINE))]*e if hit else adv[i]
    rest=ss(clamp((q-a0-len(LINE)/rate-.15)/.5)); x=x*(1-rest)+P['t_w']*.5*rest # typed: the carriage comes back, the whole line stands in the middle
    ch={'أ':'ا','إ':'ا','آ':'ا','؟':'ظ'}.get(ch,ch); k=1.02+.012*q; jolt=(1.6*(1-abs(fr_-.45)/.12) if hit and abs(fr_-.45)<.12 and ch!=' ' else 0)
    def paint(c):
        c.save(); c.translate(960,560); c.scale(k,k); c.translate(-1000,-600+jolt); put(c,P['t_back']); ox=x-P['t_w']*.5; base=404
        put(c,P['t_roll'],140+ox,330); put(c,P['t_paper'],380+ox,-330+jolt) ; c.save(); c.clipRect(skia.Rect.MakeLTRB(994 if rest<=0 else 0,0,2100,470)); tx=1000+x; c.translate(tx,base); K1=skia.Paint(Color=C('1A1E22',.94),AntiAlias=True); c.drawPath(P['t_text'],K1); c.restore()
        put(c,P['t_bar'],140+ox,424); put(c,P['t_roll'],140+ox,448); 
        for s in(-1,1): c.save(); c.translate(1000+s*500,524); c.scale(1,.80); c.rotate(x*.55); c.translate(-85,-85); put(c,P['t_spool']); c.restore()
        put(c,P['t_body'],0,400)
        if hit and ch!=' ': # the type bar flies up and falls back
            u=max(0,1-abs(fr_-.45)/.42); j=(ord(ch)*7)%41; a=math.radians(180*(j+.5)/41); x0,y0=1000-150*math.cos(a),400+112+74*math.sin(a); x1,y1=1000-300*math.cos(a)*(1-u),400+104+150*math.sin(a)*(1-u)-(98*u); c.drawPath(poly([(x0-6,y0),(x0+6,y0),(x1+5,y1),(x1-5,y1)]),skia.Paint(Color=C('E9E2C6'),AntiAlias=True)); c.drawPath(poly([(x1-11,y1-13),(x1+11,y1-13),(x1+9,y1+9),(x1-9,y1+9)]),skia.Paint(Color=C('14181C'),AntiAlias=True))
        for h,(kx,ky) in P['t_pos'].items(): put(c,P['t_keys'][h],kx-48,400+ky-54+(15*max(0,1-abs(fr_-.40)/.45) if hit and h==ch else 0))
        put(c,P['t_space'],620,400+680-(0)+(12*max(0,1-abs(fr_-.40)/.45) if hit and ch==' ' else 0)); c.restore()
    return Plate(paint)
def deed(): # the hand that signs
    W,H=2100,1200; b=Ink(W,H,51); b.c.clear(C('3A0F2A')); [b.line([(-10,60+118*i),(W+10,40+118*i)],2.4,'24081A') for i in range(11)]; [b.line([(b.r.randint(0,1800),20+j*31),(b.r.randint(1800,2100),16+j*31)],1.3,'6A1A3A') for j in range(38)]
    P_=[(120,90),(1520,20),(1700,1190),(240,1260)]; b.fill([(x+26,y+30) for x,y in P_],'0E0806',.6); b.shape(P_,'FFE39A',3.4); R=random.Random(8)
    for i in range(7):
        y=250+62*i; x1=1440+i*9; x0=330 if i<6 else 900; u=x1
        while u>x0: q=R.randint(34,120); b.line([(u,y-u*.045+40),(u-q,y-(u-q)*.045+40)],5,'7A2A3A',a=.85); u-=q+22
    p,w=text_path('عقد شراء بنّ',0,0,74,'k',.5); b.c.save(); b.c.translate(860,178); b.c.rotate(-2.8); b.c.drawPath(p,b.pt('3A0F2A')); b.c.restore(); b.line([(300,232),(1400,176)],4,'3A0F2A')
    b.line([(380,905),(1010,874)],3,'7A2A3A'); P['d_back']=img(b.done(.08,.6))
    im=person(cast(writing_hand(Body()),(-1.5,-.45,3.3,2.6),980,0,14,((-1.6,2.4,1.5,0),)),{'*':'0B9A8D',SHIRT:'FBEFD2',TRIM:'FBEFD2',shade.THING:'E8502F'},black='0B0A0B'); P['d_hand']=im[:2]
    ys,xs=np.nonzero(im[2]>.5); j=np.argmax(ys-xs*1.0+0*ys); tip=None; m=im[2]>.5; col=np.flatnonzero(m.any(0))[0]; P['d_tip']=(col+3,int(np.flatnonzero(m[:,col:col+8].any(1)).mean()))
    u=np.linspace(0,1,260); X=960-520*u+34*np.sin(u*26); Y=880-70*np.sin(u*26+1.1)*np.exp(-2.2*u)*(1-.3*u)-20*np.sin(u*9)+16*u; tail=np.linspace(0,1,70); X=np.r_[X,440+470*tail]; Y=np.r_[Y,Y[-1]+(46*np.sin(tail*math.pi*.9)+8*tail)]; P['d_way']=np.stack([X,Y],1)
def f4(t,q):
    w=P['d_way']; u=ss(clamp((q-.35)/2.1)); i=int(u*(len(w)-1)); x,y=w[i]; lift=ss(clamp((q-2.55)/.7)); k=1.04+.02*q
    def paint(c):
        c.save(); c.translate(960,540); c.scale(k,k); c.translate(-960,-540); put(c,P['d_back'],-60,-60)
        if i>2: d=np.gradient(w[:i+1],axis=0); s=np.hypot(*d.T); n=np.stack([-d[:,1],d[:,0]],1)/(s[:,None]+1e-6); W_=(3.1+2.0*np.clip(d[:,1]/(s+1e-6),-1,1))*np.clip(np.arange(i+1)/8,.3,1); c.drawPath(poly(np.vstack([w[:i+1]+n*W_[:,None],(w[:i+1]-n*W_[:,None])[::-1]])),skia.Paint(Color=C('16203A'),AntiAlias=True))
        tx,ty=P['d_tip']; hx,hy=x+90*lift-tx,y-46*lift-ty; c.save(); p=skia.Paint(Alphaf=.42,ColorFilter=skia.ColorFilters.Blend(C('1A0F08'),skia.BlendMode.kSrcIn)); c.translate(x+90*lift+18+30*lift,y+14+20*lift); c.scale(1,.80); c.skew(-.22,0); c.drawImage(P['d_hand'][0],-tx,-ty,_S,p); c.restore()
        for im in P['d_hand']: put(c,im,hx,hy)
        c.restore()
    return Plate(paint)
GRAIN,GRAIN2,NAVY='FFC21A','F59A0C','0A2350'
def folk(name,body,h,col,yaw=-90,box=(-1.9,-.1,1.9,8.0),L=(-1.8,3.4,1.9,0)): P[name]=person(cast(body,box,h*2,yaw,1,(L,)),col,black='07090F',speck=420)[:2]
def stand(c,name,x,y,z=1.,flip=False,black=1.): # x = middle of the body, y = the soles
    z=z/2
    for im in P[name]: c.save(); c.translate(x,y); c.scale(-z if flip else z,z); c.translate(-im.width()/2,-im.height()*(1-.1/8.1)); c.drawImage(im,0,0,_S,skia.Paint(Alphaf=1.)); c.restore()
def crew():
    W_={'*':'FFF0C4',TRIM:'E8502F',HAT:'E8502F',shade.THING:GRAIN,TIE:'2F7DE1',SHIRT:'FFF0C4'}
    for i in range(12): folk(f'carry{i}',worker_(i/12,'sack'),300,W_)
    for i in range(12): folk(f'go{i}',worker_(i/12),300,{**W_,'*':'5FE0C6'})
    folk('reach',worker_(0,None,'reach'),300,{**W_,'*':'FF8A3C'}); folk('buyer',walker(.02),300,{'*':'FFF0C4',SHIRT:'FFF0C4'}); folk('clerk',walker(.02,'coat'),300,{'*':'C4283A',SHIRT:'FFF0C4',HAT:'C4283A'})
    P['boss']=person(cast(bisht_phone(),(-2.4,3.4,2.4,8.1),330,-12,5,((3.0,1.8,.95,0),)),{'*':'C4283A',SHIRT:'FFF0C4',shade.THING:GRAIN,TRIM:'0B9A8D',TIE:'07090F'},black='07090F',thr={SHIRT:.22,CLOTH:.5,shade.THING:.25})[:2]
def grainfill(c,P_,seed=1,a=1.): # a body of grain: flat gold, a darker print of kernels
    p=poly(P_); c.drawPath(p,skia.Paint(Color=C(GRAIN,a),AntiAlias=True)); c.save(); c.clipPath(p,True); c.drawImage(P['kern'],0,0,_S); c.restore(); c.drawPath(p,skia.Paint(Color=C('14181C'),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=3,StrokeJoin=skia.Paint.kRound_Join))
def stream(c,x0,y0,x1,y1,w,t,on=1.): # falling grain: a gold ribbon with dashes running down it
    if on<=0: return
    n=16; u=np.linspace(0,1,n); X=x0+(x1-x0)*np.minimum(1,u*1.5)*1.; Y=y0+(y1-y0)*u**1.35; w=w*on; c.drawPath(poly(np.vstack([np.stack([X-w/2*(1-.2*u),Y],1),np.stack([X+w/2*(1-.2*u),Y],1)[::-1]])),skia.Paint(Color=C(GRAIN),AntiAlias=True)); pt=skia.Paint(Color=C(GRAIN2),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=max(1.5,w*.10),StrokeCap=skia.Paint.kRound_Cap)
    for k in range(9): z=(t*2.6+k*.37)%1; a=np.interp([z,min(1,z+.07)],u,X); b=np.interp([z,min(1,z+.07)],u,Y); o=((k*7)%5-2)*w*.17; c.drawLine(float(a[0]+o),float(b[0]),float(a[1]+o),float(b[1]),pt)
SX=(905,1115,1325); SW,ST,SB=186,330,800; GY=930
def silos(): # the plant cut open from the side, as a child would open a doll's house and an engineer would draw it
    W,H=2100,1200; k=Ink(W,H,61,.8); [k.line([(x,y),(x+k.r.uniform(3,7),y+k.r.uniform(4,8))],3,GRAIN2,taper=.8) for x in range(0,W,13) for y in range(k.r.randint(0,6),H,17)]; P['kern']=img(k.done(0,0))
    b=Ink(W,H,62); b.c.clear(C('2FC1D6')); b.disc(330,250,104,'FF8A3C',0); 
    for x,y,s in((620,170,1.),(1770,210,1.2),(120,120,.8)): b.shape([(x-90*s,y+18*s),(x-70*s,y-10*s),(x-30*s,y-16*s),(x-6*s,y-44*s),(x+38*s,y-34*s),(x+52*s,y-8*s),(x+96*s,y+2*s),(x+100*s,y+18*s)],'FFF0C4',2.4)
    b.shape([(-20,GY),(-20,640),(160,600),(380,640),(640,700),(700,GY)],GRAIN,3); [b.line([(300-(300-x)*.25,620+abs(300-x)*.05),(x,GY)],3,GRAIN2) for x in range(-300,760,52)]
    for x in range(-10,560,34): y=640+ (x-170)**2*.0002+b.r.uniform(-6,10); b.line([(x,y+30),(x+2,y-26)],2.4,'C26A12'); [b.fill([(x+2,y-26+q*8),(x+2+s*11,y-34+q*8),(x+2+s*3,y-20+q*8)],'FFE08A') for q in range(4) for s in(-1,1)]
    b.shape([(-20,GY),(W+20,GY),(W+20,H+20),(-20,H+20)],'5B2A86',4); [b.hatch([(x,GY+4),(x+240,GY+4),(x+240,H),(x,H)],35,26,2.2,'42206A',a=.8) for x in range(-20,W,240)]
    P['s_back']=img(b.done(.06,.5)); m=Ink(W,H,63); K='0B9A8D'
    m.shape([(470,GY-2),(690,GY-2),(610,1060),(560,1060)],NAVY,4); [m.line([(490+22*i,GY-2),(490+22*i,GY+10)],4) for i in range(9)] # the pit under the truck
    m.shape([(560,1040),(770,1040),(770,1096),(560,1096)],NAVY,3.6); m.box(720,150,76,946,NAVY,4); m.box(700,110,116,60,K,3.6) # the lift
    m.shape([(796,180),(1440,180),(1440,240),(796,240)],K,3.8); [m.box(824+62*i,194,40,30,'FFC21A',2.2) for i in range(10)]; m.line([(790,176),(1446,176)],4)
    for x in SX: # three silos, front wall removed
        m.shape([(x-SW/2,ST),(x-SW/2,SB-110),(x-26,SB),(x-26,SB+34),(x+26,SB+34),(x+26,SB),(x+SW/2,SB-110),(x+SW/2,ST),(x,ST-66)],NAVY,0); 
        m.shape([(x-SW/2-13,ST-4),(x,ST-80),(x+SW/2+13,ST-4),(x+SW/2+13,ST+14),(x,ST-58),(x-SW/2-13,ST+14)],'E8502F',3); m.box(x-15,240,30,40,K,3)
        for s in(-1,1): m.shape([(x+s*SW/2,ST),(x+s*(SW/2+13),ST),(x+s*(SW/2+13),SB-106),(x+s*38,SB+4),(x+s*26,SB),(x+s*SW/2,SB-110)],'FFE9AE',3); m.line([(x+s*(SW/2+6),SB-96),(x+s*(SW/2+6),GY)],11,'E8502F'); m.line([(x+s*(SW/2+11),SB-96),(x+s*(SW/2+11),GY)],2.2)
        [m.line([(x-SW/2+6,y),(x-SW/2+30,y)],2.4,'5FE0C6') for y in range(ST+40,SB-120,48)]
    m.shape([(SX[2]+26,SB+20),(1560,640+40),(1560,714),(SX[2]+26,SB+58)],K,0) if False else None
    m.shape([(1430,150),(1720,150),(1720,470),(1430,470)],'FFE9AE',4); m.shape([(1410,150),(1575,70),(1740,150)],'E8502F',4); m.box(1456,206,238,196,'0A3570',4); m.box(1446,402,258,16,K,3); m.stones(1430,418,290,50,c='C9922E',keep=.6); [m.line([(x,470),(x,GY)],13,K) for x in(1452,1700)]; [(m.line([(1452,y),(1700,y+120)],5,K),m.line([(1700,y),(1452,y+120)],5,K)) for y in(490,)] # his window over everything
    m.shape([(SX[2]+20,SB+6),(SX[2]+58,SB-18),(1500,SB-120),(1530,SB-120),(1530,SB-70),(1512,SB-70),(1500,SB-88),(SX[2]+60,SB+34),(SX[2]+26,SB+34)],K,0) if False else None
    for s,(x,t) in(('lo',(170,'رخيص')),('hi',(1905,'غالٍ'))): # two boards carry the whole business
        m.line([(x,560),(x,GY)],12,'C2351F'); m.box(x-118,340,236,226,'FFF0C4',4); m.text(t,x,404,54,'14181C','k'); bars=(66,52,38,26) if s=='lo' else (22,42,66,96); bars=bars
        [m.box(x-92+48*i,544-h_,36,h_,'2F7DE1' if s=='lo' else 'E8502F',2.6) for i,h_ in enumerate(bars)]
    P['s_mid']=img(m.done(.05,.45))
    f=Ink(560,330,64) # the farmer's truck, tipping bed drawn apart
    f.shape([(20,230),(20,120),(60,60),(150,60),(170,120),(170,230)],'E8502F',4); f.shape([(44,126),(74,78),(138,78),(146,126)],'9BE8E0',3); f.box(170,204,330,26,'14181C',3); [ (f.disc(x,250,44,'14181C',3),f.disc(x,250,20,'FFE3A0',3)) for x in(98,400)]; f.disc(26,176,11,'FFE9AE',2.6); P['truck']=img(f.done(.05,.4))
    f=Ink(400,190,65); f.shape([(16,30),(384,30),(370,168),(30,168)],'2F7DE1',4); [f.line([(60+56*i,36),(62+54*i,164)],3) for i in range(6)]; P['bed']=img(f.done(.05,.4))
    f=Ink(460,330,66); f.shape([(16,46),(444,46),(404,214),(56,214)],NAVY,0); [f.shape([(a,30),(b_,30),(d_,226),(e_,226)],'E8502F',3.4) for a,b_,d_,e_ in((6,30,70,44),(430,454,416,390))]; f.shape([(40,206),(420,206),(414,244),(46,244)],'E8502F',3.6); [(f.disc(x,272,34,'14181C',3),f.disc(x,272,14,'FFE3A0',2.6)) for x in(96,166,296,366)]; f.line([(0,238),(46,238)],9); f.line([(414,238),(460,238)],9); P['wag']=img(f.done(.05,.4))
def f5(t,q): # cheap at harvest, stored, dear in winter: one picture, read right along the gold
    pour=ss(clamp((q-.3)/.5))*(1-ss(clamp((q-2.9)/.4))); up=clamp((q-.6)/2.6); tilt=-17*ss(clamp((q-.1)/.7))*(1-.0*q); out=ss(clamp((q-3.5)/.3))*(1-ss(clamp((q-5.7)/.3))); sold=clamp((q-3.6)/2.2); go=max(0,q-6.05); tr=60*go*go*2.2
    k=1.0+.010*q
    def paint(c):
        c.save(); c.translate(960,600); c.scale(k*.945,k*.945); c.translate(-1035,-660); put(c,P['s_back']); put(c,P['s_mid'])
        lv=(.74,.12+.62*up,.90-.62*sold) # how full each one is
        for x,l_ in zip(SX,lv):
            top=SB-l_*(SB-ST-20); w=SW/2-3; f=lambda y:w if y<SB-110 else 24+(w-24)*(SB-y)/110; hp=20 if x!=SX[2] else -26*(sold>0)*(1-.3*sold)
            grainfill(c,[(x-f(top),top+8),(x-f(top)*.4,top-hp*.4),(x,top-hp),(x+f(top)*.4,top-hp*.4),(x+f(top),top+8)]+([(x+w,SB-110)] if top<SB-110 else [])+[(x+24,SB),(x+24,SB+30),(x-24,SB+30),(x-24,SB)]+([(x-w,SB-110)] if top<SB-110 else []))
        stream(c,SX[1],250,SX[1],SB-lv[1]*(SB-ST-20),30,t,pour if q>.9 else 0)
        for i in range(17): # buckets climb, grain in each
            y=1080-((i*58+q*230)%940); p=skia.Paint(Color=C('E8502F'),AntiAlias=True); c.drawPath(poly([(734,y),(782,y),(774,y+26),(742,y+26)]),p)
            if pour>0 or up<1 and q>.6: c.drawPath(poly([(736,y+1),(747,y-10),(769,y-10),(780,y+1)]),skia.Paint(Color=C(GRAIN),AntiAlias=True))
        # truck
        tx=300; c.save(); c.translate(tx+470,GY-88); 
        c.restore(); put(c,P['truck'],tx-60,GY-294); c.save(); c.translate(tx+430,GY-92); c.rotate(-tilt); left=1-up; c.translate(-376,-170)
        if left>.03: grainfill(c,[(24,40),(120,40-54*left),(250,40-50*left),(376,40-10*left),(372,70),(30,70)])
        put(c,P['bed']); c.restore(); stream(c,tx+430,GY-86,585,1040,40,t,pour)
        if up>0 and q<3.5: grainfill(c,[(566,1090),(572,1058),(640,1048),(722,1070),(722,1090)])
        # railway and wagons
        c.drawPath(poly([(1490,GY-4),(2140,GY-4),(2140,GY+8),(1490,GY+8)]),skia.Paint(Color=C('14181C'),AntiAlias=True))
        for j in(1,0):
            wx=1500+470*j+tr; put(c,P['wag'],wx,GY-306)
            h_=(sold if j==0 else 1.); 
            if h_>.02: b_=GY-306+208; t_=b_-150*h_; s=(208-46-150*h_)/168.; lx=lambda y:wx+16+40*((y-(GY-306)-46)/168); rx=lambda y:wx+444-40*((y-(GY-306)-46)/168); grainfill(c,[(lx(t_)+4,t_),(wx+150,t_-22*h_),(wx+300,t_-22*h_),(rx(t_)-4,t_),(rx(b_)-3,b_),(lx(b_)+3,b_)])
        pipe=[(SX[2]-22,SB+26),(SX[2]+22,SB+26),(1640,700),(1700,700),(1700,740),(1652,740),(SX[2]+22,SB+66),(SX[2]-22,SB+66)]
        c.drawPath(poly(pipe),skia.Paint(Color=C('0B9A8D'),AntiAlias=True)); c.drawPath(poly(pipe),skia.Paint(Color=C('14181C'),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=3.4)); stream(c,1676,738,1676,GY-110-120*sold,34,t,out)
        # people: the farmer, the man on the valve, the one who decides
        stand(c,'buyer',62,GY+4,.62); stand(c,f'go{int(q*1.7*12)%12}' if q<3.0 else 'reach',min(1455,960+165*q),GY+4,.60,True)
        c.save(); c.clipRect(skia.Rect.MakeXYWH(1458,208,234,192)); [put(c,im,1456,206,.66) for im in P['boss']]; c.restore(); c.restore()
        for a,z,s_ in((.35,2.5,'يشتري وقت الحصاد'),(2.75,4.1,'يخزّن'),(4.35,7.2,'ويبيع حين يغلو السعر')): caption(c,s_,q,a,z)
    return Plate(paint)
def caption(c,s,q,a,z,x=960,y=1010):
    if not a<q<z: return
    k=ss(clamp((q-a)/.22))*ss(clamp((z-q)/.18)); p,w=text_path(s,x,y,62,'k'); c.save(); c.translate(0,26*(1-k)); c.drawPath(poly([(x-w/2-38,y-66),(x+w/2+34,y-70),(x+w/2+40,y+32),(x-w/2-34,y+28)]),skia.Paint(Color=C('0B0D12',k),AntiAlias=True)); c.drawPath(p,skia.Paint(Color=C('FFF0C4',k),AntiAlias=True)); c.restore()
RX=(150,790,1330,1950); FY=(170,540,980) # a store, front wall off: three doors of one trade below, three rooms above
def store_():
    W,H=2100,1200; b=Ink(W,H,71); b.c.clear(C('FF8A3C')); b.disc(1760,150,120,'FFE08A',0); b.shape([(-20,980),(W+20,980),(W+20,H+20),(-20,H+20)],'6A1A5A',4); [b.line([(-10,1010+34*i),(W+10,1010+34*i)],2.4,'4A0F42') for i in range(6)]
    cols=(('2F7DE1','E84A6A','0B9A8D'),('0B9A8D','2F7DE1','E8502F')); 
    b.shape([(100,176),(1050,40),(2000,176)],'0A2350',5); [b.line([(1050+s*u,50+u*.143),(1050+s*u,176)],3,'2F7DE1') for s in(-1,1) for u in range(0,900,60)]
    for j in range(2):
        for i in range(3): b.box(RX[i],FY[j],RX[i+1]-RX[i],FY[j+1]-FY[j],cols[j][i],0)
    for i in range(4): b.box(RX[i]-13,170,26,810,'FFE9AE',3.6)
    b.box(100,160,1900,26,'FFE9AE',3.6); b.box(137,528,820,24,'FFE9AE',3.6); b.box(1096,528,867,24,'FFE9AE',3.6); b.box(100,972,1900,22,'14181C',0)
    def sk(x,y,z=1.,c=GRAIN): b.shape([(x-46*z,y),(x-54*z,y-18*z),(x-48*z,y-44*z),(x-20*z,y-50*z),(x+24*z,y-50*z),(x+48*z,y-44*z),(x+54*z,y-18*z),(x+46*z,y)],c,3); b.line([(x-30*z,y-28*z),(x+28*z,y-26*z)],2,'C26A12')
    P['sk']=1
    for r in range(6): [sk(214+103*k+(51 if r%2 else 0),526-48*r) for k in range(5 if r%2==0 else 4)] if r<6 else None # above left: the hoard
    b.line([(1026,186),(1026,206)],8); b.disc(1026,222,20,'E8502F',3) # pulley
    b.box(1780,250,130,278,'5A1230',3); [b.box(1790+ (u%4)*28,262+66*(u//4),22,52,('FFC21A','2F7DE1','FFF0C4','E8502F')[(u*3)%4],2) for u in range(16)]; b.shape([(1404,220),(1560,220),(1560,350),(1404,350)],'FFF0C4',3); b.line([(1420,330),(1450,306),(1480,316),(1510,268),(1544,240)],6,'E8502F') # his office: the price climbs on the wall
    b.shape([(165,560),(430,560),(430,972),(165,972)],'FF8A3C',3.4); b.shape([(165,972),(165,760),(300,760),(352,836),(352,972)],'E8502F',3.6) if False else None
    b.box(-10,790,250,150,'E8502F',4); [b.line([(20+44*i,794),(20+44*i,936)],3) for i in range(5)]; [(b.disc(x,950,38,'14181C',3),b.disc(x,950,16,'FFE3A0',2.6)) for x in(60,180)]; [sk(60+104*k,790-48*r) for r in range(2) for k in range(2-r)]
    b.box(1010,958,250,16,'14181C',0); b.shape([(1150,958),(1170,640),(1210,640),(1230,958)],'FFE9AE',3.4); b.disc(1190,636,72,'FFF0C4',4); [b.line([(1190+54*math.cos(a),636+54*math.sin(a)),(1190+64*math.cos(a),636+64*math.sin(a))],3) for a in np.linspace(math.pi,2*math.pi,9)]; b.shape([(980,934),(1160,934),(1160,958),(980,958)],'E8502F',3.4) # scale
    b.box(1500,820,270,152,'FFE9AE',4); [b.box(1514+84*i,836,72,120,'0B9A8D',2.6) for i in range(3)]; b.box(1486,800,298,22,'5A1230',3.4); n=8; s=(1950-1344)/n
    [b.shape([(1344+s*i,552),(1344+s*(i+1),552),(1344+s*(i+1),606),(1344+s*(i+.5),626),(1344+s*i,606)],'FFF0C4' if i%2 else 'E84A6A',2.8) for i in range(n)]
    for j in range(2):
        b.box(1370,690+0*j-0,0,0,None,0) if False else None
    b.box(1540,730,190,10,'5A1230',2.4); [b.box(1550+34*i,686,24,44,('0B9A8D','FFF0C4','2F7DE1')[i%3],2.4) for i in range(5)]
    P['w_all']=img(b.done(.05,.45)); k=Ink(130,80,72); k.shape([(19,70),(10,52),(17,26),(45,20),(89,20),(113,26),(119,52),(111,70)],GRAIN,3); k.line([(35,42),(93,44)],2,'C26A12'); P['sack']=img(k.done(.04,.3))
def f6(t,q): # comes in, weighed, hoisted, sold
    k=1.0+.010*q; i=int(q*1.75*12)
    def paint(c):
        c.save(); c.translate(960,560); c.scale(k*.945,k*.945); c.translate(-1050,-610); put(c,P['w_all']); K_=skia.Paint(Color=C('14181C'),AntiAlias=True,StrokeWidth=5)
        for a in(0,.5): # men with sacks, truck to scale
            u=(q*.24+a)%1; stand(c,f'carry{(i+int(a*12))%12}',270+690*u,974,.92)
        stand(c,'buyer',1310-40,974,.92,True) if False else None
        w=.5+.5*math.sin(min(q*1.6,1.5)*1.0); a=math.pi+.5+1.5*w+.05*math.sin(q*7)*math.exp(-q); c.drawLine(1190,636,1190+52*math.cos(a),636+52*math.sin(a),skia.Paint(Color=C('E8502F'),AntiAlias=True,StrokeWidth=7,StrokeCap=skia.Paint.kRound_Cap)); [put(c,P['sack'],1004+(r%2)*0,866-48*r) for r in range(2)]
        y=880-500*ss(clamp((q-3.1)/1.2)); c.drawLine(1026,222,1026,y,K_) if False else None
        hx=1000-0; hx=1026; c.drawLine(hx,240,hx,y-6,K_); put(c,P['sack'],hx-65,y-24); c.drawLine(hx-34,y+4,hx,y-34,K_); c.drawLine(hx+34,y+4,hx,y-34,K_)
        stand(c,'reach',880,530,.88)
        for im in P['boss']: put(c,im,1520,206,.80)
        for a_,h_ in(((1500,452,300,20),'5A1230'),((1520,472,12,56),'5A1230'),((1768,472,12,56),'5A1230')): c.drawRect(skia.Rect.MakeXYWH(*a_),skia.Paint(Color=C(h_)))
        stand(c,'clerk',1850,974,.92,True); stand(c,'buyer',1412,974,.92); hand_=ss(clamp((q-1.0)/1.4)); stand(c,'buyer',1330+20*0+34,974,0.0001) if False else None
        put(c,P['sack'],1650-140*ss(clamp((q-4.7)/.9)),732); stand(c,f'go{i%12}' if q<1.2 else 'buyer',1345+0*q,974,.92) if False else None
        sh=lambda a,z_:ss(clamp((q-a)/.3))*ss(clamp((z_-q)/.3)); al=max(sh(.2,1.8),sh(1.8,3.2),sh(3.2,4.6),sh(4.6,9.)) # the room being told about keeps its light
        for (a,z_),R_ in zip(((.2,1.8),(1.8,3.2),(3.2,4.6),(4.6,9.)),((137,540,660,434),(790,540,547,434),(137,184,1200,356),(1337,540,620,434))):
            if a<=q<z_: pp=skia.Path(); pp.addRect(skia.Rect.MakeXYWH(-200,-200,2600,1700)); pp.addRect(skia.Rect.MakeXYWH(*R_)); pp.setFillType(skia.PathFillType.kEvenOdd); asleep(c,pp,al)
        c.restore()
        for a,z_,s_ in((.3,1.7,'يدخل'),(1.9,3.1,'يوزن'),(3.3,4.5,'يُخزّن'),(4.7,6.4,'ثم يُباع')): caption(c,s_,q,a,z_,y=1034)
    return Plate(paint)
def build():
    build_library(); alley(); P['a_lamp_n']=img(night(P['a_lamp'],'04141E','1C8A98')); P['a_lamp']=img(P['a_lamp']); office(); machine(); deed(); crew(); silos(); store_()
F=[(f1,5.0),(f5,7.2),(f6,6.4),(f2,3.6),(f3,5.0),(f4,3.5)]
_t=-PRE
for f,d in F: SHOTS.append(dict(t0=_t,t1=_t+d,f=(lambda t,f=f,a=_t:f(t,t-a)),tr='cut',d=0,c=None)); _t+=d
