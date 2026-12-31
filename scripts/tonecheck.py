"""longest steady pitch (ms) inside a sound: music and bells hold one, knocks, cloth, air and engines do not"""
import numpy as np
from scipy.signal import stft
from scipy.ndimage import median_filter
def longest(x,SR=48000,prom=14.,rng=45.,detail=False):
    x=np.r_[np.zeros(4096),x,np.zeros(4096)]; f,t,Z=stft(x,SR,nperseg=4096,noverlap=4096-512,boundary=None,padded=False); P=20*np.log10(np.abs(Z)+1e-9); lo,hi=np.searchsorted(f,(70,9000)); P=P[lo:hi]; f=f[lo:hi]; top=P.max(); best=(0,0,0); live=[]
    base=median_filter(P,size=(41,1),mode='nearest'); pk=(P>base+prom)&(P>top-rng); pk[1:-1]&=(P[1:-1]>=P[:-2])&(P[1:-1]>=P[2:]); df=f[1]-f[0]
    for j in range(P.shape[1]):
        new=[]; 
        for i in np.nonzero(pk[:,j])[0]:
            fr=f[i]
            if 0<i<len(f)-1: a,b,c=P[i-1,j],P[i,j],P[i+1,j]; fr=f[i]+df*.5*(a-c)/(a-2*b+c-1e-9)
            m=[l for l in live if abs(l[1]-fr)<max(.012*fr,df*.6) and abs(l[2]-fr)<max(.02*fr,df)]
            l=max(m,key=lambda q:q[0]) if m else (0,fr,fr,j); n=(l[0]+1,fr,l[2],l[3]); new.append(n)
            if n[0]>best[0]: best=(n[0],n[2],n[3])
        live=new
    ms=max(0,best[0]*512/SR*1000-85); return (round(ms),round(best[1]),round(best[2]*512/SR-4096/SR,2)) if detail else round(ms)
