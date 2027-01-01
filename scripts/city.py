"""A living street in natural colours. from city import *   (after library, gis, data). build_city() once in build(), then shop3(v,'sh_pizza',M).
The owner's rules for places, enforced here:
  1 every shop has a proper name on its sign, never the word for its trade alone (no 'مطعم', no 'محل'). The names are invented, a real name is written only for a brand of the story
  2 a building looks like what it is: a school is g_school(), a fuel station is g_station(). Neither ever stands in a row of shops
  3 no two neighbours share a front, a colour or an awning. No grey row: brick, plaster, wood and tile in natural colours"""
from data import *
GENERIC={'مطعم','محل','متجر','دكان','مدرسة','وقود','مقهى','مخبز','بقالة','شركة','مبنى','shop','restaurant','store'}
def sign_ok(text):
    from clean import clean
    if clean(text) in GENERIC: raise ValueError(f'"{text}" is a trade, not a name. Give the shop a name: مخبز السنابل')
    return text
def lit(n): return mat('lit_'+n,'#ffffff',n,lit=0,spec=0,f0=0,rough=5)   # a lit sign, always readable
#            front material, colour, trim, awning (two colours, one colour, or None = flat canopy), what stands in the window
KIND=dict(
 brand  =('tiles','#7E4A3A','#2B2320',('hero_f','cream'),'bread'),
 brand2 =('plaster','#C9BBA0','#2B2320',('hero_f','cream'),'bread'),
 brand3 =('planks','#4F5F52','#26302A',('hero_f','cream'),'bread'),
 pizza  =('plaster','#C9A878','#4A3426',('aw_green','cream'),'pizza'),
 bakery =('plaster','#D9C7A2','#6A4A2E',('aw_terra','aw_terra'),'bread'),
 cafe   =('planks','#3F5B4B','#2C3F35',None,'cups'),
 grocery=('tiles','#E3DAC6','#3E5A3C',('aw_leaf','cream'),'fruit'),
 books  =('planks','#35506B','#26394C',None,'books'),
 flowers=('plaster','#C98A78','#5B3A33',('cream','aw_rose'),'flowers'),
 grill  =('tiles','#A5633F','#3A2820',('aw_red','aw_red'),'jars'),
 chicken=('tiles','#E2B968','#6B4420',('aw_red','cream'),'jars'),
 burger =('planks','#7A4B34','#3B261C',('aw_navy','cream'),'bread'),
 tailor =('plaster','#8FA08A','#3D4A3B',('cream','cream'),'cloth'))
def city_mats():
    if 'aw_green' in MATS: return
    for n,c in (('aw_green','#4C7350'),('aw_terra','#B8643F'),('aw_leaf','#6E8E45'),('aw_rose','#C0776E'),('aw_red','#A23B2B'),('aw_navy','#2F4866')): SF.skin(n,'felt',c,seed=5,rough=5,f0=.02)
    SF.skin('pave','tiles','#A8957A',seed=8,scale=1.6,rough=5,f0=.02); SF.skin('asph','felt','#3A3A3C',seed=8,rough=3,f0=.04); SF.skin('grass','felt','#5E7440',seed=2,rough=5,f0=.02); SF.skin('bark','planks','#5C4430',seed=3,rough=5,f0=.02); SF.skin('oak','planks','#7F5D3C',seed=2,scale=.8,rough=4,f0=.03)
    mat('win_w','#3A2A14',em='#FFD49A',emk=.80,lit=.5,rough=5,f0=.02); mat('win_d','#1E2A33',rough=1,f0=.10); mat('leaf_a','#5F7E3C',rough=4,f0=.03,two=1); mat('leaf_b','#7C9448',rough=4,f0=.03,two=1); mat('leaf_c','#48663A',rough=4,f0=.03,two=1); mat('dough','#D9A45C',rough=5,f0=.02); mat('sauce','#B23F26',rough=3); mat('chalk','#F1E8D6',rough=5,f0=.02); mat('canopy','#F1EBDD',rough=3,f0=.04)
    for _ln in ('leaf_a','leaf_b','leaf_c'): CAST[MATS[_ln]] = False
    for i,c in enumerate(('#2E8BC7','#FFC53D','#12B5A5','#F2EAD8','#3ECF6E','#7FB6D9')): SF.skin(f'house{i}','plaster' if i%2 else 'tiles',c,seed=4+i,scale=1.5,rough=5,f0=.02)
def g_tree(h=1.25,seed=0): # a slim street tree: real trunk, branches, some hundred leaves
    r=np.random.RandomState(seed); m=MATS; g=[tube([(0,0,0),(.012,h*.28,.006),(-.006,h*.55,0),(0,h*.78,.01)],[.026,.020,.015,.007],9).mat(m['bark'])]; C=[]
    for i in range(9): a=i*2.4+r.uniform(-.3,.3); y=h*r.uniform(.46,.70); L=h*r.uniform(.14,.26); e=(math.sin(a)*L,y+L*.75,math.cos(a)*L); C.append(e); g+=[tube([(0,y,0),(e[0]*.5,y+L*.45,e[2]*.5),e],[.009,.006,.003],6).mat(m['bark'])]
    q=r.randn(330,3); q/=np.linalg.norm(q,axis=1)[:,None]; P=[]
    for i,d in enumerate(q):
        c=np.array(C[i%9])*[.75,1,.75]+[0,h*.06,0]; p=c+d*h*.17*r.uniform(.45,1.)**.5; s=h*r.uniform(.022,.040); lf=surf(np.array([[(s*x*math.sin(math.pi*(y+.02)/1.04),s*2.1*y,.18*s*abs(x)) for x in(-1,0,1)] for y in(0,.3,.65,1.)])); P.append(lf.tf(T(*p)@RY(r.uniform(0,6.3))@RX(r.uniform(.2,2.4))).mat(m[('leaf_a','leaf_b','leaf_c')[i%3]]))
    return join(g+P)
def _window(kind,w,r): # what stands behind the glass
    m=MATS; x0=-w*.12; g=[rbox(w*.56,.16,.012,.003,1).at(x0,.20,.004).mat(m['oak']),rbox(w*.58,.016,.020,.003,1).at(x0,.285,.006).mat(m['chalk'])]+[rbox(w*.50,.008,.010,.001,1).at(x0,y,.004).mat(m['oak']) for y in(.42,.54)]
    if kind=='pizza': g+=[join([cyl(.036,.008,.003,22).mat(m['dough']),cyl(.030,.0095,.001,22).mat(m['sauce'])]+[cyl(.006,.0110,.001,8).at(.018*math.cos(k*1.3),0,.018*math.sin(k*1.3)).mat(m['chalk']) for k in range(5)]).tf(T(x0-.21+.105*i,.325,.012)@RX(1.15)) for i in range(5)]
    elif kind=='bread': g+=[rbox(.05,.022,.012,.007,2).at(x0-.20+.062*i,.304,.008).mat(m['dough']) for i in range(7)]
    elif kind=='cups': g+=[lathe([[(.010,0),(.015,.026)],[(.015,.026),(.012,.026),(.008,.004)]],14).at(x0-.21+.05*i,.294,.010).mat(m[('chalk','aw_terra')[i%2]]) for i in range(9)]
    elif kind=='fruit': g+=[sphere(.014,9,7).at(x0-.21+.027*i,.302+.018*(i%2),.010).mat(m[('sauce','leaf_b','hero_f')[i//4%3]]) for i in range(16)]
    elif kind=='flowers': g+=[join([cyl(.012,.03,.003,10).mat(m['aw_terra'])]+[sphere(.010,7,5).at(.012*math.cos(k*2.1),.045+.006*(k%2),.004+.006*math.sin(k*2.1)).mat(m[('aw_rose','chalk','hero_f','sauce')[(i+k)%4]]) for k in range(4)]).at(x0-.21+.07*i,.292,.010) for i in range(7)]
    elif kind=='cloth': g+=[cyl(.012,.05,.003,12).tf(T(x0-.2+.045*i,.305,.012)@RX(1.4)).mat(m[('aw_navy','aw_rose','chalk','aw_leaf','aw_terra')[i%5]]) for i in range(10)]
    for y in(.424,.544):
        for i in range(12):
            q=x0-.225+.041*i; k=m[r.choice(('aw_terra','leaf_c','chalk','sauce','aw_navy','hero_f'))]
            g+=[rbox(r.uniform(.012,.022),r.uniform(.04,.062),.012,.001,1).at(q,y+.028,.006).mat(k) if kind in('books','cloth') else cyl(.011,r.uniform(.03,.05),.002,10).at(q,y,.006).mat(k)]
    return g+[lathe([[(.004,.030),(.020,.004)],[(.020,.004),(.018,.003),(.003,.024)]],14).at(x0+x,.655,.014).mat(m['brass_b']) for x in(-.16,0,.16)]+[tube([(x0+x,.735,.012),(x0+x,.68,.012)],.0015,5).mat(m['brass_b']) for x in(-.16,0,.16)]
def g_front(sg_name,kind='brand',on=True,w=1.,seed=0): # one shop front. origin: middle of the pavement edge, faces +z. sg_name = its printed sign (words.py, flat)
    city_mats(); m=MATS; r=random.Random(seed+len(kind)); sk,col,trim,aw,win=KIND[kind]; k_=kind in('brand','grill'); SF.skin('fr_'+kind,sk,col,seed=seed+3,scale=2.2 if k_ else 1.2,rough=5,f0=.02) if 'fr_'+kind not in m else 0; mat('tr_'+kind,trim,rough=4,f0=.03) if 'tr_'+kind not in m else 0; fr=m['tr_'+kind]
    g=[SF.uvbox(rbox(w,1.42,.30,.006,1,.12),.55).at(0,.71,-.16).mat(m['fr_'+kind]),plane(w*.86,.62,.10).at(0,.42,0).mat(m['win_w' if on else 'win_d'])]+(_window(win,w,r) if on else [])
    g+=[rbox(.020,.66,.026,.003,1).at(x*w,.42,.012).mat(fr) for x in(-.44,.17,.44)]+[rbox(w*.90,.022,.030,.003,1).at(0,y,.012).mat(fr) for y in(.10,.745)]+[tube([(w*.215,.34,.030),(w*.215,.48,.030)],.0045,8).mat(m['brass_b']),rbox(w*.24,.014,.018,.003,1).at(w*.305,.30,.016).mat(fr),SF.uvbox(rbox(w*.60,.10,.035,.004,1),.3).at(-w*.135,.05,.010).mat(m['oak']),rbox(w*.26,.018,.07,.003,1).at(w*.305,.008,.030).mat(m['pave'])]
    if aw:
        n=11
        for i in range(n): x=(i-(n-1)/2)*w*.94/n; k=m[aw[i%2]]; tn=k if on else fr; g+=[rbox(w*.94/n-.001,.006,.22,.002,1).tf(T(x,.835,.115)@RX(.42)).mat(tn),rbox(w*.94/n-.001,.030,.004,.001,1).at(x,.773,.214).mat(tn)]
    else: g+=[rbox(w*.94,.022,.17,.005,2).at(0,.80,.09).mat(fr),rbox(w*.94,.006,.006,.001,1).at(0,.788,.172).mat(m['led_w' if on else 'chalk'])]+[tube([(sx*w*.38,.98,.02),(sx*w*.38,.81,.16)],.003,6).mat(m['brass_b']) for sx in(-1,1)]
    g+=[rbox(w*.90,.17,.030,.005,2).at(0,1.02,.012).mat(fr),plane(w*.86,.140).at(0,1.02,.0285).mat(lit(sg_name) if on else fr)]
    for sx in(-1,1): g+=[tube([(sx*w*.34,1.12,.01),(sx*w*.34,1.165,.05),(sx*w*.34,1.155,.105)],.0035,8).mat(m['brass_b']),lathe([[(.006,.020),(.013,.012),(.020,-.010)],[(.020,-.010),(.018,-.010),(.006,.012)]],16).tf(T(sx*w*.34,1.140,.112)@RX(.5)).mat(m['brass_b'])]
    g+=[SF.uvbox(rbox(w+.02,.035,.34,.006,1),.4).at(0,1.435,-.15).mat(m['chalk']),rbox(w*.98,.012,.02,.003,1).at(0,1.27,.0).mat(m['chalk'])]
    if kind in('cafe','flowers','grocery'): # life on the pavement
        for i,x in enumerate((-.38,-.25) if kind!='grocery' else (-.38,-.22,-.06)): g+=([lathe([[(.026,0),(.036,.06)],[(.036,.06),(.031,.06),(.026,.045)]],18).at(x*w,.0,.11).mat(m['aw_terra']),bush(i+2,.12).mat(m[('leaf_a','leaf_b')[i%2]]).at(x*w,.05,.11)] if kind!='grocery' else [rbox(.13,.06,.09,.004,1).at(x*w,.05,.11).mat(m['oak'])]+[sphere(.013,8,6).at(x*w-.045+.03*(k%4),.088,.085+.028*(k//4)).mat(m[('sauce','leaf_b','hero_f')[i]]) for k in range(12)])
    return join(g)
def g_school(sg_name='sg_school'): # a school is a school: two long floors of tall windows, a porch, a clock, a low wall and trees. 3 m wide on the street scale
    city_mats(); m=MATS; g=[SF.uvbox(rbox(2.9,1.36,.40,.008,1,.14),.6).at(0,.70,-.30).mat(m['house1']),SF.uvbox(rbox(.86,1.62,.46,.008,1,.14),.5).at(0,.82,-.28).mat(m['house0'])]
    for sx in(-1,1):
        for i in range(4):
            for y in(.40,.98): x=sx*(.60+.235*i); g+=[plane(.155,.34).at(x,y,-.0985).mat(m['win_w' if (i+int(y*3)+(sx>0))%3 else 'win_d']),rbox(.175,.016,.022,.002,1).at(x,y-.18,-.090).mat(m['chalk'])]+[rbox(.007,.34,.010,.001,1).at(x+d,y,-.094).mat(m['chalk']) for d in(-.077,0,.077)]+[rbox(.155,.007,.010,.001,1).at(x,y+d,-.094).mat(m['chalk']) for d in(-.17,.06,.17)]
    g+=[SF.uvbox(rbox(2.96,.035,.46,.006,1),.4).at(0,1.395,-.30).mat(m['chalk']),SF.uvbox(rbox(.92,.035,.52,.006,1),.4).at(0,1.645,-.28).mat(m['chalk']),rbox(2.9,.02,.02,.003,1).at(0,.70,-.095).mat(m['chalk'])]
    g+=[plane(.34,.46).at(0,.30,-.0485).mat(m['win_w']),rbox(.012,.46,.014,.002,1).at(0,.30,-.044).mat(m['oak'])]+[rbox(.022,.48,.022,.003,1).at(sx*.18,.31,-.040).mat(m['oak']) for sx in(-1,1)]+[rbox(.62,.030,.26,.006,2).at(0,.60,.06).mat(m['chalk'])]+[cyl(.012,.57,.003,14).at(sx*.27,.03,.15).mat(m['chalk']) for sx in(-1,1)]+[SF.uvbox(rbox(.62-.04*i,.022,.24-.05*i,.003,1),.3).at(0,.011+.022*i,.10).mat(m['pave']) for i in range(2)]
    g+=[rbox(.74,.15,.02,.004,1).at(0,.79,-.042).mat(m['aw_navy']),plane(.71,.125).at(0,.79,-.0310).mat(lit(sg_name)),cyl(.115,.018,.004,40).tf(T(0,1.30,-.05)@RX(math.pi/2)).mat(m['chalk']),cyl(.100,.021,.001,40).tf(T(0,1.30,-.05)@RX(math.pi/2)).mat(m['canopy']),rbox(.008,.060,.004,.001,1).at(0,1.325,-.0265).mat(m['aw_navy']),rbox(.045,.007,.004,.001,1).at(.02,1.30,-.0265).mat(m['aw_navy'])]
    for sx in(-1,1): g+=[SF.uvbox(rbox(1.02,.10,.035,.004,1),.4).at(sx*.93,.05,.20).mat(m['house1']),SF.uvbox(rbox(.98,.012,.30,.003,1),.3).at(sx*.93,.008,.03).mat(m['grass'])]+[tube([(sx*(.46+.062*i),.10,.20),(sx*(.46+.062*i),.21,.20)],.0028,5).mat(m['tr_cafe'] if 'tr_cafe' in m else m['leaf_c']) for i in range(16)]+[tube([(sx*.44,.21,.20),(sx*1.42,.21,.20)],.0035,6).mat(m['leaf_c']),g_tree(.95,3+(sx>0)).at(sx*1.06,.0,.08)]
    return join(g)
def g_station(sg_name='sg_station'): # a fuel station is a station: a slim canopy on two posts, pumps, a small kiosk. 3 m wide
    city_mats(); m=MATS; g=[SF.uvbox(rbox(3.0,.016,1.0,.004,1,.2),.8).at(0,.008,.05).mat(m['pave'])]+[rbox(2.5,.085,1.0,.020,3).at(0,1.30,.05).mat(m['canopy']),rbox(2.52,.022,1.02,.006,2).at(0,1.268,.05).mat(m['aw_leaf']),plane(2.2,.7).tf(T(0,1.254,.05)@RX(math.pi/2)).mat(m['led_w'])]
    for sx in(-1,1): g+=[cyl(.032,1.25,.006,20).at(sx*.72,.016,.10).mat(m['canopy']),SF.uvbox(rbox(.70,.05,.26,.020,3),.3).at(sx*.72,.035,.10).mat(m['chalk']),*[g_pump_modern().at(sx*.72+d,.06,.10) for d in(-.20,.20)]]
    g+=[rbox(.92,.16,.020,.006,2).at(0,1.44,.545).mat(m['aw_leaf']),plane(.88,.135).at(0,1.44,.5565).mat(lit(sg_name)),SF.uvbox(rbox(1.1,.78,.30,.008,1),.5).at(0,.40,-.36).mat(m['house3']),plane(.98,.46).at(0,.36,-.209).mat(m['win_w'])]+[rbox(.012,.46,.012,.002,1).at(-.49+.245*i,.36,-.204).mat(m['chalk']) for i in range(5)]+[rbox(1.16,.03,.36,.006,1).at(0,.80,-.36).mat(m['aw_leaf'])]
    return join(g+[g_tree(1.05,9).at(-1.40,.016,-.30),g_tree(.95,11).at(1.42,.016,-.28)])
def g_pump_modern(): m=MATS; return join([rbox(.13,.42,.10,.020,3).at(0,.21,0).mat(m['canopy']),rbox(.132,.05,.102,.010,2).at(0,.415,0).mat(m['aw_leaf']),plane(.088,.070).at(0,.335,.0508).mat(m['screen_a']),SF.cable([(.066,.30,0),(.105,.20,.03),(.10,.09,.04),(.072,.20,.035)],.0045,m['win_d']),rbox(.012,.055,.014,.003,1).tf(T(.072,.235,.035)@RZ(.3)).mat(m['win_d'])])
def street2(): # an evening street with colour: painted houses, brick, trees, warm lamps, clean paving. Ten shop places 1.02 m apart, fronts at z=0, y=.05
    city_mats(); m=MATS; r=random.Random(3); g=[SF.uvbox(floor_(16,3.4,.10),.9).at(0,0,1.95).mat(m['asph']),SF.uvbox(rbox(16,.05,.66,.008,1,.10),.45).at(0,.025,.30).mat(m['pave']),SF.uvbox(rbox(16,.055,.045,.008,1,.15),.4).at(0,.0275,.64).mat(m['chalk'])]+[rbox(.42,.002,.022,.0008,1).at(-6+.95*i,.002,1.85).mat(m['chalk']) for i in range(14)]
    for x in(-3.56,-1.52,1.53,3.57): g+=[cyl(.011,1.60,.003,12).at(x,.05,.54).mat(m['tr_cafe'] if 'tr_cafe' in m else m['win_d']),tube([(x,1.64,.54),(x,1.70,.58),(x,1.70,.68)],.007,8).mat(m['win_d']),sphere(.032,16,10).at(x,1.67,.70).mat(m['led_w'])]
    for x,s in((-4.6,1.35),(-2.54,1.25),(2.55,1.3),(4.6,1.4)): g+=[g_tree(s,int(x*10)&31).at(x,.05,.50),SF.uvbox(rbox(.16,.012,.16,.003,1),.2).at(x,.052,.50).mat(m['bark'])]
    H=[1,0,3,2,5,4,1,3,0,2,4,5,3,1]
    for i in range(14):
        x=-7+1.05*i; h=r.uniform(2.1,3.3); g+=[SF.uvbox(rbox(1.045,h,.6,.006,1,.3),.7).at(x,h/2,-1.0).mat(m[f'house{H[i]}']),rbox(1.07,.045,.66,.006,1).at(x,h,-1.0).mat(m['chalk'])]
        for a in range(3):
            for b in range(int((h-1.75)/.42)+1):
                y=1.76+.42*b
                if y+.16<h: g+=[plane(.17,.25).at(x-.30+.30*a,y,-.698).mat(m['win_w' if r.random()<.34 else 'win_d']),rbox(.19,.012,.02,.002,1).at(x-.30+.30*a,y-.132,-.692).mat(m['chalk']),*[rbox(.052,.25,.010,.002,1).at(x-.30+.30*a+sx*.115,y,-.694).mat(m[('leaf_c','aw_navy','aw_terra')[i%3]]) for sx in(-1,1)]]
    L=[area((x,1.66,.70),(x,0,.60),.10,.10,'#FFE0B4',40) for x in(-3.56,-1.52,1.53,3.57)]+[area((-3.,4.5,4.),(0,.4,0),2.6,2.6,'#B9CAE6',24),area((2.5,2.8,5.),(0,.6,0),2.6,1.6,'#FFE9CE',22)]
    return world('street2',{'street':join(g)},L,('#1C2F4A','#3D5476','#1B1712',.50),box=((-5,.05,-.1),(5,2.,2.2)),res=(15,5,6),envpos=(0,.8,1.4))
PART={}
def m8(n,g): # any number of materials: split into groups of eight and drawn together
    u=np.unique(g.M); PART[n]=[]
    for i in range(0,len(u),8):
        q=g.copy(); keep=np.isin(g.M,u[i:i+8]); q.T=g.T[keep]; q.M=g.M[keep]; used=np.unique(q.T); rm=np.full(len(g.P),-1); rm[used]=np.arange(len(used)); q.P,q.N,q.UV,q.C=g.P[used],g.N[used],g.UV[used],g.C[used]; q.T=rm[q.T].astype(I32); rich(f'{n}~{i//8}',q,ao=False); PART[n].append(f'{n}~{i//8}')
def shop3(v,n,M_,**k): [v.add(D[q],M_,**k) for q in PART[n]]
def build_city(shops=()): # shops: [(model name, sign texture, kind)]. A closed one is made with it as name+'_off'
    city_mats(); BUILD['street']=street2
    for i,(n,s,k) in enumerate(shops): m8(n,g_front(s,k,True,seed=i)); m8(n+'_off',g_front(s,k,False,seed=i))
