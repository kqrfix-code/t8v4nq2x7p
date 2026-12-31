"""contact sheet from finished shots: python3 strip.py out.jpg 0 25   (two moments of each)"""
import sys,cv2,numpy as np
o,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); T=[]
for i in range(a,b):
    c=cv2.VideoCapture(f'out/seg/s{i:02d}.mp4'); n=int(c.get(7))
    for k in(.45,.88):
        c.set(1,int(n*k)); ok,f=c.read(); f=cv2.resize(f,(480,270),interpolation=cv2.INTER_AREA) if ok else np.zeros((270,480,3),np.uint8); cv2.putText(f,str(i),(6,262),0,.5,(255,255,255),1); T.append(f)
while len(T)%6: T.append(T[0]*0)
cv2.imwrite(o,np.vstack([np.hstack(T[i:i+6]) for i in range(0,len(T),6)]),[1,85])
