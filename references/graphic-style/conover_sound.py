import numpy as np, wave
import episode as e; from kit import PRE
from scipy.signal import butter,sosfilt
R=48000; D=e.END_+PRE; n=int(D*R); o=np.zeros((n,2)); r=np.random.RandomState(1)
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=R,output='sos'),x)
def add(t,s,g,p=0.):
    i=int((t+PRE)*R); s=s[:max(0,n-i)]
    if i<0: return
    o[i:i+len(s),0]+=s*g*(1-max(0,p)); o[i:i+len(s),1]+=s*g*(1+min(0,p))
T_=lambda d:np.arange(int(d*R))/R
def noise(d,a,b): return bp(r.randn(int(d*R)),a,b)
def thump(f=90,d=.25): t=T_(d); return np.sin(2*np.pi*f*t*(1-.8*t))*np.exp(-t*18)+.3*noise(d,200,1500)*np.exp(-t*50)
def whistle(d): t=T_(d); v=1+.004*np.sin(2*np.pi*5*t); w=np.minimum(1,t/.08)*np.minimum(1,(d-t)/.25); return w*sum(np.sin(2*np.pi*np.cumsum(f*v)/R) for f in(494,587,740))/3+.12*w*noise(d,1500,6000)
bed=noise(D,150,900)*.05; o+=bed[:,None]
add(.30,thump(140,.3),.6); add(.32,noise(.05,1800,6000),.35)                      # the light is switched on
def chuff(t0,t1,fa,g,p):
    t=t0
    while t<t1: d=.16; q=T_(d); add(t,noise(d,180,1400)*np.exp(-q*22)*np.minimum(1,q/.01),g,p); t+=fa((t-t0)/(t1-t0))
chuff(e.A1-.3,e.A1+2.5,lambda u:.15+.38*u**1.6,1.7,-.2); add(e.A1+.35,whistle(.9),.30,-.3); q=T_(1.2); add(e.A1+2.7,noise(1.2,2000,9000)*np.exp(-q*3.2),.45)
add(e.A1+3.35,thump(75,.4),.95)
q=T_(2.7); add(e.A2+.45,noise(2.7,1500,7000)*np.minimum(1,q/.2)*np.minimum(1,(2.7-q)/.4),.22,-.2)
q=T_(2.0); add(e.A2+3.2,noise(2.0,250,900)*np.sin(np.pi*q/2.0)**2,.55)                          # wind of the winter
[add(a+.55,thump(85+4*i,.2),.65,.2) for i,a in enumerate(e.SA)]
add(e.GO-.35,whistle(1.1),.30,.1); chuff(e.GO,e.END_,lambda u:.50-.32*u**.6,1.7,-.3)
o*=.5/np.percentile(np.abs(o),99.8); o=np.tanh(o*1.2)*.8; o[-int(.4*R):]*=np.linspace(1,0,int(.4*R))[:,None]
w=wave.open('out/s.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((o*32767).astype(np.int16).tobytes())
