"""The whole soundtrack: voice + effects + places. No music, no bell, no held pitch.
python3 sounds.py  -> walks the film at thumbnail size, gives every movement its own sound, mixes audio/master.wav and checks it.
Hand placed sounds: fx(t,'name',dB,pan) in episode.py. Places: PLACE={'shot_function':'shop',...} in episode.py."""
import numpy as np, soundfile as sf, subprocess, gc, math, core, foley as fo, timing as TM
from scipy.signal import oaconvolve
from scipy.ndimage import minimum_filter1d, uniform_filter1d
from tonecheck import longest
from film import *
F=np.float32; SR=48000; N=int((END+PRE)*SR); db=lambda x:10**(np.asarray(x)/20); rg=np.random.RandomState(11); f_=fo.f_; H_=480
# loudness of each sound (loudest 60 ms, dB) - the voice sits near -14
LV=dict(step=-35,steps=-37,hop=-32,tub=-26.5,tubs=-31,token=-28.5,tag=-30,tagout=-37,pill=-31,gun=-28,chap=-28,stamp=-25.5,paper=-28,page=-29.5,crinkle=-28.5,bagdrop=-28,box=-25,boxopen=-25,slide=-29,rattle=-27,knockdown=-25,squeeze=-26,sugar=-31,poof=-26,zipp=-27,tube=-29,tubeoff=-29,latch=-30,door=-22,seal=-24,cold=-32,ice=-33,creak=-27,clunk=-25,relay=-28.5,servo=-27.5,coin=-28,coinflick=-34,coinslot=-28,drawer=-26,bowl=-28,can=-25,shutter=-25,mixer=-37,print=-30,printlong=-27.5,powerdown=-22,flap=-32,flaprun=-30,autodoor=-29,sign=-26,truck=-26,scanner=-33,whoosh=-29,whooshup=-28,swish=-31,post=-25.5,pulse=-28,scan=-25.5,impact=-17,thump=-23,thud=-24,riser=-31,drip=-28.5,melt=-31,squelch=-26,slurp=-27,deflate=-27,slosh=-28,spin=-27,rewind=-26,popup=-25,marker=-30,dot=-34,pin=-37,tickk=-36,tock=-36,clockfast=-31,cart=-37)
OUT=('out','street','field','river','sea'); BIG=('cold','hall','tunnel'); PLACE=getattr(episode,'PLACE',{}); place=lambda t:PLACE.get(SHOTS[si(t)]['f'].__name__,'box')
def si(t): return max((i for i,s in enumerate(SHOTS) if s['t0']<=t+.03),default=0)
# ------------------------------------------------ 1. walk the film
boot(192,108,2); core.RECORD=True; nf=int(round((END+PRE)*30)); sp=np.zeros(nf,F)
for n in range(nf): t=n/30-PRE; core.CUR=si(t); f=SHOTS[core.CUR]['f']; v=f(t); core.RECORD=False; sp[n]=speed(v,f(t+SHUT)); core.RECORD=True
core.RECORD=False; EV=[(t,n,d,p) for t,n,d,p in FX]; r=np.random.RandomState(8); lib_go={}
e=lambda t,n,d=0.,p=0.: EV.append((float(t),n,float(d),float(np.clip(p,-1,1))))
for (k,a,*_),v in REC.items():
    i=v[0]; sh=SHOTS[i]
    if not sh['t0']-.6<=a<=sh['t1']+.1: continue
    if k=='lab':
        _,name,b,p=v; e(a,'pill' if name[:2]=='p_' else 'tag',0,p*.7)
        if b<sh['t1']-.05: e(b-.02,'tagout',0,p*.7)
    if k=='drop': e(a,v[1],0,r.uniform(-.4,.4))
    if k=='ring': e(a,'dot',1)
    if k=='fly': e(a,'coinflick'); e(a+v[1],'coinslot')
    if k=='puff': e(a,'thud',3,v[1]); e(a+.05,'poof',-2,v[1])
    if k=='word': e(a,'pin',-4,v[1]*.6)
    if k=='key': e(a,'token',0,v[1]*.6)
    if k=='count': [e(x,'flaprun',-3,.3) for x in np.arange(a,v[1]-.25,.48)]; e(v[1],'token',1,.3)
    if k=='bar': e(a,'slide',-1,.3)
    if k=='call': e(a,'dot'); e(a+.10,'swish',-6,v[1]*.6); e(a+.45,'pin',-1,v[1]*.6)
    if k=='ink': e(a,'marker',-3,v[1]*.6)
    if k=='go_year': e(a,'slide',0,.5); e(v[1]-.02,'latch',1,-.3)
for a,_ in CH: e(a,'chap',0,.55)
for s in SHOTS:
    if s['tr']=='post': e(s['t0']-.03,'post')
    if s['tr']=='dip': e(s['t0']-.05,'whoosh',-6)
    if s['tr']=='push': e(s['t0']+s['d']/2-.62,'whooshup',-3); e(s['t0']+s['d']/2,'thud',-4)
    if s['tr'] in('whip','whipr'): e(s['t0']+.02,'swish',1)
    if s['tr']=='iris': e(s['t0'],'pulse',-1)
    if s['tr']=='slab': e(s['t0'],'slide',2,.6); e(s['t0']+.12,'slide',0,0.); e(s['t0']+s['d']*.85,'pin',2,-.5)
EV=sorted(x for x in EV if -PRE<=x[0]<END-.2); lt={}; o=[]
for x in EV:
    if x[0]-lt.get(x[1],-9)>=(.035 if x[1] in('step','pin','tubs') else .02): lt[x[1]]=x[0]; o.append(x)
EV=o; bad=sorted({x[1] for x in EV}-set(fo.S)); assert not bad,('unknown sounds',bad,'known:',sorted(fo.S)); T_=np.array([x[0] for x in EV]+[END]); g=np.diff(T_); print(len(EV),'sounds; stretches over 4 s with none:',[(round(float(T_[k]),1),round(float(g[k]),1)) for k in np.nonzero(g>4)[0]])
# ------------------------------------------------ 2. voice
subprocess.run(['ffmpeg','-y','-v','error','-i',TM.voice(),'-af','aresample=48000,highpass=f=72,equalizer=f=280:t=q:w=1.1:g=-1.8,equalizer=f=3300:t=q:w=1.0:g=2.0,treble=g=2.2:f=7600,deesser=i=0.25,acompressor=threshold=-21dB:ratio=2.6:attack=7:release=130:knee=5:makeup=2.2,alimiter=limit=0.84:level=false','-ar','48000','-ac','1','audio/voice.wav'],check=True)
v,_=sf.read('audio/voice.wav'); act=np.abs(v)>.01; v=v*db(-18.6)/np.sqrt((v[act]**2).mean()); V=np.zeros(N,F); o=int(PRE*SR); k=min(len(v),N-o); V[o:o+k]=v[:k]; del v
r=fo.ir(.28,17,300,5200,5); wet=np.stack([oaconvolve(V,r[:,i].astype(F))[:N] for i in (0,1)],1).astype(F); wet*=F(db(-27)/np.sqrt((wet[::7][np.abs(wet[::7])>1e-3]**2).mean()+1e-12)*.5); wet[:,0]+=V; wet[:,1]+=V; VO=wet; del wet
e=np.sqrt((V[:N//H_*H_].reshape(-1,H_)**2).mean(1)); on=(uniform_filter1d(e**2,6)>db(-40)**2).astype(float); on=(uniform_filter1d(on,22)>.04).astype(float); dk=uniform_filter1d(on,24); duck=np.interp(np.arange(N)/H_-.5,np.arange(len(dk)),dk).astype(F); del V; gc.collect()
# ------------------------------------------------ 3. effects
def kw(x): return f_(x,90,None)+.55*f_(x,1700,None)          # rough ear weighting
def level(x): p=kw(np.r_[x,np.zeros(2400)])**2; return 10*np.log10(uniform_filter1d(p,2880).max()+1e-14)
D=np.zeros((N+SR*8,2),F); RB=np.zeros((N+SR*8,2),F); RS=np.zeros((N+SR*8,2),F); used={}
for t,n,l,p in EV:
    k=used.get(n,0); used[n]=k+1; x=fo.S[n](np.random.RandomState(1000+k*7+sum(map(ord,n)))).astype(float); a=min(len(x),48); x[:a]*=np.linspace(0,1,a); b=min(len(x),480); x[-b:]*=np.linspace(1,0,b)
    x*=db(LV[n]+3.+l+rg.uniform(-1.8,1.8)-level(x)); pk=np.abs(x).max(); lim=db(-8. if n in('impact','door') else -11.); x=x if pk<lim else lim*np.tanh(x/lim)
    i=int((t+PRE)*SR); 
    if i<0: x=x[-i:]; i=0
    if n=='post': q=np.linspace(-.85,.85,len(x))
    elif n in('cart','truck'): q=np.clip(p+np.linspace(.6,-.6,len(x))*(1 if p>=0 else -1),-1,1)
    else: q=np.clip(p,-1,1)*.8
    ang=(np.asarray(q)+1)*np.pi/4; y=np.stack([x*np.cos(ang),x*np.sin(ang)],1)*1.3; y=y[:len(D)-i]; D[i:i+len(y)]+=y; w=place(t)
    if w not in OUT: (RB if w in BIG else RS)[i:i+len(y)]+=y*(1.4 if n in('impact','door','clunk','cart') else .45 if n in('riser','scan','cold') else 1.)
big,small=fo.ir(1.7,3.9,200,4600,7),fo.ir(.38,14,240,6500,9)
def rev(b,ir_,g):
    for i in (0,1): D[:N,i]+=oaconvolve(b[:N,i],ir_[:,i].astype(F))[:N]*F(g)
rev(RB,big,.60); del RB; gc.collect(); rev(RS,small,.55); del RS; gc.collect(); BUS=D[:N].copy(); del D; gc.collect()
# ------------------------------------------------ 4. places
t=(np.arange(N)/SR-PRE).astype(F); AMB=np.zeros((N,2),F); LP=SR*24
def loop(x,l): # seamless loop at a given level; x is LP+SR long, mono or stereo
    x=x if x.ndim==2 else np.stack([x,x],1); w=np.linspace(0,1,SR)[:,None]; y=x[:LP].copy(); y[:SR]=y[:SR]*np.sqrt(w)+x[LP:LP+SR]*np.sqrt(1-w); return (y/np.sqrt((kw(y[:,0])**2).mean())*db(l)).astype(F)
Z=LP+SR; ns=lambda lo,hi,o=2:np.stack([f_(rg.randn(Z),lo,hi,o) for _ in (0,1)],1); wob=lambda f,k:np.exp(k*np.stack([fo.slow(rg,Z/SR,f)[:Z] for _ in (0,1)],1))
u=lambda x:x/x.std(); tl=np.arange(Z)/SR
rum=u(ns(48,150))*(1+.22*np.sin(2*np.pi*.31*tl)+.14*np.sin(2*np.pi*.83*tl))[:,None]; fan=u(ns(170,900,1))*wob(.3,.12); hiss=u(ns(1800,6500,1)); air=u(ns(90,480,1)); room=u(ns(70,900,1))*wob(.25,.15)
wl=fo.walla(rg,Z/SR,15); wl=np.stack([oaconvolve(wl[:,i],big[:,i])[:Z] for i in (0,1)],1); wl=u(wl)
belt=u(ns(180,1300,1))*(1+.35*np.sin(2*np.pi*7.1*tl)+.25*np.sin(2*np.pi*11.3*tl))[:,None]*wob(.5,.2); wind=np.stack([u(f_(rg.randn(Z),160,520,1))*np.exp(.55*fo.slow(rg,Z/SR,.35)[:Z])+.4*u(f_(rg.randn(Z),500,1700,1))*np.exp(.9*fo.slow(rg,Z/SR,.3)[:Z]) for _ in (0,1)],1); road=u(ns(60,320,1))*wob(.12,.5)
cic=np.stack([fo.cicada(rg,Z/SR)[:Z] for _ in (0,1)],1); cr=np.random.RandomState(5); crack=np.zeros((Z,2))
for _ in range(46): i=cr.randint(0,Z-4000); q=cr.rand(); x=fo.kn(cr,(cr.uniform(300,900),cr.uniform(1100,2400)),(5,3))[:3000]*cr.uniform(.2,1.)**2; crack[i:i+len(x),0]+=x*(1-q); crack[i:i+len(x),1]+=x*q   # the wooden set settling
swell=u(ns(90,900,1))*np.exp(.75*np.stack([fo.slow(rg,Z/SR,.16)[:Z] for _ in (0,1)],1)); lap=u(ns(260,1500,1))*np.exp(.8*np.stack([fo.slow(rg,Z/SR,.8)[:Z] for _ in (0,1)],1))   # open sea, river water
B=dict(cold=loop(rum+fan*.42+hiss*.028,-38.5),shop=loop(room*.6+fan*.2+wl*1.1,-40.),counter=loop(room*.5+wl*1.2+belt*.34,-39.5),box=loop(room*.7+wl*.55+crack*2.4,-43.),out=loop(wind*.8+road*.45+u(cic)*.10,-39.5),street=loop(wind*.4+road*1.,-39.5),room=loop(room*.8+crack*2.,-42.5),hall=loop(room*.6+wl*.5+air*.3,-41.),high=loop(wind*.9+air*.35,-41.),machine=loop(rum*.9+fan*.35,-39.),silent=loop(room*.4,-60.),field=loop(wind*.8+u(ns(2200,6200,1))*np.exp(.8*fo.slow(rg,Z/SR,.3)[:Z])[:,None]*.16,-40.),river=loop(lap*1.+wind*.25,-40.),sea=loop(swell*1.+wind*.35,-38.5))
for z in B:
    m=np.zeros(N//H_+2)
    for i,s in enumerate(SHOTS):
        if PLACE.get(s['f'].__name__,'box')==z: m[max(0,int((s['t0']+.18+PRE)*100)):int((s['t1']+.18+PRE)*100)]=1.
    m=np.sqrt(np.clip(uniform_filter1d(uniform_filter1d(m,18),18),0,1)); m=np.interp(np.arange(N)/H_,np.arange(len(m)),m).astype(F)
    for i in range(0,N,LP): j=min(N,i+LP); AMB[i:j]+=B[z][:j-i]*m[i:j,None]
bd=np.random.RandomState(21)
for s in SHOTS:
    q=s['t0']+.2
    while place(s['t0']+.1) in('out','field','river') and q<s['t1']-.8: x=fo.bird(bd); x*=db(bd.uniform(-43,-36)-level(x)); p=bd.uniform(.1,.9); i=int((q+PRE)*SR); x=x[:N-i]; AMB[i:i+len(x)]+=(np.stack([x*(1-p),x*p],1)*1.4).astype(F); q+=bd.uniform(.5,1.7)
del B; gc.collect()
sp=uniform_filter1d(np.minimum(sp,40),5); fr=np.arange(len(sp))/30    # air moved by the camera
lo_=loop(ns(150,420),0.); mi_=loop(ns(380,1300),0.); hi_=loop(ns(1200,3600),0.)
for bnd,(c0,c1,g) in ((lo_,(3.,20.,-33.)),(mi_,(8.,30.,-34.)),(hi_,(16.,40.,-38.))):
    m=np.clip((sp-c0)/(c1-c0),0,1)**.8; m=np.interp(np.arange(N)/SR,fr,m).astype(F)*F(db(g))
    for i in range(0,N,LP): j=min(N,i+LP); AMB[i:j]+=bnd[:j-i]*m[i:j,None]
del lo_,mi_,hi_,bnd,m; gc.collect()
# ------------------------------------------------ 5. make room for the words, sum, limit, check
BUS*=db(-1.6*duck).astype(F)[:,None]
def benv(x): y=f_(x,300,4500); return 10*np.log10(uniform_filter1d((y[:N//H_*H_].reshape(-1,H_)**2).mean(1),5)+1e-12)
va=benv(VO.mean(1)); fb=benv(BUS.mean(1)); gd=np.where(va>-33,np.clip(va-7.5-fb,-15,0),0.); gd=uniform_filter1d(minimum_filter1d(gd,7),5); GD=1-db(np.interp(np.arange(N)/H_-.5,np.arange(len(gd)),gd)).astype(F)   # while he speaks, effects step out of the speech band only
for i in (0,1): x=f_(BUS[:,i],38,None).astype(F); md=f_(x,420,3400,1).astype(F); BUS[:,i]=x-md*np.minimum(GD*1.08,1.); del x,md; gc.collect()
del GD; print('speech-band ducking active in %.1f%% of the film'%(100*(gd<-1).mean())); AMB*=0   # owner 2027-01-01: NO continuous place bed (air/water/birds) — voice + effects only
MG=2.9; ff=int(.9*SR); fin=np.ones(N,F); fin[-ff:]=np.linspace(1,0,ff); fin[:int(.06*SR)]=np.linspace(0,1,int(.06*SR))
R=lambda x:20*np.log10(np.sqrt((x.astype(F)**2).mean())+1e-9); q5=slice(None,None,5); s=duck[q5]>.9; q=duck[q5]<.15; print('under speech: voice %.1f fx %.1f place %.1f | pauses: fx %.1f place %.1f'%(R(VO[q5][s]),R(BUS[q5][s]),R(AMB[q5][s]),R(BUS[q5][q]),R(AMB[q5][q])))
del AMB; gc.collect(); BUS*=(fin*F(db(MG)))[:,None]; sf.write('audio/fx_only.wav',BUS,SR,subtype='PCM_24'); VO*=F(db(MG)); VO+=BUS; del BUS; gc.collect(); M=VO
pk=np.abs(M).max(1); need=np.minimum(1,db(-2.4)/np.maximum(pk,1e-9)).astype(F); w=int(.006*SR); gn=uniform_filter1d(minimum_filter1d(need,w*2+1),w); M*=gn[:,None]
sf.write('audio/master.wav',M,SR,subtype='PCM_24'); print('limiter max %.1f dB'%(20*np.log10(gn.min())))

m,_=sf.read('audio/fx_only.wav',dtype='float32'); m=m.mean(1); held=[(round(a/SR-PRE,1),)+longest(m[a:a+SR*4].astype(float),prom=16.,rng=38.,detail=True)[:2] for a in range(0,max(1,len(m)-SR*4),SR*3)]; held=[x for x in held if x[1]>=150]; print('held pitches >=150 ms (must be empty):',held)
