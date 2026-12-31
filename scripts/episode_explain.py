"""EXAMPLE of the explaining pictures, on a real table. To see it: copy over episode.py in a working copy, then
python3 sheet.py explain 3 640 4.5 6.9 12.5 15.6 18"""
from explain import *
W=TM.W; PLACE={}
def build():
    build_library(); build_explain(); m=MATS
    mat('ptfe','#F2EEE4',rough=3,f0=.05); rich('valve',join([section(g_valve(),2,0.,-1),cut_faces()]),ao=False); model('seal2',lathe([[(.018,-.026),(.068,-.026)],[(.068,-.026),(.0715,-.020),(.0715,.020),(.068,.026)],[(.068,.026),(.018,.026)],[(.018,.026),(.018,-.026)]],44).tf(RZ(math.pi/2)),M('ptfe'),ao=False); model('seal3',lathe([[(.018,0),(.068,0)],[(.068,0),(.0715,.006),(.0715,.040),(.068,.046)],[(.068,.046),(.018,.046)],[(.018,.046),(.018,0)]],44),M('ptfe'),ao=False); model('rod',cyl(.012,.44,.003,16).tf(RZ(math.pi/2)).at(.22,0,0),M('steel'),ao=False)
    rich('cradle',join([extrude([(np.array([(-.07,0),(.07,0),(.07,.05),(.13,.17),(.10,.17)]+[(.115*math.sin(q),.235-.115*math.cos(q)) for q in np.linspace(.9,-.9,14)]+[(-.10,.17),(-.13,.17),(-.07,.05)]),[])],.03,(m['iron'],m['iron'])).tf(T(-.015,0,0)@RY(math.pi/2)).at(x,0,0) for x in (-.17,.17)]+[rbox(.46,.018,.17,.005,2).at(0,.009,0).mat(m['planks_d']),SF.bolts([(sx*.205,.018,sz*.065) for sx in(-1,1) for sz in(-1,1)],.009,.006,m['steel'])]))
    rich('cap',join([lathe([[(.02,0),(.115,0)],[(.115,0),(.119,.005),(.119,.032),(.112,.040)],[(.112,.040),(.05,.044),(.045,.075),(.02,.078)]],48).mat(m['brush']),SF.ring_bolts(.092,8,.040,.010,.007,m['iron'])])); rich('ring',join([lathe([[(.088+.012*math.cos(q),.012+.012*math.sin(q)) for q in np.linspace(-math.pi,math.pi,14)]],48).mat(m['rubber'])])); rich('body',join([lathe([[(0,0),(.118,0)],[(.118,0),(.122,.006),(.122,.028),(.105,.036)],[(.105,.036),(.100,.15)],[(.100,.15),(.108,.156),(.108,.17)],[(.108,.17),(.072,.17)],[(.072,.17),(.070,.04)]],56).mat(m['brush']),SF.ribs(.106,.101,.112,18,.005,.008,m['iron']).at(0,.036,0),SF.ring_bolts(.111,10,.030,.008,.005,m['brass_b'])]))
TB=.610   # the table top
def place(v,t): motes(v,t)
@shot(-PRE,A(5)-.2)
def e1(t): # cause and effect in one cut-open part: heat, swelling, less fuel
    a,b=A(3),A(4)+.6; k=eio(t,-PRE,A(5)); v=cam('bench',(-.10+.22*k,1.02,1.18),(0,.80,-.05),36,dof=5,focus=1.2); place(v,t); Y0=TB+.235; q=swell(t,a,b,.52,1.0); h=eio(t,a-.6,b); v.add(D['cradle'],T(0,TB,-.03)); v.add(D['valve'],T(0,Y0,-.03)); v.add(D['rod'],T(.02,Y0,-.03)); v.add(D['seal2'],T(-.02,Y0,-.03)@S(1,q,q),em=(.20*h,.035*h,.005*h))
    for o in (.046,-.046): flow(v,[(.30,Y0+o,-.012),(-.30,Y0+o,-.012)],t,-PRE-1,A(5)+1,r=.0085,n=17,speed=.34,narrow=(.52,.86*eio(t,a,b)))
    callout(v,t,A(2),a-.2,(-.02,Y0+.03,.0),'السدادة','تفتح وتغلق الطريق',260,-250); scrim(v,'b',.72,.34); chain(v,t,[('حرارة',a-.3),('انتفاخ',a+.5),('وقود أقل',b)],1500,950,54); return v
@shot(A(5)-.2,A(7)-.2,'whip',.45)
def e2(t): # a comparison as weight: the longer pile pulls the beam
    k=eio(t,A(5)-.6,A(7)); v=cam('bench',(.30-.5*k,1.10,1.55),(0,.90,-.10),37,dof=5,focus=1.6); place(v,t); a=A(5)+.2; n1,n2=13,8; p=balance(v,0,TB,-.08,t,a+.5,a+1.7,0.,-.15,.92)
    for (x,y,z),n,tm in ((p[0],n1,a),(p[1],n2,a+.1)):
        for i in range(n):
            q=drop(t,tm+i*.07,.5,.2,'coin')
            if q is not None: v.add(D['coin'],T(x+.036*((i%3)-1),y+.019+.0125*(i//3)+q,z+.02*((i%2)-.5))@RY(i*.7)@S(.62))
    q0,q1=on(v,p[0]),on(v,p[1]); put(v,'4.2',q0[0],q0[1]+95,64,HERO_T,'c','k',seg(t,a+1.2,a+1.5)); put(v,'2.6',q1[0],q1[1]+95,64,PAPER,'c','k',seg(t,a+1.2,a+1.5)); return v
@shot(A(7)-.2,A(9)-.3,'push',.5)
def e3(t): # a part opens in the order of the story, each piece named once; its ghost shows what did not happen
    k=eio(t,A(7)-.5,A(9)); v=cam('bench',(-.25+.35*k,1.08,1.25),(.02,.86,-.05),37,dof=5,focus=1.3); place(v,t); a=A(7)+.2; explode(v,[('cap',(0,.42,0)),('ring',(0,.33,0)),('seal3',(0,.235,0)),('body',(0,0,0))],t,a,a+1.0,.0,TB,-.03); v.add(D['body'],T(.42,TB,-.10),**ghost(.30))
    callout(v,t,a+1.2,A(9)-.6,(.10,TB+.44,-.03),'الغطاء','',240,-60,size=44); callout(v,t,a+1.6,A(9)-.6,(-.07,TB+.26,-.01),'السدادة','',-220,-40,size=44); return v
