"""EXAMPLE of every motion graphic on top of real places. To see it: copy over episode.py in a working copy, then
python3 sheet.py motion 3 640 1.9 4.6 7.5 9.6 13 16 18.6 21 23.8"""
from library import *
W=TM.W; PLACE={}
def build(): build_library()
@shot(-PRE,A(3)-.3)
def m1(t): # the road of years over a softened place
    v=cam('desert',(.3,.75,3.6),(0,.5,0),34,**NIGHT); capsule(v,0,.115,0,.2); focus(v,t,-1,9); years(v,t,-.6,A(3)-.5,['1935','1969','2006','2014','2024','2026'],0,2,move=(.2,1.5)); return v
@shot(A(3)-.3,A(5)-.2,'iris',.7,(.36,.60))
def m2(t): # names tied to the object, a measure, a marker
    k=eio(t,A(3)-1,A(5)); v=cam('desert',(.7-.5*k,.75,3.1),(.15,.45,0),32,**NIGHT); capsule(v,0,.115,0,.2); a=A(3); callout(v,t,a,A(5)-.6,(.10,.72,.36),'الباب','يفتح من الجنب',300,-190); callout(v,t,a+.5,A(5)-.6,(-.50,.36,.38),'محرّك صغير','',-200,-170); measure(v,t,a+1.,A(5)-.6,(-.62,.02,.35),(.62,.02,.35),'عرض القاعدة',-60); return v
@shot(A(5)-.2,A(6)-.2,'push',.5)
def m3(t): v=cam('desert',(.25,.70,3.9),(0,.62,0),32,**NIGHT); capsule(v,0,.115,0,.2); world_say(v,t,5,['لم يكن فيها','*أحد*'],.0,1.42,-1.1,.26); return v   # the capsule stands in front of the word
@shot(A(6)-.2,A(8)-.3,'slab',.7)
def m4(t): # two places at once. The right one is read first
    k=.5+.5*(1-eio5(t,A(6),A(6)+.9)); a=cam('workshop',(.2,1.2,2.0),(0,.8,-.1),36); b=cam('station',(0,.1,2.6),(0,0,0),36,**SPACE); earth(b,(.6,-7.35,-5.2),6.2,30,1.02); s=Split(a,b,k if k<1 else .999); put(s,'على الأرض',1800,150,64,halo=1.); k<.7 and put(s,'في المدار',110,150,64,al='l',halo=1.); return s
@shot(A(8)-.3,A(9)-.2,'whip',.45)
def m5(t): # money, drawn at its real proportion
    v=cam('workshop',(.4,1.3,2.0),(0,.8,-.1),36); focus(v,t,A(8)-1,99,.72); compare(v,t,[('الأول',4.2,'4.2 مليار',A(8),RIVAL),('الثاني',2.6,'2.6 مليار',A(8)+.7,HERO)],1700,420,1400,80,200,size=60); return v
@shot(A(9)-.2,A(11)-.2,'push',.5)
def m6(t): # a list ticked while it is said, then cause and result
    v=cam('workshop',(.4,1.3,2.0),(0,.8,-.1),36); focus(v,t,A(9)-1,99,.72); a=A(9); steps(v,t,[('القفل',a+.3),('الوقود',a+1.),('الباب',a+1.7)],1700,240,out=A(10)-.2); chain(v,t,[('سخنت',A(9)+2.2),('انتفخت',A(9)+2.9),('ضاق الطريق',A(9)+3.6)],1700,760); return v
