"""Numbers as things on a table. from data import *   (brings gis, library, motion, kit). Call build_library(); build_gis(); build_data() in build().
Every number comes from a file with its source, nothing is typed in the direction:
  rows=series('research/series/x.csv')      first lines '# source: ...' and '# url: ...', then a header. No source = refused
  CHART  c=Chart('close',{'صب واي':pts},title='...',source=rows.source)    pts=[(x,value)]. A printed board on a desk, axis starts at zero unless you say so (then the board says it)
         c.view(x,value,dist) c.line(v,t,a,b,'name') c.cols(v,t,a,'name') c.mark(v,t,a,b,x,value,'text') c.pt(x,value)
  TILES  tiles(v,t,a,56)                    56 of 100 real pieces of land, two colours
  SOURCE source(v,t,a,b,'QSR 2026')         the small line at the bottom left. Every shot that shows a number or a map has one"""
from gis import *
from motion import _hx
class Rows(list): source=url=''
def series(path): # -> list of dicts, numbers already numbers
    o=Rows(); L=[]
    for q in open(path,encoding='utf-8-sig'):
        m=re.match(r'#\s*(source|url)\s*:\s*(.+)',q)
        if m: setattr(o,m[1],m[2].strip())
        elif q.strip() and not q.startswith('#'): L.append(q)
    if not o.source: raise ValueError(f'{path}: no "# source:" line. A number without a source does not go on screen')
    def num(x):
        try: return float(x.replace(',','').replace('−','-'))
        except Exception: return x
    o+= [{k.strip():num(x.strip()) for k,x in r.items()} for r in csv.DictReader(L)]; return o
def ar(n,dec=0): s=f'{abs(n):,.{dec}f}'; return ('−' if n<0 else '')+s
def nice(lo,hi,n=5): # round axis steps
    q=(hi-lo)/n or 1; p=10**math.floor(math.log10(q)); st=next(k*p for k in (1,2,2.5,5,10) if k*p>=q*.999); a=math.floor(lo/st+1e-9)*st; return a,math.ceil(hi/st-1e-9)*st,st
class Chart:
    """a big printed board standing on a desk. data={'name':[(x,value),...]}. xt: {x:'text'} printed under the axis (default: the x values). lo: start of the axis, 0 unless said otherwise"""
    def __init__(s,name,data,title='',unit='',source='',lo=None,hi=None,xt=None,every=1,w=3.0,h=1.45,dec=0):
        s.key,s.data,s.title,s.unit,s.src,s.w,s.h,s.dec='chart_'+name,{k:[(float(a),float(b)) for a,b in q] for k,q in data.items()},title,unit,source,w,h,dec
        if not source: raise ValueError(name+': a chart needs its source')
        V=[b for q in s.data.values() for _,b in q]; X=sorted({a for q in s.data.values() for a,_ in q}); s.y0,s.y1,s.st=nice(min(0,min(V)) if lo is None else lo,max(V+[0]) if hi is None else hi); s.cut=lo is not None and lo>0; n=len(X); d=min(np.diff(X)) if n>1 else 1.; s.x0,s.x1=X[0]-d*.7,X[-1]+d*.7; s.d=d; s.xs=X; s.xt=xt or {x:f'{x:g}' for x in X[::every]}
        s.L,s.R,s.B,s.T=-w/2+.30,w/2-.10,.18,h-.24; BUILD[s.key]=s._room
    def u(s,x): return s.L+(x-s.x0)/(s.x1-s.x0)*(s.R-s.L)
    def y(s,q): return s.B+(q-s.y0)/(s.y1-s.y0)*(s.T-s.B)
    def pt(s,x,q,z=.03): return (s.u(x),TOP+.03+s.y(q),z)
    def _print(s): # the board: paper colour ink on dark, thin grid, axis words
        W_=3072; k=W_/s.w; H_=int(s.h*k); o=np.ones((H_,W_,3),F32)*np.array(_hx('#20343A'),F32); n=SF._noise(512,60,4,4); o*=(.93+.14*cv2.resize(n,(W_,H_)))[...,None]; P=np.array(_hx(PAPER),F32); X=lambda x:int((x+s.w/2)*k); Y_=lambda y:int((s.h-y)*k)
        def ln(p,q,a,w): m=np.zeros((H_,W_),np.uint8); cv2.line(m,p,q,255,w,cv2.LINE_AA); m=m[...,None].astype(F32)/255*a; o[:]=o*(1-m)+P*m
        def word(t,x,y,z,a=1.,al='c',wt='s',col=PAPER):
            im,w,an=txt(t,z,col,wt,0); h_,w_=im.shape[:2]; x0=int(x-w_/2-{'c':0,'r':w/2,'l':-w/2}[al]); y0=int(y-an[1]*h_); a_=im[...,3:].astype(F32)/255*a; ys,xs=max(0,y0),max(0,x0); q=o[ys:y0+h_,xs:x0+w_]; I_=im[ys-y0:ys-y0+q.shape[0],xs-x0:xs-x0+q.shape[1]]; A_=a_[ys-y0:ys-y0+q.shape[0],xs-x0:xs-x0+q.shape[1]]; q[:]=q*(1-A_)+I_[...,:3].astype(F32)*A_
        for i in range(int(round((s.y1-s.y0)/s.st))*2+1):
            q=s.y0+i*s.st/2; y=Y_(s.y(q)); big=i%2==0; ln((X(s.L),y),(X(s.R),y),.26 if big else .09,3 if big else 2); big and word(ar(q,s.dec),X(s.L)-24,y,46,.72,'r','n')
        for x in s.xs: ln((X(s.u(x)),Y_(s.B)),(X(s.u(x)),Y_(s.T)),.06,2)
        ln((X(s.L),Y_(s.y(max(s.y0,min(0,s.y1))))),(X(s.R),Y_(s.y(max(s.y0,min(0,s.y1))))),.95,7)
        for x,t in s.xt.items(): word(str(t),X(s.u(x)),Y_(s.B)+58,46,.85,'c','n')
        word(s.title,X(s.R),Y_(s.h-.10),78,1.,'r','k'); s.unit and word(s.unit,X(-s.w/2)+90,Y_(s.h-.10),46,.8,'l'); word(s.src+('   المحور لا يبدأ من الصفر' if s.cut else ''),X(s.R),Y_(.036),24,.42,'r','r')
        return np.clip(o,0,255).astype(np.uint8)
    def _room(s):
        m=MATS; w,h=s.w,s.h; tex('sk_'+s.key,s._print()[...,::-1]); bd=mat(s.key,'#ffffff','sk_'+s.key,f0=.03,rough=4); y=TOP+.03+h/2; g=[]; r=random.Random(7)
        g+=[plane(w,h,.08).at(0,y,0).mat(bd),SF.uv(rbox(w+.10,h+.10,.03,.006,2),3,1.5).at(0,y,-.018).mat(m['iron'])]
        for x,yy,a,b in ((0,y+h/2+.035,w+.14,.07),(0,y-h/2-.030,w+.14,.06)): g+=[SF.uv(rbox(a,b,.055,.010,3),3,.12).at(x,yy,0).mat(m['planks_d'])]
        for sx in(-1,1): g+=[SF.uv(rbox(.07,h+.13,.055,.010,3),.12,1.6).at(sx*(w/2+.035),y,0).mat(m['planks_d'])]+[rbox(.12,.12,.012,.003,1).at(sx*(w/2+.02),y+sy*(h/2+.02),.026).mat(m['brass_b']) for sy in(-1,1)]+[SF.bolts([(sx*(w/2+.02+a),y+sy*(h/2+.02+b),.032) for sy in(-1,1) for a in(-.035,.035) for b in(-.035,.035)],.008,.005,m['steel'],'z')]
        g+=[rbox(w-.2,.012,.05,.003,1).at(0,y-h/2+.006,.035).mat(m['brass_b'])]
        g+=[SF.uv(rbox(6.5,.09,1.9,.014,3,.08),4,1.6).at(0,TOP-.075,.55).mat(m['planks']),SF.uv(plane(10,4.4,.25),6,3).at(0,2.1,-.95).mat(m['plast'])]
        for i in range(9): g+=[rbox(.05+.018*(i%3),.30+.03*(i%4),.21,.005,1).at(-w/2-.62+.074*i-.35,TOP-.03+.15+.015*(i%4),-.28).mat(m[['navy','leath','green','cloth_o','grey'][i%5]])]
        for i in range(8): L_=r.uniform(.5,.8); g+=[cyl(.032,L_,.004,14).tf(T(w/2+.35+.03*(i%3),TOP+.004+.062*(i//3),-.05+.075*(i%3)-.1)@RY(1.35+r.uniform(-.1,.1))@RZ(math.pi/2)).mat(m[r.choice(['paper','cream','blueprint'])])]
        for i in range(4): g+=[rbox(.30,.0035,.21,.001,1).tf(T(-1.28+.03*i,TOP-.026+.004*i,.62+.02*i)@RY(.25+.12*i)).mat(m['cream' if i%2 else 'paper'])]
        g+=[cyl(.007,.19,.002,8).tf(T(1.05+.06*i,TOP-.018,.60+.03*i)@RY(.5+.5*i)@RZ(math.pi/2)).mat(m[k]) for i,k in enumerate(('cloth_o','navy','steel'))]+[lathe([[(.085,0),(.098,0),(.098,.02),(.085,.02),(.085,0)]],40).at(1.45,TOP-.028,.62).mat(m['brass_b']),cyl(.084,.006,.001,36).at(1.45,TOP-.022,.62).mat(m['porth']),cyl(.013,.17,.004,12).tf(T(1.54,TOP-.015,.62)@RZ(-math.pi/2)).mat(m['planks'])]
        for sx in(-1,1): g+=[tube([(sx*.95,y+h/2+.05,-.03),(sx*.95,y+h/2+.24,.10),(sx*.95,y+h/2+.27,.40)],.012,10).mat(m['brass_b']),lathe([[(.022,.10),(.05,.09),(.10,-.03)],[(.10,-.03),(.096,-.03),(.04,.08),(0,.09)]],36).tf(T(sx*.95,y+h/2+.20,.43)@RX(-.35)).mat(m['cloth_o']),sphere(.035,14,10).at(sx*.95,y+h/2+.20,.425).mat(m['led_w'])]
        L=[area((sx*.95,y+h/2+.17,.50),(sx*.65,y-.25,0),.22,.12,'#FFE0B0',30) for sx in(-1,1)]+[area((-2.4,2.6,2.6),(0,y-.2,0),1.6,1.2,'#FFEFD8',30),area((2.8,2.0,2.2),(0,y,0),1.4,1.4,'#8FB0E0',10)]
        return world(s.key,{'board':join(g)},L,('#182130','#1D2735','#15130F',.42),box=((-w/2,TOP,.05),(w/2,TOP+h,1.)),res=(9,6,4),envpos=(0,TOP+.7,.7))
    def view(s,x=None,q=None,dist=2.95,turn=0.,up=.0,fov=34,**k): # camera looking at a place of the chart
        c=(0.,TOP+.03+s.h/2,0.) if x is None else s.pt(x,q if q is not None else (s.y0+s.y1)/2,0.); a=math.radians(turn); kw=dict(dof=3.,focus=dist); kw.update(k); return cam(s.key,(c[0]+dist*math.sin(a),c[1]+up+.10,dist*math.cos(a)),c,fov,**kw)
    def line(s,v,t,a,b,name,col=HERO,w=4.2,out=None,upto=None,dots=True): # true line through the points. upto=x stops there
        Q=[p for p in s.data[name] if upto is None or p[0]<=upto]; P=[s.pt(x,q,.012) for x,q in Q]; trail(v,t,a,b,P,col,w,True,out)
        if dots and t>=a:
            L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.array(P),axis=0),axis=1))]/max(1e-9,np.linalg.norm(np.diff(np.array(P),axis=0),axis=1).sum()) if len(P)>1 else [0]; k=eio(t,a,b)
            for p,l in zip(P,L): c=on(v,p); c and dot(v,*c,w*.95*seg(k,l,l+.03),PAPER,1. if out is None else 1-ein(t,out,out+.3,2))
    def cols(s,v,t,a,name,dt=.12,times=None,wide=.56,col='hero_f',show=True,size=44): # columns that stand on the axis, or hang from it when the value is below zero
        for i,(x,q) in enumerate(s.data[name]):
            a_=times[i] if times is not None else a+i*dt; k=eout(t,a_,a_+.7,4)
            if t<a_: continue
            ev('bar',a_,.3); w=s.d/(s.x1-s.x0)*(s.R-s.L)*wide; b=max(s.y0,min(0,s.y1)); h=(s.y(q)-s.y(b))*k; x0,y0,_=s.pt(x,b); sg=1 if h>=0 else -1; h=max(abs(h),.002)
            v.add(D['column'],T(x0,y0,.006)@S(w,h*sg,1.) if sg>0 else T(x0,y0,.006)@RZ(math.pi)@S(w,h,1.),M(col,'brass_b')); p=on(v,(x0,y0+sg*h,.075)); show and p and put(v,ar(q,s.dec),p[0],p[1]-sg*size*.75,size,PAPER,'c','n',seg(k,.5,.95),halo=.7)
    def mark(s,v,t,a,b,x,q,text,sub='',**k): callout(v,t,a,b,s.pt(x,q,.03),text,sub,**k)
def source(v,t,a,b,text,x=64,y=1050,size=17): # the owner's rule: tiny and faint, only the name a reader knows (QSR Magazine 2021). No 'المصدر', no tool, no file, no website path. The full links go in the YouTube text
    al=seg(t,a,a+.4)*(1-ein(t,b,b+.3,2)); re.search(r'https?:|github|\.(csv|json|com|org)\b|/',text) and sys.exit(f'source line for viewers, not for researchers: {text}'); put(v,text,x,y,size,PAPER,'l','s',.46*al,halo=.25)
def g_plot(on_=True): # a piece of land cut out of the ground: turf, two layers of soil with stones, corner stakes
    m=MATS; r=random.Random(3 if on_ else 4); g=[SF.uvbox(rbox(.94,.10,.94,.02,2,.2),.6).at(0,.27,0).mat(m['turf' if on_ else 'bare']),SF.uvbox(rbox(.92,.13,.92,.015,2,.2),.5).at(0,.165,0).mat(m['soil_a']),SF.uvbox(rbox(.93,.11,.93,.015,2,.2),.5).at(0,.055,0).mat(m['soil_b'])]
    g+=[rock(r.uniform(.03,.06),i).at(sx*.45,r.uniform(.06,.2),r.uniform(-.35,.35)) for i,sx in enumerate((-1,1,1,-1))]+[rock(r.uniform(.03,.06),i+5).at(r.uniform(-.35,.35),r.uniform(.06,.2),.45) for i in range(3)]
    if on_: g+=[bush(i,.16).at(r.uniform(-.3,.3),.32,r.uniform(-.3,.3)) for i in range(3)]+[rbox(.035,.20,.035,.006,1).at(sx*.42,.40,sz*.42).mat(m['hero_f']) for sx in(-1,1) for sz in(-1,1)]+[tube([(-.42,.46,-.42),(.42,.46,-.42),(.42,.46,.42),(-.42,.46,.42),(-.42,.46,-.42)],.010,6).mat(m['hero_f'])]
    return join(g)
def tiles(v,t,a,n,of=100,cols=10,x=0.,y=None,z=0.,size=1.30,b=None,order=None): # n of `of` pieces of land rise and take the colour. exact count, always
    assert float(n).is_integer(),'tiles shows whole pieces: round the number and say about'; y=.612 if y is None else y; p=size/cols; rows=math.ceil(of/cols); lit=0; b=b or a+1.6
    for i in range(of):
        X=x+(i%cols-(cols-1)/2)*p; Z=z+(i//cols-(rows-1)/2)*p; k=back(t,a+(b-a)*i/max(1,n),a+(b-a)*i/max(1,n)+.35,1.4) if i<n else 0.; lit+=t>=a+(b-a)*i/max(1,n) and i<n
        if k>.01 and i<n: i%6==0 and ev('drop',a+(b-a)*i/n+.2,'box'); v.add(D['plot1'],T(X,y+.030*k,Z)@S(p*.97))
        else: v.add(D['plot0'],T(X,y,Z)@S(p*.97))
    return lit
def build_data(): # call after build_library() and build_gis()
    SF.skin('turf','felt','#4F5C36',seed=2,rough=5,f0=.02); SF.skin('bare','sand','#8C8371',seed=3,rough=5,f0=.02); SF.skin('soil_a','concrete','#6B4E38',seed=4,rough=5,f0=.02); SF.skin('soil_b','concrete','#4C3A2C',seed=5,rough=5,f0=.02); rich('plot1',g_plot(True),ao=False); rich('plot0',g_plot(False),ao=False)
    model('column',join([rbox(1,1,.055,.004,2).at(0,.5,.030).mat(0),rbox(1.04,.010,.064,.002,1).at(0,.998,.030).mat(1)]),M('hero_f','brass_b'),ao=False)
