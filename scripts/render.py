import numpy as np
import sys,os,subprocess,time; from film import *
"""python render.py list            -> shot table
   python render.py i j k ...       -> render these shots (one mp4 each), single thread"""
FPS=30; N0=0
def fr(t): return int(round((t+PRE)*FPS))
SEG=[(i,fr(s['t0']),fr(s['t1']) if i+1==len(SHOTS) else fr(SHOTS[i+1]['t0'])) for i,s in enumerate(SHOTS)]
def enc(path): return subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','17','-g','60','-bf','2','-threads','1','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','30000',path],stdin=subprocess.PIPE)
if __name__=='__main__':
    if sys.argv[1]=='list':
        for i,a,b in SEG: print(i,SHOTS[i]['f'].__name__,a,b,b-a)
        print('total',SEG[-1][2],'frames',SEG[-1][2]/30,'s'); sys.exit()
    import rules; rules.main(True); boot(1920,1080,int(os.environ.get('TH','1'))); os.makedirs('out/seg',exist_ok=True); L=os.environ.get('LIM')
    todo=list(map(int,sys.argv[1:])); os.makedirs('out/lock',exist_ok=True); tag_=os.environ.get('RUN','')
    for i in todo:
        if tag_:
            try: os.close(os.open(f'out/lock/{tag_}_{i}',os.O_CREAT|os.O_EXCL))
            except FileExistsError: continue
        _,a,b=SEG[i]; b=min(b,a+int(L)) if L else b; tmp=f'out/seg/_{i:02d}.mp4'; p=enc(tmp); t0=time.time()
        for n in range(a,b): p.stdin.write(frame(n/FPS-PRE,n).tobytes())
        p.stdin.close()
        if p.wait()==0: os.replace(tmp,f'out/seg/s{i:02d}.mp4')
        print(f'shot {i} {SHOTS[i]["f"].__name__} {b-a} frames {(time.time()-t0)/(b-a):.3f} s/frame {os.path.getsize(f"out/seg/s{i:02d}.mp4")/1e6/(b-a)*30*8:.1f} Mbps',flush=True)
