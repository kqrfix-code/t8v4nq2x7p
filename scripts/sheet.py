import sys,time; from film import *; import cv2
"""contact sheet: python sheet.py out cols w t1 t2 ..."""
out,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); ts=[float(x) for x in sys.argv[4:]]; boot(w,w*9//16,2); ims=[]; t0=time.time()
for t in ts:
    im=frame(t); cv2.putText(im,f'{t:.1f}',(6,16),0,.45,(0,0,0),3); cv2.putText(im,f'{t:.1f}',(6,16),0,.45,(255,255,120),1); ims.append(im)
while len(ims)%cols: ims.append(np.zeros_like(ims[0]))
os.makedirs('prev',exist_ok=True); cv2.imwrite(f'prev/{out}.jpg',np.vstack([np.hstack(ims[i:i+cols]) for i in range(0,len(ims),cols)])[...,::-1],[1,87]); print(len(ts),'frames',round((time.time()-t0)/len(ts),2),'s each')
