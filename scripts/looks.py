"""Looks: one engine, many times of day. A look = colours + sky + tone + type colours. Hard shadows are cut from depth (v.cuts), so they cost almost nothing.
 use('noon')           every builder after it paints with that look        done()  back to the night look
 lookcam(name,look,eye,at,fov)   camera with the look's sky, haze and tone
 sun_cut / window_light / lamp_cone     the three hard lights            cast(g,d)  a thing's own shadow laid on the ground, exact and flat"""
from gfx import *
import shapely.affinity
from gis import _polys
C_=('black','cream','yellow','red','blue','green','orange','sky','sand','brown','navy','red2','gold','steel','win','win2','wall','ground','shade')
def _p(s): return dict(zip(C_,['#'+q for q in s.split()]))
LOOKS=dict(
 noon=dict(c=_p('1B2130 F6E3BC F3B13C C9552F 5F7896 5B6B52 D9772F B9C6CC E9CD98 6B4A35 2C3850 8E3B27 E0982A 6F8090 2A3550 39476A EFDDB6 8FA0AE 28303F'),sky=((-2,'#F3E6C8'),(4,'#CFE0DF'),(12,'#8FBCCB'),(30,'#5E97B3')),tone=(.62,.16,.24,0),ink=0.,txt=('#1B2130','#B8472A')),
 lamp=dict(c=_p('071C2C E9D9A8 F4C95A C94A3C 12486A 4E8C82 D9773C 5F9C92 F0CE86 4A2A2A 0A2C45 7A2F35 E0A83C 2C5870 FFD66B F0A040 C94A3C EBC27A 04111C'),sky=((-2,'#0C3A55'),(30,'#041A2A')),tone=(.60,.18,.24,0),ink=0.,txt=(PAPER,'#F4C95A')),
 ember=dict(c=_p('14121C F2C9A0 F0A24A B8472A 2F5560 24413F E0693A 7FA9B8 E88B4C 5A2A22 2A1636 8E3524 F0A24A 3A2A44 2A1636 2A1636 E0693A 1F3A3E 0E2226'),sky=((-2,'#7A4C66'),(1.5,'#B06A5E'),(5,'#E8964E'),(10,'#C9A78C'),(17,'#6FA9BF'),(30,'#4E9CC0')),tone=(.42,.20,.44,.35),ink=0.,txt=('#14121C','#14121C')),
 saffron=dict(c=_p('0F1A26 F6E0A0 F5C21E EE6A2C 1D3346 1F3A40 F08228 33506A F2C230 3A2A2A 17283A C94A22 F0A81E 2B4256 FFC61A F0702C 1D3346 F0C41E 14202E'),sky=((-2,'#F0C41E'),(30,'#F0C41E')),tone=(.55,.20,.35,.4),ink=0.,txt=('#0F1A26','#C9431C')),
 bluehour=dict(c=_p('0A1030 9CC4FF F3C58A A34A44 2F6FD6 142A66 C9685A 6FA8F4 7FB0F0 2A1A3A 12307C 7A3838 F0B070 3C62B0 F2C9B4 0E1A4A 4C8CF0 173A8C 0C1F5C'),sky=((-2,'#F7CDA0'),(1.2,'#F0BFB0'),(4,'#A9AEE6'),(8,'#6FA2F2'),(16,'#4A8EF0'),(30,'#3A7CE0')),tone=(.50,.20,.40,.35),ink=0.,txt=(PAPER,'#FFD9B0')),
 teal=dict(c=_p('04121C 9FD0D8 FFD35A D8402E 0E4A60 0B3A40 F08A2C 2F7F98 5F9FA8 1A2A30 072434 7A2A24 F0A83C 1C5A70 FFD04A F08A34 0A3044 0A2A3A 030C14'),sky=((-2,'#3E9AB4'),(4,'#2F86A4'),(12,'#1C5F80'),(30,'#0E3A54')),tone=(.30,.30,.45,.6),ink=.35,txt=(PAPER,'#FFD35A')),
 room=dict(c=_p('0D1018 F0D9B0 F5A83C D2402A 1B2A3E 1C2C2C F26A24 33455A E8A060 5A2C1C 141E2E 8E2A20 E8952A 2A3A4E F58A3C E0452A 86503A 5A3A30 07090E'),sky=((-2,'#E0402E'),(1.4,'#F0602E'),(4,'#F58A4A'),(9,'#F7A878'),(30,'#E88A78')),tone=(.86,.07,.09,0),ink=0.,txt=(PAPER,'#F5A83C')),
 sepia=dict(c=_p('12110E F2E4C4 E3C98A 8E3B27 5F7F74 3E5C50 B8703A C9D2C0 D9C08C 4A3A2A 24302C 6A3024 C9A45A 7A8A7C F2E4C4 C9A45A 5F7F74 E9D8B4 1E1C17'),sky=((-2,'#F0E2C2'),(30,'#E3CD9A')),tone=(.62,.16,.24,0),ink=0.,txt=('#12110E','#8E3B27')))
def use(look):
    MOOD[0]=look; q=LOOKS[look]
    for k,c in q['c'].items(): em=k in('win','win2'); mat(f'gx_{look}_{k}','#000000' if em else c,em=c if em else None,emk=1.,lit=0 if em or k=='shade' or (k=='ground' and look=='saffron') else 1,two=1)
def done(): MOOD[0]=''
def sky_of(look,z=-33.): SKIES['_']=LOOKS[look]['sky']; g=sky_('_',z); n=f'gx_sky_{look}'; return g.mat(mat(n,'#FFFFFF',lit=0,two=1))
_SL={}
def skylut(look): # the sky of a look by direction: endless, no sheet needed
    if look not in _SL: S_=LOOKS[look]['sky']; h=[max(0,math.sin(math.atan2(q[0],33.))) for q in S_]; h[-1]=1.; u=np.linspace(0,1,256); C=np.array([[int(q[1].lstrip('#')[i:i+2],16) for i in(0,2,4)] for q in S_],float); _SL[look]=np.ascontiguousarray(np.stack([np.interp(u,h,C[:,k]) for k in range(3)],1).astype(F32))
    return _SL[look]
def lookcam(name,look,eye,at,fov=36,haze=0.,hz=5.,**k):
    q=LOOKS[look]; h=lin(q['sky'][0][1]); kw=dict(bg=(tuple(h),tuple(h)),fog=tuple(lin(q['sky'][1][1])),fogk=haze,fogz=hz,exposure=1.,dof=0,bloom=0.,vig=.22); kw.update(k); v=cam(name,eye,at,fov,**kw); v.tone=q['tone']; v.ink=q['ink']; v.cuts=[]; v.skylut=skylut(look); return v
# ---- hard light
def _cut(v,P,dim,warm,stripe=(0,0,0,1,0),zmax=60.,soft=.012,hatch=None): v.cuts.append((np.ascontiguousarray(np.array(P,F32)),np.array(stripe,F32),np.array([*dim,*warm,zmax,soft,getattr(v,'hatch',0.)*.8 if hatch is None else hatch],F32)))
def sun_cut(v,p,n,dim=(.24,.27,.38),warm=(1.06,1.03,.94),more=(),**k): # one great diagonal: the side that n points to is in the sun. more: other (p,n) planes that also bound it
    P=[]
    for p_,n_ in ((p,n),)+tuple(more): n_=np.array(n_,float); n_/=np.linalg.norm(n_); P.append([*n_,float(n_@np.array(p_,float))])
    _cut(v,P,dim,warm,**k)
def window_light(v,c,u,w,d,dim=(.20,.22,.30),warm=(1.25,1.05,.85),blind=0.,duty=.55,**k): # sun through a window: c its centre, u,w half sizes as vectors, d the way the light travels. blind: distance between slats, 0 = none
    c,u,w,d=(np.array(q,float) for q in(c,u,w,d)); P=[]
    for a,b in((u,w),(-u,w),(w,u),(-w,u)): n=np.cross(b,d); n/=np.linalg.norm(n); n=n if n@a<0 else -n; P.append([*n,float(n@(c+a))])
    st=(0,0,0,1,0)
    if blind: n=np.cross(u,d); n/=np.linalg.norm(n); st=(*n,blind*abs(n@(w/np.linalg.norm(w))),duty)
    _cut(v,P,dim,warm,st,**k)
def lamp_cone(v,lamp,at,deg=32,dim=(.30,.34,.46),warm=(1.10,1.04,.90),k=1.): # a street lamp or a hanging shade: everything outside its cone is night
    a=np.array(lamp,float); d=np.array(at,float)-a; d/=np.linalg.norm(d); q=math.cos(math.radians(deg)); v.spotl=(np.array([*a,*d,q,.004,k,*dim,*warm],np.float32),np.zeros((3,2),np.float32),0.)
def cast(g,d=(1.,-.55,.35),y=.004,k='shade'): # the exact shadow of a thing on flat ground
    q=g.copy(); h=np.maximum(g.P[:,1]-y,0); q.P=np.stack([g.P[:,0]-d[0]/d[1]*h,np.full(len(h),y),g.P[:,2]-d[2]/d[1]*h],-1).astype(F32); q.N=np.tile(np.array([0,1,0],F32),(len(h),1)); return q.mat(G(k))
# ---- shapes these pictures live on
_BF=[((1,0,0),(0,1,0),(0,0,1)),((-1,0,0),(0,1,0),(0,0,-1)),((0,1,0),(1,0,0),(0,0,1)),((0,-1,0),(1,0,0),(0,0,-1)),((0,0,1),(1,0,0),(0,1,0)),((0,0,-1),(1,0,0),(0,-1,0))]
def slab(w,h,d,k,b=0.): # a plain box: 12 triangles. These pictures have no soft edges, so none are paid for
    if b>.002: return bx(w,h,d,k,b)
    s=np.array([w,h,d])/2; P=[];N=[];T_=[]
    for n,u,v in _BF:
        n,u,v=(np.array(q,float) for q in(n,u,v)); i=len(P); q=[n-u-v,n+u-v,n+u+v,n-u+v]; q=q if np.dot(np.cross(q[1]-q[0],q[2]-q[0]),n)>0 else q[::-1]; P+=[p*s for p in q]; N+=[n]*4; T_+=[(i,i+1,i+2),(i,i+2,i+3)]
    g=plane(1,1); g=g.copy(); g.P=np.array(P,F32); g.N=np.array(N,F32); g.UV=np.zeros((24,2),F32); g.C=np.ones((24,3),F32); g.T=np.array(T_,np.int32); g.M=np.zeros(12,np.int32); return g.mat(G(k))
def window(w=.30,h=.42,lit='win',seed=0,bars=(2,2),frame='black',sill=True,thing=True): # faces +z, centre at the origin
    r=random.Random(seed); g=[plane(w,h).at(0,0,.004).mat(G(lit))]+[plane(.012,h).at(-w/2+w*(i+1)/bars[0],0,.010).mat(G(frame)) for i in range(bars[0]-1)]+[plane(w,.012).at(0,h/2-h*(j+1)/bars[1]*.8,.010).mat(G(frame)) for j in range(bars[1]-1)]
    g+=[slab(w+.05,.022,.05,frame).at(0,-h/2-.011,.02),slab(w+.05,.022,.03,frame).at(0,h/2+.011,.012)]+[slab(.022,h,.03,frame).at(s*(w/2+.011),0,.012) for s in(-1,1)]
    if thing: # what people left there tells who lives here
        c=thing if isinstance(thing,str) else r.choice(('plant','lamp','curtain','chair','books','man','sitter','none','none')); y=-h/2; z=.007; m=G('black')
        if c=='plant': g+=[plane(.05,.05).at(w*.2,y+.03,z).mat(m)]+[tri(.018,.10,'black').tf(T(w*.2,y+.05,z)@RZ(a)) for a in(-.7,-.3,.05,.4,.8)]
        if c=='lamp': g+=[plane(.006,.16).at(-w*.2,h/2-.08,z).mat(m),tri(.11,.05,'black').at(-w*.2,h/2-.20,z)]
        if c=='curtain': g+=[plane(w*.24,h).at(-w*.38,0,z).mat(m)]
        if c=='chair': g+=[plane(.012,.17).at(w*.1,y+.085,z).mat(m),plane(.09,.012).at(w*.1+.045,y+.085,z).mat(m),plane(.012,.08).at(w*.1+.085,y+.04,z).mat(m)]
        if c=='books': g+=[plane(.018,r.uniform(.06,.10)).at(-w*.3+.022*i,y+.045,z).mat(m) for i in range(5)]
        if c in('man','sitter'): pz=person(h*(.86 if c=='man' else 1.05),'black',pose='stand' if c=='man' else 'sit',hat=r.random()<.3,flip=r.random()<.5); g.append(pz.at(w*r.uniform(-.16,.16),y-(0 if c=='man' else h*.02),z-.002))
    return join(g)
def balcony(w,h=.13,d=.12,k='black',n=9): return join([slab(w,.018,d,k).at(0,-.009,d/2),slab(w,.010,.010,k).at(0,h,d)]+[slab(.006,h,.006,k).at(-w/2+w*i/(n-1),h/2,d) for i in range(n)]+[slab(.010,.010,d,k).at(s*w/2,h,d/2) for s in(-1,1)])
def facade(w,floors,cols,seed=0,wall='wall',fh=.62,lit=.6,frame='black',balc=.3,win=(.30,.40),bars=(2,2),depth=.5,trim=None,off='navy',thing=True): # a front with its windows, faces +z, stands on y=0
    r=random.Random(seed); h=fh*floors+.18; g=[slab(w,h,depth,wall).at(0,h/2,-depth/2)]
    for f in range(floors):
        if trim: g.append(slab(w+.03,.03,.05,trim).at(0,fh*(f+1)+.03,.012))
        for c in range(cols):
            x=-w/2+w*(c+.5)/cols; y=fh*(f+.56); a=r.random(); k='win' if a<lit*.72 else 'win2' if a<lit else off
            g.append(window(*win,k,r.randint(0,9999),bars,frame,thing=thing and k!=off).at(x,y,0)); r.random()<balc and g.append(balcony(win[0]+.12,k=frame).at(x,y-win[1]/2-.02,0))
    g.append(slab(w+.08,.07,depth+.08,trim or wall).at(0,h,-depth/2)); return join(g)
def streetlamp(h=1.7,k='black',glow='win'): return join([lathe([[(.075,0),(.075,.04),(.045,.10),(.032,.20),(.020,.45),(.016,h-.18)]],18).mat(G(k)),lathe([[(.030,h-.18),(.040,h-.15),(.055,h-.02)]],8).mat(G(glow)),lathe([[(.075,h-.02),(.045,h+.05),(.012,h+.08),(0,h+.13)]],8).mat(G(k)),slab(.20,.010,.010,k).at(0,h-.24,0)])
def chair(k='orange'): return join([cyl(.085,.014,.004,18).at(0,.20,0).mat(G(k))]+[tube([(sx*.06,.20,sz*.06),(sx*.075,0,sz*.075)],.007,6).mat(G('black')) for sx in(-1,1) for sz in(-1,1)]+[tube([(-.078,.20,-.03),(-.092,.33,-.05),(-.092,.39,0),(-.092,.33,.05),(-.078,.20,.03)],.008,6).mat(G(k))])
def cafe(k='cream'): return join([cyl(.15,.014,.004,30).at(0,.28,0).mat(G(k)),cyl(.012,.28,.002,8).mat(G('black')),cyl(.08,.010,.003,18).mat(G('black')),cyl(.020,.030,.004,12).at(.04,.294,.02).mat(G('black'))])
def awning(w=1.2,d=.42,h=.24,k='yellow',n=6): return join([surf(np.array([[(x0,h,0),(x1,h,0)],[(x0,0,d),(x1,0,d)]])).mat(G(k)) for i in range(n) for x0,x1 in((-w/2+w*i/n+.004,-w/2+w*(i+1)/n-.004),)]+[slab(w,.07,.012,k).at(0,-.035,d),slab(w,.012,.014,'black').at(0,.002,d+.002)])
def palm(h=1.5,seed=0,k='black'):
    r=random.Random(seed); t=[(.05*math.sin(q*2.2)*h,h*q,0) for q in np.linspace(0,1,9)]; x0,y0,_=t[-1]; o=[tube(t,[.030-.010*q for q in np.linspace(0,1,9)],7)]
    for i in range(13): a=-.35+i*(math.pi+.7)/12; L=h*r.uniform(.27,.36); c,s=math.cos(a),math.sin(a); p=[(x0+c*L*q,y0+s*L*q-.55*L*q*q,(i%3-1)*.03*q) for q in np.linspace(0,1,7)]; o.append(surf(np.array([[(a_[0],a_[1]+.018*h*math.sin(math.pi*min(1,j/6+.12)),a_[2]) for j,a_ in enumerate(p)],[(a_[0],a_[1]-.045*h*math.sin(math.pi*min(1,j/6+.12)),a_[2]) for j,a_ in enumerate(p)]])))
    return join(o).mat(G(k))
def car(k='yellow',roof=None): # a plain saloon in true proportion, faces +x, 1.5 long
    S_=[(-.75,.16),(-.75,.30),(-.70,.335),(-.42,.355),(-.28,.50),(.12,.505),(.30,.36),(.68,.32),(.75,.27),(.75,.16)]; g=[extrude([(np.array(S_),[])],.58,(0,0)).at(0,0,-.29).mat(G(k))]
    for s in(-1,1): g+=[extrude([(np.array([(-.38,.36),(-.26,.475),(-.09,.475),(-.09,.36)]),[]),(np.array([(-.06,.36),(-.06,.475),(.105,.475),(.245,.36)]),[])],.004,(0,0)).at(0,0,s*.292-.002).mat(G('black'))]
    g+=[surf(np.array([[(.135,.492,-.25),(.135,.492,.25)],[(.292,.372,-.27),(.292,.372,.27)]])).at(.006,.006,0).mat(G('black')),surf(np.array([[(-.292,.492,-.25),(-.292,.492,.25)],[(-.415,.365,-.27),(-.415,.365,.27)]])).at(-.006,.006,0).mat(G('black'))]
    for x in(-.45,.45):
        for s in(-1,1): g+=[cyl(.115,.07,.01,22).tf(T(x,.115,s*.27-.035)@RX(math.pi/2)).mat(G('black')),cyl(.055,.076,.004,16).tf(T(x,.115,s*.27-.038)@RX(math.pi/2)).mat(G('sky'))]
    g+=[slab(.012,.05,.10,'win').at(.752,.265,s*.20) for s in(-1,1)]+[slab(.012,.045,.12,'red').at(-.752,.275,s*.20) for s in(-1,1)]+[slab(.03,.035,.58,'steel').at(s*.755,.19,0) for s in(-1,1)]
    return join(g)
# ---- people: dark cut-outs, never a face, never a likeness
def _limb(*P): return so.unary_union([sg.MultiPoint([a[:2],b[:2]]).convex_hull if False else sg.GeometryCollection([sg.Point(a[0],a[1]).buffer(a[2],12),sg.Point(b[0],b[1]).buffer(b[2],12)]).convex_hull for a,b in zip(P,P[1:])])
def person_shape(pose='stand',ph=0.,hat=False,coat=True,umbrella=False,bag=False,skirt=False,thobe=False,parts=False): # 1 tall, feet on y=0, side poses look to +x
    U=[]; sh=.79
    if pose=='stand':
        if thobe: U.append(sg.Polygon([(-.088,.79),(.088,.79),(.074,.52),(.088,.05),(-.088,.05),(-.074,.52)]).buffer(.016)); U+=[_limb((s*.05,.05,.02),(s*.075,.018,.018)) for s in(-1,1)]
        else: U+=[_limb((s*.040,.48,.046),(s*.046,.26,.034),(s*.050,.04,.022),(s*.075,.018,.018)) for s in(-1,1)]; U.append(sg.Polygon([(-.085,.80),(.085,.80),(.070,.56),(.105 if coat else .068,.34 if coat else .46),(-.105 if coat else -.068,.34 if coat else .46),(-.070,.56)]).buffer(.022))
        U+=[_limb((s*.098,.775,.034),(s*.128,.62,.027),(s*.118,.47,.020)) for s in(-1,1)]; hd=(0,.925); U.append(_limb((0,.80,.04),(0,.88,.030)))
    elif pose=='walk':
        a=math.sin(ph)*.52; b=-a; L=lambda q,k:((0,.49,.050),(.24*math.sin(q),.49-.24*math.cos(q),.036),(.24*math.sin(q)+.225*math.sin(q-k),.49-.24*math.cos(q)-.225*math.cos(q-k),.023)); 
        for q,k in((a,max(0,.75*math.cos(ph))),(b,max(0,-.75*math.cos(ph)))):
            P=L(q,k); f=P[-1]; U.append(_limb(*P,(f[0]+.045,f[1]-.012,.016)))
        U.append(sg.Polygon([(-.050,.80),(.062,.80),(.066,.60),(.085 if coat else .052,.35 if coat else .47),(-.105 if coat else -.055,.34 if coat else .47),(-.062,.60)]).buffer(.022)); w=.34*math.sin(ph); U.append(_limb((.004,.775,.034),(-.155*math.sin(w)-.012,.625,.027),(-.155*math.sin(w)+.06-.09*math.sin(w),.49,.020))); hd=(.022,.925); U.append(_limb((.005,.80,.040),(.016,.88,.030)))
    else: # sit, on a seat .27 high; 'bowed' = head low
        l=.10 if pose=='bowed' else .03; U+=[_limb((0,.31,.058),(.21,.30,.044),(.215,.03,.024),(.262,.018,.017)),_limb((0,.31,.058),(.19,.29,.044),(.165,.03,.024),(.212,.018,.017)),sg.Polygon([(-.062,.29),(.052,.29),(.045+l*.7,.60),(-.050+l*.7,.60)]).buffer(.026),_limb((l,.575,.036),(.10+l*.6,.44,.028),(.20,.40 if pose!='bowed' else .47,.021))]; hd=(l*1.9+.02,.725-l*.55); U.append(_limb((l*.9,.60,.038),(hd[0]-.012,hd[1]-.04,.028)))
    hx_,hy=hd; U.append(sg.Point(0,0).buffer(1,24)); U[-1]=shapely.affinity.translate(shapely.affinity.scale(U[-1],.050,.063,origin=(0,0)),hx_,hy)
    if thobe: U+=[sg.Polygon([(hx_-.040,hy+.050),(hx_,hy+.068),(hx_+.040,hy+.050),(hx_+.052,hy-.005),(hx_+.064,hy-.060),(hx_+.100,hy-.128),(hx_-.100,hy-.128),(hx_-.064,hy-.060),(hx_-.052,hy-.005)]).buffer(.006),sg.box(hx_-.055,hy+.034,hx_+.055,hy+.047)]
    if hat: U+=[shapely.affinity.translate(shapely.affinity.scale(sg.Point(0,0).buffer(1,24),.105,.016,origin=(0,0)),hx_+.008,hy+.026),sg.Polygon([(hx_-.055,hy+.026),(hx_+.055,hy+.026),(hx_+.040,hy+.098),(hx_+.004,hy+.088),(hx_-.040,hy+.098)]).buffer(.006)]
    if umbrella: c=(hx_+.06,hy+.04); dome=sg.Point(c).buffer(.30,40).intersection(sg.box(c[0]-.4,c[1]+.02,c[0]+.4,c[1]+.5)); dome=shapely.affinity.scale(dome,1,.62,origin=(c[0],c[1]+.02)); dome=dome.difference(so.unary_union([sg.Point(c[0]-.225+.15*i,c[1]-.012).buffer(.082,16) for i in range(4)])); U+=[dome,sg.box(c[0]-.006,.52,c[0]+.006,c[1]+.24),_limb((.09,.775,.03),(.135,.64,.026),(c[0],.60,.020))]
    if bag: U.append(sg.box(.095,.30,.215,.42).buffer(.008) if pose!='sit' else sg.box(-.30,.0,-.12,.15).buffer(.008))
    if parts: return U
    return so.unary_union(U).buffer(.004).buffer(-.004)
def person(h=.62,k='black',rim=None,flip=False,**kw): # a card .012 thick. rim: colour of the light on one side
    S_=person_shape(**kw); S_=shapely.affinity.scale(S_,-h if flip else h,h,origin=(0,0)); f=lambda q,z,m:[extrude([(np.array(p.exterior.coords)[:-1][::(-1 if not p.exterior.is_ccw else 1)],[np.array(i.coords)[:-1] for i in p.interiors])],.004,(0,0)).at(0,0,z).mat(G(m)) for p in _polys(q) if p.area>1e-5]
    g=f(S_,0,k)
    if rim: e=S_.difference(shapely.affinity.translate(S_,-.014 if not flip else .014,-.004)); g+=f(e.buffer(-.0008),.006,rim)
    return join(g)
def walkers(name,h=.62,k='black',n=12,**kw): # n steps of a walk as models: v.add(D[walk(name,t)],T(x,0,z))
    for i in range(n): model(f'{name}{i}',person(h,k,pose='walk',ph=2*math.pi*i/n,**kw).mat(0),[G(k)],ao=False)
def walk(name,t,speed=1.05,n=12): return f'{name}{int(t*speed*n)%n}'   # one full stride per 1/speed seconds: move it .40*h*... see step_len
def step_len(h): return .92*h   # metres walked in one full stride; x = x0 + t*speed*step_len(h) keeps the feet from sliding
def shade_of(v,name,M,d=(1.,-.55,.35),y=.006,k='shade',look=None): # the flat shadow of a moving model. d: the way the light travels
    if look: MOOD[0]=look
    F=np.array([[1,-d[0]/d[1],0,0],[0,0,0,y],[0,-d[2]/d[1],1,0],[0,0,0,1.]]); v.add(D[name],F@M,[G(k)]*8); MOOD[0]=''
def flatworld(name,parts,L,amb=.5,box=((-3,.05,-3),(3,2.6,3))): # a place for flat pictures: direct light only, no bounces. Ready in seconds instead of minutes
    return Set(name,parts,L,sky('#8890A0','#8890A0','#808080',amb),box=box,res=(2,2,2),envpos=(0,1,1.5),nh=24,ns=4,passes=0)
