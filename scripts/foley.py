"""Sound palette without a single musical note: wood, paper, metal, ice, air, crowds. Everything is noise or short damped knocks."""
import numpy as np
from scipy.signal import butter, sosfilt
SR=48000
def tt(d): return np.arange(int(d*SR))/SR
def f_(x,lo=None,hi=None,o=2):
    s=butter(o,[lo,hi],'band',fs=SR,output='sos') if lo and hi else butter(o,lo or hi,'high' if lo else 'low',fs=SR,output='sos'); return sosfilt(s,x)
def mix(*a):
    o=np.zeros(max(len(x) for _,x in a)); 
    for g,x in a: o[:len(x)]+=g*x
    return o
def at(x,d): return np.r_[np.zeros(int(max(0,d)*SR)),x]
def nb(r,d,lo,hi,k): return f_(r.randn(int(d*SR)),lo,hi)*np.exp(-tt(d)*k)          # noise burst
def kn(r,fs,ms,j=.09,d=None): # damped knock: a few unrelated modes that die within milliseconds, so it never sounds pitched
    d=d or max(ms)*.001*7; t=tt(d); o=0
    for i,(f,m) in enumerate(zip(fs,ms)): o=o+np.sin(2*np.pi*f*(1+r.uniform(-j,j))*t)*np.exp(-t/(m*.001))/(1+.45*i)
    return o
def th(r,f0,f1,k,d): # dull body thud: a burst of low noise, not a falling tone, so rows of them never turn into drumming
    n=int(d*SR); x=f_(r.randn(n+2400),f1*.62,f0*1.25,1)[2400:]; x=x*np.minimum(1,tt(d)/.0015)*np.exp(-tt(d)*k*1.15); return x[:n]/(np.abs(x).max()+1e-9)
def hump(d,p=.4,s=2.): t=np.linspace(0,1,int(d*SR)); return np.where(t<p,np.sin(t/p*np.pi/2),np.cos((t-p)/(1-p)*np.pi/2))**s
def sw(r,d,cs,q=.6): # moving band of air through centre frequencies cs
    n=int(d*SR); x=r.randn(n); b=1024; o=np.zeros(n+b); w=np.hanning(b); fr=np.fft.rfftfreq(b,1/SR)+1; P=np.linspace(0,1,len(cs))
    for s in range(0,n,b//2): fc=np.exp(np.interp(s/n,P,np.log(cs))); g=x[s:s+b]; g=np.r_[g,np.zeros(b-len(g))]*w; o[s:s+b]+=np.fft.irfft(np.fft.rfft(g)*np.exp(-(np.log2(fr/fc)/q)**2))
    return o[:n]
def clk(r,d,n,lo,hi,k=0,pw=1.): x=np.zeros(int(d*SR)); i=(r.rand(n)**pw*len(x)).astype(int); x[i]=r.randn(n)*np.exp(-i/SR*k); return f_(x,lo,hi)*6
S={}
def snd(f): S[f.__name__[1:]]=f; return f
# --- wood, paper, card
@snd
def _step(r): return mix((1.,kn(r,(165,310,520,830),(16,13,9,6),.14)),(.5,nb(r,.03,900,3800,150)),(.6,th(r,150,85,60,.07)))
@snd
def _steps(r): return mix((1.,kn(r,(520,900,1500),(7,5,4),.16)),(.4,nb(r,.02,1500,5000,230)))
@snd
def _hop(r): return mix((1.,kn(r,(190,360,640,1010),(20,15,10,7),.12)),(.7,th(r,140,80,42,.10)),(.3,nb(r,.03,800,3000,140)))
@snd
def _tub(r): return mix((1.,th(r,205,98,30,.16)),(.8,kn(r,(280,520,870),(14,10,7),.12)),(.55,nb(r,.05,500,3600,90)))
@snd
def _tubs(r): return mix((1.,kn(r,(330,610,980),(9,7,5),.14)),(.5,th(r,170,110,55,.07)))
@snd
def _token(r): return mix((1.,kn(r,(430,790,1260,1990),(12,9,7,5),.13)),(.55,th(r,170,95,48,.08)),(.35,nb(r,.015,2500,8000,300)))
@snd
def _tag(r): return mix((.55,sw(r,.15,(2600,5200,3400))*hump(.15,.6)),(1.,at(mix((1.,kn(r,(720,1430,2600),(7,5,3),.1)),(.8,nb(r,.012,2500,9000,380)),(.8,th(r,210,120,70,.05))),.13)))
@snd
def _tagout(r): return sw(r,.16,(3600,5400,2400))*hump(.16,.35)
@snd
def _pill(r): return mix((1.,kn(r,(880,1720,3050),(6,4,3),.12)),(.6,nb(r,.010,3000,9000,420)),(.6,th(r,240,150,85,.04)))
@snd
def _gun(r): return mix((1.,nb(r,.012,1800,7500,330)),(.8,kn(r,(950,2100),(5,4),.08)),(1.3,at(nb(r,.016,1200,6000,260),.052)),(1.1,at(th(r,190,100,55,.07),.052)),(.45,at(sw(r,.09,(3000,5600))*hump(.09,.3),.07)))   # price-tag gun: ka-chunk
@snd
def _chap(r): return mix((.7,sw(r,.28,(900,3200,2000))*hump(.28,.7)),(1.3,at(_stamp(r),.24)))
@snd
def _stamp(r): return mix((1.2,th(r,150,62,22,.22)),(.8,kn(r,(240,470,900),(16,11,7),.1)),(.7,nb(r,.04,600,4200,95)),(.25,at(nb(r,.06,1500,5000,60),.10)))
@snd
def _paper(r): return mix((1.,sw(r,.9,(1500,4300,2300,3000))*hump(.9,.3)*(1+.7*f_(r.randn(int(.9*SR)),None,30)*8)),(.9,clk(r,.8,240,2200,9500,2.)))
@snd
def _page(r): return mix((1.,sw(r,.26,(1700,5400,2500))*hump(.26,.35)),(.7,at(nb(r,.03,900,5000,120),.20)))
@snd
def _crinkle(r): return mix((1.,clk(r,.36,300,2400,11500,8,1.3)),(.4,nb(r,.22,1500,7000,18)),(.5,th(r,170,105,48,.08)))
@snd
def _bagdrop(r): return mix((1.,clk(r,.30,260,2200,10500,11,1.5)),(1.2,th(r,150,78,30,.14)),(.5,nb(r,.10,400,2600,45)))
@snd
def _box(r): return mix((1.2,th(r,150,70,24,.20)),(.8,nb(r,.10,250,1900,42)),(.5,kn(r,(210,390,700),(18,13,8),.1)))
@snd
def _boxopen(r): return mix((1.,clk(r,.55,460,900,7000,3.5)*1.2),(.6,sw(r,.5,(700,2400,900))*hump(.5,.35)),(1.,at(_box(r),.46)))
@snd
def _slide(r): return sw(r,.44,(480,1150,600),.8)*hump(.44,.35)*(1+.5*f_(r.randn(int(.44*SR)),None,45)*6)
@snd
def _rattle(r): # a wooden doll shaking with laughter: two uneven bursts
    o=[]; q=0.
    for n,g in ((9,1.),(6,.75)):
        for i in range(n): o.append((g*r.uniform(.45,1.)*(1-.05*i),at(_hop(r) if r.rand()<.6 else _steps(r),q))); q+=r.uniform(.055,.125)
        q+=.16
    return mix(*o)
@snd
def _knockdown(r): return mix(*[(1.-.13*i,at(_token(r),.11*i+r.uniform(0,.04))) for i in range(5)],(.4,sw(r,.4,(500,1400,700))*hump(.4,.3)))
@snd
def _squeeze(r): t=tt(.75); g=(np.sin(2*np.pi*np.cumsum(34+26*np.sin(t*7))/SR)>.55); return mix((1.,f_(r.randn(len(t))*g,300,2300)*hump(.75,.4)*2),(.7,f_(r.randn(len(t)),70,300)*hump(.75,.5)))
@snd
def _sugar(r): return mix((1.,clk(r,.07,26,2600,9500,34)),(.6,kn(r,(900,1700),(6,4),.2)))
@snd
def _poof(r): return mix((1.2,th(r,170,70,18,.22)),(1.,sw(r,.5,(700,2600,900))*np.exp(-tt(.5)*7)),(.9,clk(r,.7,420,2200,9500,4.5)))
@snd
def _zipp(r): # wrapper pulled round a cup
    d=.55; t=tt(d); rate=55+190*(t/d)**1.4; g=np.diff(np.floor(np.cumsum(rate)/SR),prepend=0)>0; return mix((1.,f_(g*r.uniform(.6,1,len(t)),1400,7500)*7*hump(d,.7,1.)),(.5,sw(r,d,(900,3600))*hump(d,.8)))
# --- metal, glass, machines
@snd
def _tube(r): return mix((1.,clk(r,.05,16,1500,8000,60)),(.7,at(kn(r,(640,1500,2700),(5,4,3),.1),.03)),(.35,f_(r.randn(int(.34*SR))*(np.abs(np.sin(tt(.34)*60*np.pi))>.55),500,5200)*(np.abs(np.sin(tt(.34)*61))>.35)*np.exp(-tt(.34)*8)))
@snd
def _tubeoff(r): return mix((1.,kn(r,(480,1050,1900),(8,6,4),.1)),(.8,th(r,190,80,38,.12)),(.4,nb(r,.03,1500,6000,160)))
@snd
def _latch(r): return mix((1.,kn(r,(760,1620,2850,4100),(10,8,6,4),.1)),(.8,at(nb(r,.012,1500,6500,320),.018)),(.8,th(r,170,95,50,.08)))
@snd
def _door(r): return mix((1.3,th(r,120,46,12,.42)),(.8,nb(r,.18,120,900,26)),(.5,at(nb(r,.12,300,2000,38),.06)),(.45,at(_latch(r),.015)),(.3,at(clk(r,.25,40,900,4000,12),.05)))
@snd
def _seal(r): return mix((1.,sw(r,.11,(400,1800))*hump(.11,.8)),(1.2,at(th(r,95,190,26,.16),.08)),(.6,at(f_(r.randn(int(.9*SR)),1700,None)*hump(.9,.12),.10)))
@snd
def _cold(r): return f_(r.randn(int(2.4*SR)),1400,8500)*hump(2.4,.22)*(1+.35*np.sin(tt(2.4)*8))
@snd
def _ice(r): return mix(*[(r.uniform(.4,1.),at(mix((1.,kn(r,(1900,3300,5200),(5,4,3),.25)),(.8,nb(r,.02,2500,11000,220))),r.uniform(0,.5))) for _ in range(9)])
@snd
def _creak(r): # dry hinge: stick-slip bursts of filtered noise
    d=.95; t=tt(d); rate=42+30*np.sin(t*5.)+14*np.sin(t*11); g=np.diff(np.floor(np.cumsum(rate)/SR),prepend=0)>0; k=np.exp(-tt(.012)*380); b=np.convolve(g*r.uniform(.5,1.,len(t)),k)[:len(t)]; return mix((1.,f_(b*r.randn(len(t)),700,3300)*3*hump(d,.35,1.1)),(.5,f_(b,350,1500)*2*hump(d,.35,1.1)))
@snd
def _clunk(r): return mix((1.,th(r,140,68,26,.2)),(.9,kn(r,(310,760,1480),(20,13,8),.1)),(.5,nb(r,.03,900,4500,140)))
@snd
def _relay(r): return mix((1.,kn(r,(560,1290,2400),(9,7,5),.08)),(.9,at(kn(r,(430,1010),(10,7),.08),.032)),(.9,th(r,160,90,45,.09)))
@snd
def _servo(r): return mix((.8,f_(r.randn(int(.42*SR))*(np.sin(2*np.pi*np.cumsum(np.linspace(62,96,int(.42*SR)))/SR)>0),350,2600)*hump(.42,.3,.7)),(1.1,at(_clunk(r),.40)))
def clink(r,n,lo,hi,ms): t=tt(ms*.009); return sum(r.uniform(.35,1.)*np.sin(2*np.pi*f*t+r.rand()*6)*np.exp(-t/(ms*.001*r.uniform(.5,1.))) for f in np.exp(r.uniform(np.log(lo),np.log(hi),n)))/n**.5   # many unrelated metal partials: a clink, never a note
@snd
def _coin(r): return mix((1.,clink(r,11,2700,11500,17)),(.75,nb(r,.010,3000,12000,360)),(.6,at(clink(r,9,3000,11000,11),.05+r.uniform(0,.02))),(.35,at(nb(r,.02,1500,7000,200),.10)))
@snd
def _coinflick(r): return mix((1.,nb(r,.012,2500,9000,320)),(.5,sw(r,.3,(1800,4200,2600))*hump(.3,.3)*(np.sin(tt(.3)*150)>0)))
@snd
def _coinslot(r): return mix((1.,_coin(r)),(.9,at(kn(r,(620,1240,2300),(12,9,6),.1),.09)),(.7,at(clk(r,.22,16,1800,8000,10),.13)))
@snd
def _drawer(r): return mix((1.,_latch(r)),(1.,at(sw(r,.20,(260,620,380),.8)*hump(.2,.6)*1.6,.03)),(1.2,at(_clunk(r),.21)),(.55,at(clk(r,.30,34,2600,9500,9),.22)))
@snd
def _bowl(r): return mix((1.,clink(r,9,1300,6800,16)),(.9,th(r,230,130,50,.08)),(.4,nb(r,.012,2500,9000,320)))
@snd
def _can(r): return mix((1.,kn(r,(640,1510,2440,3700),(24,18,12,8),.08)),(1.1,th(r,170,88,30,.14)),(.9,at(mix((1.2,nb(r,.012,2500,9000,300)),(1.,f_(r.randn(int(.55*SR)),3800,None)*np.minimum(tt(.55)/.004,1)*np.exp(-tt(.55)*8))),.26)))   # lands, then opens: psssht
@snd
def _shutter(r):
    d=1.1; t=tt(d); rate=13+16*(t/d); g=np.diff(np.floor(np.cumsum(rate)/SR),prepend=0)>0; idx=np.nonzero(g)[0]; o=np.zeros(len(t)+SR//4)
    for i in idx: x=mix((1.,kn(r,(520,1180,2100),(14,10,6),.15)),(.6,nb(r,.03,700,5000,110))); o[i:i+len(x)]+=x*r.uniform(.6,1.)
    return mix((1.,o),(.35,f_(r.randn(len(t)),200,1500)*hump(d,.5)),(1.2,at(_clunk(r),1.06)))
@snd
def _mixer(r): # ice-cream churn: rumble that turns, no whine
    d=8.8; t=tt(d); a=.5+.5*np.sin(2*np.pi*3.4*t); x=f_(r.randn(len(t)),70,520)*(.55+.45*a)+.5*f_(r.randn(len(t)),700,2600)*a**4+.35*f_(r.randn(len(t))*(np.sin(2*np.pi*31*t)>.2),120,900); return x*np.minimum(1,np.minimum(t/.5,(d-t)/.8))
@snd
def _printer(r,d=.7):
    t=tt(d); g=(np.sin(2*np.pi*27*t)>-.1)*(np.sin(2*np.pi*4.3*t)>-.85); return mix((1.,f_(r.randn(len(t))*g,1300,6800)*np.minimum(1,np.minimum(t/.02,(d-t)/.05))),(.5,f_(r.randn(len(t))*g,250,900)),(.9,at(nb(r,.05,2000,8000,70),d-.02)))
S['print']=S.pop('printer'); S['printlong']=lambda r:S['print'](r,1.55)
@snd
def _powerdown(r): d=1.7; t=tt(d); rate=95*np.exp(-t*1.9)+7; g=(np.sin(2*np.pi*np.cumsum(rate)/SR)>.3); return mix((1.2,_latch(r)),(1.,f_(r.randn(len(t))*g,45,700)*np.exp(-t*1.7)*1.6),(1.1,th(r,95,30,5,.8)))
@snd
def _flap(r): return mix((1.,nb(r,.014,1500,6500,260)),(.7,kn(r,(620,1340),(6,4),.14)),(.3,th(r,210,130,90,.04)))   # split-flap board
@snd
def _flaprun(r): return mix(*[(r.uniform(.6,1.),at(_flap(r),i*.034+r.uniform(-.004,.004))) for i in range(13)],(1.2,at(_flap(r),.47)))
@snd
def _autodoor(r): return mix((1.,sw(r,.95,(300,620,420),.9)*hump(.95,.4)*(1+.4*(np.sin(tt(.95)*150)>0))),(.8,at(_clunk(r),.90)),(.4,_latch(r)))
@snd
def _sign(r): return mix((.6,clk(r,.35,40,1500,6000,8)),(1.,at(_clunk(r),.02)),(.5,at(_creak(r)[:int(.4*SR)],.10)))
@snd
def _truck(r): d=3.6; t=tt(d); rate=27+9*np.sin(t*1.3+.3); g=.35+.65*(np.sin(2*np.pi*np.cumsum(rate)/SR)>0); x=f_(r.randn(len(t))*g,45,430)*1.5+.35*f_(r.randn(len(t)),500,2200); return mix((1.,x*np.minimum(1,np.minimum(t/.7,(d-t)/.5))),(.8,at(f_(r.randn(int(.45*SR)),1800,7500)*np.exp(-tt(.45)*8),3.25)),(.9,at(_clunk(r),3.9)))
@snd
def _scanner(r): return mix((1.,f_(r.randn(int(.07*SR)),1700,3400,1)*np.minimum(1,np.minimum(tt(.07)/.003,(.07-tt(.07))/.012))),(.9,kn(r,(980,1870),(5,3),.1)),(.5,at(nb(r,.012,2000,8000,300),.075)))   # red light sweeps the bar code: tsst-tk
# --- air, water, impacts
@snd
def _whoosh(r): return sw(r,.62,(260,1500,420))*hump(.62,.45)
@snd
def _whooshup(r): return sw(r,.85,(240,900,4200))*hump(.85,.75)
@snd
def _swish(r): return sw(r,.30,(900,3300,1300))*hump(.30,.42)
@snd
def _post(r): return mix((1.,sw(r,.72,(150,950,210))*hump(.72,.44)),(.7,f_(r.randn(int(.72*SR)),35,120)*hump(.72,.45)*1.6),(.35,at(clk(r,.35,46,900,5200,5),.16)),(.7,at(_clunk(r),.40)))
@snd
def _pulse(r): return mix((1.,sw(r,.42,(300,820,360),.7)*hump(.42,.16)),(.9,th(r,120,62,14,.26)))
@snd
def _scan(r): d=.85; t=tt(d); return mix((1.,sw(r,d,(700,2600,5200))*hump(d,.6)),(.8,clk(r,d,170,2600,10000,0)*(.4+.6*(np.sin(t*70)>0))),(.7,at(th(r,130,60,12,.3),.02)))
@snd
def _impact(r): return mix((1.2,_door(r)),(.9,at(_clunk(r),.02)),(.9,nb(r,.5,45,260,9)),(.7,at(_latch(r),.075)),(.55,at(clk(r,.5,60,700,4200,7),.10)),(.35,sw(r,1.3,(1500,300))*np.exp(-tt(1.3)*3.4)))
@snd
def _thump(r): return mix((1.3,th(r,105,40,6,.8)),(.6,nb(r,.16,None,320,22)))
@snd
def _thud(r): return mix((1.2,th(r,140,56,15,.32)),(.7,nb(r,.08,150,1400,50)))
@snd
def _riser(r): d=1.35; t=tt(d); return sw(r,d,(180,700,5200),.7)*(t/d)**2.4*np.minimum(1,(d-t)/.02)
@snd
def _drip(r): t=tt(.075); f=520+900*(t/.075)**2; return mix((1.,np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*46)*np.minimum(t/.003,1)),(.5,at(clk(r,.06,9,1800,7000,30),.02)))
@snd
def _melt(r): return f_(r.randn(int(1.5*SR)),110,620)*hump(1.5,.5)*(.4+.6*np.clip(f_(r.randn(int(1.5*SR)),None,9)*40,0,1.6))
@snd
def _squelch(r): d=.52; t=tt(d); return mix((1.,sw(r,d,(260,900,340,760,240),.45)*hump(d,.3)*(1+.8*np.sin(t*46+3*np.sin(t*17)))),(.6,clk(r,d,60,500,2600,3)))
@snd
def _slurp(r): return mix((1.,sw(r,.30,(600,2300,3300),.5)*np.linspace(0,1,int(.3*SR))*(1+.7*np.sin(tt(.3)*190))),(.6,at(kn(r,(420,900),(9,6),.1),.30)))
@snd
def _deflate(r): d=.95; t=tt(d); return sw(r,d,(2500,1300,420),.55)*hump(d,.12,1.2)*(1+.75*np.sin(2*np.pi*np.cumsum(30-16*t/d)/SR))
@snd
def _slosh(r): return mix(*[(g,at(sw(r,.28,(300,820,380),.5)*hump(.28,.3)*(1+.6*np.sin(tt(.28)*60)),x)) for g,x in ((1.,0),(.7,.24),(.4,.46))])
@snd
def _spin(r): d=1.05; t=tt(d); return sw(r,d,(420,1500,2700))*(t/d)**1.4*(1+.75*np.sin(2*np.pi*np.cumsum(6+24*(t/d)**2)/SR))
@snd
def _rewind(r): return mix(*[(.8,at(sw(r,.10,(900+300*i,3200+260*i))*hump(.10,.5),.075*i)) for i in range(9)],(.6,clk(r,.7,120,1500,6500,1)))
@snd
def _popup(r): return mix((.8,sw(r,1.1,(300,1100,2600))*hump(1.1,.7)),*[(r.uniform(.4,.9),at(_token(r),.15+.85*(i/15)**.8+r.uniform(-.02,.02))) for i in range(16)],(1.,at(_stamp(r),1.10)))
@snd
def _marker(r): d=1.; t=tt(d); return f_(r.randn(len(t)),1100,4200)*(.55+.45*np.abs(np.sin(t*21+2*np.sin(t*5))))*np.minimum(1,np.minimum(t/.05,(d-t)/.06))
@snd
def _dot(r): return mix((1.,kn(r,(520,1080),(8,5),.12)),(.6,nb(r,.02,1500,5000,190)),(.25,at(nb(r,.03,2500,7000,110),.03)))
@snd
def _pin(r): return mix((1.,nb(r,.007,1500,8000,480)),(.8,kn(r,(740,1500),(5,3),.18)))
@snd
def _tickk(r): return mix((1.,kn(r,(1980,3150),(5,3),.02)),(.6,nb(r,.006,2500,9000,520)),(.35,th(r,260,170,90,.03)))
@snd
def _tock(r): return mix((1.,kn(r,(1430,2350),(6,4),.02)),(.5,nb(r,.006,1800,7000,520)),(.45,th(r,230,140,80,.04)))
@snd
def _clockfast(r): return mix(*[(1. if i%2 else .8,at((_tickk if i%2 else _tock)(r),i*.098)) for i in range(17)])
@snd
def _cart(r): # trolley rolling past
    d=3.6; t=tt(d); e=hump(d,.5,1.6); return mix((.8,f_(r.randn(len(t)),90,480)*e),(1.,clk(r,d,520,1500,7500,0)*e),(.7,f_(r.randn(len(t))*(np.sin(2*np.pi*9.5*t)>.5),300,1600)*e))
@snd
def _squeal(r): return _creak(r)[:int(.5*SR)]
def bird(r):
    k=r.randint(3); n=r.randint(3,8); o=[]; b=r.uniform(2900,4700)
    for i in range(n):
        d=r.uniform(.035,.10); t=np.linspace(0,1,int(d*SR)); f=b*(1+(.35*(1-t) if k==0 else (.28*np.sin(t*np.pi) if k==1 else .16*np.sin(t*np.pi*r.uniform(3,6))))); o.append(np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(t*np.pi)**1.3*r.uniform(.5,1.)); o.append(np.zeros(int(r.uniform(.02,.11)*SR)))
    return np.concatenate(o)
def syl(r,f0,g): # one spoken-like syllable: gliding pitch, moving mouth, no words
    d=r.uniform(.10,.26); t=tt(d); f=f0*(1+r.uniform(-.18,.22)*(t/d)+.03*np.sin(t*31+r.rand()*6)); ph=np.cumsum(f)/SR; src=np.diff(np.floor(ph),prepend=0)*8+.12*r.randn(len(t)); F1,F2,F3=r.uniform(280,760),r.uniform(850,2100),r.uniform(2300,2900); o=sum(k*f_(src,c*.87,c*1.14,1) for c,k in ((F1,1.),(F2,.5),(F3,.2))); return o*np.sin(np.pi*np.linspace(0,1,len(t))**.7)**1.2*g
def walla(r,d,n): # n people talking far away
    o=np.zeros((int((d+1)*SR),2))
    for k in range(n):
        t=r.uniform(0,1.5); f0=r.uniform(95,145) if r.rand()<.6 else r.uniform(170,235); p=r.uniform(.15,.85); g=r.uniform(.4,1.)
        while t<d:
            for _ in range(r.randint(3,12)):
                x=syl(r,f0*r.uniform(.88,1.14),g*r.uniform(.5,1.)); i=int(t*SR); x=x[:len(o)-i]; o[i:i+len(x),0]+=x*(1-p); o[i:i+len(x),1]+=x*p; t+=r.uniform(.12,.27)
                if t>d: break
            t+=r.uniform(.4,3.2)
    return np.stack([f_(o[:,i],170,1900,1) for i in (0,1)],1)[:int(d*SR)]
def cicada(r,d): t=tt(d); return f_(r.randn(len(t)),4300,7600)*(.45+.55*np.abs(np.sin(2*np.pi*19*t)))*(.35+.65*np.clip(np.sin(2*np.pi*t/7.3)+.35,0,1))
def slow(r,d,f): x=r.randn(int(d*100)+400); k=np.hanning(max(3,int(100/f))); y=np.convolve(x,k/np.sqrt((k**2).sum()),'same'); return np.interp(np.arange(int(d*SR))/480.,np.arange(len(y)),y)
def ir(d,k,lo=250,hi=6500,seed=3): r=np.random.RandomState(seed); t=tt(d); return np.stack([f_(r.randn(len(t))*np.exp(-t*k),lo,hi) for _ in (0,1)],1)*.05
if __name__=='__main__':
    r=np.random.RandomState(1)
    for n in S:
        x=S[n](r); assert np.isfinite(x).all() and np.abs(x).max()>1e-4,n
    print(len(S),'sounds ok')
