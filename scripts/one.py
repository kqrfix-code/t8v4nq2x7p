import sys; from film import *
import episode; W_,H_=(1920,1080) if '-f' in sys.argv else (960,540); boot(W_,H_,2); T_=[x for x in sys.argv[2:] if x!='-f']; ims=[]
for x in T_:
    n,k=x.split(':'); s=next(q for q in SHOTS if q['f'].__name__==n); ims.append(frame(lerp(s['t0'],s['t1'],float(k))).copy())
if '-f' in sys.argv: [cv2.imwrite(f'prev/{sys.argv[1]}_{i}.jpg',im[...,::-1],[1,92]) for i,im in enumerate(ims)]
else:
    while len(ims)%3: ims.append(ims[0]*0)
    cv2.imwrite(f'prev/{sys.argv[1]}.jpg',np.vstack([np.hstack(ims[i:i+3]) for i in range(0,len(ims),3)])[...,::-1],[1,88])
