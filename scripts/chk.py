import sys,traceback,os; from film import *
import episode
P,NP=int(os.environ.get('P',0)),int(os.environ.get('NP',1))
boot(480,270,2); ims=[]; bad=0
for i,s in enumerate(SHOTS):
    if i%NP!=P: continue
    for k in((.45,.9) if len(sys.argv)<2 else (.12,.4,.65,.93)):
        t=lerp(s['t0'],s['t1'],k)
        try: im=frame(t).copy()
        except Exception as e:
            bad+=1; tb_=traceback.extract_tb(e.__traceback__); w=[f'{f.filename.split("/")[-1]}:{f.lineno}' for f in tb_ if 'air' in f.filename][-3:]; print(flush=True,*(i,s['f'].__name__,round(k,2),type(e).__name__,str(e)[:140],w)); im=np.zeros((270,480,3),np.uint8)
        cv2.putText(im,f"{i} {s['f'].__name__} {t:.1f}",(6,14),0,.4,(255,255,120),1); ims.append(im)
print('shots',len(SHOTS),'bad',bad); np.save(f'prev/chk{P}.npy',np.array(ims))
for p in range(0,len(ims),40):
    q=ims[p:p+40]
    while len(q)%5: q.append(q[0]*0)
    cv2.imwrite(f'prev/c{p//40}.jpg',np.vstack([np.hstack(q[i:i+5]) for i in range(0,len(q),5)])[...,::-1],[1,86])
