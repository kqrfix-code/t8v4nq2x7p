import numpy as np,cv2,sys
a,b=np.load('prev/chk0.npy'),np.load('prev/chk1.npy'); n=2; o=[]
for i in range(max(len(a),len(b))//n):
    for q in(a,b): o+=list(q[i*n:i*n+n])
c=6
for p in range(0,len(o),48):
    q=o[p:p+48]
    while len(q)%c: q.append(q[0]*0)
    cv2.imwrite(f'prev/s{p//48}.jpg',np.vstack([np.hstack(q[i:i+c]) for i in range(0,len(q),c)])[...,::-1],[1,86])
print(len(o))
