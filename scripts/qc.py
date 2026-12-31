from timing import PRE
import subprocess,numpy as np,glob,sys,json,re
"""flag one-frame pops inside each finished shot"""
seg={}
for l in subprocess.run(['python3','render.py','list'],capture_output=True,text=True).stdout.split('\n'):
    p=l.split()
    if len(p)==5 and p[0].isdigit(): seg[int(p[0])]=(p[1],int(p[2]),int(p[3]))
for f in sorted(glob.glob('out/seg/s*.mp4')):
    i=int(re.search(r's(\d+)',f.split('/')[-1]).group(1)); nm,a,b=seg[i]
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vf','scale=160:90:flags=area','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout,np.uint8).reshape(-1,90,160).astype(np.float32); d=np.abs(np.diff(x,axis=0)).mean((1,2)); n=len(x); bad=[]
    for k in range(1,len(d)-1):
        nb=max(d[k-1],d[k+1]); 
        if d[k]>2.2 and d[k]>3.2*nb+.4: bad.append((round((a+k+1)/30-PRE,2),round(float(d[k]),1)))
    if n!=b-a or bad: print(f'{i:2d} {nm} frames {n}/{b-a} pops {bad[:8]}')
print('checked',len(glob.glob('out/seg/s*.mp4')))
