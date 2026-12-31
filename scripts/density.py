"""Is the picture as rich as the first film? python3 density.py film.mp4 | picture.png ...   or   python3 density.py t1 t2 ... (draws those times)
empty = share of the picture (24x14 tiles) with nothing in it, detail = share of pixels on an edge. Labels count too, so judge frames without big cards."""
import sys,glob,cv2,numpy as np
def score(im):
    g=cv2.GaussianBlur(cv2.cvtColor(cv2.resize(im,(960,540),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY),(3,3),0); e=cv2.Canny(g,30,80)>0
    t=e[:532,:].reshape(14,38,24,40).mean((1,3)); return float((t<.004).mean()),float(e.mean())
def frames(a):
    if a.endswith(('.mp4','.mov')):
        c=cv2.VideoCapture(a); n=int(c.get(7)); 
        for k in np.linspace(.03,.97,60): c.set(1,int(n*k)); ok,f=c.read(); yield f'{n*k/30:.1f}s',f
    else: yield a,cv2.imread(a)
if __name__=='__main__':
    args=sys.argv[1:]; R=[]
    if args[0].replace('.','',1).lstrip('-').isdigit():
        import film; film.boot(960,540,2); src=((t,np.ascontiguousarray(film.frame(float(t))[...,::-1])) for t in args)
    else: src=(x for a in args for x in frames(a))
    for n,f in src:
        if f is None: continue
        R.append((n,*score(f)))
    q=np.array([r[1:] for r in R]); print('median empty %.2f detail %.3f | quartiles empty %s detail %s'%(*np.median(q,0),np.round(np.percentile(q[:,0],[25,75]),2),np.round(np.percentile(q[:,1],[25,75]),3)))
    if len(R)<=16: [print(n,'empty %.2f detail %.3f'%(a,b)) for n,a,b in R]
