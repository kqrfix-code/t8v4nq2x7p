"""a sample of the new board: the sea rises with every person who crossed, and the ship rides on it.
Needs in episode.py:   import press
  EV=[(22,157),(24,356),(26,2351),(29,4879),(31,5409),(34,6073),(35,7839),(42,8455)]
  and inside build(), after build_data():  G['ev']=Chart('evac',{'a':EV},'title','unit','SPA 2023',hi=9000,xt={22:'22',42:'12'},w=2.9,h=1.45)
The numbers are only an example of the drawing; that story was rejected."""
from film import *; import film, episode, sys, subprocess
from episode import *; from hlp import *
from data import *; import press
EV=episode.EV
def lev(x): return float(np.interp(x,[a for a,_ in EV],[b for _,b in EV]))
T0,T1=1.0,8.2
def xat(t): q=clamp((t-T0)/(T1-T0)); q=q*q*(3-2*q)*.35+q*.65; return lerp(22,42,q)
def line2(v,a,b,col,w,al):
    def g(im):
        q=core.H/1080; o=im.copy(); cv2.line(o,tuple(int(z*q) for z in a),tuple(int(z*q) for z in b),(250,244,232),max(1,int(w*q)),cv2.LINE_AA); return cv2.addWeighted(o,al,im,1-al,0)
    al>.01 and v.ov.append((g,0,0,{}))
def f(t):
    s=G['ev']; T0,T1=1.0,8.2; k=eio(t,-.5,10.); q=clamp((t-T0)/(T1-T0)); q=q*q*(3-2*q)*.35+q*.65; x=lerp(22,42,q)
    z=lerp(5.7,3.15,eio(t,0,4.2)); v=s.view(dist=z,turn=lerp(-8,5,k),up=lerp(.42,.05,eio(t,0,4.2)),fov=36,dof=2.,exposure=1.35)
    N=300; W=(s.R-s.L)/N; b=s.pt(22,0)[1]
    for i in range(N):
        xi=22+20*(i+.5)/N
        if xi>x: break
        w_=.010*math.sin(i*.13-t*2.6)*min(1,lev(xi)/900); h=max(.004,s.y(lev(xi))-s.y(0)+w_); X=s.pt(xi,0)[0]; v.add(D['column'],T(X,b,.006)@S(W*1.05,h,1.),M('hero_f','paper'))
    y=lev(x); xs=min(x,40.7); ys=lev(xs); p=s.pt(xs,ys); sl=math.atan2(s.y(lev(min(42,x+.4)))-s.y(lev(max(22,x-.4))),(s.u(min(42,x+.4))-s.u(max(22,x-.4)))+1e-6)*.45
    put3(v,'ship',T(p[0],p[1]-.012+.008*math.sin(t*2.1),.10)@RZ(sl+.02*math.sin(t*1.7))@S(.19))
    n=int(round(y)) if t>T0 else 0; c=on(v,s.pt(22.6,7500,.03)); a=eout(t,.5,1.,3)
    if c: w=put(v,f'{n:,}'.replace(',',' '),c[0],c[1],150,PAPER,'l','n',a); put(v,'إنسانا',c[0]+w+26,c[1]+26,54,PAPER,'l','s',a)
    if x>33.2:
        a=eout(t,(tm:=next(q_/30 for q_ in range(400) if xat(q_/30)>33.2)),tm+.45,4); c1=on(v,s.pt(26,2351,.03)); c2=on(v,s.pt(31.6,2300,.03)); dot(v,*c1,11,PAPER,a); line2(v,c1,(c2[0]-255,c2[1]-22),PAPER,3,a); put(v,'سفينة واحدة',c2[0]+130,c2[1]-26,60,'#0B2E3F','r','k',a,halo=0); put(v,'1687 إنسانا من 58 جنسية',c2[0]+130,c2[1]+42,42,'#0B2E3F','r','s',a,halo=0)
    if t>8.3: put(v,'من 110 جنسيات',c[0]+6,c[1]+128,60,'#9FE0F5','l','s',eout(t,8.3,8.8,4))
    return v
if __name__=='__main__':
    w,h=(1920,1080); boot(w,h,2)
    if sys.argv[1]=='still':
        ims=[film.draw(dict(f=f),float(q),1) for q in sys.argv[2:]]; cv2.imwrite('prev/b.jpg',np.vstack([cv2.resize(i,(1280,720),interpolation=cv2.INTER_AREA) for i in ims])[...,::-1],[1,90])
    else:
        p=subprocess.Popen('ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 30 -i - -vf format=yuv420p -c:v libx264 -crf 17 -preset fast -movflags +faststart out/board.mp4'.split(),stdin=subprocess.PIPE)
        for n in range(330): p.stdin.write(film.draw(dict(f=f),n/30,n).tobytes())
        p.stdin.close(); p.wait()
