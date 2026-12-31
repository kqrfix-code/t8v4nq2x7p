"""two moments of each shot: python3 sh.py out from to [w] [cols]   (shot numbers of render.py list)"""
import sys,time; from film import *
a,b=int(sys.argv[2]),int(sys.argv[3]); w=int(sys.argv[4]) if len(sys.argv)>4 else 480; cols=int(sys.argv[5]) if len(sys.argv)>5 else 6
boot(w,w*9//16,2); ims=[]; t0=time.time()
for i in range(a,b+1):
    s=SHOTS[i]; e=s['t1']
    for k in(.52,.86):
        t=s['t0']+(e-s['t0'])*k
        try: im=frame(t)
        except (Exception,SystemExit) as x: print(i,s['f'].__name__,type(x).__name__,x); import traceback; 'fp' in str(x) and traceback.print_exc(); im=np.zeros((w*9//16,w,3),np.uint8)
        im=im.copy(); cv2.putText(im,f"{i} {s['f'].__name__} {t:.1f}",(6,14),0,.4,(0,0,0),3); cv2.putText(im,f"{i} {s['f'].__name__} {t:.1f}",(6,14),0,.4,(255,255,120),1); ims.append(im)
while len(ims)%cols: ims.append(np.zeros_like(ims[0]))
cv2.imwrite(f'prev/{sys.argv[1]}.jpg',np.vstack([np.hstack(ims[i:i+cols]) for i in range(0,len(ims),cols)])[...,::-1],[1,88]); print(round((time.time()-t0)/len(ims),2),'s each')
