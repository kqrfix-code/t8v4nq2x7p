"""Real geography as things you can film. from gis import *   (brings library, motion, kit)
Every line comes from open data, nothing is drawn by hand:
  Natural Earth 1:10m (public domain): borders, coast, rivers, lakes, roads, towns with their Arabic names   - from GitHub
  ETOPO1 at 10 arc-minutes (NOAA): heights and sea depth, true everywhere, smooth below 20 km                 - from GitHub
  Natural Earth shaded relief (public domain): the look of the ground                                         - from PyPI
  OpenStreetMap (ODbL, credit it on screen) or a city's open data: streets and buildings of one place          - Site()
  Finer heights, only if the session may reach s3.amazonaws.com: Map(..., fine=True)
  MAP    m=Map('nm',lon,lat,width_km)   a relief map on a table, equal-area, north up, with a true ruler. m.view(lon,lat,dist) m.pin m.name m.border m.tint m.route m.ring m.dots m.bars m.plates m.xyz
  SITE   s=Site('loop',lon,lat,width_m,[files])   a real quarter as a model, every building at its true height. The same tools: view pin name route ring
  GLOBE  g=Globe(lon,lat)               g.draw(v) g.pt(lon,lat,h) g.route g.orbit
  km((lon,lat),(lon,lat))               true distance on the ellipsoid.   read(path)  your own GeoJSON, KML, GPX, CSV, SHP
Borders are drawn as Saudi Arabia draws them (VIEW), and what it does not recognise is never named (UNNAMED)."""
from library import *
from motion import _hx
import json, subprocess, sys, urllib.request, csv, re
import shapely, shapely.geometry as sg, shapely.ops as so
from pyproj import Geod, Proj
CACHE=os.path.expanduser('~/.cache/miniature-gis/'); NE='https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/'; WGS=Geod(ellps='WGS84')
def fetch(name,url):
    p=CACHE+name
    if os.path.exists(p): return p
    os.makedirs(CACHE,exist_ok=True); print('downloading',name,flush=True)
    tmp=p+f'.{os.getpid()}.part'
    try:
        with urllib.request.urlopen(url,timeout=90) as r, open(tmp,'wb') as f:
            while (b:=r.read(1<<20)): f.write(b)
        try: os.link(tmp,p)
        except FileExistsError: pass
        os.unlink(tmp)
    finally:
        if os.path.exists(tmp):
            try: os.unlink(tmp)
            except OSError: pass
    return p
_ne={}
def ne(layer): # one Natural Earth layer: [(shape, properties)]
    if layer not in _ne: _ne[layer]=[(sg.shape(f['geometry']),{k.upper():v for k,v in f['properties'].items()}) for f in json.load(open(fetch(f'ne_10m_{layer}.geojson',NE+f'ne_10m_{layer}.geojson'),encoding='utf-8'))['features'] if f['geometry']]
    return _ne[layer]
VIEW='sau'                                    # the owner's rule: borders as Saudi Arabia draws them
UNNAMED={'ISR','TWN','KOS','CYN','SOL','SAH'}  # the owner's rule: never named or shown apart, neither they nor their towns. Change only if he says so
def countries(view=None): view=VIEW if view is None else view; return ne('admin_0_countries'+('_'+view if view else ''))
def country(code,view=None): # three letters: SAU, USA
    for g,p in countries(view):
        if code in (p.get('ADM0_A3'),p.get('ISO_A3'),p.get('ISO_A3_EH')): return g,p
    raise KeyError(code)
def town(name): # real coordinates of a town: English or Arabic name. If several share it, the largest
    q=[p for _,p in ne('populated_places') if name in (p.get('NAME'),p.get('NAMEASCII'),p.get('NAME_AR'))]
    if not q: raise KeyError(f'{name}: not in Natural Earth. Look its coordinates up, keep the source in research/places.csv')
    p=max(q,key=lambda p:p.get('POP_MAX') or 0); return (p['LONGITUDE'],p['LATITUDE'])
def places(path='research/places.csv'): # name,lon,lat,source: a point without a source is refused
    o={}
    for r in csv.DictReader(open(path,encoding='utf-8-sig')):
        if not (r.get('source') or '').strip(): raise ValueError(f"{r.get('name')}: no source for its coordinates")
        x,y=float(r['lon']),float(r['lat']); assert -180<=x<=180 and -90<=y<=90,(r,'lon and lat look swapped'); o[r['name']]=(x,y)
    return o
def km(a,b): return WGS.inv(*a,*b)[2]/1000
def great(a,b,n=80): # the shortest line on the earth
    return [a]+[tuple(p) for p in WGS.npts(*a,*b,n)]+[b]
def read(path): # -> list of shapes in lon/lat
    e=path.rsplit('.',1)[-1].lower()
    if e in('geojson','json'): d=json.load(open(path,encoding='utf-8')); return [sg.shape(f['geometry']) for f in d.get('features',[d]) if f.get('geometry')]
    if e=='csv': return [sg.Point(float(r['lon']),float(r['lat'])) for r in csv.DictReader(open(path,encoding='utf-8-sig'))]
    if e=='gpx': s=open(path,encoding='utf-8').read(); P=[(float(re.search(r'lon="([-\d.]+)"',t)[1]),float(re.search(r'lat="([-\d.]+)"',t)[1])) for t in re.findall(r'<(?:trkpt|rtept|wpt)\b[^>]*>',s)]; return [sg.LineString(P)] if len(P)>1 else [sg.Point(P[0])]
    if e=='kml':
        o=[]
        for c in re.findall(r'<coordinates>(.*?)</coordinates>',open(path,encoding='utf-8').read(),re.S): P=[tuple(map(float,q.split(',')[:2])) for q in c.split()]; o.append(sg.Point(P[0]) if len(P)==1 else sg.Polygon(P) if P[0]==P[-1] and len(P)>3 else sg.LineString(P))
        return o
    if e=='shp': import shapefile; return [sg.shape(s.__geo_interface__) for s in shapefile.Reader(path).shapes()]
    raise ValueError(e)
# ---------------------------------------------------------------- heights
_tp=[None]
def topo(lon,lat): # metres, sea depth negative
    if _tp[0] is None:
        import h5py; f=h5py.File(fetch('topo10.nc','https://github.com/fatiando-data/earth-topography-10arcmin/releases/download/v1/earth-topography-10arcmin.nc')); z=f['topography'][:].astype(F32); y,x=f['latitude'][:],f['longitude'][:]; z=z if y[0]<y[-1] else z[::-1]; _tp[0]=(np.pad(z,((0,0),(4,4)),'wrap') if abs(z[:,0]-z[:,-1]).max()>1 else np.pad(z[:,:-1],((0,0),(4,5)),'wrap'),float(x.min()))
    z,x0=_tp[0]; lon,lat=np.asarray(lon,F32),np.asarray(lat,F32); return cv2.remap(z,np.atleast_2d(((lon-x0)%360.)*6+4).astype(F32),np.atleast_2d((lat+90)*6).astype(F32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).reshape(lon.shape)
def topo_fine(lon,lat,zoom): # Terrarium tiles: about 150000/2**zoom metres per pixel
    n=2**zoom; X=(np.asarray(lon)+180)/360*n*256; Y_=(1-np.arcsinh(np.tan(np.radians(lat)))/np.pi)/2*n*256; x0,x1,y0,y1=(int(q//256) for q in (X.min(),X.max(),Y_.min(),Y_.max())); assert (x1-x0+1)*(y1-y0+1)<=64,'too many tiles: lower the zoom'; M_=np.zeros(((y1-y0+1)*256,(x1-x0+1)*256),F32)
    for j in range(y0,y1+1):
        for i in range(x0,x1+1): q=cv2.imread(fetch(f'z{zoom}_{i}_{j}.png',f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{zoom}/{i}/{j}.png')).astype(F32); M_[(j-y0)*256:(j-y0+1)*256,(i-x0)*256:(i-x0+1)*256]=q[...,2]*256+q[...,1]+q[...,0]/256-32768
    return cv2.remap(M_,(X-x0*256-.5).astype(F32),(Y_-y0*256-.5).astype(F32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
_rl=[None]
def relief(lon,lat): # brightness of the shaded ground, 0..1 (about 3.7 km per pixel)
    if _rl[0] is None:
        p=CACHE+'shadedrelief.jpg'
        if not os.path.exists(p): import tempfile,glob,zipfile; d=tempfile.mkdtemp(); subprocess.run([sys.executable,'-m','pip','download','--no-deps','-q','basemap-data','-d',d],check=True); os.makedirs(CACHE,exist_ok=True); open(p,'wb').write(zipfile.ZipFile(glob.glob(d+'/*.whl')[0]).read('mpl_toolkits/basemap_data/shadedrelief.jpg'))
        _rl[0]=cv2.cvtColor(cv2.imread(p),cv2.COLOR_BGR2GRAY).astype(F32)/255
    z=_rl[0]; h,w=z.shape; return cv2.remap(z,(((np.asarray(lon)+180)%360)/360*w-.5).astype(F32),((90-np.asarray(lat))/180*h-.5).astype(F32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_WRAP)
_bm=[None]
def nature(lon,lat): # true colour of the ground from space, 0..255 RGB (NASA Blue Marble, public domain): forests green, deserts sand, ice white. Never one grey for the whole earth
    if _bm[0] is None:
        p=CACHE+'bmng.jpg'
        if not os.path.exists(p): import tempfile,glob,zipfile; d=tempfile.mkdtemp(); subprocess.run([sys.executable,'-m','pip','download','--no-deps','-q','basemap-data','-d',d],check=True); os.makedirs(CACHE,exist_ok=True); open(p,'wb').write(zipfile.ZipFile(glob.glob(d+'/*.whl')[0]).read('mpl_toolkits/basemap_data/bmng.jpg'))
        q=cv2.imread(p)[...,::-1].astype(F32)/255; f=np.clip(q.max(2),1e-3,1); w=((q[...,2]>q[...,0]*1.12)&(q[...,2]>q[...,1]*1.05)).astype(np.uint8)   # sea pixels must not bleed into the coast
        w=cv2.dilate(w,np.ones((3,3),np.uint8)); k=(1-w).astype(F32); a=q*k[...,None]
        for s_ in (3,9,31): b=cv2.GaussianBlur(k,(0,0),s_); c=cv2.GaussianBlur(q*k[...,None],(0,0),s_)/np.maximum(b,1e-3)[...,None]; m=(k<.5)&(b>.02); a[m]=c[m]; 
        _bm[0]=a
    z=_bm[0]; h,w=z.shape[:2]; o=cv2.remap(z,(((np.asarray(lon)+180)%360)/360*w-.5).astype(F32),((90-np.asarray(lat))/180*h-.5).astype(F32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_WRAP); o=np.clip(o,0,1); y=o.mean(-1,keepdims=True); o=np.clip(y+(o-y)*1.12,0,1)**.62; return o*np.array((232,226,206),F32)
# ---------------------------------------------------------------- the map on the table
FLAT_LAND,FLAT_SEA,LINE,HOT='#F0AE2E','#1450A0','#050609','#A5432F'   # graphic maps: one land, one sea, black borders. HOT marks things on them
LAND,SEA=None,'#1D4E6E'   # LAND None = natural colours (the owner's rule). tone darkens them under data
def _polys(g): return [g] if g.geom_type=='Polygon' else [p for q in getattr(g,'geoms',[]) for p in _polys(q)]
def _lines(g): return [g] if g.geom_type in('LineString','LinearRing') else [p for q in getattr(g,'geoms',[]) for p in _lines(q)]
# ---------------------------------------------------------------- the searchlight (detective film): everything falls into night, one hard circle shows the evidence
def searchlight(v,t,a,p,r=.3,lamp=None,n=(0,1,0),out=None,sweep=None,k=1.,beam=.13):
    """p: world point it stops on, r: radius of the pool, lamp: where the lamp hangs, n: the surface normal there, sweep: world offset it comes from"""
    # rule: the light needs a reason. Maps, globe, evidence wall and desk only; never a beam from the sky in an outdoor place, never beside a lamp that is off
    if t<a-.45: return
    p=np.array(p,float); n=np.array(n,float); c=v.cam(); up,rt=c[6:9].astype(float),c[3:6].astype(float); q=eout(t,a-.05,a+.75,3); q=q+.05*math.sin(math.pi*clamp((t-a-.45)/.5))
    lamp=np.array(lamp,float) if lamp is not None else p+n*r*7+up*r*6-rt*r*9
    p=p+(np.array(sweep,float) if sweep is not None else rt*r*3.4)*(1-q); d=np.linalg.norm(p-lamp); ax=(p-lamp)/d; ang=math.atan(r/d); on_=seg(t,a-.45,a+.1)*(1. if out is None else 1-seg(t,out,out+.35))*k
    L=np.array([*lamp,*ax,math.cos(ang),(1-math.cos(ang))*.10,on_,.11,.13,.72,1.10,1.06,.98],np.float32)
    e=np.cross(ax,[.3,1,.2]); e/=np.linalg.norm(e); f=np.cross(ax,e); P=[]
    for w in np.linspace(0,2*math.pi,48,endpoint=False):
        d_=ax*math.cos(ang)+(e*math.cos(w)+f*math.sin(w))*math.sin(ang); s=((p-lamp)@n)/(d_@n) if abs(d_@n)>.12 else d; P.append(lamp+d_*min(max(s,0),d*1.6))
    S=[v.project(q_)[:2] for q_ in P+[lamp] if v.project(q_)[2]>.05]; H_=cv2.convexHull(np.array(S,np.float32))[:,0] if len(S)>2 else np.zeros((3,2),np.float32); v.spotl=(L,np.ascontiguousarray(H_.astype(np.float32)),beam)
class Map:
    def __init__(s,name,lon,lat,width_km,w=2.4,h=1.5,ex=None,tall=.10,px=4096,view=None,names=1.,roads=None,fine=False,towns=True,land=LAND,sea=SEA,hide=(),tone=.70):
        """name: cache name. ex: height of the relief (default: the highest ground stands `tall` metres high). names: size of printed names, 0 = none. hide: words not to print"""
        s.key,s.w,s.h,s.k,s.pov=name,w,h,w/(width_km*1000.),view; s.pj=Proj(proj='laea',lon_0=lon,lat_0=lat,ellps='WGS84'); s.px,s.py=px,int(px*h/w); s.width_km=width_km; s.args=(lon,lat,width_km,w,h,ex,tall,px,view,names,roads,fine,towns,land,sea,tuple(hide),tone); s.land,s.sea,s.tone=land,sea,tone
        X,Y_=np.meshgrid(np.linspace(-w/2,w/2,241),np.linspace(-h/2,h/2,151)); lo,la=s.ll(X,Y_); z=topo_fine(lo,la,max(0,min(12,int(math.log2(150000*241/(width_km*1000)))))) if fine else topo(lo,la); s.fine=fine; s.Z=np.maximum(z,0.); s.ex=ex if ex is not None else tall/max(float(s.Z.max()),300.)
        b=[s.ll(x,y) for x,y in zip(np.r_[X[0],X[-1],X[:,0],X[:,-1]],np.r_[Y_[0],Y_[-1],Y_[:,0],Y_[:,-1]])]; b=np.array(b); s.bb=sg.box(b[:,0].min()-.3,b[:,1].min()-.3,b[:,0].max()+.3,b[:,1].max()+.3); s.names,s.towns,s.hide=names,towns,set(hide); s.roads=width_km<2500 if roads is None else roads
        BUILD['map_'+name]=s._room
    # --- positions
    def ll(s,X,Z): return s.pj(np.asarray(X)/s.k,-np.asarray(Z)/s.k,inverse=True)
    def xz(s,lon,lat): x,y=s.pj(lon,lat); return np.asarray(x)*s.k,-np.asarray(y)*s.k
    def hgt(s,X,Z): return cv2.remap(s.Z.astype(F32),np.atleast_2d((np.asarray(X)/s.w+.5)*240).astype(F32),np.atleast_2d((np.asarray(Z)/s.h+.5)*150).astype(F32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).reshape(np.shape(X))*s.ex
    def xyz(s,lon,lat,up=0.): x,z=s.xz(lon,lat); return (float(x),float(s.hgt(x,z))+TOP+up,float(z))
    def path(s,P,up=.004): P=np.array(P,float); x,z=s.xz(P[:,0],P[:,1]); k=(np.abs(x)<=s.w/2)&(np.abs(z)<=s.h/2); return np.c_[x,s.hgt(x,z)+TOP+up,z][k]
    # --- the picture of the map
    def _pt(s,c,S_=1): c=np.asarray(c,float); x,z=s.xz(c[:,0],c[:,1]); return np.c_[(x/s.w+.5)*s.px,(z/s.h+.5)*s.py]*S_
    def mask(s,g): # shape -> soft 0..1 picture
        m=np.zeros((s.py,s.px),np.uint8)
        for p in _polys(g):
            p=shapely.segmentize(p,.25); a=[np.round(s._pt(r.coords)*16).astype(np.int32) for r in [p.exterior]+list(p.interiors)]; q=np.zeros_like(m); cv2.fillPoly(q,a,255,cv2.LINE_AA,4); m=np.maximum(m,q)
        return m.astype(F32)/255
    def _stroke(s,m,gs,w):
        for g in gs:
            for l in _lines(g): cv2.polylines(m,[np.round(s._pt(l.coords)*16).astype(np.int32).reshape(-1,1,2)],False,255,max(1,int(round(w))),cv2.LINE_AA,4)
        return m
    def clip(s,layer,test=lambda p:True): return [(q,p) for g,p in ne(layer) if test(p) and g.intersects(s.bb) and not (q:=shapely.make_valid(g).intersection(s.bb)).is_empty]
    def image(s):
        f=f'{HERE}/tex/map_{s.key}.png'; key=hashlib.md5(repr(('v8flat',FLAT_LAND,FLAT_SEA,VIEW,sorted(UNNAMED),s.args,INK,PAPER)).encode()).hexdigest(); kf=f+'.key'
        if os.path.exists(f) and os.path.exists(kf) and open(kf).read()==key: return cv2.imread(f)
        W_,H_=s.px,s.py; X,Z=np.meshgrid((np.arange(W_//2)+.5)/(W_//2)*s.w-s.w/2,(np.arange(H_//2)+.5)/(H_//2)*s.h-s.h/2); lo,la=s.ll(X,Z); up=lambda a:cv2.resize(a.astype(F32),(W_,H_),interpolation=cv2.INTER_CUBIC); z=up(topo(lo,la)); rel=up(relief(lo,la)); u=s.px/4096
        C=[(shapely.make_valid(g).intersection(s.bb),p) for g,p in countries(s.pov) if g.intersects(s.bb)]; land=s.mask(so.unary_union([g for g,_ in C])) if C else np.zeros((H_,W_),F32); lk=s.clip('lakes'); lake=s.mask(so.unary_union([g for g,_ in lk])) if lk else np.zeros((H_,W_),F32); wet=np.clip(1-land+lake,0,1)
        hx=lambda c:np.array(_hx(c),F32); r=np.clip((rel-.55)/.40,0,1); n_=None if s.land else np.dstack([up(q) for q in np.moveaxis(nature(lo,la),-1,0)]); g=(hx(s.land) if s.land else n_*s.tone)*(.62+.52*r)[...,None]; hi=np.clip(z/2600,0,1)[...,None]*(.34 if s.land else 0); g=g*(1-hi)+hx('#CFC4AC')*hi*(.6+.55*r)[...,None]
        if s.fine: gx,gy=np.gradient(up(s.Z)); q=np.clip((-gx-gy)*.5/max(1e-6,np.percentile(np.abs(gx+gy),98)),-.4,.4); g=g*(1+q)[...,None]
        step=next(q for q in (100,200,250,500,1000) if np.ptp(np.maximum(z,0))/q<14); c=np.abs(((np.maximum(z,1)/step)%1)-.5); gz=np.hypot(cv2.Sobel(z,cv2.CV_32F,1,0),cv2.Sobel(z,cv2.CV_32F,0,1))/8/step; g=g*(1-.13*np.clip(1.2-(.5-c)/np.maximum(gz,1e-6),0,1)*(z>step*.5))[...,None]   # contour lines, computed
        d=np.clip(-z/5000,0,1); sea=hx(s.sea)*(s.tone if not s.land else 1.)*(1.22-.62*d)[...,None]; sh=cv2.GaussianBlur(land,(0,0),14*u); sea=sea*(1+.55*(sh*(1-land)))[...,None]; o=g*(1-wet[...,None])+sea*wet[...,None]
        q_=.55+.45*min(1.,s.tone/.70); g=hx(FLAT_LAND)*q_*(.93+.07*r)[...,None]; sea=np.broadcast_to(hx(FLAT_SEA)*q_,g.shape); o=g*(1-wet[...,None])+sea*wet[...,None]   # same data, two colours, snow is land
        def ink(gs,w,col,a): 
            nonlocal o
            if gs: m=s._stroke(np.zeros((H_,W_),np.uint8),gs,w).astype(F32)[...,None]/255*a; o=o*(1-m)+hx(col)*m
        q=s.clip('urban_areas') if s.roads else []; m=s.mask(so.unary_union([a for a,_ in q]))[...,None]*.55 if q else 0; o=o*(1-m)+hx('#B9801A')*m
        if s.roads: big=lambda p:(p.get('TYPE') or '') in('Major Highway','Beltway'); R_=s.clip('roads'); ink([a for a,p in R_ if not big(p)] if s.width_km<1300 else [],1.8*u,LINE,.30); ink([a for a,p in R_ if big(p)],3.2*u,LINE,.50)
        ink([a for a,p in s.clip('rivers_lake_centerlines',lambda p:(p.get('SCALERANK') or 9)<=(9 if s.width_km<2500 else 5))],3.4*u,FLAT_SEA,1.); ink([a.boundary for a,_ in lk],3*u,LINE,.9)
        if s.width_km<3500: ink([a for a,p in s.clip('admin_1_states_provinces_lines')],3*u,LINE,.45)
        ink([a.boundary.difference(s.bb.boundary.buffer(.05)) for a,_ in C if not a.is_empty],8*u,LINE,1.)
        for ml in range(-180,181,s._deg()): ink([sg.LineString([(ml,y) for y in np.linspace(-85,85,120)]).intersection(s.bb)],1.2*u,PAPER,.10)
        for ml in range(-80,81,s._deg()): ink([sg.LineString([(x,ml) for x in np.linspace(-180,180,241)]).intersection(s.bb)],1.2*u,PAPER,.10)
        if s.names:
            used=[]
            def word(t,x,y,z,col,a,dot=0,wt='s'):
                nonlocal o
                if not t or t in s.hide: return
                im,w,an=txt(t,round(z,1),col,wt,.55); hh,ww=im.shape[:2]; x0=int(x-(ww/2 if not dot else ww/2+w/2+dot*2.2)); y0=int(y-an[1]*hh); bx=(x0+(ww-w)/2,y-z*.6,x0+(ww+w)/2,y+z*.6)
                if x0<4 or y0<4 or x0+ww>W_-4 or y0+hh>H_-4 or any(bx[0]<b[2] and b[0]<bx[2] and bx[1]<b[3] and b[1]<bx[3] for b in used): return
                used.append(bx); al=im[...,3:].astype(F32)/255*a; q=o[y0:y0+hh,x0:x0+ww]; q[:]=q*(1-al)+im[...,:3].astype(F32)*a
                if dot: cv2.circle(o,(int(x),int(y)),int(dot*1.5),(20,24,30),-1,cv2.LINE_AA); cv2.circle(o,(int(x),int(y)),int(dot),tuple(float(v) for v in _hx(PAPER)),-1,cv2.LINE_AA)
            cap=[]
            if s.towns:
                lim=3 if s.width_km>4000 else 5 if s.width_km>1800 else 8
                T_=sorted(s.clip('populated_places',lambda p:p['SCALERANK']<=lim and p.get('ADM0_A3') not in UNNAMED),key=lambda q:(q[1]['SCALERANK'],-(q[1].get('POP_MAX') or 0)))[:34]
                for a,p in T_[:12]: x,y=s._pt([(a.x,a.y)])[0]; word(p.get('NAME_AR'),x,y,50*u*s.names,LINE,1.,7*u)
            for a,p in sorted(C,key=lambda q:-q[0].area): 
                if a.is_empty or a.area<s.bb.area*.012 or p.get('ADM0_A3') in UNNAMED: continue
                c=shapely.maximum_inscribed_circle(max(_polys(a),key=lambda q:q.area)).coords[0]; x,y=s._pt([c])[0]; word(p.get('NAME_AR'),x,y,(110 if a.area>s.bb.area*.12 else 72)*u*s.names,LINE,.85,0,'k')
            if s.towns: [word(p.get('NAME_AR'),*s._pt([(a.x,a.y)])[0],44*u*s.names,LINE,.95,5*u) for a,p in T_[12:]]
        o=np.clip(o,0,255).astype(np.uint8)[...,::-1]; os.makedirs(HERE+'/tex',exist_ok=True); cv2.imwrite(f,o); open(kf,'w').write(key); [_ne.pop(q,None) for q in ('roads','urban_areas','rivers_lake_centerlines','populated_places','admin_1_states_provinces_lines')]; return o
    def _deg(s): return next(q for q in (1,2,5,10,20) if s.width_km/111/q<14)
    # --- the room: framed relief, true ruler, brass, lamp, map drawers behind
    def _room(s):
        m=MATS; tex('sk_map_'+s.key,s.image()); top=mat('map_'+s.key,'#ffffff','sk_map_'+s.key,f0=.035,rough=4); w,h=s.w,s.h; X,Z=np.meshgrid(np.linspace(-w/2,w/2,241),np.linspace(-h/2,h/2,151)); yy=s.Z*s.ex+TOP; g=surf(np.stack([X,yy,Z],-1),np.stack([X/w+.5,Z/h+.5],-1)); g.N[g.N[:,1]<0]*=-1; g=fixw(g).mat(top); s.geo=g; r=random.Random(5); P=[g]
        P+=[SF.uv(rbox(w+2.4,.09,h+1.5,.014,3,.07),3,2).at(0,TOP-.115,.05).mat(m['planks'])]
        for x,z,a,b in ((0,h/2+.045,w+.18,.09),(0,-h/2-.045,w+.18,.09),(w/2+.045,0,.09,h),(-w/2-.045,0,.09,h)): P+=[SF.uv(rbox(a,.10,b,.012,3,.10),max(a,b)*1.2,.2).at(x,TOP-.035,z).mat(m['planks_d'])]
        P+=[rbox(w+.012,.012,.008,.002,1).at(0,TOP+.012,sz*(h/2+.004)).mat(m['brass_b']) for sz in(-1,1)]+[rbox(.008,.012,h+.012,.002,1).at(sx*(w/2+.004),TOP+.012,0).mat(m['brass_b']) for sx in(-1,1)]
        P+=[rbox(.15,.008,.15,.003,1).at(sx*(w/2+.035),TOP+.018,sz*(h/2+.035)).mat(m['brass_b']) for sx in(-1,1) for sz in(-1,1)]+[SF.bolts([(sx*(w/2+.035+a),TOP+.022,sz*(h/2+.035+b)) for sx in(-1,1) for sz in(-1,1) for a in(-.045,.045) for b in(-.045,.045)],.010,.006,m['steel'])]
        P+=s._ruler()+[x.tf(T(0,-.25,-h/2-1.75)@S(1.55)) for x in interior(green=False)]
        L=[area((-1.9,3.0,.6),(0,TOP,0),1.8,1.4,'#FFF3E2',46),area((2.6,2.6,1.6),(0,TOP,0),1.6,1.6,'#D7E4F2',26),area((0,3.1,-1.2),(0,TOP+.4,-h/2-1.6),2.4,.8,'#FFE7C8',22)]
        return world('map_'+s.key,{'map':g,'room':join(P[1:])},L,('#182130','#1D2735','#15130F',.42),box=((-w/2,TOP+.02,-h/2),(w/2,TOP+1.2,h/2)),res=(9,5,7),envpos=(0,TOP+.5,.3))
    def _ruler(s): # brass and paper, its marks are true kilometres at the middle of the map
        st=next(q for q in (10,20,50,100,200,500,1000,2000) if q*1000*s.k>=.16); n=4; L_=st*1000*s.k*n; W_,H_=2048,256; im=np.full((H_,W_,3),(236,241,244),np.uint8); pad=.06*W_; f=(W_-2*pad)/n
        for i in range(n*10+1): x=int(pad+f*i/10); cv2.line(im,(x,0),(x,(110 if i%10==0 else 76 if i%5==0 else 48)),(40,34,28),6 if i%10==0 else 4,cv2.LINE_AA)
        for i in range(n+1): a,w,_=txt(f'{st*i:,}'+(' كم' if i==n else ''),78,INK,'s',0); x0=int(np.clip(pad+f*i-a.shape[1]/2,0,W_-a.shape[1])); y0=178-a.shape[0]//2; a=a[max(0,-y0):]; y0=max(0,y0); a=a[:H_-y0]; al=a[...,3:]/255.; q=im[y0:y0+a.shape[0],x0:x0+a.shape[1]]; q[:]=(q*(1-al)+a[...,2::-1]).astype(np.uint8)
        nm='ruler_'+s.key; tex('sk_'+nm,im); mt=mat(nm,'#ffffff','sk_'+nm,f0=.04,rough=3); full=L_*W_/(W_-2*pad); x=-s.w/2+full/2+.02; z=s.h/2+.20; s.ruler=(st,n,L_); return [rbox(full+.02,.014,.125,.004,2).at(x,TOP-.061,z).mat(MATS['brass_b']),floor_(full,.11).at(x,TOP-.0525,z).mat(mt)]
    # --- things on the map
    def draw_on(s): stage('map_'+s.key)   # makes s.geo ready
    def view(s,lon=None,lat=None,dist=2.2,turn=0.,down=48.,fov=34,**k): # camera looking at a real place: dist in metres of the room, turn and down in degrees
        x,z=(0.,0.) if lon is None else [float(q) for q in s.xz(lon,lat)]; y=TOP+(float(s.hgt(x,z)) if lon is not None else 0); a,b=math.radians(turn),math.radians(down); kw=dict(dof=3.5,focus=dist); kw.update(k); return cam('map_'+s.key,(x+dist*math.cos(b)*math.sin(a),y+dist*math.sin(b),z+dist*math.cos(b)*math.cos(a)),(x,y,z),fov,**kw)
    def pin(s,v,t,a,lon,lat,k=1.,mat_='hot_f'): # a pin falls on the true point
        q=drop(t,a-.24,.55,.24,'pin')
        if q is None: return
        x,y,z=s.xyz(lon,lat); v.add(D['mappin'],T(x,y+q,z)@S(k),M('steel',mat_,'brass_b')); shadow(v,x+.004,z,.010*k,.6*(1-clamp(q*3)),y); ringp(v,x,y+.004,z,t,a,.055*k,.6,k=.8)
    def light(s,v,t,a,lon,lat,km_=None,**k): searchlight(v,t,a,s.xyz(lon,lat),(km_*1000*s.k if km_ else .22),**k)   # km_: radius on the real ground
    def spot(s,v,t,a,lon,lat,col=HOT,r=7,out=None): # the quiet marker, the first choice: a clean point of light and one thin ring, flat on the true place. No pin at all
        p=on(v,s.xyz(lon,lat,.003))
        if p is None or t<a: return
        ev('call',a,p[0]/960-1); k=back(t,a,a+.4,1.6)*(1. if out is None else 1-ein(t,out,out+.3,2)); q=seg(t,a+.1,a+.9); q<1 and dot(v,*p,r+38*(1-(1-q)**3),col,.7*(1-q)*k,2.5); dot(v,*p,r*1.9*k,PAPER,.95*k,2.5); dot(v,*p,r*k,col,min(1,k))
    def name(s,v,t,a,b,lon,lat,text,sub='',**k): callout(v,t,a,b,s.xyz(lon,lat,.075),text,sub,**k)
    def border(s,v,t,a,b,code,out=None,col=HOT,w=5): # the real border draws itself
        g=country(code,s.pov)[0].intersection(s.bb)
        for i,p in enumerate(sorted(_polys(g),key=lambda q:-q.area)[:12]): c=shapely.simplify(p,s.width_km/111/900).exterior.coords; P=s.path(c); len(P)>2 and trail(v,t,a,b,P,col,w,head=i==0,out=out)
    def tint(s,v,code,k,col=HOT,a=.55): # a country takes a colour: k 0..1
        if k<=.01: return
        s.draw_on(); n=f'{s.key}_{code}'
        if 'tn_'+n not in D:
            q=s.mask(country(code,s.pov)[0].intersection(s.bb)); im=np.full((s.py,s.px,4),255,np.uint8); im[...,3]=(q*255).astype(np.uint8); tex('sk_tn_'+n,im[::2,::2]); m_=mat('tn_'+n,'#ffffff','sk_tn_'+n,f0=0,spec=0,rough=5); CAST[m_]=False; g=s.geo.copy(); g.M[:]=0; g.P=g.P+np.array([0,.0016,0],F32); D['tn_'+n]=Dyn(g,[m_],ao=False)
        v.add(D['tn_'+n],np.eye(4),tint=tuple(q*.55 for q in rgb(col)),alpha=a*k,layer=1,ppos=np.array([0,TOP+.05,0]))
    def glow(s,v,name,codes,k,col=HOT,a=.60,em=0.): # a group of countries takes a colour together. k 0..1
        if k<=.01: return
        s.draw_on(); n=f'{s.key}_{name}'
        if 'gl_'+n not in D:
            G=[shapely.make_valid(country(c,s.pov)[0]) for c in codes if c]; q=np.zeros((s.py,s.px),F32)
            for g in G: q=np.maximum(q,s.mask(g))
            im=np.full((s.py,s.px,4),255,np.uint8); im[...,3]=(q*255).astype(np.uint8); tex('sk_gl_'+n,im[::2,::2]); m_=mat('gl_'+n,'#ffffff','sk_gl_'+n,f0=0,spec=0,rough=5); CAST[m_]=False; g=s.geo.copy(); g.M[:]=0; i=s.__dict__.setdefault('_gn',{}).setdefault(n,len(s.__dict__.get('_gn',{}))); g.P=g.P+np.array([0,.0026+.00016*i,0],F32); D['gl_'+n]=Dyn(g,[m_],ao=False)   # every group has its own thin layer, or only one would be seen
        v.add(D['gl_'+n],np.eye(4),tint=tuple(q*.52 for q in rgb(col)),alpha=min(.74,a)*k,layer=v.__dict__.setdefault('_gl',5),ppos=np.array([0,-60.,0]),em=tuple(q*em*k for q in rgb(col))); v._gl+=1   # inside one layer only the top surface is drawn: every group takes its own
    def route(s,v,t,a,b,P,lift=0.,col=HOT,w=6,out=None,head=True): # P in lon/lat. lift>0: an arc in the air (flight, missile, money)
        Q=s.path(P); 
        if lift: u=np.linspace(0,1,len(Q)); Q=Q+np.c_[0*u,lift*4*u*(1-u),0*u]
        trail(v,t,a,b,Q,col,w,head,out); return Q
    def ring(s,v,t,a,b,lon,lat,r_km,out=None,col=HOT,w=6,up=.006): # a true radius on the ground
        P=[WGS.fwd(lon,lat,q,r_km*1000)[:2] for q in np.linspace(0,360,121)]; Q=s.path(P,up); trail(v,t,a,b,Q,col,w,False,out); return Q
    def dots(s,v,t,a,b,pts,col=HOT,r=2.6,keep=None,dim=.16,at=None,up=.004): # pts: lon,lat pairs, thousands are fine; each lights between a and b. keep=mask, at=second: the others go dim
        P=np.asarray(pts,float); key=(id(pts),len(P))
        if s.__dict__.get('_dk')!=key: x,z=s.xz(P[:,0],P[:,1]); s._dk=key; s._dp=np.c_[x,s.hgt(x,z)+TOP+up,z]; s._din=(np.abs(x)<s.w/2)&(np.abs(z)<s.h/2); s._do=np.random.RandomState(3).permutation(len(P))/max(1,len(P))
        t>=a and ev('ink',a,0.); al=np.clip((t-a-(b-a)*s._do)/.35,0,1)*s._din; 
        if keep is not None and at is not None: al=al*np.where(np.asarray(keep),1.,1-(1-dim)*eio(t,at,at+.8))
        sparks(v,s._dp,al,col,r)
    def bars(s,v,t,a,vals,h=.45,w=.045,col=HOT,dt=.12): # vals={(lon,lat):value}: columns that stand on their real places, height = value
        mx=max(vals.values())
        for i,((lo,la),q) in enumerate(sorted(vals.items(),key=lambda x:-x[1])):
            k=eout(t,a+i*dt,a+i*dt+.8,4)
            if k>0: x,y,z=s.xyz(lo,la); ev('bar',a+i*dt,0.); v.add(D['unitbar'],T(x,y,z)@S(w,h*q/mx*k,w),M('hero_f') if col==HERO else [mat('b_'+col,col,rough=4,f0=.03)])
    def plates(s,v,t,a,vals,h=.32,lo=RIVAL,hi=HERO,dt=.05): # vals={'SAU':value}: countries rise by their value, real outlines
        mx=max(vals.values())
        for i,(c,q) in enumerate(sorted(vals.items(),key=lambda x:x[1])):
            n=f'pl_{s.key}_{c}'
            if n not in D:
                R_=[]
                for p in _polys(shapely.make_valid(country(c,s.pov)[0].simplify(s.width_km/111/1200)).intersection(s.bb)):
                    f=lambda r:np.stack(s.xz(*np.array(r.coords)[:-1].T),1)*[1,-1]; e=f(p.exterior); 
                    if abs(poly_area(e))>1e-4: R_.append((e,[f(r) for r in p.interiors if abs(poly_area(f(r)))>1e-5]))
                sgm=sg.box(-s.w/2,-s.h/2,s.w/2,s.h/2); D[n]=Dyn(extrude(R_,1.,(0,0)).tf(RX(-math.pi/2)),M('paper'),ao=False)
            k=eout(t,a+i*dt,a+i*dt+.9,4)
            if k>0: ev('bar',a+i*dt,0.); f=q/mx; cc=tuple(np.array(rgb(lo))*(1-f)+np.array(rgb(hi))*f); v.add(D[n],T(0,TOP+.002,0)@S(1,max(.004,h*f*k),1),tint=cc,ppos=np.array([*s.xyz(*country(c,s.pov)[0].representative_point().coords[0])]))
class World(Map):
    """the whole world as one relief map on the table, equal-area rectangle (Hobo-Dyer), the seam in the Pacific. The same tools as Map, and glow() for many countries at once"""
    def __init__(s,name='world',w=3.6,land=None,sea='#1B4664',px=4096,tone=.80):
        s.pj=Proj('+proj=cea +lat_ts=37.5 +lon_0=11 +y_0=-600000 +ellps=WGS84'); s.width_km=31795.; s.w=w; s.k=w/(s.width_km*1000); s.h=h=round(14500e3*s.k,3); s.key,s.pov,s.px,s.py=name,None,px,int(px*h/w); s.land,s.sea,s.tone=land,sea,tone; s.args=('world4',w,px,land,sea,tone); X,Y_=np.meshgrid(np.linspace(-w/2,w/2,241),np.linspace(-h/2,h/2,151)); lo,la=s.ll(X,Y_); s.fine=False; z=topo(lo,la); s.Z=cv2.GaussianBlur(np.maximum(z,0.),(0,0),.8); s.ex=.055/float(s.Z.max()); s.bb=sg.box(-180,-60,180,81); s.names=0; s.towns=False; s.hide=set(); s.roads=False; BUILD['map_'+name]=s._room
    def _deg(s): return 30
    def _ruler(s): return []
    def _stroke(s,m,gs,w): # thin lines for a whole world: small islets are left to the ground colour, nothing jumps across the seam
        for g in gs:
            for l in _lines(g):
                P=s._pt(l.coords)
                if len(P)<2 or (np.ptp(P[:,0])+np.ptp(P[:,1])<s.px*.006): continue
                j=np.where(np.abs(np.diff(P[:,0]))>s.px*.4)[0]+1
                for q in np.split(P,j):
                    if len(q)>1: cv2.polylines(m,[np.round(q*16).astype(np.int32).reshape(-1,1,2)],False,255,max(1,int(round(w*.42))),cv2.LINE_AA,4)
        return m
    def mask(s,g): # the seam lies at 169 W: pieces that cross it are drawn once on each side
        m=np.zeros((s.py,s.px),np.uint8)
        for p in _polys(g):
            p=shapely.segmentize(p,.5); a=[]
            for r in [p.exterior]+list(p.interiors): a.append(np.round(s._pt(r.coords)*16).astype(np.int32))
            if np.ptp(a[0][:,0])>s.px*16*.9 and p.area<4000: continue
            q=np.zeros_like(m); cv2.fillPoly(q,a,255,cv2.LINE_AA,4); m=np.maximum(m,q)
        return m.astype(F32)/255
TOP=.62
def sparks(v,P,al,col,r=2.6): # many small round points of light at true positions, soft edges, drawn in one go
    x,y,z=v.project(P); k=1080/core.H; q=(z>.02)&(al>.01); x,y,al=np.asarray(x)[q],np.asarray(y)[q],np.asarray(al)[q]; R_=r*core.H/1080
    def f(im):
        H_,W_=im.shape[:2]; m=np.zeros((H_,W_),F32); n=int(math.ceil(R_+1)); xi,yi=np.floor(x).astype(int),np.floor(y).astype(int)
        for j in range(-n,n+1):
            for i in range(-n,n+1):
                X,Y_=xi+i,yi+j; ok=(X>=0)&(X<W_)&(Y_>=0)&(Y_<H_); c=np.clip(R_+.5-np.hypot(X+.5-x,Y_+.5-y),0,1)*al; ok&=c>0; np.maximum.at(m,(Y_[ok],X[ok]),c[ok].astype(F32))
        g=cv2.GaussianBlur(m,(0,0),max(1.,R_*1.6)); m=m[...,None]; h=np.array(_hx(col),F32); return np.clip(im*(1-m)+h*m+h*.30*np.minimum(g,1)[...,None]*(1-m),0,255).astype(np.uint8)
    v.ov.append((f,0,0,{}))
class _L(list): tf_list=lambda s,M_:[g.tf(M_) for g in s]
def compass_rose(): # a brass compass, needle to the north of the map
    m=MATS; return _L([lathe([[(0,0),(.12,0)],[(.12,0),(.126,.008),(.126,.034),(.114,.040)],[(.114,.040),(.108,.034),(.108,.020)],[(.108,.020),(0,.020)]],48).mat(m['brass_b']),cyl(.107,.003,.001,40).at(0,.020,0).mat(m['cream'])]+[rbox(.003,.002,.016 if i%9 else .03,.0005,1).tf(RY(i*math.pi/18)@T(0,.0245,-.092)).mat(m['ink']) for i in range(36)]+[extrude([(np.array([(-.011,0),(0,.078),(.011,0)]),[])],.004,(m['red'],)*2).tf(T(0,.030,0)@RX(-math.pi/2)),extrude([(np.array([(-.011,0),(.011,0),(0,-.078)]),[])],.004,(m['steel'],)*2).tf(T(0,.030,0)@RX(-math.pi/2)),cyl(.008,.012,.002,14).at(0,.026,0).mat(m['brass_b'])])
# ---------------------------------------------------------------- the globe
class Globe:
    """a globe that keeps still: lon,lat stand in front of the lens axis (+z). turn it by passing other values each frame"""
    def __init__(s,lon,lat,c=(0,0,0),R=1.,sun=(-.62,.45,.64)): s.c,s.R,s.sun=np.array(c,float),R,sun; s.M=T(*c)@RX(math.radians(lat))@RY(-math.radians(lon))
    def pt(s,lon,lat,h=0.): a,b=math.radians(lon),math.radians(lat); r=s.R*(1+h); return tuple((s.M@np.array([r*math.sin(a)*math.cos(b),r*math.sin(b),r*math.cos(a)*math.cos(b),1.]))[:3])
    def draw(s,v,air=1.): v.add(D['globe'],s.M@S(s.R),sh=sunlit(s.sun)); f=v.eye-s.c; d=np.linalg.norm(f); r=s.R*d/math.sqrt(max(d*d-s.R**2,1e-6))/.90; v.add(D['quad'],T(*(s.c+f/d*s.R*.02))@RY(math.atan2(f[0],f[2]))@RX(-math.atan2(f[1],math.hypot(f[0],f[2])))@S(2*r,2*r,1),M('atmo'),em=tuple(q*.8*air for q in (.30,.52,.86)),layer=4)
    def seen(s,v,p): n=np.array(p)-s.c; e=v.eye-np.array(p); L=np.linalg.norm(n); return n@e>0 or L>s.R*1.001 and np.linalg.norm(np.cross(n,v.eye-s.c))/np.linalg.norm(v.eye-np.array(p))>s.R
    def route(s,v,t,a,b,P,h=.004,lift=0.,col=HOT,w=5,head=True,out=None): # only the near side is drawn
        u=np.linspace(0,1,len(P)); Q=np.array([s.pt(x,y,h+lift*4*q*(1-q)) for (x,y),q in zip(P,u)]); q=part(Q,eio(t,a,b)) if t>=a else Q[:0]; A_=1. if out is None else 1-ein(t,out,out+.3,2); run=[]; t>=a and ev('ink',a,0.)
        for p in list(q)+[None]:
            if p is not None and s.seen(v,p): run.append(on(v,p))
            else: len(run)>1 and line(v,run,w,col,A_); run=[]
        if head and len(q) and s.seen(v,q[-1]): dot(v,*on(v,q[-1]),w*1.9,col,A_)
        return Q
    def orbit(s,inc,node=0.,n=240): # ground points of a circular orbit: inc = inclination in degrees. A shape, not a dated position: write توضيحي
        u=np.linspace(0,2*math.pi,n); i=math.radians(inc); return [(((math.degrees(math.atan2(math.cos(i)*math.sin(q),math.cos(q)))+node+180)%360)-180,math.degrees(math.asin(math.sin(i)*math.sin(q)))) for q in u]
    def light(s,v,t,a,lon,lat,r=.2,**k): p=s.pt(lon,lat); e=v.eye-np.array(p); e=e/np.linalg.norm(e); c=v.cam(); k.setdefault('lamp',np.array(p)+(e*8+(np.array(p)-s.c)/s.R*3+c[6:9]*3.5-c[3:6]*4)*r*s.R); searchlight(v,t,a,p,r*s.R,n=(np.array(p)-s.c)/s.R,**k)
    def spot(s,v,t,a,lon,lat,col=HOT,r=7,out=None): # the quiet marker, the first choice: a clean point of light and one thin ring, flat on the true place. No pin at all
        q_=s.pt(lon,lat,.004); p=on(v,q_) if s.seen(v,q_) else None
        if p is None or t<a: return
        ev('call',a,p[0]/960-1); k=back(t,a,a+.4,1.6)*(1. if out is None else 1-ein(t,out,out+.3,2)); q=seg(t,a+.1,a+.9); q<1 and dot(v,*p,r+38*(1-(1-q)**3),col,.7*(1-q)*k,2.5); dot(v,*p,r*1.9*k,PAPER,.95*k,2.5); dot(v,*p,r*k,col,min(1,k))
    def name(s,v,t,a,b,lon,lat,text,sub='',**k): p=s.pt(lon,lat,.006); s.seen(v,p) and callout(v,t,a,b,p,text,sub,**k)
def globe_skin(n=4096,land=None,sea='#1B4664'): # real ground, real sea floor, no invented clouds
    f=f'{HERE}/tex/globe.png'; key=f'{n}{land}{sea}v5flat{FLAT_LAND}{FLAT_SEA}'
    if os.path.exists(f) and os.path.exists(f+'.key') and open(f+'.key').read()==key: return cv2.imread(f)
    lo,la=np.meshgrid((np.arange(n)+.5)/n*360-180,90-(np.arange(n//2)+.5)/(n//2)*180); z=topo(lo,la); r=relief(lo,la); m=np.zeros((n//2,n),np.uint8); P=lambda c:np.round(np.c_[(np.array(c)[:,0]+180)/360*n,(90-np.array(c)[:,1])/180*(n/2)]*16).astype(np.int32)
    for g,_ in ne('land'): [cv2.fillPoly(m,[P(p.exterior.coords)]+[P(i.coords) for i in p.interiors],255,cv2.LINE_AA,4) for p in _polys(g)]
    for g,p in ne('lakes'):
        if (p.get('SCALERANK') or 9)<=2: [cv2.fillPoly(m,[P(q.exterior.coords)],0,cv2.LINE_AA,4) for q in _polys(g)]
    m=m.astype(F32)[...,None]/255; hx=lambda c:np.array(_hx(c),F32); s_=np.clip((r-.5)/.45,0,1)[...,None]; dry=np.clip(1-np.abs(np.abs(la)-24)/13,0,1)[...,None]; g=(hx(land) if land else nature(lo,la))*(.62+.52*s_); dry=dry*0 if not land else dry; g=g*(1-.5*dry)+hx('#C2A97E')*.5*dry*(.60+.55*s_); ice=np.clip((np.abs(la)-66)/7,0,1)[...,None]; ice=np.maximum(ice,(la<-60)[...,None]*1.); g=g*(1-ice)+hx('#E6EBEE')*ice*(.72+.34*s_); hi=np.clip((z-2500)/2500,0,1)[...,None]*(1. if land else 0.); g=g*(1-.5*hi)+hx('#D9D3C6')*.5*hi
    d=np.clip(-z/6000,0,1); gx=cv2.Sobel(z,cv2.CV_32F,1,0)-cv2.Sobel(z,cv2.CV_32F,0,1); w=hx(sea)*((1.42-.80*d)*(1+np.clip(gx/9000,-.18,.18)))[...,None]; o=hx(FLAT_SEA)*(1-m)+hx(FLAT_LAND)*(.93+.07*s_)*m; e=np.zeros((n//2,n),np.uint8)
    for g_,_ in list(countries())+[q for q in ne('lakes') if (q[1].get('SCALERANK') or 9)<=2]: [cv2.polylines(e,[P(c_.coords).reshape(-1,1,2)],False,255,max(2,n//1500),cv2.LINE_AA,4) for p in _polys(g_) for c_ in [p.exterior]+list(p.interiors) if len(c_.coords)>12]
    e=e.astype(F32)[...,None]/255; o=o*(1-e)+hx(LINE)*e; o=np.clip(o,0,255).astype(np.uint8)[...,::-1]; os.makedirs(HERE+'/tex',exist_ok=True); cv2.imwrite(f,o); open(f+'.key','w').write(key); return o
def build_gis(): # call after build_library()
    mat('hot_f',HOT)
    interior_mats()
    tex('sk_globe',globe_skin(),clampm=0); mat('globe','#ffffff','sk_globe',wrap=1,f0=.03,rough=4); model('globe',SF.uv(sphere(1,160,96),1,1),[MATS['globe']],ao=False); model('mappin',join([tube([(0,.0008,0),(0,.076,0)],.00125,12).mat(0),lathe([[(0,0),(.0052,0)],[(.0052,0),(.0056,.0005),(.0050,.0011)],[(.0050,.0011),(0,.0013)]],30).mat(2),lathe([[(.0083*math.cos(q),.0815+.0083*math.sin(q)) for q in np.linspace(-1.42,math.pi/2,22)]],36).mat(1)]),M('steel','hero_f','brass_b'),ao=False); model('unitbar',rbox(1,1,1,.02,2).at(0,.5,0),M('hero_f'),ao=False)
# ---------------------------------------------------------------- one place from OpenStreetMap: streets, water, green, buildings with their height
def osm(path): # .osm, .osm.bz2, Overpass json, or a city's own GeoJSON (floors or height, streets) -> [(points, tags)]
    if path.endswith('.geojson'):
        o=[]
        for f in json.load(open(path,encoding='utf-8'))['features']:
            if not f.get('geometry'): continue
            p={k.lower():q for k,q in (f.get('properties') or {}).items()}; g=sg.shape(f['geometry']); lv=next((p[k] for k in ('building:levels','levels','stories','floors') if p.get(k)),None); h=next((p[k] for k in ('height','height_m') if p.get(k)),None)
            if 'Polygon' in g.geom_type: tg={'building':'yes','name':p.get('name') or ''}; lv and tg.update({'building:levels':str(lv)}); h and tg.update(height=str(h)); [o.append((list(q.exterior.coords),tg)) for q in _polys(g)]
            else: c=str(p.get('highway') or p.get('class') or ''); [o.append((list(q.coords),{'waterway':'river'} if c=='RIV' else {'highway':{'1':'motorway','2':'primary','3':'secondary','4':'residential','5':'service','7':'service','9':'motorway'}.get(c,c)})) for q in _lines(g)]
        return o
    if path.endswith('.json'): d=json.load(open(path,encoding='utf-8'))['elements']; return [([(q['lon'],q['lat']) for q in e['geometry'] if q],e.get('tags',{})) for e in d if e['type']=='way' and 'geometry' in e]
    import xml.etree.ElementTree as ET, bz2; R_=ET.parse(bz2.open(path) if path.endswith('.bz2') else path).getroot(); N_={n.get('id'):(float(n.get('lon')),float(n.get('lat'))) for n in R_.iter('node')}; return [([N_[q.get('ref')] for q in w.iter('nd') if q.get('ref') in N_],{q.get('k'):q.get('v') for q in w.iter('tag')}) for w in R_.iter('way')]
ROADW=dict(motorway=18,trunk=16,primary=16,secondary=13,tertiary=11,residential=9,service=5,unclassified=8,footway=2.,path=1.6,cycleway=2.2,pedestrian=6,living_street=6,rail=3.5)
FLOOR=3.6   # metres for one floor when only the number of floors is known
def facades(): # window walls: one repeat = 4 bays by 4 floors. One family of stone, brick and steel
    if 'fac0' in MATS: return
    for i,(wall,glass,wide) in enumerate((('#BFAE8D','#36434D',.52),('#86513F','#2E3840',.44),('#5B7688','#35566A',.80),('#CFC5B0','#43545F',.58),('#5F7C77','#33544F',.80),('#6E4B3B','#30353A',.46),('#A67E5C','#384650',.50),('#574638','#3F5868',.72))):
        n=256; r=np.random.RandomState(i); im=np.ones((n,n,3),F32)*np.array(_hx(wall),F32); c=n//4
        for a in range(4):
            for b in range(4):
                w=int(c*wide); x,y=a*c+(c-w)//2,b*c+int(c*.24); h=int(c*.56); g=np.array(_hx(glass),F32)*r.uniform(.75,1.25); lit=r.rand()<.10; im[y:y+h,x:x+w]=(np.array((226,190,128),F32) if lit else g); im[y-2:y,x-1:x+w+1]*=.72; im[y+h:y+h+2,x-1:x+w+1]*=1.10
            im[a*c:a*c+2]*=.80
        tex(f'sk_fac{i}',np.dstack([np.clip(im,0,255).astype(np.uint8)[...,::-1],np.full((n,n),255,np.uint8)]),clampm=0); mat(f'fac{i}','#ffffff',f'sk_fac{i}',wrap=1,f0=.06 if i in(2,4,7) else .03,rough=2 if i in(2,4,7) else 4)
    mat('roof_a','#8F8067',rough=5,f0=.02); mat('roof_b','#6B5546',rough=5,f0=.02); mat('roof_c','#5B684F',rough=5,f0=.02); mat('roof_d','#A79F8D',rough=5,f0=.02)
def block(q,h,k,seed): # one real outline -> walls with windows at true floor height, a parapet, a sunk roof
    out=[]; r=random.Random(seed); wm=MATS['fac'+str(r.choice((0,1,5,6,3,1,0) if h/k<45 else (2,2,4,3,0,7,6)))]; rm=MATS[r.choice(('roof_a','roof_b','roof_d','roof_a','roof_c'))]; fl=max(1,round(h/k/FLOOR)); bay=4.*k
    for p in _polys(q):
        if p.area<1.2e-6: continue
        rings=[np.array(p.exterior.coords)[:-1]]+[np.array(i.coords)[:-1] for i in p.interiors]
        g=extrude([(rings[0],rings[1:])],h,(rm,wm)).tf(RX(-math.pi/2)); w=g.M==wm if len(g.M)==len(g.T) else None
        P=g.P; N=g.N; side=np.abs(N[:,1])<.5; hor=np.where(np.abs(N[:,0])>np.abs(N[:,2]),P[:,2],P[:,0])/np.maximum(np.maximum(np.abs(N[:,0]),np.abs(N[:,2])),.3); g.UV=np.where(side[:,None],np.c_[hor/bay/4,P[:,1]/h*fl/4],g.UV).astype(F32); out.append(g)
        t=min(.0032,.10*math.sqrt(p.area)); inn=p.buffer(-t)
        if h>.012 and not inn.is_empty and p.area>4e-5: # parapet round the roof
            e=max(.0012,.012*h); c=p.difference(inn); out+=[extrude([(np.array(a.exterior.coords)[:-1],[np.array(i.coords)[:-1] for i in a.interiors])],e,(wm,wm)).tf(RX(-math.pi/2)).at(0,h,0) for a in _polys(c) if a.area>1e-8]
    return out
class Site(Map):
    """a real quarter as a model on the table. files: OpenStreetMap or a city's GeoJSON. Buildings with no height in the data stand at `low` metres and are counted in the log.
    mark: words found in building names that take the hero colour. credit() is the line to show on screen"""
    def __init__(s,name,lon,lat,width_m,files,w=2.4,h=1.5,mark=(),low=9.,tall=1.,lake=True,park=(),trees=260):
        s.key,s.w,s.h,s.k,s.pov='site_'+name,w,h,w/width_m,None; s.pj=Proj(proj='laea',lon_0=lon,lat_0=lat,ellps='WGS84'); s.width_km=width_m/1000; s.ex=0.; s.park,s.trees=park,trees; s.files,s.mark,s.low,s.tall,s.lake=[files] if isinstance(files,str) else list(files),mark,low,tall,lake
        b=np.array([s.ll(x,y) for x in(-w/2,w/2) for y in(-h/2,h/2)]); s.bb=sg.box(b[:,0].min(),b[:,1].min(),b[:,0].max(),b[:,1].max()); BUILD['map_'+s.key]=s._room
    def hgt(s,X,Z): return np.zeros(np.shape(X))
    def path(s,P,up=.004): P=np.array(P,float); x,z=s.xz(P[:,0],P[:,1]); k=(np.abs(x)<=s.w/2)&(np.abs(z)<=s.h/2); return np.c_[x,np.full(len(x),TOP+up),z][k]
    def _room(s):
        facades(); m=MATS; w,h,k=s.w,s.h,s.k; bx=sg.box(-w/2,-h/2,w/2,h/2); f=lambda P:(lambda q:np.c_[np.array(q[0])*k,np.array(q[1])*k])(s.pj(*np.array(P,float)[:,:2].T)); g=[]; n=no=0; roads=[]; river=[]; water=[]; green=[]; B=[]
        gr=SF.skin('st_ground','plaster','#8E8168',rough=5,f0=.02); rd=SF.skin('st_road','felt','#45413C',rough=5,f0=.02); wt=mat('st_water','#1F5670',rough=1,f0=.10); gn=SF.skin('st_green','felt','#46552F',rough=5,f0=.02); ln=mat('st_line','#C9C2B0',rough=5,f0=.02)
        flat=lambda S_,y,hh,mm:[g.append(SF.uvbox(extrude([(np.array(p.exterior.coords)[:-1],[np.array(i.coords)[:-1] for i in p.interiors])],hh,(mm,mm)).tf(RX(-math.pi/2)).at(0,TOP+y,0),.35)) for p in _polys(S_) if p.area>1e-6]
        for path in s.files:
            for P,tg in osm(path):
                if len(P)<2: continue
                Q=f(P); num=lambda q:float(re.sub(r'[^\d.]','',str(q or '').split(';')[0]) or 0)
                if 'building' in tg and len(Q)>3:
                    q=shapely.make_valid(sg.Polygon(Q)).intersection(bx)
                    if q.is_empty: continue
                    H_=num(tg.get('height')) or num(tg.get('building:levels'))*FLOOR; no+=not H_; n+=1; B.append((q,(H_ or s.low)*k*s.tall,any(x.lower() in (tg.get('name') or '').lower() for x in s.mark)))
                elif tg.get('waterway')=='river': river.append(sg.LineString(Q).buffer(32*k,6))
                elif tg.get('highway') in ROADW or tg.get('railway')=='rail': roads.append(sg.LineString(Q).buffer(max(.0022,ROADW.get(tg.get('highway'),3.)*k/2),4))
                elif len(Q)>3 and (tg.get('natural')=='water' or 'water' in tg): water.append(shapely.make_valid(sg.Polygon(Q)))
                elif len(Q)>3 and (tg.get('leisure') in('park','garden','pitch','golf_course') or tg.get('landuse') in('grass','forest','cemetery','recreation_ground')): green.append(shapely.make_valid(sg.Polygon(Q)))
        al=so.unary_union([q.buffer(20*k) for q,_,_ in B]) if B else sg.Polygon(); R_=so.unary_union(roads).simplify(.0005) if roads else sg.Polygon()
        if s.lake: water+=[so.transform(lambda x,y,z=None:tuple(np.array(s.pj(x,y))*k),q).difference(al).difference(R_.buffer(25*k)) for q,_ in s.clip('lakes')]
        green+=[shapely.make_valid(sg.Polygon(f(P))).difference(al) for P in s.park]   # park=[[(lon,lat),...]]: a green place whose edges are known streets, when the files hold no parks
        W_=so.unary_union(water+river).intersection(bx) if water or river else sg.Polygon(); flat(so.unary_union(green).intersection(bx).difference(W_) if green else sg.Polygon(),.0014,.0010,gn); flat(R_.intersection(bx),.0018,.0010,rd); flat(W_.difference(al),.0012,.0010,wt)
        if green and s.trees: # small trees on the green, away from roads and roofs
            G_=so.unary_union(green).intersection(bx).difference(W_).difference(R_.buffer(8*k)); rr=random.Random(4); x0,z0,x1,z1=G_.bounds if not G_.is_empty else (0,0,0,0); c=0; tr=[mat('st_tree%d'%j,q,rough=5,f0=.02) for j,q in enumerate(('#3B4F2A','#4A6032','#5A6E3C'))]; ball=rock(1.,3)
            for _ in range(s.trees*6):
                x,z=rr.uniform(x0,x1),rr.uniform(z0,z1)
                if c<s.trees and G_.contains(sg.Point(x,z)): c+=1; a=k*rr.uniform(5.,8.5); g.append(ball.tf(T(x,TOP+a*1.1,-z)@RY(rr.uniform(0,6))@S(a,a*1.15,a)).mat(tr[c%3]))
        for i,(q,H_,hero) in enumerate(B):
            for e in block(q,H_,k*s.tall,i): g.append((e.mat(m['hero_f']) if hero else e).at(0,TOP+.001,0))
        s.n,s.no=n,no; print(f'[site] {s.key}: {n} real buildings, {no} without a height in the data (drawn at {s.low:g} m)',flush=True)
        P=[SF.uvbox(floor_(w,h,.03),.6).at(0,TOP+.0008,0).mat(gr),SF.uv(rbox(w+2.4,.09,h+1.5,.014,3,.07),3,2).at(0,TOP-.10,.05).mat(m['planks'])]+[SF.uv(rbox(a,.07,b,.012,3,.10),max(a,b)*1.2,.2).at(x,TOP-.02,z).mat(m['oak']) for x,z,a,b in ((0,h/2+.045,w+.18,.09),(0,-h/2-.045,w+.18,.09),(w/2+.045,0,.09,h),(-w/2-.045,0,.09,h))]+[rbox(.15,.008,.15,.003,1).at(sx*(w/2+.035),TOP+.018,sz*(h/2+.035)).mat(m['brass_b']) for sx in(-1,1) for sz in(-1,1)]
        bk=[x.tf(T(0,-.25,-h/2-1.75)@S(1.55)) for x in interior(green=False)]
        L=[area((-1.7,2.7,-.7),(0,TOP,0),.55,.55,'#FFE6C4',84),area((2.6,2.4,1.6),(0,TOP,0),1.4,1.4,'#8FB0E0',16),area((-.3,2.9,2.0),(0,TOP,0),2.2,.9,'#FFF2DE',26)]
        return world('map_'+s.key,{'site':join(g+P),'back':join(bk)},L,('#182130','#1D2735','#15130F',.42),box=((-w/2,TOP+.02,-h/2),(w/2,TOP+1.,h/2)),res=(13,5,9),envpos=(0,TOP+.5,.3))
