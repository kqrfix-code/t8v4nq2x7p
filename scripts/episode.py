"""من يدير شبكات أمريكا كل يوم؟ — 43 scenes on the corrected narration (260 lines).
Map ONLY when the narration is about a place (founding city, river, route, spread).
Every other shot lives in the story's own world: night street, layered underground,
brick wall, dam canyon, bridge deck, design towers, water plant, server hall,
landfill layers, construction site. No office / studio / workshop / bench / table.
Vibrant hero colours: water turquoise, energy gold, construction coral, waste green,
design violet. No viewer address, no greeting, like/subscribe only in the last line.
All times from voice A/Z/W. Engine grain fix (rn jitter) lives in engine.c."""
from data import *
from city import build_city
import core as _core
import kit as _kit
W = TM.W
TURQ = '#12B5A5'; GOLD = '#FFB52E'; CORAL = '#FF6B4A'; GREEN = '#3ECF6E'; VIOLET = '#9B7EDE'
OMA = (-95.93647, 41.26592); NYC = (-73.99938, 40.75501); REST = (-77.35745, 38.95446)
HOV = (-114.73749, 36.01572); BAYW = (-122.41942, 37.77493); BAYE = (-122.27108, 37.80441)
BATH = (-79.80000, 38.20889); CAM = (-75.13312, 39.94880); BRYN = (-75.31551, 40.02032)
DAL = (-96.81814, 32.92910); KC = (-94.59883, 38.95827); OP = (-94.65569, 38.92448)
PAS = (-118.07823, 34.15022); CHA = (-77.44208, 38.87301); HOU = (-95.36466, 29.75974)
PHX = (-111.93014, 33.65434); GAR = (-101.42, 47.47); FRI = (-119.71, 36.93)
SA = (-117.86782, 33.74557); IRV = (-96.95173, 32.90133)
# ---------------------------------------------------------------- story objects
def _faucet_geo():
    m = MATS
    return join([cyl(.035, .30, .004, 16).at(0, .15, 0).mat(m['steel']),
                 tube([(0, .28, 0), (0, .31, .09), (.03, .27, .15)], .024, 8).mat(m['steel']),
                 cyl(.05, .03, .004, 16).at(0, .315, 0).mat(m['steel_d']),
                 rbox(.17, .025, .025, .005, 1).at(0, .345, 0).mat(m['coralm']),
                 sphere(.028, 10, 8).at(-.085, .345, 0).mat(m['coralm']),
                 sphere(.028, 10, 8).at(.085, .345, 0).mat(m['coralm'])])
def _crane_geo():
    m = MATS
    return join([rbox(.09, 1.55, .09, .01, 1).at(0, .775, 0).mat(m['steel_d']),
                 rbox(1.7, .07, .07, .01, 1).at(.25, 1.52, 0).mat(m['coralm']),
                 rbox(.5, .16, .16, .01, 1).at(-.55, 1.44, 0).mat(m['steel_d']),
                 tube([(0, 1.63, 0), (.95, 1.56, 0)], .010, 6).mat(m['ink']),
                 tube([(.95, 1.52, 0), (.95, .97, 0)], .008, 6).mat(m['ink']),
                 rbox(.17, .17, .17, .01, 1).at(.95, .87, 0).mat(m['goldm'])])
def _car_geo():
    m = MATS
    g = [rbox(.42, .13, .20, .03, 2).at(0, .115, 0).mat(m['coralm']),
         rbox(.22, .10, .18, .03, 2).at(-.02, .215, 0).mat(m['window']),
         rbox(.44, .03, .21, .008, 1).at(0, .045, 0).mat(m['steel_d'])]
    for x in (-.14, .14):
        for z in (-.105, .105):
            g.append(cyl(.045, .03, .003, 14).tf(T(x, .045, z) @ RX(math.pi / 2)).mat(m['tyre']))
    return join(g)
def _metro_geo():
    m = MATS
    g = [rbox(1.15, .36, .32, .03, 2).at(0, .30, 0).mat(m['steel']),
         rbox(1.17, .09, .34, .02, 1).at(0, .50, 0).mat(m['turq']),
         rbox(1.05, .11, .335, .01, 1).at(0, .37, 0).mat(m['window']),
         rbox(.20, .10, .30, .01, 1).at(-.38, .09, 0).mat(m['dark']),
         rbox(.20, .10, .30, .01, 1).at(.38, .09, 0).mat(m['dark']),
         sphere(.035, 10, 8).at(.585, .30, .08).mat(m['led_w']),
         sphere(.035, 10, 8).at(.585, .30, -.08).mat(m['led_w'])]
    return join(g)
def _layers_props():
    m = MATS; g = []
    for x, w, h in ((-1.25, .55, .34), (-.35, .48, .30), (.75, .55, .34), (1.45, .48, .30)):
        g.append(house(w, h, .45).at(x, 1.32, -.35))
    g += [rbox(3.6, .09, 1.5, .01, 1).at(0, 1.28, .1).mat(m['asphm']),
          rbox(3.6, 1.15, 1.5, .01, 1).at(0, .62, -.1).mat(m['sandm']),
          cyl(.15, 3.4, .01, 20).tf(T(0, .78, .68) @ RZ(math.pi / 2)).mat(m['turq']),
          rbox(3.6, .50, 1.2, .01, 1).at(0, .28, -.15).mat(m['darkm']),
          rbox(3.6, .03, .05, .004, 1).at(0, .045, .52).mat(m['steel']),
          rbox(3.6, .03, .05, .004, 1).at(0, .045, .66).mat(m['steel'])]
    for x in (-1.0, 0.0, 1.0):
        g.append(cyl(.19, .12, .008, 20).tf(T(x, .78, .68) @ RZ(math.pi / 2)).mat(m['steel_d']))
    for x in (-1.25, -.35, .75, 1.45):
        g.append(cyl(.045, .55, .004, 12).at(x, 1.05, .68).mat(m['turq']))
    for x in (-1.6, 1.6):
        g += [cyl(.02, .72, .003, 10).at(x, 1.68, .55).mat(m['ink']),
              tube([(x, 2.02, .55), (x, 2.06, .68)], .012, 6).mat(m['ink']),
              sphere(.045, 12, 8).at(x, 2.04, .72).mat(m['led_w'])]
    return g
def _brick_props():
    m = MATS; g = []; r = random.Random(4)
    cols = [m['coralm'], m['sandm'], m['cream']]
    for row in range(9):
        y = .12 + row * .145
        for i in range(9):
            x = -1.45 + i * .36 + (.18 if row % 2 else 0)
            if x > 1.6: continue
            g.append(rbox(.33, .12, .14, .008, 1).at(x, y, -.55).mat(cols[(i + row) % 3]))
    g.append(house(.62, .38, .5).at(1.05, 0, .25))
    for i in range(3):
        g.append(rbox(.5, .11, .3, .01, 1).at(-1.15 + (i % 2) * .06, .06 + i * .12, .3).mat(m['coralm']))
    g.append(rbox(3.4, .05, 1.4, .01, 1).at(0, .025, 0).mat(m['concm']))
    return g
def _site_props():
    m = MATS; g = []
    for x in (-1.2, 0.0, 1.2):
        for z in (-.45, .25):
            g.append(rbox(.09, 1.5, .09, .008, 1).at(x, .75, z).mat(m['steel_d']))
    for y in (.5, 1.0, 1.5):
        g.append(rbox(2.8, .08, 1.3, .01, 1).at(0, y, -.1).mat(m['concm']))
    g += [rbox(.7, 1.6, .7, .01, 1).at(-1.35, .8, -.45).mat(m['rival']),
          rbox(3.4, .05, 1.5, .01, 1).at(0, .025, 0).mat(m['sandm'])]
    for x in (-.9, -.45, 0.0):
        g.append(lathe([[(.001, 0), (.09, 0), (.02, .22), (.001, .22)]], 14).at(x, 0, .55).mat(m['coralm']))
    return g
def _dam_props():
    m = MATS
    return [rbox(1.0, 1.7, 1.4, .02, 1).at(-1.55, .85, -.3).mat(m['concm']),
            rbox(1.0, 1.7, 1.4, .02, 1).at(1.55, .85, -.3).mat(m['concm']),
            rbox(2.2, 1.25, .35, .02, 1).at(0, .62, -.45).mat(m['goldm']),
            rbox(2.3, .10, .45, .01, 1).at(0, 1.30, -.45).mat(m['steel_d']),
            rbox(2.0, .06, .9, .01, 1).at(0, 1.18, -.85).mat(m['turq']),
            rbox(1.6, .05, 1.2, .01, 1).at(0, .03, .45).mat(m['turq'])]
def _bridge_props():
    m = MATS; g = [rbox(3.6, .09, .55, .01, 1).at(0, .95, 0).mat(m['concm']),
                   rbox(3.6, .05, 1.4, .01, 1).at(0, .03, 0).mat(m['turq'])]
    for x in (-1.15, 1.15):
        for z in (-.18, .18):
            g.append(rbox(.08, 1.5, .08, .008, 1).at(x, .75, z).mat(m['steel_d']))
        g.append(rbox(.08, .08, .44, .008, 1).at(x, 1.42, 0).mat(m['steel_d']))
    pts = [(-1.8, .98, 0), (-1.5, 1.18, 0), (-1.15, 1.5, 0), (-.5, 1.12, 0), (0, 1.02, 0), (.5, 1.12, 0), (1.15, 1.5, 0), (1.5, 1.18, 0), (1.8, .98, 0)]
    for z in (-.22, .22):
        g.append(tube([(x, y, z) for x, y, _ in pts], .014, 6).mat(m['ink']))
    return g
def _design_props():
    m = MATS; g = []
    for x, h in ((-1.1, 1.5), (0.0, 1.85), (1.1, 1.3)):
        g.append(rbox(.5, h, .5, .01, 1).at(x, h / 2, -.2).mat(m['violetm']))
        y = .25
        while y < h:
            g.append(rbox(.52, .045, .52, .004, 1).at(x, y, -.2).mat(m['white']))
            y += .28
    g.append(rbox(3.4, .05, 1.5, .01, 1).at(0, .025, 0).mat(m['concm']))
    return g
def _water_props():
    m = MATS
    return [cyl(.42, .85, .01, 24).at(-.9, .43, -.2).mat(m['steel']),
            sphere(.42, 20, 10).tf(T(-.9, .85, -.2) @ S(1, .35, 1)).mat(m['steel_d']),
            cyl(.30, .65, .01, 20).at(.75, .33, -.25).mat(m['steel']),
            cyl(.11, 3.0, .008, 16).tf(T(-.1, .35, .28) @ RZ(math.pi / 2)).mat(m['turq']),
            cyl(.07, .8, .005, 12).at(-.9, 1.15, -.2).mat(m['turq']),
            rbox(.5, .35, .4, .01, 1).at(.05, .18, .3).mat(m['rival']),
            rbox(3.4, .05, 1.5, .01, 1).at(0, .025, 0).mat(m['concm'])]
def _data_props():
    m = MATS; g = []
    for i in range(6):
        x = -1.5 + i * .6
        g.append(rbox(.42, 1.35, .25, .01, 1).at(x, .68, -.4).mat(m['rackm']))
        for j in range(4):
            g.append(rbox(.05, .03, .012, .002, 1).at(x - .1 + j * .07, .35 + j * .22, -.265).mat(m['led_g'] if j % 2 else m['led_w']))
    g += [rbox(3.4, .06, .3, .008, 1).at(0, 1.5, -.4).mat(m['steel_d']),
          rbox(3.4, .05, 1.5, .01, 1).at(0, .025, 0).mat(m['concm'])]
    return g
def _land_props():
    m = MATS
    return [rbox(3.2, .22, 1.3, .01, 1).at(0, .11, -.1).mat(m['land1']),
            rbox(3.2, .22, 1.3, .01, 1).at(.08, .33, -.1).mat(m['sandm']),
            rbox(3.2, .22, 1.3, .01, 1).at(-.06, .55, -.1).mat(m['land1']),
            rbox(3.2, .10, 1.3, .01, 1).at(0, .71, -.1).mat(m['concm']),
            cyl(.05, .7, .005, 12).at(1.3, 1.05, -.35).mat(m['steel']),
            sphere(.09, 12, 8).at(1.3, 1.42, -.35).mat(m['led_r'])]
def _symbols_props():
    m = MATS
    return [_faucet_geo().tf(T(-1.35, .25, -.1) @ S(2.4, 2.4, 2.4)),
            rbox(.9, .55, .18, .01, 1).at(-.45, .28, -.2).mat(m['goldm']),
            rbox(.9, .08, .3, .01, 1).at(-.45, .58, -.2).mat(m['steel_d']),
            rbox(.8, .07, .5, .01, 1).at(-.45, .62, -.45).mat(m['turq']),
            _crane_geo().tf(T(.45, 0, -.15) @ S(.85, .85, .85)),
            rbox(3.4, .05, 1.5, .01, 1).at(0, .025, 0).mat(m['concm'])]
def _dry_props():
    m = MATS
    return [rbox(3.4, 2.0, .08, .01, 1).at(0, 1.0, -.7).mat(m['wallm']),
            _faucet_geo().tf(T(-.7, .35, .15) @ S(3.0, 3.0, 3.0)),
            rbox(1.15, .18, .6, .02, 1).at(-.7, .18, .25).mat(m['steel']),
            rbox(.95, .05, .45, .01, 1).at(-.7, .28, .25).mat(m['darkm']),
            rbox(.6, 1.1, .4, .01, 1).at(1.25, .55, -.3).mat(m['wallm']),
            rbox(.3, .35, .03, .005, 1).at(1.25, .75, -.09).mat(m['darkm'])]
def build():
    global usa
    _core.INKK = .35
    build_library(); build_gis(); build_data(); build_city()
    m = mat
    m('turq', TURQ, rough=3); m('goldm', GOLD, rough=3); m('coralm', CORAL, rough=3)
    m('greenm', GREEN, rough=3); m('violetm', VIOLET, rough=3)
    m('asphm', '#2E4A66', rough=5); m('sandm', '#E8C88A', rough=5); m('concm', '#7FB6D9', rough=4)
    m('darkm', '#10191D', rough=4); m('rackm', '#22344E', rough=3); m('land1', '#3E9B6B', rough=5)
    m('wallm', '#35648F', rough=5)
    rich('faucet1', _faucet_geo()); rich('crane1', _crane_geo()); rich('car1', _car_geo()); rich('metro1', _metro_geo())
    B = _kit.BUILD
    B['layers'] = lambda: bay('layers', '#14507A', '#1B6CA8', _layers_props(), light='#FFF3E2', k=1.25)
    B['brick'] = lambda: bay('brick', '#1B6CA8', '#2E8BC7', _brick_props(), light='#FFF1D8', k=1.4)
    B['site'] = lambda: bay('site', '#14507A', '#1B6CA8', _site_props(), light='#FFF3E2', k=1.3)
    B['dam'] = lambda: bay('dam', '#1B6CA8', '#2E8BC7', _dam_props(), light='#FFF1D8', k=1.35)
    B['bridge'] = lambda: bay('bridge', '#14507A', '#1B6CA8', _bridge_props(), light='#FFF3E2', k=1.3)
    B['design'] = lambda: bay('design', '#274E7D', '#35648F', _design_props(), light='#F3F6FF', k=1.35)
    B['waterp'] = lambda: bay('waterp', '#0E4A6E', '#17648F', _water_props(), light='#FFEFD9', k=1.4)
    B['data'] = lambda: bay('data', '#0E4A6E', '#17648F', _data_props(), light='#EAF2FF', k=1.25)
    B['landfill'] = lambda: bay('landfill', '#146B6B', '#1E8A7A', _land_props(), light='#FFF6E6', k=1.3)
    B['symbols'] = lambda: bay('symbols', '#0E4A6E', '#17648F', _symbols_props(), light='#FFEFD9', k=1.4)
    B['dry'] = lambda: bay('dry', '#274E7D', '#35648F', _dry_props(), light='#F3F6FF', k=1.1)
    usa = Map('usa', -98, 39, 4500, w=3.4, h=2.13, names=0, towns=False)
chapter(A(1) - .1, 1); chapter(A(8) - .1, 2); chapter(A(69) - .1, 3)
chapter(A(129) - .1, 4); chapter(A(203) - .1, 5)
def _bay(t, a, b, name, eye=(0, 1.12, 3.35), at=(0, .72, -.15)):
    # Owner order 2027-01-01: FLAT frontal is the origin style. Camera faces the
    # stage straight-on, centred on the hero (no side/off-centre focal, no deep
    # perspective push). Only a tiny centred breathing drift, never a push-in.
    ex, ey, ez = 0., max(eye[1], 1.02), max(eye[2], 3.35)
    k = eio(t, a, b); drift = .015 * math.sin(t * .7)
    return bv(name, drift, ey, ez, 0., at[1], at[2], 36)
def _street(t, a, b):
    # Flat frontal, centred: hero (truck/street) in the middle of frame, no side focal.
    return cam('street', (0., 1.55, 6.2), (0., .85, .1), 36, dof=6)
def _crane(v, t, x, y, z, ry):
    v.add(D['crane1'], T(x, y, z) @ RY(ry) @ RZ(.015 * math.sin(t * .9)) @ S(1.0))
@shot(-PRE, A(3) - .25, 'cut')
def s01(t):
    v = usa.view(-98, 39, 3.3, 0, 80, 36)
    usa.dots(v, t, A(1), Z(2), [NYC, (-87.63, 41.88), (-118.24, 34.05), HOU, (-75.17, 39.95), (-122.42, 37.77)], col=TURQ, r=3.4)
    say(v, t, 1, ['قبل أن تستيقظ أمريكا، تُفتح *الحنفية*'], 1800, 220, b=Z(1) + .5, size=66)
    say(v, t, 2, ['يخرج الماء في الحال. *نظيفًا وباردًا*'], 1800, 340, size=62)
    source(v, t, -PRE, Z(2) + .3, 'شبكات أمريكا'); return v
@shot(A(3) - .25, A(6) - .25, 'push', .5)
def s02(t):
    v = _bay(t, A(3), A(5), 'layers', eye=(0, 1.25, 3.5), at=(0, .78, 0))
    obj(v, 'truck', lerp(-2.0, 2.0, seg(t, A(4), Z(4))), 1.32, .35, s=1.15)
    obj(v, 'metro1', lerp(2.0, -2.0, seg(t, A(5), Z(5))), .05, .58, ry=math.pi, s=1.5, sh=0)
    say(v, t, 3, ['وينطفئ *مصباح الشارع* مع أول ضوء'], 1800, 260, size=64)
    say(v, t, 4, ['وتمر *شاحنة النفايات* في الشارع الهادئ'], 1800, 400, size=64)
    say(v, t, 5, ['وتحت الأرض، يتحرك *قطار المترو*'], 1800, 540, size=64)
    return v
@shot(A(6) - .25, A(8) - .25, 'iris', .6, c=(.5, .5))
def s03(t):
    v = usa.view(-98, 39, 3.3, 0, 80, 36)
    usa.dots(v, t, A(6), Z(7), [NYC, OMA, HOU, DAL, PHX, (-87.63, 41.88)], col=GOLD, r=3.2)
    say(v, t, 6, ['وكل هذا يحدث في الليل، في *صمتٍ تام*'], 1800, 240, b=Z(6) + .4, size=64)
    say(v, t, 7, ['فمن يدير *شبكات أمريكا* كل يوم؟'], 1800, 380, size=70)
    source(v, t, A(6), A(8), 'شبكات أمريكا'); return v
@shot(A(8) - .25, A(10) - .25, 'slab', .6)
def s04(t):
    v = _bay(t, A(8), A(9), 'brick', eye=(0, 1.05, 3.2), at=(0, .68, -.2))
    say(v, t, 8, ['هذه الشبكات لم تولد مع *المدينة الحديثة*'], 1800, 240, b=Z(8) + .4, size=62)
    say(v, t, 9, ['بدأت *بحجر طوب*'], 1800, 360, size=66)
    return v
@shot(A(10) - .25, A(16) - .25, 'cut')
def s05(t):
    v = usa.view(*OMA, 2.9, 0, 80, 36)
    usa.spot(v, t, A(10), *OMA, col=CORAL, r=9)
    usa.name(v, t, A(10) + .2, Z(15) + .4, *OMA, 'أوماها', 'كيويت 1884', dx=260, dy=-150, size=50)
    years(v, t, A(10), A(11), ['1884'], 0, 0, y=760, size=140)
    say(v, t, 11, ['كان أخوان يضعان الطوب. اسمهما *كيويت*'], 1800, 220, b=Z(11) + .4, size=60)
    say(v, t, 14, ['اليوم، كيويت من *أكبر شركات البناء* في أمريكا'], 1800, 340, b=Z(14) + .4, size=60)
    say(v, t, 15, ['وهي *مملوكة لموظفيها* لا لعائلةٍ واحدة'], 1800, 460, size=60)
    source(v, t, A(10), A(16), 'كيويت'); return v
@shot(A(16) - .25, A(20) - .25, 'slab', .6)
def s06(t):
    v = _bay(t, A(16), A(19), 'brick', eye=(.3, 1.05, 3.1), at=(0, .68, -.2))
    _crane(v, t, 1.35, 0, .35, -.5)
    years(v, t, A(16), A(17), ['1898'], 0, 0, y=430, size=170)
    say(v, t, 18, ['اسمه *وارن بيكتل*'], 1800, 640, b=Z(18) + .4, size=64)
    say(v, t, 19, ['أسس شركةً صغيرة. وبقيت *عائليةً* من بعده'], 1800, 760, size=60)
    source(v, t, A(16), A(20), 'بيكتل'); return v
@shot(A(20) - .25, A(26) - .25, 'push', .5)
def s07(t):
    v = _bay(t, A(20), A(25), 'site', eye=(0, 1.15, 3.4), at=(0, .75, -.1))
    _crane(v, t, 1.3, 0, .4, -.4)
    count(v, t, A(24), Z(24), 0, 50000, 1800, 300, 170, 'موظف')
    say(v, t, 20, ['يقودها *الجيل الخامس* من العائلة نفسها'], 1800, 620, b=Z(20) + .4, size=60)
    say(v, t, 21, ['لم تدخل بيكتل *البورصة* أبدًا'], 1800, 740, size=62)
    source(v, t, A(20), A(26), 'بيكتل'); return v
@shot(A(26) - .25, A(30) - .25, 'cut')
def s08(t):
    v = usa.view(*NYC, 2.9, 0, 80, 36)
    usa.spot(v, t, A(26), *NYC, col=CORAL, r=9)
    usa.name(v, t, A(26) + .2, Z(29) + .4, *NYC, 'نيويورك', 'ترنر 1902', dx=260, dy=-150, size=50)
    years(v, t, A(26), A(27), ['1902'], 0, 0, y=760, size=140)
    say(v, t, 27, ['أسس *هنري ترنر* شركةً للبناء'], 1800, 220, b=Z(27) + .4, size=62)
    say(v, t, 29, ['وصارت *أكبر مقاولٍ عام* في أمريكا'], 1800, 340, size=62)
    source(v, t, A(26), A(30), 'ترنر'); return v
@shot(A(30) - .25, A(37) - .25, 'slab', .6)
def s09(t):
    v = usa.view(*SA, 2.9, 0, 80, 36)
    usa.spot(v, t, A(30), *SA, col=CORAL, r=9)
    usa.name(v, t, A(30) + .2, Z(36) + .4, *SA, 'سانتا آنا', 'كاليفورنيا', dx=260, dy=-150, size=48)
    years(v, t, A(30), A(31), ['1912'], 0, 0, y=760, size=140)
    say(v, t, 31, ['أسس *جون فليور* شركةً للبناء'], 1800, 220, b=Z(31) + .4, size=62)
    say(v, t, 34, ['رهنت *عائلة فليور بيوتها*'], 1800, 340, b=Z(34) + .4, size=62)
    say(v, t, 35, ['لتدفع *رواتب عمالها* ولم تتركهم'], 1800, 460, size=62)
    source(v, t, A(30), A(37), 'فلور'); return v
@shot(A(37) - .25, A(43) - .25, 'cut')
def s10(t):
    v = usa.view(*HOV, 2.9, 0, 80, 36)
    usa.spot(v, t, A(40), *HOV, col=GOLD, r=9)
    usa.name(v, t, A(40) + .2, Z(42) + .4, *HOV, 'سد هوفر', 'نهر كولورادو', dx=260, dy=-150, size=50)
    years(v, t, A(37), A(38), ['1931'], 0, 0, y=760, size=140)
    say(v, t, 40, ['وعلى نهر كولورادو، بين *نيفادا وأريزونا*'], 1800, 220, b=Z(40) + .4, size=60)
    say(v, t, 42, ['وقررت أمريكا أن تبني فيه *سدًّا ضخمًا*'], 1800, 340, size=62)
    source(v, t, A(37), A(43), 'سد هوفر'); return v
@shot(A(43) - .25, A(45) - .25, 'push', .5)
def s11(t):
    v = usa.view(*HOV, 2.9, 0, 80, 36)
    usa.dots(v, t, A(43), Z(44), [HOV, (-114.5, 36.3), (-115.0, 35.7), (-114.3, 35.8), (-114.9, 36.4), (-114.6, 35.9)], col=GOLD, r=4)
    say(v, t, 43, ['اتحدت *ست شركاتٍ* لبناء السد'], 1800, 240, b=Z(43) + .4, size=64)
    say(v, t, 44, ['وكانت *بيكتل* واحدةً منها'], 1800, 360, size=64)
    source(v, t, A(43), A(45), 'سد هوفر'); return v
@shot(A(45) - .25, A(47) - .25, 'cut')
def s12(t):
    v = usa.view(*HOV, 2.9, 0, 80, 36)
    money(v, t, A(45), Z(45), 49, 1800, 300, 180, unit='مليون دولار', cur='$', out=Z(45) + .3)
    money(v, t, A(46), Z(46), 860, 1800, 560, 160, unit='مليون دولار اليوم', cur='$', out=Z(46) + .4)
    source(v, t, A(45), A(47), 'سد هوفر'); return v
@shot(A(47) - .25, A(52) - .25, 'slab', .6)
def s13(t):
    v = usa.view(*HOV, 2.9, 0, 80, 36)
    stat(v, t, A(48), Z(48), '726', 'قدمًا ارتفاع السد', 1800, 300, size=150, col=GOLD)
    stat(v, t, A(49), Z(49), '1244', 'قدمًا طوله عند القمة', 1800, 560, size=150, col=GOLD)
    say(v, t, 50, ['انتهى السد *قبل موعده بسنتين*'], 1800, 800, size=60)
    source(v, t, A(47), A(52), 'سد هوفر'); return v
@shot(A(52) - .25, A(57) - .25, 'cut')
def s14(t):
    v = _bay(t, A(52), A(56), 'dam', eye=(0, 1.15, 3.4), at=(0, .75, -.2))
    _crane(v, t, -1.3, 1.35, -.1, .5)
    say(v, t, 52, ['قال المشككون وقتها: هذا *السد لن يُبنى*'], 1800, 260, b=Z(52) + .4, size=60)
    say(v, t, 54, ['لكن *التحالف* تحرك بجرأة'], 1800, 400, b=Z(54) + .4, size=62)
    say(v, t, 56, ['وخرج من السد *درسٌ* ما زال يُدرَّس'], 1800, 540, size=62)
    return v
@shot(A(57) - .25, A(61) - .25, 'push', .5)
def s15(t):
    v = usa.view(*HOV, 2.9, 0, 80, 36)
    usa.spot(v, t, A(57), *HOV, col=GOLD, r=9)
    say(v, t, 57, ['واليوم، ما زال يولّد *كهرباء* لملايين الناس'], 1800, 240, b=Z(57) + .4, size=60)
    say(v, t, 59, ['المشروع الضخم لا يبنيه *مقاولٌ واحد*'], 1800, 360, b=Z(59) + .4, size=62)
    say(v, t, 60, ['يحتاج *تحالف شركات* ونظامًا واحدًا يديره'], 1800, 480, size=60)
    source(v, t, A(57), A(61), 'سد هوفر'); return v
@shot(A(61) - .25, A(64) - .25, 'whip', .45)
def s16(t):
    v = usa.view(-122.35, 37.8, 2.9, 0, 80, 36)
    usa.route(v, t, A(62), Z(63), [BAYW, (-122.35, 37.82), BAYE], col=TURQ, w=6)
    usa.spot(v, t, A(62), *BAYW, col=TURQ, r=8); usa.spot(v, t, A(62), *BAYE, col=TURQ, r=8)
    say(v, t, 62, ['بنت *جسر الخليج* بين سان فرانسيسكو وأوكلاند'], 1800, 240, b=Z(62) + .4, size=60)
    say(v, t, 63, ['وكان وقتها *أطول جسرٍ في العالم*'], 1800, 360, size=62)
    source(v, t, A(61), A(64), 'بيكتل'); return v
@shot(A(64) - .25, A(69) - .25, 'cut')
def s17(t):
    v = _bay(t, A(64), A(68), 'bridge', eye=(0, 1.2, 3.4), at=(0, .8, 0))
    obj(v, 'car1', lerp(-1.9, 1.9, seg(t, A(64), A(68))), 1.0, .13, s=1.6, sh=0)
    obj(v, 'car1', lerp(1.9, -1.9, seg(t, A(65), A(68))), 1.0, -.13, ry=math.pi, s=1.6, sh=0)
    say(v, t, 65, ['وكل يومٍ يعبره *مئات آلاف السيارات*'], 1800, 260, b=Z(65) + .4, size=62)
    say(v, t, 67, ['هذا هو *عمل هذه الشركات*'], 1800, 400, b=Z(67) + .4, size=64)
    say(v, t, 68, ['تبني ما يُعبر كل يوم. *ولا يظهر اسمها*'], 1800, 540, size=62)
    return v
@shot(A(69) - .25, A(74) - .25, 'slab', .6)
def s18(t):
    v = usa.view(-98, 39, 3.2, 0, 80, 36)
    usa.route(v, t, A(71), Z(73), [(-122.4, 37.8), (-105, 39.7), (-87.6, 41.9), (-74, 40.7)], col=CORAL, w=5)
    years(v, t, A(70), A(71), ['1956'], 0, 0, y=760, size=140)
    count(v, t, A(72), Z(72), 0, 41000, 1800, 300, 170, 'ميل')
    say(v, t, 71, ['أذن *قانونٌ أمريكي* ببناء الطرق السريعة'], 1800, 580, b=Z(71) + .4, size=60)
    say(v, t, 73, ['وكان *أكبر مشروع أشغالٍ* في تاريخ أمريكا وقتها'], 1800, 700, size=58)
    source(v, t, A(69), A(74), 'قانون الطرق السريعة 1956'); return v
@shot(A(74) - .25, A(80) - .25, 'cut')
def s19(t):
    v = usa.view(-98, 39, 3.2, 0, 80, 36)
    usa.spot(v, t, A(74), *OMA, col=CORAL, r=8); usa.spot(v, t, A(76), *GAR, col=CORAL, r=8); usa.spot(v, t, A(77), *FRI, col=CORAL, r=8)
    say(v, t, 74, ['وكانت *كيويت* من كبار بناة هذه الطرق'], 1800, 240, b=Z(74) + .4, size=62)
    say(v, t, 76, ['*سد غاريسون* في داكوتا الشمالية'], 1800, 360, b=Z(76) + .4, size=62)
    say(v, t, 78, ['وبدأت أصلًا *بأعمال حجرٍ صغيرة* في أوماها'], 1800, 480, size=60)
    source(v, t, A(74), A(80), 'كيويت'); return v
@shot(A(80) - .25, A(85) - .25, 'push', .5)
def s20(t):
    v = _bay(t, A(80), A(84), 'dam', eye=(.2, 1.15, 3.4), at=(0, .75, -.2))
    _crane(v, t, 1.3, 1.35, -.1, -.5)
    years(v, t, A(80), A(81), ['1955'], 0, 0, y=430, size=170)
    say(v, t, 81, ['كان *ستيف بيكتل* حاضرًا. ابن مؤسس الشركة'], 1800, 640, b=Z(81) + .4, size=60)
    say(v, t, 83, ['تحتاج من *يصمّمها* أولًا'], 1800, 760, size=62)
    source(v, t, A(80), A(85), 'بيكتل'); return v
@shot(A(85) - .25, A(88) - .25, 'slab', .6)
def s21(t):
    v = _bay(t, A(85), A(87), 'layers', eye=(0, 1.25, 3.5), at=(0, .78, 0))
    steps(v, t, [('التصميم', W(86, 'التصميم.')), ('البناء', W(105, 'البناء.')), ('التشغيل', W(129, 'التشغيل'))], 1750, 300, gap=120, out=A(88) - .3)
    say(v, t, 85, ['وهنا انقسم العمل في أمريكا إلى *ثلاثة أدوار*'], 1800, 180, size=58)
    return v
@shot(A(88) - .25, A(96) - .25, 'cut')
def s22(t):
    v = _bay(t, A(88), A(95), 'design', eye=(0, 1.15, 3.4), at=(0, .8, -.1))
    money(v, t, A(88), Z(88), 16, 1800, 300, 170, unit='مليار دولار', cur='$', out=Z(88) + .3)
    count(v, t, A(92), Z(92), 0, 14000, 1800, 540, 160, 'موظف')
    money(v, t, A(94), Z(94), 7, 1800, 760, 150, unit='مليارات دولار', cur='$', out=Z(94) + .4)
    source(v, t, A(88), A(96), 'إيكوم 2025'); return v
@shot(A(96) - .25, A(104) - .25, 'slab', .6)
def s23(t):
    v = _bay(t, A(96), A(103), 'design', eye=(.2, 1.15, 3.4), at=(0, .8, -.1))
    count(v, t, A(99), Z(99), 0, 13000, 1800, 300, 170, 'موظف')
    say(v, t, 103, ['كلها ترسم. وقلةٌ منها *تنفّذ بنفسها*'], 1800, 580, size=62)
    source(v, t, A(96), A(104), 'بلاك آند فيتش'); return v
@shot(A(104) - .25, A(110) - .25, 'cut')
def s24(t):
    v = _bay(t, A(104), A(109), 'site', eye=(0, 1.15, 3.4), at=(0, .75, -.1))
    _crane(v, t, 1.3, 0, .4, -.4)
    say(v, t, 106, ['*ترنر الأولى* في قائمة أكبر مقاولين أمريكا'], 1800, 220, b=Z(106) + .4, size=62)
    money(v, t, A(107), Z(107), 29, 1800, 380, 180, unit='مليار دولار', cur='$', out=Z(107) + .3)
    money(v, t, A(108), Z(108), 44, 1800, 640, 160, unit='مليار دولار', cur='$', out=Z(108) + .4)
    source(v, t, A(104), A(110), 'ترنر 2025'); return v
@shot(A(110) - .25, A(117) - .25, 'push', .5)
def s25(t):
    v = _bay(t, A(110), A(116), 'site', eye=(.2, 1.15, 3.4), at=(0, .75, -.1))
    _crane(v, t, -1.3, 0, .4, .4)
    count(v, t, A(109), Z(109), 0, 15000, 1800, 300, 170, 'موظف')
    say(v, t, 112, ['وهناك *كلارك كونستركشن* أمريكية منذ عام ألفٍ وتسعمئةٍ وستة'], 1800, 580, b=Z(112) + .4, size=56)
    say(v, t, 115, ['وهي *شركةٌ خاصةٌ أمريكية*'], 1800, 700, size=62)
    source(v, t, A(110), A(117), 'ترنر 2025'); return v
@shot(A(117) - .25, A(124) - .25, 'slab', .6)
def s26(t):
    v = _bay(t, A(117), A(123), 'site', eye=(0, 1.15, 3.4), at=(0, .75, -.1))
    _crane(v, t, 1.3, 0, .4, -.4)
    money(v, t, A(119), Z(119), 20, 1800, 280, 170, unit='مليار دولار', cur='$', out=Z(119) + .3)
    count(v, t, A(120), Z(120), 0, 50000, 1800, 520, 160, 'موظف')
    money(v, t, A(122), Z(122), 18, 1800, 740, 150, unit='مليار دولار', cur='$', out=Z(122) + .3)
    source(v, t, A(117), A(124), 'بيكتل 2024'); return v
@shot(A(124) - .25, A(129) - .25, 'cut')
def s27(t):
    v = _bay(t, A(124), A(128), 'site', eye=(.2, 1.15, 3.4), at=(0, .75, -.1))
    _crane(v, t, -1.3, 0, .4, .4)
    money(v, t, A(125), Z(125), 16, 1800, 300, 170, unit='مليار دولار', cur='$', out=Z(125) + .3)
    money(v, t, A(127), Z(127), 600, 1800, 560, 160, unit='مليار دولار', cur='$', out=Z(127) + .4)
    source(v, t, A(124), A(129), 'فلور 2024'); return v
@shot(A(129) - .25, A(139) - .25, 'push', .5)
def s28(t):
    v = _bay(t, A(129), A(138), 'waterp', eye=(0, 1.1, 3.3), at=(0, .65, -.1))
    count(v, t, A(132), Z(132), 0, 14, 1800, 300, 180, 'مليون إنسان')
    count(v, t, A(134), Z(134), 0, 7000, 1800, 560, 160, 'موظف فقط')
    say(v, t, 135, ['سبعة آلاف يديرون ماء *أربعة عشر مليون إنسان*'], 1800, 780, size=58)
    source(v, t, A(129), A(139), 'أميريكان ووتر'); return v
@shot(A(139) - .25, A(144) - .25, 'cut')
def s29(t):
    v = _bay(t, A(139), A(143), 'layers', eye=(0, 1.25, 3.5), at=(0, .78, 0))
    count(v, t, A(140), Z(140), 0, 5, 1800, 320, 180, 'ملايين إنسان')
    say(v, t, 142, ['شركتان فقط للماء. وأمريكا كلها *تتشابك أنابيبها*'], 1800, 600, size=60)
    source(v, t, A(139), A(144), 'إسنشال يوتيليتيز'); return v
@shot(A(144) - .25, A(153) - .25, 'slab', .6)
def s30(t):
    v = _street(t, A(144), A(152))
    obj(v, 'truck', lerp(-3.2, 3.2, seg(t, A(146), A(152))), 0, 2.0, s=1.7)
    obj(v, 'truck', lerp(3.2, -3.2, seg(t, A(149), A(152))), 0, 2.55, ry=math.pi, s=1.7)
    say(v, t, 144, ['وشركة *دبليو إم* هي أكبر شركة نفاياتٍ في أمريكا'], 1800, 240, b=Z(144) + .4, size=58)
    say(v, t, 146, ['عندها *عشرات آلاف الشاحنات*'], 1800, 360, b=Z(146) + .4, size=62)
    say(v, t, 149, ['ولا تُرى إلا *لحظة مرورها*'], 1800, 480, b=Z(149) + .4, size=62)
    say(v, t, 151, ['ومنافسها الكبير *ريبابليك سيرفيسز*'], 1800, 600, size=62)
    source(v, t, A(144), A(153), 'دبليو إم'); return v
@shot(A(153) - .25, A(160) - .25, 'iris', .6, c=(.5, .5))
def s31(t):
    v = _bay(t, A(153), A(159), 'layers', eye=(0, 1.25, 3.5), at=(0, .78, 0))
    obj(v, 'truck', lerp(-1.8, 1.8, seg(t, A(153), A(159))), 1.32, .35, s=1.15)
    steps(v, t, [('تصميمٌ يرسم', W(154, 'تصميمٌ')), ('بناءٌ ينفّذ', W(154, 'وبناءٌ')), ('تشغيلٌ لا يتوقف', W(154, 'وتشغيلٌ'))], 1750, 280, gap=120, out=A(160) - .3)
    say(v, t, 154, ['*تصميمٌ* يرسم. وبناءٌ ينفّذ. وتشغيلٌ لا يتوقف'], 1800, 180, size=58)
    say(v, t, 158, ['نفس الأنابيب. ونفس الشاحنات'], 1800, 660, size=62)
    return v
@shot(A(160) - .25, A(172) - .25, 'cut')
def s32(t):
    v = _bay(t, A(160), A(171), 'layers', eye=(0, .95, 3.2), at=(0, .72, .1))
    obj(v, 'truck', lerp(-1.8, 1.8, seg(t, A(160), A(171))), 1.32, .35, s=1.15)
    say(v, t, 161, ['وتحت الشارع *طبقة ماء*'], 1800, 240, b=Z(161) + .4, size=64)
    say(v, t, 164, ['وأنابيب توصله إلى *كل بيت*'], 1800, 380, b=Z(164) + .4, size=62)
    say(v, t, 169, ['الصمت هنا هو *النجاح نفسه*'], 1800, 520, b=Z(169) + .4, size=64)
    say(v, t, 171, ['وحين تتوقف. *يشعر بها الجميع* في ساعة'], 1800, 660, size=60)
    return v
@shot(A(172) - .25, A(180) - .25, 'push', .5)
def s33(t):
    v = usa.view(-98, 39, 3.2, 0, 80, 36)
    usa.spot(v, t, A(175), *BATH, col=GOLD, r=8); usa.spot(v, t, A(172), *HOV, col=GOLD, r=8)
    count(v, t, A(179), Z(179), 0, 3000, 1800, 300, 170, 'ميجاواط')
    say(v, t, 178, ['كأنه *أكبر بطاريةٍ* في العالم'], 1800, 580, size=62)
    source(v, t, A(172), A(180), 'باث كاونتي'); return v
@shot(A(180) - .25, A(187) - .25, 'slab', .6)
def s34(t):
    v = _bay(t, A(180), A(186), 'data', eye=(0, 1.15, 3.4), at=(0, .75, -.1))
    say(v, t, 182, ['*ومراكز بياناتٍ* ضخمة'], 1800, 240, b=Z(182) + .4, size=64)
    stat(v, t, A(185), Z(185), '70%', 'من زيادة إنفاق الإنشاء الخاص', 1800, 400, size=160, col=CORAL)
    years(v, t, A(186), Z(186), ['2024', '2025'], 0, 1, y=760, size=130)
    source(v, t, A(180), A(187), 'مراكز البيانات 2025'); return v
@shot(A(187) - .25, A(199) - .25, 'cut')
def s35(t):
    v = _bay(t, A(187), A(198), 'landfill', eye=(0, 1.15, 3.4), at=(0, .7, -.1))
    obj(v, 'truck', lerp(-1.6, 1.6, seg(t, A(188), A(197))), .76, .25, s=1.3)
    say(v, t, 188, ['*شاحنةٌ* تجمع. ومصنعٌ يفرز'], 1800, 220, b=Z(188) + .4, size=62)
    stat(v, t, A(190), Z(190), '12%', 'من النفايات تُحرق فتولّد طاقة', 1800, 380, size=140, col=GREEN)
    stat(v, t, A(191), Z(191), '50%', 'من النفايات يُدفن في المكبات', 1800, 600, size=140, col=GREEN)
    say(v, t, 197, ['له طبقات وبطانات *ومراقبة للغاز والماء*'], 1800, 800, size=58)
    return v
@shot(A(199) - .25, A(203) - .25, 'iris', .6, c=(.5, .5))
def s36(t):
    v = _bay(t, A(199), A(202), 'symbols', eye=(0, 1.1, 3.4), at=(0, .7, -.1))
    obj(v, 'truck', 1.35, 0, .3, ry=-.25, s=1.35)
    say(v, t, 199, ['الماء *فيروزيٌّ* ورمزه الصنبور'], 1800, 220, b=Z(199) + .3, size=62, col=TURQ)
    say(v, t, 200, ['والطاقة *ذهبيةٌ* ورمزها السد'], 1800, 340, b=Z(200) + .3, size=62, col=GOLD)
    say(v, t, 201, ['والبناء *مرجانيٌّ* ورمزه الرافعة'], 1800, 460, b=Z(201) + .3, size=62, col=CORAL)
    say(v, t, 202, ['والنفايات *خضراء* ورمزها الشاحنة'], 1800, 580, size=62, col=GREEN)
    return v
@shot(A(203) - .25, A(210) - .25, 'cut')
def s37(t):
    v = _bay(t, A(203), A(209), 'site', eye=(0, 1.15, 3.4), at=(0, .75, -.1))
    _crane(v, t, 1.3, 0, .4, -.4)
    years(v, t, A(205), A(206), ['2025'], 0, 0, y=430, size=170)
    stat(v, t, A(206), Z(207), 'جيم', 'الدرجة العامة', 1800, 620, size=170, col=GOLD)
    say(v, t, 207, ['وهي *أعلى درجةٍ* منذ بدأ التقييم عام ألفٍ وتسعمئةٍ وثمانيةٍ وتسعين'], 1800, 820, size=54)
    source(v, t, A(203), A(210), 'تقرير المهندسين الأمريكيين 2025'); return v
@shot(A(210) - .25, A(217) - .25, 'slab', .6)
def s38(t):
    v = _bay(t, A(210), A(216), 'layers', eye=(0, 1.25, 3.5), at=(0, .78, 0))
    steps(v, t, [('الطرق — دال زائد', W(210, 'دال')), ('ماء الشرب — جيم ناقص', W(211, 'جيم')), ('الصرف — دال زائد', W(212, 'دال')), ('الطاقة والسدود — دال زائد', W(213, 'دال')), ('العواصف والعبور العام — دال', W(214, 'دال.'))], 1750, 240, gap=100, out=A(217) - .3)
    say(v, t, 215, ['الموانئ والسكك الحديدية في *الأعلى*'], 1800, 180, size=60)
    source(v, t, A(210), A(217), 'تقرير المهندسين الأمريكيين 2025'); return v
@shot(A(217) - .25, A(226) - .25, 'push', .5)
def s39(t):
    v = _bay(t, A(217), A(225), 'site', eye=(0, 1.15, 3.4), at=(0, .75, -.1))
    _crane(v, t, -1.3, 0, .4, .4)
    stat(v, t, A(218), Z(219), '3.6', 'تريليون دولار — الفجوة لعشر سنوات', 1800, 280, size=180, col=GOLD)
    count(v, t, A(221), Z(221), 0, 60000, 1800, 560, 160, 'مشروع موّلها قانون البنية')
    say(v, t, 225, ['بقرارٍ *فيدرالي* صدر عام ألفين وأربعةٍ وعشرين'], 1800, 800, size=58)
    source(v, t, A(217), A(226), 'تقرير المهندسين الأمريكيين 2025'); return v
@shot(A(226) - .25, A(233) - .25, 'cut')
def s40(t):
    v = _bay(t, A(226), A(232), 'dry', eye=(0, 1.1, 3.3), at=(0, .7, 0))
    say(v, t, 227, ['*حنفيةٌ جافةٌ* في كل بيت'], 1800, 240, b=Z(227) + .4, size=64)
    say(v, t, 229, ['ونفاياتٌ متراكمةٌ بلا *طريقٍ تذهب إليه*'], 1800, 380, b=Z(229) + .4, size=60)
    say(v, t, 231, ['هذا هو *الخوف الحقيقي*'], 1800, 520, size=64)
    return v
@shot(A(233) - .25, A(246) - .25, 'push', .5)
def s41(t):
    v = usa.view(-98, 39, 3.1, 0, 80, 36)
    usa.dots(v, t, A(233), Z(245), [NYC, OMA, HOU, DAL, PHX, (-87.63, 41.88), (-122.42, 37.77), BATH], col=TURQ, r=3.2)
    say(v, t, 233, ['لكن الشبكة لا تتوقف. لأن من يديرها *لا ينام*'], 1800, 240, b=Z(233) + .4, size=60)
    say(v, t, 240, ['بفضل الله، تعود *الحنفية* كل صباح'], 1800, 380, b=Z(240) + .4, size=62)
    say(v, t, 243, ['ومشغّلون لم *يتوقفوا ساعة*'], 1800, 520, b=Z(243) + .4, size=62)
    say(v, t, 245, ['أربعة أنظمة. تعمل كأنها *نظامٌ واحد*'], 1800, 660, size=60)
    source(v, t, A(233), A(246), 'شبكات أمريكا'); return v
@shot(A(246) - .25, A(254) - .25, 'iris', .6, c=(.5, .5))
def s42(t):
    v = usa.view(-98, 39, 3.3, 0, 80, 36)
    usa.dots(v, t, A(246), Z(253), [NYC, OMA, HOU, DAL, PHX, (-87.63, 41.88)], col=GOLD, r=3.2)
    say(v, t, 248, ['من يدير *شبكات أمريكا* كل يوم؟'], 1800, 240, b=Z(248) + .4, size=68)
    say(v, t, 249, ['شركاتٌ *تصمّم وتبني وتشغّل*'], 1800, 380, b=Z(249) + .4, size=64)
    say(v, t, 252, ['بعضها عمره أكثر من *مئةٍ وأربعين سنة*'], 1800, 520, size=60)
    source(v, t, A(246), A(254), 'شبكات أمريكا'); return v
@shot(A(254) - .25, Z(260) + 1.2, 'cut')
def s43(t):
    v = _street(t, A(254), Z(260))
    obj(v, 'truck', lerp(-3.2, 3.2, seg(t, A(254), Z(258))), 0, 2.0, s=1.7)
    say(v, t, 254, ['لا تظهر لأنها *تحت الأرض وفوقها وحولها*'], 1800, 220, b=Z(254) + .4, size=58)
    say(v, t, 258, ['وهي ستظل تعمل في الليل، *بلا توقف*'], 1800, 360, b=Z(258) + .4, size=62)
    say(v, t, 259, ['كما *بدأنا* تمامًا'], 1800, 500, b=Z(259) + .4, size=64)
    say(v, t, 260, ['إن أعجبك الفيلم فضع *لايك واشترك* في القناة'], 1800, 640, size=64)
    return v
def thumb(t):
    v = cam('street', (0., 1.55, 6.2), (0., .85, .1), 36, exposure=1.3)
    obj(v, 'truck', .8, 0, 2.0, ry=-.15, s=2.0)
    scrim(v, 'r', .62, .6)
    put(v, 'من يدير شبكات أمريكا', 1820, 300, 170, halo=.8, wt='k')
    put(v, 'كل يوم؟', 1820, 540, 220, HERO_T, halo=.8, wt='k')
    put(v, 'شركات تعمل في الليل بصمت', 1820, 790, 110, PAPER, halo=.8, wt='s')
    return v
