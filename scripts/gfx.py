"""Graphic kit: things drawn as clean shapes in the film's few colours. No textures, black outline from the engine."""
from gis import *
import core
P7=dict(black='#121212',cream='#EDE3CD',yellow='#E3A72F',red='#A5432F',blue='#1F4E86',green='#5F6E55',orange='#C8742F',sky='#A9ADA8',sand='#DCCBA6',brown='#5C3B2A',navy='#1A2B45',red2='#77301F',gold='#C08A22',steel='#6F7F8E')
def gx():
    _lamp()
    for k,c in P7.items(): mat('gx_'+k,c)
    mat('gx_grain','#B07C08',two=1,em='#D9A214',emk=.62)
    mat('gx_sun','#000000',em='#A5432F',emk=1.0,lit=0); mat('gx_smoke','#8F938F',lit=0); mat('gx_line','#121212',lit=0)
    for k,c in (('f_red','#A5432F'),('f_blue','#1F4E86'),('f_yellow','#E3A72F'),('f_grey','#A9ADA8'),('f_black','#121212'),('f_cream','#EDE3CD')): mat('gx_'+k,c,lit=0)   # flat planes that take no light: backgrounds, big circles; mat('gx_lamp','#000000',em='#FFE08A',emk=1.5,lit=0)
def _lamp(): mat('gx_lamp','#000000',em='#FFE08A',emk=1.5,lit=0)
MOOD=['']
def G(k): return MATS.get('gx_'+MOOD[0]+'_'+k,None) or MATS['gx_'+k]
def bx(w,h,d,k,b=.006): return rbox(w,h,d,b,1).mat(G(k))
def wheel(r,k='red',n=8): # faces +z, spokes show it turning
    return join([lathe([[(r*.80,-.012),(r,-.012)],[(r,-.012),(r,.012)],[(r,.012),(r*.80,.012)],[(r*.80,.012),(r*.80,-.012)]],36).tf(RX(math.pi/2)).mat(G('black')),cyl(r*.2,.034,.003,16).at(0,-.017,0).tf(RX(math.pi/2)).mat(G('yellow'))]+[rbox(.012,r*.7,.010,.002,1).at(0,r*.45,0).tf(RZ(i*2*math.pi/n)).mat(G(k)) for i in range(n)])
def loco(): # an engine of the 1860s in true proportion: long slim boiler, tall thin stack, rods, pipes. faces +x, the smoke leaves at (.47,.70)
    X=lambda r,l,k,x,y=.300,z=0:cyl(r,l,.004,40).tf(RZ(-math.pi/2)).at(x,y,z).mat(G(k))
    g=[X(.088,.70,'navy',-.13)]+[X(.0905,.008,'gold',x) for x in(-.02,.12,.26,.40)]+[X(.094,.11,'black',.50),X(.070,.008,'steel',.612),X(.012,.012,'gold',.618)]+[rbox(.008,.012,.016,.002,1).at(.612,.300+.080*math.sin(q),.080*math.cos(q)).mat(G('gold')) for q in np.linspace(0,2*math.pi,12,endpoint=False)]
    g+=[lathe([[(.026,0),(.024,.20),(.030,.21),(.062,.29),(.062,.30),(.034,.325)],[(.034,.325),(.022,.325)]],30).at(.47,.375,0).mat(G('black')),lathe([[(.040,0),(.040,.055),(.030,.085),(0,.095)]],26).at(.22,.375,0).mat(G('gold')),lathe([[(.030,0),(.030,.05),(.016,.07),(0,.07)]],24).at(.04,.38,0).mat(G('steel')),cyl(.004,.05,.001,8).at(.04,.45,0).mat(G('gold'))]
    w=.27; g+=[bx(.24,.085,w,'red',.003).at(-.27,.245,0),bx(.24,.012,w+.004,'gold',.002).at(-.27,.290,0)]+[bx(.018,.20,.018,'red2',.002).at(x,.39,z) for x in(-.38,-.27,-.16) for z in(-w/2+.01,w/2-.01)]+[bx(.012,.10,w,'red',.002).at(-.155,.34,0),bx(.30,.012,w+.05,'black',.004).at(-.27,.497,0),bx(.26,.018,w-.05,'black',.004).at(-.27,.510,0)]
    g+=[bx(1.02,.026,.17,'black',.003).at(.06,.185,0),bx(.72,.006,.29,'steel',.001).at(.12,.215,0),bx(.022,.042,.27,'red2',.003).at(.60,.180,0)]+[bx(.12,.05,.05,'steel',.004).at(.43,.150,s*.150) for s in(-1,1)]+[bx(.50,.012,.008,'steel',.002).at(.10,.115,.196)]
    g+=[tube([(-.14,.335,.093),(.40,.335,.093),(.44,.30,.096)],.004,6).mat(G('gold')),bx(.05,.055,.05,'black',.003).at(.585,.43,0),cyl(.020,.006,.001,20).tf(RZ(-math.pi/2)).at(.612,.43,0).mat(G('lamp'))]+[tube([(.61,.168,z),(.74,.030,z*.35)],.0045,6).mat(G('black')) for z in np.linspace(-.125,.125,9)]+[tube([(.61,.166,-.125),(.61,.166,.125)],.006,6).mat(G('red2')),tube([(.735,.034,-.046),(.735,.034,.046)],.006,6).mat(G('red2'))]
    return join(g)
def wagon(load=False):
    g=[bx(.66,.035,.32,'black').at(0,.165,0)]+[bx(.66,.05,.012,'brown').at(0,.21+.056*i,s*.154) for i in range(3) for s in(-1,1)]+[bx(.012,.165,.30,'brown').at(s*.324,.266,0) for s in(-1,1)]+[bx(.022,.19,.014,'yellow').at(x,.268,s*.164) for x in(-.31,-.1,.1,.31) for s in(-1,1)]+[bx(.12,.02,.03,'black').at(s*.38,.165,0) for s in(-1,1)]
    return join(g)
def sack(): return join([lathe([[(0,0),(.055,.004),(.072,.03),(.068,.09),(.040,.125),(.022,.135)],[(.022,.135),(.040,.160),(0,.158)]],18).mat(G('sand')),cyl(.026,.014,.003,14).at(0,.128,0).mat(G('red'))])
def house(w,h,d,k,rk): return join([bx(w,h,d,k).at(0,h/2,0),extrude([(np.array([(-d*.62,0),(d*.62,0),(0,d*.55)]),[])],w*1.12,(0,0)).tf(RY(math.pi/2)).at(-w*.56,h,0).mat(G(rk)),bx(.07,.13,.012,'black').at(-w*.2,.065,d/2),bx(.08,.08,.012,'yellow').at(w*.18,h*.55,d/2),bx(.05,.13,.05,'black').at(w*.25,h+d*.40,-d*.1)])
BW,BH,BD=1.70,.66,.86   # the warehouse
def barn(): # -> (always there, front wall that can be taken away)
    w,h,d=BW,BH,BD; t=.03; r=[bx(w,h,t,'red2').at(0,h/2,-d/2),bx(t,h,d,'red').at(-w/2,h/2,0),bx(t,h,d,'red').at(w/2,h/2,0),bx(w,.02,d,'brown').at(0,.012,0)]
    gab=[(np.array([(-d/2,0),(d/2,0),(0,.40)]),[])]; r+=[extrude(gab,t,(0,0)).tf(RY(math.pi/2)).at(x,h,0).mat(G('red')) for x in(-w/2-t/2,w/2-t/2)]
    L=math.hypot(d/2+.10,.47); a=math.atan2(.47,d/2+.10); back_=[bx(w+.20,.03,L,'black').tf(T(0,h+.40-.20,-d/4-.02)@RX(-a+.0))]; front=[bx(w+.20,.03,L,'black').tf(T(0,h+.40-.20,d/4+.02)@RX(a))]
    r+=[bx(.022,h-.03,.012,'red').at(x,h/2,-d/2+.022) for x in np.linspace(-w/2+.1,w/2-.1,9)]+back_+[bx(.05,.05,d,'brown').at(x,h,0) for x in(-.42,.42)]
    f=[bx(w*.34,h,t,'red').at(s*w*.33,h/2,d/2) for s in(-1,1)]+[bx(w*.32,h*.22,t,'red').at(0,h*.89,d/2),bx(w*.35,.03,.05,'yellow').at(0,h*.80,d/2+.02)]+[bx(.016,h,.012,'red2').at(s*x,h/2,d/2+.018) for s in(-1,1) for x in(.33,.45,.57,.69,.80)]+[bx(.03,h,.05,'yellow').at(s*w/2,h/2,d/2+.01) for s in(-1,1)]+[bx(w,.03,.05,'yellow').at(0,h,d/2+.01)]
    for s in(-1,1): x=s*.56; f+=[bx(.20,.20,.014,'black').at(x,.40,d/2+.024),bx(.22,.02,.02,'yellow').at(x,.40,d/2+.032),bx(.02,.22,.02,'yellow').at(x,.40,d/2+.032)]
    return join(r),join(f+front)

# ---- Bauhaus planes: flat, unlit, facing +z
def disc(r,k,a0=0.,a1=360.,r0=0.): # circle, half circle, quarter, ring
    A=np.radians(np.linspace(a0,a1,max(8,int((a1-a0)/4))+1)); P=np.array([[[r0*math.cos(a),r0*math.sin(a),0] for a in A],[[r*math.cos(a),r*math.sin(a),0] for a in A]]); g=surf(P); g.N[:]=(0,0,1); return fixw(g).mat(G(k))
def tri(w,h,k,x=0.): return extrude([(np.array([(-w/2,0),(w/2,0),(x*w/2,h)]),[])],.004,(0,0)).mat(G(k))
def bars(w,h,n,k,duty=.5): return join([plane(w/n*duty,h).at(-w/2+w/n*(i+.5),h/2,0).mat(G(k)) for i in range(n)])

SKIES=dict(  # height in the picture (metres at the far wall) -> colour. dusk is the first choice
 dusk=((-2,'#F58A3E'),(.6,'#F36A4B'),(2.2,'#E44B78'),(4.4,'#A6499A'),(7.,'#5A55B0'),(10.5,'#2359B4'),(16,'#0F438F'),(30,'#071F4E')),
 night=((-2,'#1F7FC4'),(1.5,'#1B6FB4'),(5,'#17498F'),(9.5,'#131F55'),(14,'#090B1C'),(30,'#050609')),
 dawn=((-2,'#F7D08A'),(1.2,'#F3A97C'),(4,'#C98AA0'),(8,'#6E86B8'),(14,'#3569A8'),(30,'#1C4580')))
def sky_(kind='dusk',z=-33.): # the sky as one smooth sheet behind the stars
    S_=SKIES[kind]; ys=np.concatenate([np.linspace(a[0],b[0],12,endpoint=False) for a,b in zip(S_,S_[1:])]+[[S_[-1][0]]]); C=np.stack([np.interp(ys,[q[0] for q in S_],[lin(q[1])[k]**(1/2.2) for q in S_])**2.2 for k in range(3)],-1)
    g=surf(np.array([[(-90,y,z),(0,y,z),(90,y,z)] for y in ys])); g.N[:]=(0,0,1); g=fixw(g); g.C=np.repeat(C,3,0).astype(F32); return g.mat(mat('gx_sky_','#FFFFFF',lit=0,two=1))
def night(): # black masses. Colour only where light falls, or on the hero thing
    for k,c in dict(black='#15181F',cream='#B9B3A4',yellow='#D9A02E',red='#A83A34',blue='#22344F',green='#26332E',orange='#7E4526',sky='#4C545E',sand='#A98F66',brown='#3A2A22',navy='#1C2538',red2='#4A2320',gold='#C08A2C',steel='#39424E').items(): lib.eng_mat(ci(MATS['gx_'+k]),fp(np.array([*lin(c),0,0,0,0,0,1,0,1,0,0],F32)),ci(0),ci(3),ci(0))
    mat('gx_wet','#1C222C',mirror=.72); mat('gx_win','#000000',em='#FFC24A',emk=1.2,lit=0); mat('gx_win2','#000000',em='#F0803C',emk=.9,lit=0); mat('gx_moon','#000000',em='#FFC928',emk=1.1,lit=0); mat('gx_blk','#050609',lit=0); mat('gx_smk','#474C9E',lit=0); mat('gx_smk2','#5B60B4',lit=0); mat('gx_straw','#C98A2E',lit=0,two=1); mat('gx_tail','#000000',em='#FF3B52',emk=1.1,lit=0)
    if 'speck' not in core.TEXS: # dry ground: light grains on black, printed, no shine
        n=1024; r=np.random.RandomState(2); im=np.full((n,n,3),(20,15,12),np.uint8)
        for _ in range(26000): a,b=r.randint(0,n,2); v=int(r.choice([70,105,150,205],p=[.45,.3,.18,.07])); cv2.circle(im,(int(a),int(b)),1 if v>100 else 0,(v,int(v*.95),int(v*.92)),-1)
        tex('speck',im,clampm=0)
    mat('gx_dry','#FFFFFF','speck',wrap=1,lit=0)
def dryground(w=60,z0=-9,z1=8,s=2.2): g=floor_(w,z1-z0).at(0,0,(z0+z1)/2); return SF.uv(g,w/s,(z1-z0)/s).mat(G('dry'))
def grass(x0,x1,z,n=260,h=.16,seed=1): # a line of dry blades
    r=random.Random(seed); o=[]
    for _ in range(n): x,k,l=r.uniform(x0,x1),r.uniform(.5,1.3)*h,r.uniform(-.35,.35)*h; q=z+r.uniform(-.12,.12); o.append(surf(np.array([[(x-.004,0,q),(x+l*.4-.004,k*.6,q),(x+l,k,q)],[(x+.004,0,q),(x+l*.4+.004,k*.6,q),(x+l+.001,k,q)]])))
    return join(o).mat(G('straw'))
def pole(h=2.6): return join([cyl(.032,h,.003,10).mat(G('black')),bx(.62,.035,.035,'black',.003).at(0,h-.16,0),bx(.46,.03,.03,'black',.003).at(0,h-.42,0)]+[cyl(.012,.05,.002,8).at(x,h-.145,0).mat(G('black')) for x in(-.27,-.12,.12,.27)])
def wires(P,h=2.6): # P: feet of the poles in order
    o=[]
    for a,b in zip(P,P[1:]):
        for dx,dh in((-.27,-.09),(.27,-.09),(-.2,-.36),(.2,-.36)): u=np.linspace(0,1,14); o.append(tube([(a[0]+(b[0]-a[0])*q+dx,h+dh-.55*q*(1-q)*1.0,a[1]+(b[1]-a[1])*q) for q in u],.0065,5))
    return join(o).mat(G('blk'))
def tree_(h=1.2,seed=0): # a full dark crown on a short trunk, a cut-out against the sky
    r=np.random.RandomState(seed); o=[tube([(0,0,0),(.03,h*.3,0),(0,h*.55,0)],[.05,.03,.02],7)]
    for _ in range(70): a=r.uniform(0,2*math.pi); d=math.sqrt(r.uniform())*.46*h; o.append(sphere(r.uniform(.05,.11)*h,8,5).at(d*math.cos(a)*1.15,h*.68+d*math.sin(a)*.62,r.uniform(-.1,.1)*h))
    return join(o).mat(G('blk'))
def tower(w,h,d,seed,n=(5,12),p=.35): # a dark mass with a few lit windows
    r=random.Random(seed); g=[bx(w,h,d,'black',.004).at(0,h/2,0)]; sx,sy=w/(n[0]+1),h/(n[1]+2)
    for i in range(n[0]):
        for j in range(n[1]):
            if r.random()<p: g.append(plane(sx*.42,sy*.34).at(-w/2+sx*(i+1),sy*(j+1.6),d/2+.004).mat(G('win' if r.random()<.75 else 'win2')))
    return join(g)
