"""The room of an investigative reporter: the place where every board of the film stands.
use:  import press   (once, in episode.py, after data) -> every Chart(...) stands in this room.  s.view(dist=4.6) shows the wall, dist=3.2 the board
No people and no faces on the wall: only papers, maps, machines, ships, factories, receipts."""
from data import *; import data
def _paper(kind,seed,W=360,H=480): # one printed page, drawn: letter, table, map, blueprint, photo of a thing, cutting
    r=np.random.default_rng(seed); base={'photo':(236,232,222),'blue':(150,96,44)}.get(kind,(222,234,240)); o=np.full((H,W,3),base,np.uint8); ink=(66,58,50); L=cv2.LINE_AA
    if kind=='letter':
        cv2.rectangle(o,(30,30),(130,46),ink,-1,L); cv2.line(o,(30,64),(W-30,64),(120,120,120),2,L)
        for i in range(17): y=92+i*21; w=int((W-60)*(1. if i%6!=5 else r.uniform(.3,.6))); cv2.line(o,(W-30-w,y),(W-30,y),(150,145,138),5,L); i in(4,5,11) and cv2.rectangle(o,(W-30-int(w*.7),y-8),(W-40,y+8),(30,28,26),-1)
        cv2.circle(o,(82,H-52),30,(60,78,190),4,L); cv2.line(o,(60,H-52),(104,H-52),(60,78,190),4,L)
    elif kind=='table':
        cv2.rectangle(o,(26,30),(W-26,58),ink,-1)
        for i in range(12): y=76+i*32; cv2.line(o,(26,y+22),(W-26,y+22),(190,188,180),1,L); [cv2.line(o,(x,y+8),(x+int(r.uniform(34,64)),y+8),(130,126,120),6,L) for x in(34,130,236)]
        cv2.ellipse(o,(258,76+5*32+8),(60,20),0,0,360,(60,78,200),4,L)
    elif kind=='map':
        o[:]=(196,176,140); P=np.array([[60+int(r.uniform(-20,20)),70],[230,50],[320,160],[280,300],[180,420],[80,330],[40,190]]); P=cv2.GaussianBlur(np.zeros((1,1),np.uint8),(1,1),0) is None and P or P; cv2.fillPoly(o,[P.astype(np.int32)],(170,206,220),L); cv2.polylines(o,[P.astype(np.int32)],True,(240,244,246),4,L)
        Q=np.array([[90,330],[150,250],[210,230],[270,140]],np.int32); cv2.polylines(o,[Q],False,(52,76,205),5,L); [cv2.circle(o,tuple(int(z) for z in q),9,(52,76,205),-1,L) for q in Q]
    elif kind=='blue':
        for i in range(0,W,24): cv2.line(o,(i,0),(i,H),(172,120,66),1)
        for i in range(0,H,24): cv2.line(o,(0,i),(W,i),(172,120,66),1)
        c=(240,236,226); cv2.rectangle(o,(70,150),(290,330),c,3,L); cv2.circle(o,(180,240),62,c,3,L); cv2.circle(o,(180,240),24,c,3,L); cv2.line(o,(40,240),(320,240),c,1,L); cv2.line(o,(180,110),(180,370),c,1,L); cv2.rectangle(o,(200,400),(330,455),c,2,L)
    elif kind=='photo':
        a=o[24:H-90,24:W-24]; h,w=a.shape[:2]; g=np.linspace(0,1,h)[:,None,None]; a[:]=(np.array([196,176,150])*(1-g)+np.array([222,214,204])*g).astype(np.uint8); d=(74,66,58)
        if seed%3==0: cv2.rectangle(a,(0,int(h*.7)),(w,h),(128,104,76),-1); cv2.fillPoly(a,[np.array([[40,int(h*.6)],[w-30,int(h*.6)],[w-60,int(h*.74)],[60,int(h*.74)]],np.int32)],d,L); cv2.rectangle(a,(60,int(h*.42)),(100,int(h*.6)),d,-1); [cv2.rectangle(a,(112+i*32,int(h*.52)),(140+i*32,int(h*.6)),[(70,96,180),(120,130,70),(90,150,200)][i%3],-1) for i in range(4)]
        elif seed%3==1: cv2.rectangle(a,(0,int(h*.78)),(w,h),(120,124,126),-1); cv2.rectangle(a,(30,int(h*.5)),(w-40,int(h*.78)),d,-1); [cv2.rectangle(a,(70+i*70,int(h*.18)),(94+i*70,int(h*.5)),d,-1) for i in range(3)]; [cv2.rectangle(a,(48+i*42,int(h*.58)),(70+i*42,int(h*.66)),(120,190,230),-1) for i in range(5)]
        else: cv2.rectangle(a,(0,int(h*.74)),(w,h),(110,128,140),-1); [cv2.rectangle(a,(30+i*62,int(h*.40)-14*(i%2)),(84+i*62,int(h*.74)),d,-1) for i in range(4)]; cv2.line(a,(0,int(h*.86)),(w,int(h*.86)),(60,60,60),4,L)
        cv2.line(o,(60,H-48),(W-60,H-48),(130,124,116),5,L)
    else: # cutting
        cv2.rectangle(o,(24,26),(W-24,74),ink,-1); cv2.rectangle(o,(24,92),(W//2-8,250),(160,158,150),-1)
        for c0 in(24,W//2+8):
            for i in range(20): y=(268 if c0==24 else 98)+i*17; y<H-24 and cv2.line(o,(c0,y),(c0+W//2-36,y),(158,154,146),4,L)
    n=r.normal(0,3,(H,W,1)); return np.clip(o+n,0,255).astype(np.uint8)
def _room(s):
    for n_,c_ in (('navy','#22344E'),('red','#B3392E'),('wood_c','#A8743A')): mat(n_,c_,rough=5,f0=.02)   # a no-op when the story already has them
    m=MATS; w,h=s.w,s.h; tex('sk_'+s.key,s._print()[...,::-1]); SF.skin('cork_p','felt','#E8A85C',seed=9,rough=5,f0=.02); m=MATS; bd=mat(s.key,'#ffffff','sk_'+s.key,f0=.03,rough=4,lit=.12); y=TOP+.03+h/2; g=[]; r=random.Random(7)
    g+=[plane(w,h,.08).at(0,y,0).mat(bd),SF.uv(rbox(w+.10,h+.10,.03,.006,2),3,1.5).at(0,y,-.018).mat(m['iron'])]
    for x,yy,a,b in ((0,y+h/2+.035,w+.14,.07),(0,y-h/2-.030,w+.14,.06)): g+=[SF.uv(rbox(a,b,.055,.010,3),3,.12).at(x,yy,0).mat(m['planks_d'])]
    for sx in(-1,1): g+=[SF.uv(rbox(.07,h+.13,.055,.010,3),.12,1.6).at(sx*(w/2+.035),y,0).mat(m['planks_d'])]+[rbox(.12,.12,.012,.003,1).at(sx*(w/2+.02),y+sy*(h/2+.02),.026).mat(m['brass_b']) for sy in(-1,1)]
    # the desk and the wall
    g+=[SF.uv(rbox(8.6,.09,2.1,.014,3,.08),5,1.6).at(0,TOP-.075,.62).mat(m['planks']),SF.uv(plane(13,5.4,.25),8,4).at(0,2.4,-.95).mat(m['wall_i'])]
    # the wall of evidence: cork, papers, pins, one thread that ends at the board
    Z=-.90; W_,H_=8.0,2.75; cy=TOP+1.38; g+=[SF.uv(plane(W_,H_,.2),9,3.2).at(0,cy,Z).mat(m['cork_p'])]+[SF.uv(rbox(W_+.1,.07,.05,.01,2),6,.1).at(0,cy+q*H_/2,Z).mat(m['planks_d']) for q in(-1,1)]
    P=[(-3.05,1.95,'map',1,.62),(-2.45,2.12,'letter',2,.44),(-2.30,1.42,'photo',3,.46),(-2.95,1.12,'table',4,.46),(-3.55,1.35,'cut',5,.44),(-3.62,2.18,'photo',7,.42),
       (2.38,2.10,'photo',6,.46),(2.98,2.16,'blue',8,.60),(2.42,1.42,'letter',9,.44),(3.02,1.30,'cut',10,.46),(3.60,1.72,'table',11,.42),(3.58,2.30,'photo',13,.38),
       (-1.62,2.44,'cut',14,.36),(-1.02,2.50,'photo',9,.34),(-.40,2.44,'letter',15,.36),(.24,2.50,'map',16,.40),(.86,2.44,'photo',5,.34),(1.50,2.48,'table',17,.36)]
    pin=[]
    for i,(x,yy,k,sd,sz) in enumerate(P):
        n=f'pr_{k}{sd}'; tex(n,_paper(k,sd)); mt=mat(n,'#ffffff',n,f0=.02,rough=5); a=r.uniform(-.07,.07); g+=[plane(sz*.75,sz,.1).tf(T(x,TOP+yy,Z+.012+.002*(i%3))@RZ(a)).mat(mt),sphere(.020,14,10).at(x,TOP+yy+sz*.44,Z+.03).mat(m['cloth_o' if i%3 else 'brass_b'])]; pin.append((x,TOP+yy+sz*.44,Z+.036))
    for a,b in ((0,1),(1,2),(2,3),(5,0),(6,7),(7,8),(8,9),(10,7)): p,q=pin[a],pin[b]; g+=[tube([p,((p[0]+q[0])/2,(p[1]+q[1])/2-.02,p[2]+.004),q],.0045,6).mat(m['red'])]
    for a,sx in((2,-1),(8,1)): p=pin[a]; e=(sx*(w/2+.03),y+h*.30,.03); g+=[tube([p,((p[0]+e[0])/2,(p[1]+e[1])/2-.03,(p[2]+e[2])/2),e],.0045,6).mat(m['red']),sphere(.022,14,10).at(*e).mat(m['cloth_o'])]
    # what a reporter works with
    D_=TOP-.030
    for i in range(6): g+=[rbox(.46,.030+.008*(i%3),.33,.004,1).tf(T(-w/2-.62+.012*(i%2),D_+.018+.040*i,.18)@RY(.10*(i%3)-.1)).mat(m[('kraft','cream','kraft','navy','kraft','paper')[i]])]+[rbox(.09,.005,.03,.002,1).tf(T(-w/2-.52+.05*(i%3),D_+.036+.040*i,.36)).mat(m['cloth_o' if i%2 else 'paper'])]
    x=w/2+.62; g+=[rbox(.40,.030,.28,.012,3).tf(T(x,D_+.015,.25)@RY(-.25)).mat(m['iron']),rbox(.34,.10,.05,.012,3).tf(T(x-.02,D_+.075,.16)@RY(-.25)).mat(m['iron']),cyl(.030,.44,.006,24).tf(T(x-.03,D_+.135,.15)@RY(-.25)@RZ(math.pi/2)).mat(m['rubber']),plane(.26,.30,.1).tf(T(x-.035,D_+.27,.135)@RY(-.25)@RX(-.14)).mat(m['paper'])]
    for a in range(3):
        for b in range(9): g+=[cyl(.013,.012,.003,14).tf(T(x,D_+.040,.25)@RY(-.25)@T(-.145+.036*b+.012*a,0,-.005+.040*a)).mat(m['cream'])]
    g+=[lathe([[(0,0),(.052,0),(.058,.01),(.058,.115),(.050,.115),(.050,.02),(0,.02)]],36).at(-1.02,D_,.98).mat(m['navy']),cyl(.049,.004,.001,30).at(-1.02,D_+.10,.98).mat(m['wood_c']),tube([(-1.078,D_+.09,.98),(-1.115,D_+.075,.98),(-1.115,D_+.040,.98),(-1.078,D_+.025,.98)],.008,10).mat(m['navy'])]
    g+=[rbox(.30,.012,.21,.004,2).tf(T(-.52,D_+.007,1.02)@RY(.18)).mat(m['leath']),rbox(.285,.010,.20,.002,1).tf(T(-.52,D_+.017,1.02)@RY(.18)).mat(m['paper']),cyl(.006,.17,.002,10).tf(T(-.45,D_+.030,1.03)@RY(.8)@RZ(math.pi/2)).mat(m['brass_b'])]
    g+=[rbox(.085,.030,.17,.010,3).tf(T(.52,D_+.016,1.02)@RY(-.35)).mat(m['iron']),rbox(.060,.004,.055,.001,1).tf(T(.515,D_+.033,.99)@RY(-.35)).mat(m['screen_a']),cyl(.007,.006,.002,14).tf(T(.54,D_+.034,1.06)).mat(m['led_r'])]
    g+=[lathe([[(.090,0),(.104,0),(.104,.02),(.090,.02),(.090,0)]],40).at(1.18,D_+.004,1.0).mat(m['brass_b']),cyl(.089,.006,.001,36).at(1.18,D_+.012,1.0).mat(m['porth']),cyl(.014,.18,.004,12).tf(T(1.33,D_+.014,1.07)@RY(-.45)@RZ(math.pi/2)).mat(m['planks_d'])]
    for i in range(3): n=f'pr_{("letter","table","cut")[i]}{(2,4,5)[i]}'; g+=[plane(.24,.32,.1).tf(T(.06+.19*i,D_+.004+.002*i,.92-.03*i)@RY(.3-.28*i)@RX(-math.pi/2)).mat(mat(n+'d','#ffffff',n,f0=.02,rough=5))]
    for sx in(-1,1): g+=[tube([(sx*.95,y+h/2+.05,-.03),(sx*.95,y+h/2+.24,.10),(sx*.95,y+h/2+.27,.40)],.012,10).mat(m['brass_b']),lathe([[(.022,.10),(.05,.09),(.10,-.03)],[(.10,-.03),(.096,-.03),(.04,.08),(0,.09)]],36).tf(T(sx*.95,y+h/2+.20,.43)@RX(-.35)).mat(m['green_e' if 'green_e' in m else 'cloth_o']),sphere(.035,14,10).at(sx*.95,y+h/2+.20,.425).mat(m['led_w'])]
    L=[area((sx*.95,y+h/2+.17,.50),(sx*.65,y-.25,0),.22,.12,'#FFE0B0',30) for sx in(-1,1)]+[area((-2.4,2.9,2.8),(0,y-.2,0),1.6,1.2,'#FFEFD8',34),area((3.0,2.4,2.2),(0,y,0),1.4,1.4,'#A9BEDC',14)]+[area((sx*2.9,3.25,.35),(sx*2.9,2.0,-.9),.9,.25,'#FFD9A0',16) for sx in(-1,1)]
    for q in L[2:]: q.a[9:12]=[z_*.42 for z_ in q.a[9:12]]   # a dark room: the lamps hold the board, the rest falls into black
    return world(s.key,{'board':join(g)},L,('#1E2836','#242E3C','#1A1713',.55),box=((-3.8,TOP,-.85),(3.8,TOP+2.4,1.2)),res=(13,7,5),envpos=(0,TOP+.7,.9))
data.Chart._room=_room
