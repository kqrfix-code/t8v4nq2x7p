"""Models: tubs, bags, furniture. 1 unit = 1 metre."""
from core import *
ORG='#FF6B1A'
def setup_mats():
    m=mat
    m('steel','#C3CDD2',metal=1,rough=2); m('steel_d','#46565D',metal=1,rough=3); m('gun','#2A363B',f0=.10,rough=2); m('dark','#10191D',f0=.05,rough=3); m('white','#EEF3F4',f0=.04,rough=3); m('cream','#F6EAD3',f0=.04,rough=3); m('ink','#14262D',f0=.05,rough=3)
    [m(f'g{i}','#ffffff',f'g{i}',f0=.05,rough=2) for i in range(6)]; m('hinge','#A9BAC0',metal=.35,f0=.35,rough=2); m('chrome','#E8EEF0',metal=1,rough=1); m('brass','#D9A441',metal=1,rough=2); m('copper','#C97B4A',metal=1,rough=2)
    m('orange',ORG,f0=.05,rough=2); m('lidh','#ffffff','lid_h',f0=.05,rough=2); m('lid','#ffffff','lid',f0=.05,rough=2)
    for k in ('van','cho','cof','f4','f5','f6','blank','choc',*[f'c{i}' for i in range(1,9)]): m('tub_'+k,'#ffffff','tub_'+k,f0=.045,rough=2,wrap=1)
    for k in ('lays','dor','che',*[f'b{i}' for i in range(1,9)]): m('bag_'+k,'#ffffff','bag_'+k,f0=.07,rough=1,spec=1.25,two=1)
    m('foil','#C9D0D4',f0=.3,rough=2,two=1)
    for k in ('bar1','bar2','bar3','bar4'): m(k,'#ffffff',k,f0=.08,rough=1)
    for k in ('can1','can2','can3','can4'): m(k,'#ffffff',k,f0=.10,rough=1,wrap=1)
    m('milk','#ffffff','milk',f0=.05,rough=2); m('kraft','#ffffff','kraft',rough=5,f0=.02); m('box_h','#ffffff','box_h',rough=5,f0=.02); m('box_c','#ffffff','box_c',rough=5,f0=.02); m('wood','#ffffff','wood',rough=3,f0=.04,wrap=1); m('woodd','#8A6A52','wood',rough=3,f0=.04,wrap=1)
    m('rail','#ffffff','rail',f0=.05,rough=2,wrap=1); m('rail_k','#ffffff','rail_k',f0=.05,rough=2,wrap=1); m('paper','#FCF8EE',f0=.02,rough=5,two=1)
    for k in ('s_frozen','s_sale','s_chips','s_cash','s_milk','s_pay','s_go','s_self','s_11','s_stop','cal0','cal1','cal2','cal3','days14','rc_cust','rc_jor','plan_blue','plan_store','doc15'): m(k,'#ffffff',k,f0=.02,rough=5,two=1)
    m('skin1','#E3B48C',f0=.04,rough=3); m('skin2','#C98F63',f0=.04,rough=3); m('skin3','#8C5A3C',f0=.04,rough=3); m('skin4','#F0CBA8',f0=.04,rough=3)
    for k,c in dict(sw_org=ORG,sw_wht='#F3EFE6',sw_nav='#1B2F62',sw_blu='#1F55D6',sw_grn='#2F8A58',sw_red='#B9403A',sw_teal='#2B7E86',sw_grey='#8C979B',sw_yel='#E2B33C',sw_pur='#6A548F',sw_pnk='#D98A9A',hair_g='#A9A7A2',hair_d='#241B18',hair_b='#5C3A22',hair_y='#C9974A').items(): m(k,c,f0=.05,rough=2) if k[:4]!='hair' else m(k,c,f0=.035,rough=4)
    m('shadow','#000000','shadow',alpha=1,lit=0,spec=0,f0=0); CAST[MATS['shadow']]=False
    m('glow','#000000','glow',em='#ffffff',lit=0,spec=0,f0=0,add=1); m('ringm','#000000','ring',em='#ffffff',lit=0,spec=0,f0=0,add=1)
    m('glass','#0A2026',alpha=.10,f0=.06,rough=1,spec=1.0,lit=0); m('frost','#ffffff','frost',lit=0,spec=0,f0=0,alpha=.55)
    m('coin','#D5DBDF',metal=1,rough=2); m('coin10','#ffffff','coin10',metal=.85,rough=2); m('leaf','#3F8F5B',f0=.05,rough=3,two=1); m('leafd','#2C6E48',f0=.05,rough=3,two=1); m('grass','#8DB56A',f0=.02,rough=5); m('sand','#E9C08C',f0=.02,rough=5); m('hill1','#D99A6C',f0=.02,rough=5); m('hill2','#C27A58',f0=.02,rough=5); m('sun','#FFD27A',em='#FFC25A',emk=.9,lit=.4); m('trunk','#9B6B45',rough=5,f0=.02)
    m('roof','#C8553D',rough=4,f0=.03); m('wall_h','#FBF1DF',rough=5,f0=.03); m('door_h','#3F7F8C',rough=3); m('win_h','#9BD0E0',rough=1,f0=.12); m('van_ic','#FFF0C6',f0=.05,rough=2); m('choc_ic','#5E3420',f0=.06,rough=2); m('cof_ic','#B88658',f0=.05,rough=2); m('grey_ic','#D9DAD6',f0=.05,rough=2); m('mint_ic','#B9D08A',f0=.05,rough=2); m('pink_ic','#F0A3B4',f0=.05,rough=2); m('sugar','#ffffff',f0=.05,rough=3)
    m('em_g','#1A3324',em='#3CF08A',emk=1.6); m('em_r','#33201A',em='#FF4B3A',emk=1.3); m('em_w','#ffffff',em='#EAF8FF',emk=1.6,lit=.2); m('em_s','#12313A',em='#8CE3F5',emk=.8,lit=.3); m('em_o','#331A0A',em='#FF7A22',emk=1.6); m('belt','#20282B',f0=.05,rough=3); m('tyre','#1A1D1F',f0=.03,rough=4); m('red','#C8432B',f0=.05,rough=2); m('blue','#1F55D6',f0=.05,rough=2); m('navy','#1B2F62',f0=.05,rough=2); m('green','#2F8A58',f0=.05,rough=2); m('teal','#1E7C86',f0=.05,rough=2); m('pinh','#ffffff',f0=.05,rough=2)
def M(*n): return [MATS[k] for k in n]
D={}
# ---------------------------------------------------------------- tubs
def g_tub(r0=.064,r1=.078,h=.17,seg=28,lid=True,hi=True):
    lh=.022; b=.004; side=[(r0,b),(r0+(r1-r0)*.5,h*.5),(r1,h)] if hi else [(r0,0),(r1,h)]
    P=[[(0,0),(r0-b,0)],side]; m=[0,0]
    if hi: P.insert(1,[(r0-b,0),(r0,b)]); m=[0,0,0]
    vr=[None]*(len(P)-1)+[(0.,1.)]
    if lid:
        R=r1+.0045
        P+=[[(r1,h-.001),(R,h-.001)],[(R,h-.001),(R,h+lh-.004)],[(R,h+lh-.004),(R-.001,h+lh-.0012),(R-.004,h+lh)],[(R-.004,h+lh),(R-.012,h+lh),(R-.013,h+lh-.004)],[(R-.013,h+lh-.004),(0,h+lh-.004)]] if hi else [[(R,h),(R,h+lh)],[(R,h+lh),(0,h+lh)]]
        m+=[1]*(4 if hi else 1)+[2]; vr+=[None]*(5 if hi else 2)
    return lathe(P,seg,m,vr)
TUBH=.192
def g_cup(r0=.064,r1=.078,h=.17,seg=36):
    t=.004; return lathe([[(0,0),(r0,0)],[(r0,0),(r1,h)],[(r1,h),(r1+.003,h+.003),(r1,h+.006),(r1-t,h+.003)],[(r1-t,h+.003),(r0-t,t)],[(r0-t,t),(0,t)]],seg,[0,0,1,1,1],[None,(0.,1.),None,None,None])
def g_scoop(r=.06,seg=40,seed=1):
    rg=np.random.RandomState(seed); a=np.linspace(-.5,math.pi/2,18); g=lathe([[(max(r*math.cos(x),0),r*math.sin(x)) for x in a]],seg); n=g.N; p=g.P; ph=np.arctan2(p[:,0],p[:,2]); q=p[:,1]/r
    d=(.05*np.sin(ph*3+q*4+1)+.035*np.sin(ph*7-q*9)+.03*np.sin(ph*13+q*17+2))*np.clip(1-q,0,1); skirt=np.exp(-((q+.33)/.16)**2)*(.17+.07*np.sin(ph*9+.6)); g.P=(p+n*((d+skirt)*r)[:,None]).astype(F32); return resmooth(g)
def resmooth(g):
    P=np.round(g.P,5); u,inv=np.unique(P,axis=0,return_inverse=True); inv=inv.ravel(); a,b,c=g.P[g.T[:,0]],g.P[g.T[:,1]],g.P[g.T[:,2]]; f=np.cross(b-a,c-a); n=np.zeros((len(u),3)); [np.add.at(n,inv[g.T[:,k]],f) for k in range(3)]; n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12); h=g.copy(); h.N=n[inv].astype(F32); return h
