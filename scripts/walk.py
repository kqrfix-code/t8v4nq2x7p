"""look at the finished film before anyone else does: one picture every 1.5 s, 110 per sheet -> prev/walk0.jpg ...   python3 walk.py [file] [seconds]"""
import sys,cv2,numpy as np
f=sys.argv[1] if len(sys.argv)>1 else 'out/video.mp4'; st=max(1,round(float(sys.argv[2] if len(sys.argv)>2 else 1.5)*30)); c=cv2.VideoCapture(f); R=[]; n=0
while c.grab():
    if n%st==st//2: im=cv2.resize(c.retrieve()[1],(232,130),interpolation=3); cv2.putText(im,f'{n/30-1.6:.1f}',(3,11),0,.36,(0,255,255),1); R.append(im)
    n+=1
for j in range(0,len(R),110):
    r=R[j:j+110]; r+=[r[0]*0]*(-len(r)%11); cv2.imwrite(f'prev/walk{j//110}.jpg',np.vstack([np.hstack(r[i:i+11]) for i in range(0,len(r),11)]),[1,90]); print(f'prev/walk{j//110}.jpg')
