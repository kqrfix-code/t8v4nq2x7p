"""Scene kit: geometry, materials, textures, baked sets, frame assembly for engine.c"""
import ctypes as ct, numpy as np, os, hashlib, math, cv2
from ctypes import c_int as ci, c_float as cf
HERE = os.path.dirname(os.path.abspath(__file__))
lib = ct.CDLL(HERE + '/libeng.so')
F32 = np.float32; I32 = np.int32
def fp(a):
    assert a.dtype == np.float32, a.dtype
    return a.ctypes.data_as(ct.POINTER(cf))
def ip(a):
    assert a.dtype == np.int32, a.dtype
    return a.ctypes.data_as(ct.POINTER(ci))
def bp(a): return a.ctypes.data_as(ct.POINTER(ct.c_uint8))
lib.eng_gfx(1); lib.eng_texmark.restype = ct.c_size_t; lib.eng_texreset.argtypes = [ct.c_size_t]
W, H = 1920, 1080
def init(w=1920, h=1080, threads=0, maxv=1_600_000, maxt=2_400_000):
    global W, H
    W, H = w, h
    threads = threads or (os.cpu_count() or 2)
    lib.eng_init(ci(w), ci(h), ci(maxv), ci(maxt)); lib.eng_threads(ci(threads))
# ------------------------------------------------------------------ colour / maths
def lin(c):
    if isinstance(c, str):
        c = c.lstrip('#'); c = [int(c[i:i+2], 16)/255 for i in (0, 2, 4)]
        return np.array([x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4 for x in c], F32)
    return np.array(c, F32)
def T(x=0, y=0, z=0): m = np.eye(4); m[:3, 3] = (x, y, z); return m
def S(x=1, y=None, z=None):
    y = x if y is None else y; z = x if z is None else z
    return np.diag([x, y, z, 1.0])
def RX(a): c, s = math.cos(a), math.sin(a); return np.array([[1,0,0,0],[0,c,-s,0],[0,s,c,0],[0,0,0,1.]])
def RY(a): c, s = math.cos(a), math.sin(a); return np.array([[c,0,s,0],[0,1,0,0],[-s,0,c,0],[0,0,0,1.]])
def RZ(a): c, s = math.cos(a), math.sin(a); return np.array([[c,-s,0,0],[s,c,0,0],[0,0,1,0],[0,0,0,1.]])
def D2R(a): return a*math.pi/180
clamp = lambda x, a=0., b=1.: a if x < a else (b if x > b else x)
def lerp(a, b, k): return a+(b-a)*k
def lerp3(a, b, k): return tuple(x+(y-x)*k for x, y in zip(a, b))
# easing over a time window
def ss(k): k = clamp(k); return k*k*(3-2*k)
def seg(t, a, b): return clamp((t-a)/(b-a)) if b > a else float(t >= a)
def eio(t, a, b): return ss(seg(t, a, b))
def eio5(t, a, b): k = seg(t, a, b); return k*k*k*(k*(k*6-15)+10)
def eout(t, a, b, p=3): return 1-(1-seg(t, a, b))**p
def ein(t, a, b, p=2.5): return seg(t, a, b)**p
def back(t, a, b, s=1.5): k = seg(t, a, b)-1; return k*k*((s+1)*k+s)+1 if t > a else 0.
def spring(t, a, f=2.2, d=5.0):
    x = t-a
    return 0. if x <= 0 else 1-math.exp(-d*x)*math.cos(2*math.pi*f*x)
def hop(t, a, b): k = seg(t, a, b); return 4*k*(1-k)
def bump(t, a, b, c, d): return eio(t, a, b)*(1-eio(t, c, d))
def keys(t, ks, ease=ss):
    if t <= ks[0][0]: return ks[0][1]
    for (a, x), (b, y) in zip(ks, ks[1:]):
        if t <= b:
            k = ease((t-a)/(b-a)); return tuple(p+(q-p)*k for p, q in zip(x, y)) if isinstance(x, tuple) else x+(y-x)*k
    return ks[-1][1]
def noise1(t, s=0): return (math.sin(t*1.3+s*7.1)+math.sin(t*2.17+s*3.3)*.6+math.sin(t*.71+s*1.7)*.9)/2.5
# ------------------------------------------------------------------ geometry
class Geo:
    __slots__ = 'P N UV C T M'.split()
    def __init__(s, P, N, UV, T, M=0, C=None):
        s.P = np.asarray(P, F32).reshape(-1, 3); s.N = np.asarray(N, F32).reshape(-1, 3); s.UV = np.asarray(UV, F32).reshape(-1, 2); s.T = np.asarray(T, I32).reshape(-1, 3)
        s.M = np.full(len(s.T), M, I32) if np.isscalar(M) else np.asarray(M, I32); s.C = np.ones((len(s.P), 3), F32) if C is None else np.broadcast_to(np.asarray(C, F32), (len(s.P), 3)).copy()
    def tf(s, m):
        A = m[:3, :3]; g = Geo.__new__(Geo); g.P = (s.P@A.T+m[:3, 3]).astype(F32); n = s.N@np.linalg.inv(A); g.N = (n/np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)).astype(F32)
        g.UV, g.C, g.M = s.UV, s.C, s.M; g.T = s.T if np.linalg.det(A) > 0 else s.T[:, ::-1].copy(); return g
    def at(s, x=0, y=0, z=0): return s.tf(T(x, y, z))
    def mat(s, m): g = s.copy(); g.M = np.full(len(s.T), m, I32); return g
    def rem(s, d):  # remap slots -> material ids
        g = s.copy(); a = np.asarray(d, I32); g.M = a[s.M]; return g
    def col(s, c): g = s.copy(); g.C = s.C*lin(c); return g
    def copy(s): g = Geo.__new__(Geo); g.P, g.N, g.UV, g.C, g.T, g.M = s.P, s.N, s.UV, s.C, s.T, s.M; return g
def join(gs):
    gs = [g for g in gs if g is not None and len(g.T)]
    o = np.cumsum([0]+[len(g.P) for g in gs]); r = Geo.__new__(Geo)
    r.P = np.concatenate([g.P for g in gs]); r.N = np.concatenate([g.N for g in gs]); r.UV = np.concatenate([g.UV for g in gs]); r.C = np.concatenate([g.C for g in gs])
    r.T = np.concatenate([g.T+k for g, k in zip(gs, o)]).astype(I32); r.M = np.concatenate([g.M for g in gs]).astype(I32); return r
def _grid(nu, nv):
    i = np.arange(nu-1)[None, :]+np.arange(nv-1)[:, None]*nu
    a, b, c, d = i, i+1, i+nu, i+nu+1
    return np.stack([np.stack([a, c, b], -1), np.stack([b, c, d], -1)], 2).reshape(-1, 3)
def rbox(w, h, d, r=.01, seg=2, tess=1e9, mats=None, faces='XxYyZz'):
    H_ = np.array([w, h, d])/2; r = min(r, H_.min()*.999); inn = H_-r; out = []; k = 0
    def lines(a):
        s = [inn[a]+r*math.tan(math.pi/4*(i/seg)) for i in range(seg, 0, -1)]; n = max(1, int(math.ceil(2*inn[a]/tess))); mid = np.linspace(-inn[a], inn[a], n+1)
        return np.concatenate([-np.array(s), mid, np.array(s[::-1])])
    for fi, (ax, sg, ua, us, va, vs) in enumerate([(0,1,2,-1,1,-1),(0,-1,2,1,1,-1),(1,1,0,1,2,1),(1,-1,0,1,2,-1),(2,1,0,1,1,-1),(2,-1,0,-1,1,-1)]):
        if 'XxYyZz'[fi] not in faces: continue
        lu, lv = lines(ua)*us, lines(va)*vs
        if us < 0: lu = lu[::1]
        lu = np.sort(lu*us)*us; lv = np.sort(lv*vs)*vs
        U, V = np.meshgrid(lu, lv); p = np.zeros(U.shape+(3,)); p[..., ax] = sg*H_[ax]; p[..., ua] = U; p[..., va] = V
        q = np.clip(p, -inn, inn); n = p-q; n /= np.linalg.norm(n, axis=-1, keepdims=True); P = q+r*n
        uv = np.stack([(U*us+H_[ua])/(2*H_[ua]), (V*vs+H_[va])/(2*H_[va])], -1)
        out.append(Geo(P, n, uv, _grid(len(lu), len(lv)), 0 if mats is None else mats[fi]))
    return join(out)
def plane(w, h, tess=1e9, uvs=(1, 1)):  # XY, facing +z, uv origin top-left
    nx, ny = max(1, int(math.ceil(w/tess)))+1, max(1, int(math.ceil(h/tess)))+1
    X, Y = np.meshgrid(np.linspace(-w/2, w/2, nx), np.linspace(h/2, -h/2, ny)); P = np.stack([X, Y, X*0], -1)
    return Geo(P, np.broadcast_to([0, 0, 1.], P.shape), np.stack([(X/w+.5)*uvs[0], (.5-Y/h)*uvs[1]], -1), _grid(nx, ny))
def floor_(w, d, tess=1e9, uvs=(1, 1)): return plane(w, d, tess, uvs).tf(RX(-math.pi/2))
def lathe(polys, seg=32, mats=None, vr=None, a0=-math.pi, a1=math.pi, cap_uv=True):
    """polys: list of smooth polylines [(r,y)...] running bottom->outside->top"""
    out = []; ph = np.linspace(a0, a1, seg+1); s, c = np.sin(ph), np.cos(ph)
    for k, pl in enumerate(polys):
        pl = np.asarray(pl, float); d = np.gradient(pl, axis=0) if len(pl) > 2 else np.repeat(pl[1:]-pl[:1], 2, 0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9)
        nr, ny = d[:, 1], -d[:, 0]; R, Y = pl[:, 0], pl[:, 1]
        P = np.stack([R[:, None]*s, np.repeat(Y[:, None], seg+1, 1), R[:, None]*c], -1); N = np.stack([nr[:, None]*s, np.repeat(ny[:, None], seg+1, 1), nr[:, None]*c], -1)
        flat = cap_uv and np.ptp(Y) < 1e-6
        if flat: rm = max(R.max(), 1e-6); uv = np.stack([P[..., 0]/rm*.5+.5, P[..., 2]/rm*.5+.5], -1)
        else:
            L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(pl, axis=0), axis=1))]); L /= max(L[-1], 1e-9); v = 1-L
            if vr is not None and vr[k] is not None: v = vr[k][0]+(vr[k][1]-vr[k][0])*(1-L)
            uv = np.stack([np.repeat(((ph-a0)/(a1-a0))[None], len(pl), 0), np.repeat(v[:, None], seg+1, 1)], -1)
        n = seg+1; i = np.arange(seg)[None, :]+np.arange(len(pl)-1)[:, None]*n; a, b, e, f = i, i+1, i+n, i+n+1
        t = np.stack([np.stack([a, b, e], -1), np.stack([b, f, e], -1)], 2).reshape(-1, 3)
        p = P.reshape(-1, 3); ar = np.linalg.norm(np.cross(p[t[:, 1]]-p[t[:, 0]], p[t[:, 2]]-p[t[:, 0]]), axis=1); t = t[ar > 1e-12]
        out.append(Geo(P, N, uv, t, 0 if mats is None else mats[k]))
    return join(out)
def arc(cx, cy, r, a0, a1, n=8): a = np.radians(np.linspace(a0, a1, n)); return [(cx+r*math.cos(x), cy+r*math.sin(x)) for x in a]
def sphere(r=1, seg=24, n=14): return lathe([[(max(r*math.cos(x), 0), r*math.sin(x)) for x in np.linspace(-math.pi/2, math.pi/2, n)]], seg)
def cyl(r, h, bev=.004, seg=28, mats=None):
    return lathe([[(0, 0), (r-bev, 0)], [(r-bev, 0)]+arc(r-bev, bev, bev, -90, 0, 4)+arc(r-bev, h-bev, bev, 0, 90, 4), [(r-bev, h), (0, h)]], seg, mats)
def tube(path, r, seg=10, closed=False):
    p = np.asarray(path, float); n = len(p); t = np.gradient(p, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); up = np.array([0, 0, 1.]) if abs(t[0][2]) < .9 else np.array([1., 0, 0]); fr = []
    u = np.cross(t[0], up); u /= np.linalg.norm(u)
    for i in range(n): u = u-t[i]*np.dot(u, t[i]); u /= np.linalg.norm(u); fr.append((u.copy(), np.cross(t[i], u)))
    r = np.broadcast_to(r, n); a = np.linspace(0, 2*math.pi, seg+1); P = np.array([[p[i]+r[i]*(math.cos(x)*fr[i][0]+math.sin(x)*fr[i][1]) for x in a] for i in range(n)]); N = np.array([[math.cos(x)*fr[i][0]+math.sin(x)*fr[i][1] for x in a] for i in range(n)])
    U, V = np.meshgrid(np.linspace(0, 1, seg+1), np.linspace(0, 1, n)); return fixw(Geo(P, N, np.stack([U, V], -1), _grid(seg+1, n)))
def fixw(g):
    a, b, c = g.P[g.T[:, 0]], g.P[g.T[:, 1]], g.P[g.T[:, 2]]; f = np.einsum('ij,ij->i', np.cross(b-a, c-a), g.N[g.T].sum(1)) < 0; t = g.T.copy(); t[f] = t[f][:, ::-1]; g.T = t; return g
def surf(P, uv=None):  # grid of points (v,u,3), smooth normals, two sided use
    P = np.asarray(P, float); du = np.gradient(P, axis=1); dv = np.gradient(P, axis=0); n = np.cross(dv, du); n /= np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-12)
    h, w = P.shape[:2]
    if uv is None: U, V = np.meshgrid(np.linspace(0, 1, w), np.linspace(0, 1, h)); uv = np.stack([U, V], -1)
    return fixw(Geo(P, n, uv, _grid(w, h)))
def bag(w, h, d, nx=13, ny=17, seed=0, mats=(0, 1)):
    """pillow bag standing on y=0, front +z"""
    rg = np.random.RandomState(seed); U, V = np.meshgrid(np.linspace(-1, 1, nx), np.linspace(-1, 1, ny)); sm = .075
    v2 = np.sign(V)*np.minimum(np.abs(V)/(1-2*sm), 1); puff = np.clip(1-np.abs(U)**2.6, 0, 1)**.55*np.clip(1-np.abs(v2)**3.2, 0, 1)**.6
    puff *= 1+.10*V*-1  # contents settle at the bottom
    wr = sum(rg.uniform(.012, .03)*np.sin(U*rg.uniform(5, 13)+rg.uniform(0, 6)) for _ in range(3))*np.clip(np.abs(V)-.45, 0, 1)*1.6
    X = U*w/2*(1-.05*np.clip(1-np.abs(v2), 0, 1)**.5*np.abs(U)); Y = V*h/2+h/2; out = []
    for s, m in ((1, mats[0]), (-1, mats[1])):
        Z = s*(puff*d/2*(1+wr*6)+.0015); P = np.stack([X, Y, Z], -1); uv = np.stack([U*.5*s+.5, .5-V*.5], -1); g = surf(P, uv); n = g.N; f = np.where(n[:, 2]*s < 0, -1, 1)[:, None]; g.N = (n*f).astype(F32); g = fixw(g); g.M[:] = m; out.append(g)
    return join(out)
def poly_area(p): x, y = p[:, 0], p[:, 1]; return .5*np.sum(x*np.roll(y, -1)-np.roll(x, -1)*y)
def extrude(polys, depth, mats=(0, 1), bev=0.):
    """polys: list of (outer Nx2, [holes]); front at z=depth, back at 0"""
    import mapbox_earcut as me
    out = []
    for outer, holes in polys:
        outer = np.asarray(outer, float); outer = outer if poly_area(outer) > 0 else outer[::-1]; rs = [outer]+[(np.asarray(h_, float) if poly_area(np.asarray(h_, float)) < 0 else np.asarray(h_, float)[::-1]) for h_ in holes]
        v = np.concatenate(rs); ends = np.cumsum([len(r) for r in rs]).astype(np.uint32); t = me.triangulate_float64(v, ends).reshape(-1, 3).astype(I32)
        a, b, c = v[t[:, 0]], v[t[:, 1]], v[t[:, 2]]; cr = (b[:, 0]-a[:, 0])*(c[:, 1]-a[:, 1])-(b[:, 1]-a[:, 1])*(c[:, 0]-a[:, 0]); t[cr < 0] = t[cr < 0][:, ::-1]
        n = len(v); P = np.c_[v, np.full(n, depth)]; out.append(Geo(P, np.tile([0, 0, 1.], (n, 1)), v*[1, -1], t, mats[0])); out.append(Geo(np.c_[v, np.zeros(n)], np.tile([0, 0, -1.], (n, 1)), v, t[:, ::-1], mats[0]))
        for r in rs:
            m = len(r); q = np.roll(r, -1, 0); d = q-r; L = np.maximum(np.linalg.norm(d, axis=1), 1e-12); nn = np.c_[d[:, 1], -d[:, 0]]/L[:, None]; pv = np.roll(nn, 1, 0)
            sm = (nn*pv).sum(1) > .8; na = np.where(sm[:, None], nn+pv, nn); nb_ = np.roll(nn, -1, 0); sm2 = np.roll(sm, -1); nb = np.where(sm2[:, None], nn+nb_, nn); na = na/np.linalg.norm(na, axis=1, keepdims=True); nb = nb/np.linalg.norm(nb, axis=1, keepdims=True)
            P = np.concatenate([np.c_[r, np.full(m, depth)], np.c_[q, np.full(m, depth)], np.c_[r, np.zeros(m)], np.c_[q, np.zeros(m)]]); z = np.zeros((m, 1)); N = np.concatenate([np.c_[na, z], np.c_[nb, z], np.c_[na, z], np.c_[nb, z]]); i = np.arange(m)
            out.append(fixw(Geo(P, N, np.zeros((4*m, 2)), np.concatenate([np.stack([i, i+2*m, i+m], 1), np.stack([i+m, i+2*m, i+3*m], 1)]), mats[1])))
    return join(out)
# ------------------------------------------------------------------ 3-D Arabic text
_fonts = {}
def text_polys(txt, font='Alexandria', size=1., wght=800):
    import uharfbuzz as hb; from fontTools.ttLib import TTFont; from fontTools.varLib.instancer import instantiateVariableFont; from fontTools.pens.recordingPen import DecomposingRecordingPen
    k = (font, wght)
    if k not in _fonts:
        p = f'{HERE}/fonts/{font}.ttf'; q = f'{HERE}/cache/{font}-{wght}.ttf'
        if not os.path.exists(q):
            f = TTFont(p)
            if 'fvar' in f: f = instantiateVariableFont(f, {'wght': wght})
            f.save(q)
        f = TTFont(q); face = hb.Face(hb.Blob.from_file_path(q)); _fonts[k] = (f, f.getGlyphSet(), f.getGlyphOrder(), hb.Font(face), f['head'].unitsPerEm)
    f, gs, order, hf, upm = _fonts[k]; buf = hb.Buffer(); buf.add_str(txt); buf.guess_segment_properties(); hb.shape(hf, buf); x = 0; cs = []
    for inf, pos in zip(buf.glyph_infos, buf.glyph_positions):
        pen = DecomposingRecordingPen(gs); gs[order[inf.codepoint]].draw(pen); cur = []; ox, oy = x+pos.x_offset, pos.y_offset
        for op, a in pen.value:
            a = [(p[0]+ox, p[1]+oy) if p is not None else None for p in a]
            if op == 'moveTo': cur = [a[0]]
            elif op == 'lineTo': cur.append(a[0])
            elif op == 'qCurveTo':
                pts = list(a)
                if pts[-1] is None: pts = pts[:-1]; pts.append(((pts[0][0]+pts[-1][0])/2, (pts[0][1]+pts[-1][1])/2)); cur = [pts[-1]] if not cur else cur
                p0 = cur[-1]
                for i in range(len(pts)-1):
                    c = pts[i]; e = pts[i+1] if i == len(pts)-2 else ((pts[i][0]+pts[i+1][0])/2, (pts[i][1]+pts[i+1][1])/2)
                    for s in (.2, .4, .6, .8, 1.): cur.append(((1-s)**2*p0[0]+2*s*(1-s)*c[0]+s*s*e[0], (1-s)**2*p0[1]+2*s*(1-s)*c[1]+s*s*e[1]))
                    p0 = e
            elif op == 'curveTo':
                p0 = cur[-1]; b, c, e = a
                for s in np.linspace(.125, 1, 8): cur.append(tuple((1-s)**3*p0[i]+3*s*(1-s)**2*b[i]+3*s*s*(1-s)*c[i]+s**3*e[i] for i in (0, 1)))
            elif op in ('closePath', 'endPath') and len(cur) > 2:
                q = np.array(cur); q = q[np.r_[True, np.linalg.norm(np.diff(q, axis=0), axis=1) > .5]]
                if np.linalg.norm(q[0]-q[-1]) < .5: q = q[:-1]
                if len(q) > 2: cs.append(q)
        x += pos.x_advance
    # sort contours into outers and holes by orientation of the largest
    big = max(cs, key=lambda c: abs(poly_area(c))); sg = np.sign(poly_area(big)); outs = [(c, []) for c in cs if np.sign(poly_area(c)) == sg]
    for h_ in (c for c in cs if np.sign(poly_area(c)) != sg):
        o = [q for q in outs if cv2.pointPolygonTest(q[0].astype(F32).reshape(-1, 1, 2), (float(h_[0][0]), float(h_[0][1])), False) >= 0]
        if o: min(o, key=lambda q: abs(poly_area(q[0])))[1].append(h_)
    s = size/upm; return [(o*s, [h_*s for h_ in hs]) for o, hs in outs], x*s
def text3d(txt, size=1., depth=.12, font='Alexandria', wght=800, mats=(0, 1), align=.5):
    ps, w = text_polys(txt, font, size, wght); return extrude(ps, depth, mats).at(-w*align, 0, 0), w
# ------------------------------------------------------------------ materials / textures
BUSY = {}; MATS = {}; _nm = [0]; TEXS = {}; _nt = [1]; TINT = {}
def tex(name, img=None, clampm=1):
    if name in TEXS: return TEXS[name]
    if img is None: img = cv2.imread(f'{HERE}/tex/{name}.png', cv2.IMREAD_UNCHANGED)
    if img is None: raise FileNotFoundError(name)
    if img.shape[2] == 3: img = np.dstack([img, np.full(img.shape[:2], 255, np.uint8)])
    if img.dtype != np.uint8: raise ValueError
    h, w = img.shape[:2]; w2, h2 = 1 << round(math.log2(w)), 1 << round(math.log2(h))
    if (w2, h2) != (w, h): img = cv2.resize(img, (w2, h2), interpolation=cv2.INTER_AREA)
    img = np.ascontiguousarray(cv2.cvtColor(img, cv2.COLOR_BGRA2RGBA)); i = _nt[0]; _nt[0] += 1; lib.eng_tex(ci(i), ci(w2), ci(h2), bp(img), ci(clampm)); TEXS[name] = i
    a = img.astype(F32)/255; l = np.where(a[..., :3] <= .04045, a[..., :3]/12.92, ((a[..., :3]+.055)/1.055)**2.4); TINT[i] = (l*a[..., 3:]).sum((0, 1))/max(a[..., 3].sum(), 1e-6); BUSY[i] = bool(a[..., 3].min() < .5 or a[..., :3].reshape(-1, 3).std(0).max() > .17); return i
PAL7 = dict(black='#121212', yellow='#E3A72F', red='#A5432F', blue='#1F4E86', green='#5F6E55', orange='#C8742F', sky='#A9ADA8', sand='#DCCBA6', brown='#5C3B2A', cream='#EDE3CD')
KEEP = ('map', 'globe', 'earth', 'tn_', 'gl_', 'atmo', 'puff', 'sky')
INKK = .85   # Bauhaus: planes meet by colour, the pen line is only a whisper
def snap(c):
    """any linear colour -> one of the nine, in one of three fixed depths"""
    f = lambda q: cv2.cvtColor(np.clip(np.asarray(q, F32), 0, 1).reshape(1, 1, 3)**(1/2.2), cv2.COLOR_RGB2LAB)[0, 0]
    L, a, b = f(c); C = math.hypot(a, b); k = 1.
    if L < 13: return lin(PAL7['black'])
    warm = 0.6 < math.atan2(b, a) < 1.75
    if warm and 9 < C < 38: n = 'sand' if L > 44 else 'brown'; k = 1. if L > 58 else (.72 if L > 44 else (.8 if L > 24 else .4))
    elif C < 13: n = 'cream' if L > 70 else 'sky'; k = 1. if L > 70 else (.62 if L > 45 else (.26 if L > 25 else .10))
    else:
        h = math.atan2(b, a); q = {}
        for n in ('yellow', 'red', 'blue', 'green', 'orange'): _, x, y = f(lin(PAL7[n])); d = abs(math.atan2(y, x)-h); q[n] = min(d, 2*math.pi-d)
        n = min(q, key=q.get); k = 1. if L > 42 else (.55 if L > 24 else .22)
    return lin(PAL7[n])*k
def mat(name, col='#ffffff', tx=None, f0=.04, rough=3, metal=0, lit=1, mirror=0, alpha=1, add=0, em=None, emk=1, spec=1, two=0, wrap=0):
    if name in MATS: return MATS[name]
    i = _nm[0]; _nm[0] += 1; t = 0 if tx is None else tex(tx, clampm=0 if wrap else 1); c = lin(col); e = lin(em)*emk if em is not None else np.zeros(3)
    if name.startswith('gx_'): f0 = 0; metal = 0; mirror = mirror if 'wet' in name else 0; spec = 0   # already a colour of the palette
    elif alpha >= 1 and not add and not any(w in name+str(tx) for w in KEEP):
        busy = t and not (wrap and str(tx).startswith('sk_'))   # only repeating skins become a flat colour; every printed picture stays
        if t and not busy: c = snap(c*TINT[t]); t = 0
        elif not t and lit: c = snap(c)
        if t: lit = min(lit, .40)   # printed words and pictures stay readable: no grain eats them
        f0 = 0; metal = 0; mirror = 0; spec = 0
    p = np.array([*c, *e, f0, metal, lit, mirror, alpha, add, spec], F32); lib.eng_mat(ci(i), fp(p), ci(t), ci(rough), ci(two)); MATS[name] = i; ALB[i] = np.clip(c*(TINT.get(t, 1.) if t else 1.), 0, .92)*(1-metal*.35); EMI[i] = e*(TINT.get(t, 1.) if t else 1.); CAST[i] = alpha >= 1 and not add; return i
ALB, EMI, CAST = {}, {}, {}
# ------------------------------------------------------------------ dynamic meshes
_nmesh = [0]
class Dyn:
    def __init__(s, geo, mats, ground=False, ao=True, rays=96, key=None, rmax=1e3, aop=1.):
        s.pc = np.append((geo.P.min(0)+geo.P.max(0))/2, 1.); s.id = _nmesh[0]; _nmesh[0] += 1; s.mats = list(mats)+[0]*(8-len(mats)); s.geo = geo; s.aop = aop; A = np.ones(len(geo.P), F32)
        if False:  # owner order 2027-01-01: shadows/AO deleted everywhere
            hk = hashlib.md5(geo.P.tobytes()+geo.T.tobytes()+bytes([ground, rays])).hexdigest()[:16]; f = f'{HERE}/cache/ao_{hk}.npy'
            if os.path.exists(f): A = np.load(f)
            else:
                P = np.ascontiguousarray(geo.P); tt = np.ascontiguousarray(geo.T); lib.bvh_build(ci(len(tt)), fp(P), ip(tt), bp(np.ones(len(tt), np.uint8))); lib.bake_ao(ci(len(P)), fp(P), fp(np.ascontiguousarray(geo.N)), ci(int(ground)), cf(float(P[:, 1].min())), ci(rays), cf(rmax), fp(A)); np.save(f, A)
        s.A = A; s.up(geo)
    def up(s, geo):
        s._k = [np.ascontiguousarray(x) for x in (geo.P, geo.N, geo.UV, geo.C, s.A if len(s.A) == len(geo.P) else np.ones(len(geo.P), F32), geo.T, geo.M)]; k = s._k
        lib.eng_mesh(ci(s.id), ci(len(k[0])), fp(k[0]), fp(k[1]), fp(k[2]), fp(k[3]), fp(k[4]), ci(len(k[5])), ip(k[5]), ip(k[6]))
# ------------------------------------------------------------------ baked sets
class Light:
    def __init__(s, c, u, v, col, power=1., g=0, two=0): s.a = [*c, *u, *v, *(lin(col)*power), g, two]
def sky(zen='#ffffff', hor='#ffffff', gnd='#808080', k=1., g=0, lobes=()):
    a = [*(lin(zen)*k), *(lin(hor)*k), *(lin(gnd)*k), g, len(lobes)]
    for d, ang, soft, col, p in lobes: d = np.array(d, float); d /= np.linalg.norm(d); c0 = math.cos(D2R(ang)); a += [*d, c0, max(1e-3, math.cos(D2R(max(0, ang-soft)))-c0), *(lin(col)*p)]
    return np.array(a, F32)
_env = [0]
class Set:
    """static geometry + lights -> baked vertex light, SH probe grid and environment map (all cached on disk)"""
    def __init__(s, name, geo, lights=(), sky_=None, G=1, box=((-2, 0, -2), (2, 2, 2)), res=(5, 3, 4), envpos=(0, 1, 1), nh=160, ns=36, passes=2, envgain=None, chunk=None, local=(), alias=None):
        s.alias = alias or {}
        s.parts = None; s.local = [(np.array(b, float), np.array(r)) for b, r in local]
        if isinstance(geo, dict):  # ordered dict name -> Geo, each becomes its own slot
            s.parts = []; vo = to = 0
            for k, g in geo.items(): s.parts.append((k, vo, len(g.P), to, len(g.T))); vo += len(g.P); to += len(g.T)
            geo = join(list(geo.values()))
        s.name, s.geo, s.G = name, geo, G; s.loaded = None
        P, N = np.ascontiguousarray(geo.P), np.ascontiguousarray(geo.N); tt = np.ascontiguousarray(geo.T); nt = len(tt)
        L = np.array([l.a for l in lights], F32).reshape(-1, 14); sk = sky_ if sky_ is not None else sky('#000000', '#000000', '#000000')
        um = np.unique(geo.M); mx = int(um.max())+1; al = np.zeros((mx, 3), F32); em = np.zeros((mx, 3), F32); ca = np.zeros(mx, np.uint8)
        for m in um: al[m] = ALB[m]; em[m] = EMI[m]; ca[m] = 0  # owner order 2027-01-01: baked shadows deleted (they showed as dots)
        vc = geo.C[tt].mean(1); alb = np.ascontiguousarray((al[geo.M]*vc).astype(F32)); emi = np.ascontiguousarray(np.c_[em[geo.M], np.zeros(nt)].astype(F32)); cast = np.ascontiguousarray(ca[geo.M])
        h = hashlib.md5(); [h.update(x.tobytes()) for x in (P, N, tt, alb, emi, cast, L, sk)]; h.update(repr((G, box, res, envpos, nh, ns, passes, envgain)+((tuple(map(repr, local)),) if local else ())).encode()); f = f'{HERE}/cache/set_{name}_{h.hexdigest()[:12]}.npz'
        if os.path.exists(f): z = np.load(f); s.I, s.pr, s.env = z['I'], z['pr'], z['env']; s.lp = [z[f'lp{i}'] for i in range(len(local))]
        else:
            import time; t0 = time.time(); lib.bvh_build(ci(nt), fp(P), ip(tt), bp(cast)); I = np.zeros((len(P), G, 3), F32); lib.bake(ci(len(P)), fp(N), fp(alb), fp(emi), ci(len(L)), fp(L), fp(sk), ci(G), ci(nh), ci(ns), ci(passes), fp(I))
            gr = []
            for bx, rs in [(box, res)]+list(local):
                g = [np.linspace(a, b, n) for a, b, n in zip(*bx, rs)]; pp = np.ascontiguousarray(np.stack(np.meshgrid(*g, indexing='ij'), -1).reshape(-1, 3).astype(F32)); pr = np.zeros((len(pp), G, 27), F32); lib.probes(ci(len(pp)), fp(pp), fp(alb), fp(emi), fp(I), ci(len(L)), fp(L), fp(sk), ci(G), ci(768), fp(pr)); gr.append(pr.reshape(*rs, G, 27))
            pr = gr[0]; s.lp = gr[1:]
            eg = np.array(envgain if envgain else [1]*G, F32); env = np.zeros((6*128*128, 3), F32); lib.envmap(fp(np.array(envpos, F32)), fp(alb), fp(emi), fp(I), ci(len(L)), fp(L), fp(sk), ci(G), fp(eg), fp(env)); s.I, s.pr, s.env = I, pr, env
            if not os.environ.get('NOCACHE'): np.savez(f, I=s.I.astype(np.float16), pr=s.pr, env=s.env.astype(np.float16), **{f'lp{i}': a for i, a in enumerate(s.lp)})
            print(f'[bake] {name}: {len(P)} verts {nt} tris {time.time()-t0:.1f}s', flush=True)
        s.I = s.I.astype(F32); s.env = np.ascontiguousarray(s.env.astype(F32)); s.box, s.res = np.array(box, float), np.array(res); s.envid = None
        k = np.arange(len(P)); s._keep = (P, N, tt)
    def load(s):
        if s.envid is None: s.envid = _env[0] % 60; _env[0] += 1; lib.eng_env(ci(s.envid), fp(s.env))
        g = s.geo; s.slots = {}; s.bb = {}
        for k, vo, nv, to, nt in (s.parts or [('all', 0, len(g.P), 0, len(g.T))]):
            c = lambda a, d=np.float32: np.ascontiguousarray(a.astype(d)); p = g.P[vo:vo+nv]; lo, hi = p.min(0), p.max(0); s.bb[k] = np.array([[a, b, d] for a in (lo[0], hi[0]) for b in (lo[1], hi[1]) for d in (lo[2], hi[2])]); s.slots[k] = lib.eng_static(ci(nv), fp(c(g.P[vo:vo+nv])), fp(c(g.N[vo:vo+nv])), fp(c(g.UV[vo:vo+nv])), fp(c(g.C[vo:vo+nv])), ci(nt), ip(c(g.T[to:to+nt]-vo, np.int32)), ip(c(g.M[to:to+nt], np.int32)), ci(s.G), fp(c(s.I[vo:vo+nv])))
            for an, (src, rm) in s.alias.items():  # same geometry and light, other packaging
                if src == k:
                    M2 = g.M[to:to+nt].copy(); [M2.__setitem__(g.M[to:to+nt] == a_, b_) for a_, b_ in rm.items()]; s.bb[an] = s.bb[k]; s.slots[an] = lib.eng_static(ci(nv), fp(c(g.P[vo:vo+nv])), fp(c(g.N[vo:vo+nv])), fp(c(g.UV[vo:vo+nv])), fp(c(g.C[vo:vo+nv])), ci(nt), ip(c(g.T[to:to+nt]-vo, np.int32)), ip(c(M2, np.int32)), ci(s.G), fp(c(s.I[vo:vo+nv])))
    def sh(s, pos, gains):  # pos (n,3) -> (n,G,27)
        out = s._sh(pos, s.box, s.res, s.pr)
        for (b, r), p in zip(s.local, s.lp):
            k = ((pos >= b[0]-.02) & (pos <= b[1]+.02)).all(1)
            if k.any(): out[k] = s._sh(pos[k], b, r, p)
        return out
    def _sh(s, pos, box, res, pr):
        q = (pos-box[0])/np.maximum(box[1]-box[0], 1e-6)*(res-1); q = np.clip(q, 0, res-1.001); i = q.astype(int); f = q-i; out = np.zeros((len(pos), s.G, 27), F32)
        for a in (0, 1):
            for b in (0, 1):
                for c in (0, 1):
                    w = (f[:, 0] if a else 1-f[:, 0])*(f[:, 1] if b else 1-f[:, 1])*(f[:, 2] if c else 1-f[:, 2]); out += w[:, None, None]*pr[np.minimum(i[:, 0]+a, res[0]-1), np.minimum(i[:, 1]+b, res[1]-1), np.minimum(i[:, 2]+c, res[2]-1)]
        return out
_loaded = []
def activate(sets):
    """make sure these sets are in the static arena"""
    global _loaded
    if all(s in _loaded for s in sets): return
    if sum(len(x.slots) for x in _loaded)+sum(len(x.parts or [1]) for x in sets) > 220 or len(_loaded) > 7 or sum(len(x.geo.P) for x in _loaded)+sum(len(x.geo.P) for x in sets if x not in _loaded) > 1_000_000: lib.eng_static_reset(); _loaded = []
    for s in sets:
        if s not in _loaded: s.load(); _loaded.append(s)
# ------------------------------------------------------------------ frame
class View:
    """one 3-D picture: camera + set + draws"""
    def __init__(v, st, eye, at, fov=30, roll=0, focus=None, dof=9., maxr=13., gains=None, tint=(1, 1, 1), exposure=1., bloom=.35, bth=1.0, vig=.34, contrast=.22, sat=1.06, lift=(0, 0, 0), gain=(1, 1, 1), fog=(0, 0, 0), fogk=0, fogz=5, mirror=None, mblur=3, bg=((.02,)*3, (.02,)*3), zone=None, shift=(0, 0), extra=(), hide=(), ptint=None, actor=None, actorz=.3):
        v.actor, v.actorz = actor, actorz
        v.hide = set(hide); v.ptint = ptint or {}
        v.st, v.eye, v.at, v.fov, v.roll = st, np.array(eye, float), np.array(at, float), fov, roll; v.focus = focus; v.dof, v.maxr = dof, maxr; v.gains = gains; v.tint = tint; v.post = dict(exposure=exposure, bloom=bloom, bth=bth, vig=vig, contrast=contrast, sat=sat, lift=lift, gain=gain); v.fog, v.fogk, v.fogz = fog, fogk, fogz; v.mirror, v.mblur, v.bg, v.zone, v.shift = mirror, mblur, bg, zone, shift; v.dr = []; v.ov = []; v.extra = list(extra)
    def add(v, m, M, mats=None, tint=(1, 1, 1), em=(0, 0, 0), alpha=1., layer=0, aop=None, ppos=None, sh=None):
        if alpha <= .003: return
        v.dr.append((m, M, mats, tint, em, alpha, layer, m.aop if aop is None else aop, ppos, sh))
    def cam(v):
        f = v.at-v.eye; f /= np.linalg.norm(f); r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, f)
        if v.roll: c, s = math.cos(v.roll), math.sin(v.roll); r, u = r*c+u*s, u*c-r*s
        F = H/2/math.tan(D2R(v.fov)/2); return np.array([*v.eye, *r, *u, *f, F, F, W/2+v.shift[0]*H, H/2+v.shift[1]*H], F32)
    def sees(v, bb):
        c = v.cam(); d = bb-c[:3]; z = d@c[9:12]; x = d@c[3:6]; k = (W/2+abs(v.shift[0])*H)/c[12]*1.02
        return not ((z < .03).all() or (x > k*z+.05).all() or (x < -k*z-.05).all())
    def project(v, p):
        c = v.cam(); d = np.array(p, float)-c[:3]; z = d@c[9:12]; return c[14]+c[12]*(d@c[3:6])/z, c[15]-c[13]*(d@c[6:9])/z, z
    def render(v, seed=0):
        lib.eng_tone(fp(np.array(tuple(getattr(v, 'tone', (.03, .30, .72, 1.)))[:4]+(getattr(v, 'hatch', 0.),), F32))); sets = [v.st]+v.extra; activate(sets); ls = [(s, k, q) for s in sets for k, q in s.slots.items() if k not in v.hide and v.sees(s.bb[k])]; G = np.zeros((len(ls), 4, 3), F32); st = np.ones((len(ls), 4), F32)
        for i, (s, pn, q) in enumerate(ls):
            g = v.gains if v.gains is not None else [1.]*s.G
            for k in range(s.G): G[i, k] = g[k]
            st[i, :3] = v.ptint.get(pn, v.tint)
        nd = len(v.dr); di = np.zeros((max(nd, 1), 10), I32); df = np.zeros((max(nd, 1), 47), F32); nl = 1
        if nd:
            pos = np.array([((d[1]@d[0].pc)[:3] if d[8] is None else d[8]) for d in v.dr]); sh = v.st.sh(pos, None); gz = np.ones((nd, 4, 1), F32)
            g = v.gains if v.gains is not None else [1.]*v.st.G
            if v.zone is not None and v.st.G > 1:
                zx0, zdx, z = v.zone; q = np.clip((pos[:, 0]-zx0)/zdx, 0, len(z)-1.001); qi = q.astype(int); qf = np.clip((q-qi-.35)/.3, 0, 1); gz[:, 1, 0] = np.asarray(z)[qi]*(1-qf)+np.asarray(z)[qi+1]*qf
            sh27 = sum(sh[:, k].reshape(nd, 9, 3)*np.asarray(g[k], F32)*gz[:, k:k+1] for k in range(v.st.G)); sh27 = (sh27*np.asarray(v.tint, F32)).reshape(nd, 27)
            if v.actor is not None:  # soft wrap light that only touches the players
                ax = np.array(v.actor[0], float); ax /= np.linalg.norm(ax); ac = np.array(v.actor[1], F32); k = (pos[:, 2] > v.actorz).astype(F32)[:, None]
                for j, w in ((0, .30), (1, .55*ax[1]), (2, .55*ax[2]), (3, .55*ax[0])): sh27[:, 3*j:3*j+3] += k*ac*w
            for i, (m, M, mats, tint, em, al, ly, aop, pp, s_) in enumerate(v.dr):
                di[i, 0] = m.id; di[i, 1] = ly; nl = max(nl, ly+1); ms = m.mats if mats is None else list(mats)+m.mats[len(mats):]; di[i, 2:10] = ms[:8]; df[i, :12] = M[:3].ravel(); df[i, 12:15] = tint; df[i, 15:18] = em; df[i, 18] = al; df[i, 19:46] = sh27[i] if s_ is None else s_; df[i, 46] = aop
        fpv = np.array([*v.bg[0], *v.bg[1], *v.fog, v.fogk, v.fogz, v.mirror if v.mirror is not None else 0, 1 if v.mirror is not None else 0, v.mblur], F32)
        zn, z0, zd, za = (len(v.zone[2]), v.zone[0], v.zone[1], np.array(v.zone[2], F32)) if v.zone is not None else (0, 0, 1, np.zeros(1, F32))
        sl = np.array([q for _, _, q in ls], I32); c = v.cam()
        lib.eng_frame(fp(c), fp(fpv), ci(v.st.envid), ci(len(ls)), ip(sl), fp(G), fp(st), ci(zn), cf(z0), cf(zd), fp(za), ci(nd), ip(di), fp(df), ci(nl))
        p = v.post; fz = v.focus if v.focus is not None else float(np.linalg.norm(v.at-v.eye))
        pp = np.array([p['exposure'], fz, 0., v.maxr, p['bloom']*.35, p['bth'], p['vig']*.8, .16, 1.02, *p['lift'], *p['gain'], 1.15, seed % 9973], F32); out = np.empty((H, W, 3), np.uint8); lib.eng_post(fp(pp), bp(out)); ik = getattr(v, 'ink', INKK); (lib.eng_ink(bp(out), cf(ik)) if ik >= 0 else lib.eng_line(bp(out), cf(-ik), cf(float(v.cam()[12])), fp(np.array(getattr(v, 'inkcol', (12, 14, 26)), F32)))); return out
# ------------------------------------------------------------------ 2-D sprites
_spr = {}
def sprite(name):
    if name not in _spr:
        a = cv2.imread(f'{HERE}/tex/{name}.png', cv2.IMREAD_UNCHANGED)
        if a is None: raise FileNotFoundError(name)
        if a.shape[2] == 3: a = np.dstack([a, np.full(a.shape[:2], 255, np.uint8)])
        a = cv2.cvtColor(a, cv2.COLOR_BGRA2RGBA).astype(np.uint16); a[..., :3] = (a[..., :3]*a[..., 3:]+127)//255; _spr[name] = np.ascontiguousarray(a.astype(np.uint8))
    return _spr[name]
def blit(img, name, cx, cy, scale=1., alpha=1., rot=0., clip=None, sx=1., sy=1., anchor=(.5, .5), soft=1., base=1.):
    """cx,cy in 1920x1080 space; sprite pixels are 1:1 at scale 1 (base= sprite oversampling)"""
    if alpha <= .004: return
    a = sprite(name) if isinstance(name, str) else name; sh, sw = a.shape[:2]; k = H/1080; s = scale*k/base; X, Y = cx*k, cy*k; kx, ky = max(s*sx, 1e-4), max(s*sy, 1e-4); c, n = math.cos(rot), math.sin(rot); ax, ay = anchor[0]*sw, anchor[1]*sh
    m = np.array([c/kx, n/kx, ax-(c*X+n*Y)/kx, -n/ky, c/ky, ay-(-n*X+c*Y)/ky], F32)
    if max(1/kx, 1/ky) > 1.7:  # pre-shrink for clean minification
        q = min(1/kx, 1/ky); q = max(1.7, q); a2 = _shr(name, a, q); return blit(img, a2, cx, cy, scale, alpha, rot, clip, sx, sy, anchor, soft, base*a2.shape[1]/sw)
    cs = [(X+c*(x-ax)*kx-n*(y-ay)*ky, Y+n*(x-ax)*kx+c*(y-ay)*ky) for x in (0, sw) for y in (0, sh)]; bb = np.array([math.floor(min(p[0] for p in cs))-1, math.floor(min(p[1] for p in cs))-1, math.ceil(max(p[0] for p in cs))+1, math.ceil(max(p[1] for p in cs))+1], I32)
    cl = np.array([-1e6, -1e6, 1e6, 1e6, soft, soft] if clip is None else [clip[0]*k, clip[1]*k, clip[2]*k, clip[3]*k, max(soft*k, 1), max(soft*k, 1)], F32)
    if clip is not None: bb = np.array([max(bb[0], int(cl[0]-soft)), max(bb[1], int(cl[1]-soft)), min(bb[2], int(cl[2]+soft+1)), min(bb[3], int(cl[3]+soft+1))], I32)
    lib.eng_blit(bp(img), ci(W), ci(H), bp(a), ci(sw), ci(sh), fp(m), cf(alpha), fp(cl), ip(bb))
_sh = {}
def _shr(name, a, q):
    k = (name if isinstance(name, str) else None, round(math.log2(q)*4)); q2 = 2**(k[1]/4)
    if k[0] is None: return np.ascontiguousarray(cv2.resize(a, (max(1, round(a.shape[1]/q2)), max(1, round(a.shape[0]/q2))), interpolation=cv2.INTER_AREA))
    if k not in _sh: _sh[k] = np.ascontiguousarray(cv2.resize(a, (max(1, round(a.shape[1]/q2)), max(1, round(a.shape[0]/q2))), interpolation=cv2.INTER_AREA))
    return _sh[k]
def fade(img, k, col=(0, 0, 0)):
    if k <= 0: return img
    return cv2.addWeighted(img, 1-k, np.full_like(img, col), k, 0) if k < 1 else np.full_like(img, col)
