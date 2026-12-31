"""joins the shots and the sound, writes captions, checks the result: python3 finish.py "film title" """
import subprocess as sp, sys, os, json
import render as R, timing as TM
t=sys.argv[1] if len(sys.argv)>1 else 'film'; miss=[i for i,_,_ in R.SEG if not os.path.exists(f'out/seg/s{i:02d}.mp4')]; assert not miss,('render these shots first',miss)
open('out/list.txt','w').write(''.join(f"file 'seg/s{i:02d}.mp4'\n" for i,_,_ in R.SEG)); run=lambda *a:sp.run(a,check=True)
run('ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','out/list.txt','-c','copy','out/video.mp4'); run('ffmpeg','-v','error','-y','-i','out/video.mp4','-i','audio/master.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart','-metadata','title='+t,f'out/{t}.mp4')
TM.write(f'out/{t}.srt'); q=json.loads(sp.run(['ffprobe','-v','error','-show_entries','stream=codec_type,nb_frames,duration','-of','json',f'out/{t}.mp4'],capture_output=True,text=True).stdout)['streams']; print(q,'expected frames',R.SEG[-1][2]); assert int(q[0]['nb_frames'])==R.SEG[-1][2]
run('ffmpeg','-v','error','-i',f'out/{t}.mp4','-f','null','-'); print(*[l.strip() for l in sp.run(['ffmpeg','-hide_banner','-nostats','-i',f'out/{t}.mp4','-vn','-af','ebur128=framelog=quiet:peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('\n') if l.strip()[:2]=='I:' or 'Peak:' in l],'decodes cleanly')
