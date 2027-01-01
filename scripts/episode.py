"""Saudi Fund for Development — v2 radical rebuild: 87 scenes on the SAME voice/text.
Scenario: scenario-v2.md. Maps from above (down=78-84), printed names OFF (names=0),
our own big names only, routes/dots/bars/plates actually used, picture before number,
one idea per scene, grain lowered (core.INKK=.35 set in build). All times from voice A/Z/W."""
from data import *
import core as _core
W = TM.W
SRC = 'صندوق التنمية السعودي'
RIY = (46.6753, 24.7136); CAI = (31.2357, 30.0444); RAB = (-6.8498, 34.0209)
RAM = (35.2024, 31.9043); ISB = (73.1389, 33.7294); KIG = (30.0619, -1.9403)
KAM = (32.5825, 0.3476); HAV = (-82.3666, 23.1136); CAS = (-60.9789, 13.9094)
TIR = (19.8187, 41.3275); BEL = (20.4612, 44.8164); HON = (159.9723, -9.443)
PAR = (-55.2038, 5.852); BRI = (-59.5988, 13.0954); KIN = (-61.2248, 13.1578)
MAS = (28.2336, -29.6167); BAS = (72.0, 34.6); SOF = (44.0, -28.8)
def build():
    global world, arab, africa, asia, amer, europe, sec_fund, sec_proj, arab_sar
    _core.INKK = .35
    build_library(); build_gis(); build_data()
    world = World('world')
    arab = Map('arab', 38, 27, 5200, w=3.4, h=2.13, names=0, towns=False)      # bigger clearer plate (owner 2027-01-01)
    africa = Map('africa', 20, 5, 9000, w=3.4, h=2.13, names=0, towns=False)
    asia = Map('asia', 75, 30, 9000, w=3.4, h=2.13, names=0, towns=False)
    amer = Map('amer', -75, 18, 11000, w=3.4, h=2.13, names=0, towns=False)
    europe = Map('europe', 18, 46, 6000, w=3.4, h=2.13, names=0, towns=False)
    r = series('research/series/sector_funding_usd_billion_fact_sheet_2024.csv')
    sec_fund = Chart('secfund', {'a': [(i, q['value']) for i, q in enumerate(r)]}, 'تمويل القطاعات مليار دولار', 'مليار', r.source, xt={i: t for i, t in enumerate(['اجتماعية', 'نقل', 'طاقة', 'زراعة', 'صناعة'])}, dec=2)
    r2 = series('research/series/sector_projects_fact_sheet_2024.csv')
    sec_proj = Chart('secproj', {'a': [(i, q['value']) for i, q in enumerate(r2)]}, 'عدد مشاريع القطاعات', 'مشروع', r2.source, xt={i: t for i, t in enumerate(['اجتماعية', 'نقل', 'زراعة', 'طاقة', 'صناعة'])})
    r4 = series('research/series/arab_cumulative_sar_billion_2023.csv')
    arab_sar = Chart('arabsar', {'a': [(i, q['value']) for i, q in enumerate(r4)]}, 'تراكمي الدول العربية مليار ريال 2023', 'مليار ريال', r4.source, xt={i: t for i, t in enumerate(['مصر', 'فلسطين', 'المغرب', 'عمان', 'البحرين', 'السودان', 'اليمن', 'الأردن', 'لبنان', 'سوريا'])}, dec=1)
chapter(A(1) - .1, 1); chapter(A(18) - .1, 2); chapter(A(62) - .1, 3); chapter(A(91) - .1, 4)
chapter(A(103) - .1, 5); chapter(A(121) - .1, 6); chapter(A(205) - .1, 7)
def _wk(t, a, b):
    k = eio(t, a, b); return cam('workshop', lerp3((.5, 1.3, 2.0), (.12, 1.02, 1.55), k), (0, .82, -.05), 36, dof=5, focus=lerp(2.0, 1.4, k))
def _bn(t, a, b):
    k = eio(t, a, b); return cam('bench', lerp3((.6, 1.6, 1.9), (.25, 1.35, 1.7), k), (0, .68, .05), 36, dof=4)
@shot(-PRE, A(2) - .25, 'cut')
def s01(t):
    v = arab.view(*RIY, lerp(3.4, 2.9, eio(t, -PRE, A(2))), 0, 80, 36)
    arab.border(v, t, A(1), Z(2) + .4, 'SAU', w=5)
    say(v, t, 1, ['في الأول من سبتمبر عام ألف وتسعمائة وأربعة وسبعين', 'صدر *مرسوم ملكي* رقم ثمانية وأربعين'], 1800, 200, b=Z(1) + .5, size=62)
    source(v, t, -PRE, Z(2) + .3, SRC); return v
@shot(A(2) - .25, A(3) - .25, 'cut')
def s02(t):
    v = arab.view(*RIY, 3.0, 0, 80, 36)
    arab.spot(v, t, A(2), *RIY, r=9)
    arab.name(v, t, A(2) + .2, Z(2) + .4, *RIY, 'الرياض', 'صندوق التنمية السعودي', dx=260, dy=-150, size=50)
    say(v, t, 2, ['وبهذا المرسوم وُلد *الصندوق السعودي للتنمية*'], 1800, 220, size=68)
    source(v, t, A(2), A(3), SRC); return v
@shot(A(3) - .25, A(5) - .25, 'push', .5)
def s03(t):
    v = _wk(t, A(3), A(5)); motes(v, t)
    say(v, t, 3, ['لم يكن صندوقا يوزع المال على *الطاولات*'], 1800, 260, size=64)
    say(v, t, 4, ['كان فكرة أبسط وأجرأ من ذلك *بكثير*'], 1800, 400, size=64)
    return v
@shot(A(5) - .25, A(6) - .25, 'slab', .6)
def s04(t):
    v = _bn(t, A(5), A(6))
    steps(v, t, [('طرق', W(5, 'طرق')), ('موانئ', W(5, 'وموانئ')), ('سدود', W(5, 'وسدود')), ('مدارس', W(5, 'ومدارس'))], 1750, 300, gap=120, out=A(6) - .3)
    say(v, t, 5, ['أن تأخذ السعودية قوتها المالية وتحولها إلى *طرق وموانئ وسدود ومدارس*'], 1800, 180, size=54)
    return v
@shot(A(6) - .25, A(7) - .25, 'whip', .45)
def s05(t):
    v = world.view(None, None, 4.2, lerp(-6, 4, eio(t, A(6), A(7))), 60, 36)
    world.route(v, t, A(6), Z(6), [RIY, (20, 15), (0, 30)], lift=.12, w=6)
    world.spot(v, t, A(6), *RIY, r=8)
    say(v, t, 6, ['وأن تمتد يدها من الرياض إلى *مئة دولة ودولة*'], 1800, 220, size=62)
    source(v, t, A(6), A(7), SRC); return v
@shot(A(7) - .25, A(8) - .25, 'cut')
def s06(t):
    v = _wk(t, A(7), A(8)); motes(v, t)
    years(v, t, A(7), A(8), ['1974', '1975', '2025'], 0, 2, y=430)
    say(v, t, 7, ['بدأ الصندوق عملياته فعليا في الأول من مارس عام ألف وتسعمائة وخمسة وسبعين'], 1800, 640, size=56)
    return v
@shot(A(8) - .25, A(9) - .25, 'slab', .6)
def s07(t):
    v = world.view(None, None, 4.4, 0, 62, 36)
    count(v, t, A(8), Z(8), 0, 808, 1800, 300, 200, 'قرضاً')
    source(v, t, A(8), A(9), SRC); return v
@shot(A(9) - .25, A(10) - .25, 'cut')
def s08(t):
    v = world.view(None, None, 4.4, 0, 62, 36)
    world.dots(v, t, A(9), Z(9), [RIY, CAI, ISB, KIG, HAV, TIR, HON, PAR, (-60, -15), (25, 45), (100, 20), (45, -5)], r=4)
    count(v, t, A(9), Z(9), 0, 101, 1800, 300, 200, 'دولة')
    source(v, t, A(9), A(10), SRC); return v
@shot(A(10) - .25, A(11) - .25, 'cut')
def s09(t):
    v = _bn(t, A(10), A(11))
    money(v, t, A(10), Z(10), 83, 1800, 380, 190, unit='مليار ريال', cur='SAR', out=Z(10) + .4)
    return v
@shot(A(11) - .25, A(12) - .25, 'cut')
def s10(t):
    v = _bn(t, A(11), A(12))
    money(v, t, A(11), Z(11), 20, 1800, 380, 190, unit='مليار', cur='$', out=Z(11) + .4)
    return v
@shot(A(12) - .25, A(14) - .25, 'push', .5)
def s11(t):
    v = _wk(t, A(12), A(14)); motes(v, t)
    years(v, t, A(12), A(13), ['1975', '2000', '2025'], 0, 2, y=430, move=(A(13), Z(13)))
    say(v, t, 13, ['خمسون عاما من *الأثر العالمي*'], 1800, 660, size=62)
    return v
@shot(A(14) - .25, A(15) - .25, 'slab', .6)
def s12(t):
    v = _wk(t, A(14), A(15)); motes(v, t)
    say(v, t, 14, ['لكن السؤال الحقيقي ليس *كم دفع* الصندوق'], 1800, 300, size=68)
    return v
@shot(A(15) - .25, A(16) - .25, 'cut')
def s13(t):
    v = _wk(t, A(15), A(16))
    steps(v, t, [('سد', W(15, 'بنى')), ('مدرسة', W(15, 'بهذا')), ('مستشفى', W(15, 'المال'))], 1750, 700, out=A(16) - .3)
    say(v, t, 15, ['السؤال هو ماذا *بنى* بهذا المال'], 1800, 260, size=66)
    return v
@shot(A(16) - .25, A(18) - .25, 'iris', .6, c=(.5, .5))
def s14(t):
    v = _wk(t, A(16), A(18)); motes(v, t)
    say(v, t, 16, ['وأين ذهبت كل هذه *القروض*'], 1800, 260, size=64)
    say(v, t, 17, ['تعالوا *نتتبع المال*'], 1800, 400, size=64)
    return v
@shot(A(18) - .25, A(19) - .25, 'whip', .45)
def s15(t):
    v = africa.view(20, 5, 3.4, 0, 78, 36)
    africa.glow(v, 'af', ['DZA', 'NGA', 'EGY', 'KEN', 'ETH', 'ZAF', 'MAR', 'TZA'], eio(t, A(18), A(19)) * .55)
    say(v, t, 18, ['*أفريقيا* أولا'], 1800, 240, size=76)
    source(v, t, A(18), A(19), SRC); return v
@shot(A(19) - .25, A(20) - .25, 'cut')
def s16(t):
    v = africa.view(20, 5, 3.4, 0, 78, 36)
    africa.bars(v, t, A(19), {KIG: 3, KAM: 2, CAI: 4, MAS: 2.4, (28, -26): 1.6}, h=.5)
    say(v, t, 19, ['فهي القارة التي أخذت *النصيب الأكبر*'], 1800, 240, size=62)
    source(v, t, A(19), A(20), SRC); return v
@shot(A(20) - .25, A(21) - .25, 'slab', .6)
def s17(t):
    v = africa.view(20, 5, 3.4, 0, 78, 36)
    count(v, t, A(20), Z(20), 0, 460, 1800, 300, 200, 'قرضاً')
    source(v, t, A(20), A(21), SRC); return v
@shot(A(21) - .25, A(22) - .25, 'cut')
def s18(t):
    v = africa.view(20, 5, 3.4, 0, 78, 36)
    money(v, t, A(21), Z(21), 44, 1800, 320, 180, unit='مليار ريال', cur='SAR', out=Z(21) + .4)
    source(v, t, A(21), A(22), SRC); return v
@shot(A(22) - .25, A(23) - .25, 'cut')
def s19(t):
    v = africa.view(20, 5, 3.4, 0, 78, 36)
    africa.dots(v, t, A(22), Z(22), [CAI, KIG, KAM, MAS, RAB, (3, 9), (28, -26), (32, -10), (47, -18), (-17, 15)], r=3.4)
    count(v, t, A(22), Z(22), 0, 47, 1800, 300, 200, 'دولة أفريقية')
    source(v, t, A(22), A(23), SRC); return v
@shot(A(23) - .25, A(24) - .25, 'push', .5)
def s20(t):
    v = _wk(t, A(23), A(24)); motes(v, t)
    say(v, t, 23, ['خذوا *ليسوتو* مثالا صغيرا يكشف الحكاية كلها'], 1800, 300, size=62)
    return v
@shot(A(24) - .25, A(25) - .25, 'iris', .6, c=(.5, .5))
def s21(t):
    v = africa.view(*MAS, 2.9, 0, 80, 36)
    africa.spot(v, t, A(24), *MAS, r=9)
    africa.name(v, t, A(24) + .2, Z(24) + .4, *MAS, 'ليسوتو', 'سد ميتولونغ', dx=240, dy=-140, size=48)
    source(v, t, A(24), A(25), SRC); return v
@shot(A(25) - .25, A(26) - .25, 'slab', .6)
def s22(t):
    v = africa.view(*MAS, 2.9, 0, 80, 36)
    money(v, t, A(25), Z(25), 25, 1800, 320, 180, unit='مليون دولار', cur='$', out=Z(25) + .4)
    source(v, t, A(25), A(26), SRC); return v
@shot(A(26) - .25, A(27) - .25, 'cut')
def s23(t):
    v = africa.view(*MAS, 2.9, 0, 80, 36)
    africa.dots(v, t, A(26), Z(26), [(28.0, -29.4), (28.6, -29.9), (27.8, -29.2), (28.4, -30.2), (27.5, -29.6), (28.9, -29.7)], r=3.4)
    count(v, t, A(26), Z(26), 0, 280, 1800, 300, 190, 'ألف إنسان')
    source(v, t, A(26), A(27), SRC); return v
@shot(A(27) - .25, A(28) - .25, 'cut')
def s24(t):
    v = africa.view(*MAS, 2.9, 0, 80, 36)
    africa.route(v, t, A(27), Z(27), [MAS, (28.3, -29.6), (28.6, -30.0)], w=5)
    say(v, t, 27, ['مياه نقية تصل إلى *بيوتهم*'], 1800, 260, size=62)
    source(v, t, A(27), A(28), SRC); return v
@shot(A(28) - .25, A(29) - .25, 'whip', .45)
def s25(t):
    v = africa.view(*KIG, 2.9, 0, 80, 36)
    africa.spot(v, t, A(28), *KIG, r=9)
    africa.name(v, t, A(28) + .2, Z(28) + .4, *KIG, 'رواندا', 'مستشفى الملك فيصل', dx=240, dy=-140, size=48)
    source(v, t, A(28), A(29), SRC); return v
@shot(A(29) - .25, A(30) - .25, 'cut')
def s26(t):
    v = africa.view(*KIG, 2.9, 0, 80, 36)
    years(v, t, A(29), A(30), ['1986', '2025'], 0, 1, y=760, size=150)
    say(v, t, 29, ['هناك تقدم خدمات زرع الكلى منذ عام ألف وتسعمائة وستة وثمانين لأول مرة في تاريخ البلاد'], 1800, 240, size=52)
    source(v, t, A(29), A(30), SRC); return v
@shot(A(30) - .25, A(31) - .25, 'whip', .45)
def s27(t):
    v = africa.view(*KAM, 2.9, 0, 80, 36)
    africa.spot(v, t, A(30), *KAM, r=9)
    africa.name(v, t, A(30) + .2, Z(30) + .4, *KAM, 'أوغندا', 'معهد القلب', dx=240, dy=-140, size=48)
    stat(v, t, A(30), Z(30), '220', 'سريراً', 1800, 700, size=120)
    source(v, t, A(30), A(31), SRC); return v
@shot(A(31) - .25, A(32) - .25, 'slab', .6)
def s28(t):
    v = africa.view(*KAM, 2.9, 0, 80, 36)
    count(v, t, A(31), Z(31), 0, 62, 1800, 300, 190, 'ألف مريض كل عام')
    source(v, t, A(31), A(32), SRC); return v
@shot(A(32) - .25, A(33) - .25, 'whip', .45)
def s29(t):
    v = asia.view(75, 30, 3.4, 0, 78, 36)
    asia.glow(v, 'as', ['PAK', 'IND', 'BGD', 'IDN', 'PHL', 'VNM', 'KHM', 'LAO'], eio(t, A(32), A(33)) * .55)
    say(v, t, 32, ['ثم ننتقل إلى *آسيا والمحيط الهادئ*'], 1800, 240, size=62)
    source(v, t, A(32), A(33), SRC); return v
@shot(A(33) - .25, A(34) - .25, 'slab', .6)
def s30(t):
    v = asia.view(75, 30, 3.4, 0, 78, 36)
    count(v, t, A(33), Z(33), 0, 295, 1800, 300, 200, 'قرضاً')
    source(v, t, A(33), A(34), SRC); return v
@shot(A(34) - .25, A(35) - .25, 'cut')
def s31(t):
    v = asia.view(75, 30, 3.4, 0, 78, 36)
    money(v, t, A(34), Z(34), 31, 1800, 320, 180, unit='مليار ريال', cur='SAR', out=Z(34) + .4)
    source(v, t, A(34), A(35), SRC); return v
@shot(A(35) - .25, A(37) - .25, 'cut')
def s32(t):
    v = asia.view(75, 30, 3.4, 0, 78, 36)
    asia.dots(v, t, A(35), Z(35), [ISB, (78, 21), (90, 23), (102, 13), (121, 14), (107, 12)], r=3.4)
    count(v, t, A(35), Z(35), 0, 34, 1800, 260, 180, 'دولة')
    count(v, t, A(36), Z(36), 0, 271, 1800, 520, 180, 'مشروعاً')
    source(v, t, A(35), A(37), SRC); return v
@shot(A(37) - .25, A(38) - .25, 'cut')
def s33(t):
    v = asia.view(75, 30, 3.4, 0, 78, 36)
    money(v, t, A(37), Z(37), 8, 1800, 320, 180, unit='مليارات دولار', cur='$', out=Z(37) + .4)
    source(v, t, A(37), A(38), SRC); return v
@shot(A(38) - .25, A(39) - .25, 'iris', .6, c=(.5, .5))
def s34(t):
    v = asia.view(*BAS, 2.9, 0, 80, 36)
    asia.spot(v, t, A(38), *BAS, r=9)
    asia.name(v, t, A(38) + .2, Z(38) + .4, *BAS, 'سد موهماند', 'باكستان', dx=250, dy=-140, size=48)
    count(v, t, A(38), Z(38), 0, 800, 1800, 640, 160, 'ميغاواط')
    source(v, t, A(38), A(39), SRC); return v
@shot(A(39) - .25, A(40) - .25, 'cut')
def s35(t):
    v = asia.view(*BAS, 2.9, 0, 80, 36)
    asia.ring(v, t, A(39), Z(39), *BAS, 55)
    stat(v, t, A(39), Z(39), '1.6', 'مليون متر مكعب', 1800, 300, size=150)
    source(v, t, A(39), A(40), SRC); return v
@shot(A(40) - .25, A(41) - .25, 'cut')
def s36(t):
    v = asia.view(*BAS, 2.9, 0, 80, 36)
    asia.route(v, t, A(40), Z(40), [(70.5, 33.5), (72.0, 34.6), (74.5, 33.8)], w=5)
    say(v, t, 40, ['ويحمي من *الفيضانات*'], 1800, 260, size=64)
    source(v, t, A(40), A(41), SRC); return v
@shot(A(41) - .25, A(42) - .25, 'slab', .6)
def s37(t):
    v = asia.view(*BAS, 2.9, 0, 80, 36)
    count(v, t, A(41), Z(41), 0, 2860, 1800, 300, 180, 'مليون وحدة كهرباء كل عام')
    source(v, t, A(41), A(42), SRC); return v
@shot(A(42) - .25, A(44) - .25, 'push', .5)
def s38(t):
    v = asia.view(75, 30, 3.4, 0, 78, 36)
    asia.spot(v, t, A(42), 74.5, 35.2, r=8)
    asia.spot(v, t, A(42), 76.0, 34.8, r=8)
    money(v, t, A(42), Z(42), 101, 1800, 300, 170, unit='مليون دولار', cur='$', out=Z(43))
    source(v, t, A(42), A(44), SRC); return v
@shot(A(44) - .25, A(45) - .25, 'whip', .45)
def s39(t):
    v = amer.view(-75, 18, 3.4, 0, 78, 36)
    say(v, t, 44, ['ثم نعبر المحيط إلى *أمريكا اللاتينية والكاريبي*'], 1800, 240, size=60)
    source(v, t, A(44), A(45), SRC); return v
@shot(A(45) - .25, A(46) - .25, 'slab', .6)
def s40(t):
    v = amer.view(-75, 18, 3.4, 0, 78, 36)
    count(v, t, A(45), Z(45), 0, 30, 1800, 300, 200, 'قرضاً فقط')
    source(v, t, A(45), A(46), SRC); return v
@shot(A(46) - .25, A(47) - .25, 'iris', .6, c=(.5, .5))
def s41(t):
    v = amer.view(*HAV, 2.9, 0, 80, 36)
    amer.spot(v, t, A(46), *HAV, r=9)
    amer.name(v, t, A(46) + .2, Z(46) + .4, *HAV, 'هافانا', 'كوبا', dx=240, dy=-140, size=48)
    money(v, t, A(46), Z(46), 35, 1800, 640, 150, unit='مليون دولار', cur='$', out=Z(46) + .4)
    source(v, t, A(46), A(47), SRC); return v
@shot(A(47) - .25, A(48) - .25, 'cut')
def s42(t):
    v = amer.view(*HAV, 2.9, 0, 80, 36)
    amer.route(v, t, A(47), Z(47), [(-82.6, 23.0), (-82.2, 23.2), (-81.8, 23.1)], w=5)
    say(v, t, 47, ['لإعادة تأهيل شبكة المياه والصرف الصحي'], 1800, 260, size=58)
    source(v, t, A(47), A(48), SRC); return v
@shot(A(48) - .25, A(49) - .25, 'whip', .45)
def s43(t):
    v = amer.view(*CAS, 2.9, 0, 80, 36)
    amer.spot(v, t, A(48), *CAS, r=9)
    amer.name(v, t, A(48) + .2, Z(48) + .4, *CAS, 'سانت لوسيا', 'مستشفى سانت جود', dx=250, dy=-140, size=46)
    source(v, t, A(48), A(49), SRC); return v
@shot(A(49) - .25, A(50) - .25, 'slab', .6)
def s44(t):
    v = amer.view(*CAS, 2.9, 0, 80, 36)
    money(v, t, A(49), Z(49), 75, 1800, 320, 180, unit='مليون دولار', cur='$', out=Z(49) + .4)
    source(v, t, A(49), A(50), SRC); return v
@shot(A(50) - .25, A(52) - .25, 'whip', .45)
def s45(t):
    v = amer.view(*BRI, 2.9, 0, 80, 36)
    amer.spot(v, t, A(50), *BRI, r=9)
    amer.name(v, t, A(50) + .2, Z(50) + .4, *BRI, 'سانت فنسنت والغرينادين', '', dx=270, dy=-140, size=44)
    money(v, t, A(50), Z(50), 50, 1800, 640, 150, unit='مليون دولار', cur='$', out=Z(51) + .3)
    source(v, t, A(50), A(52), SRC); return v
@shot(A(52) - .25, A(53) - .25, 'whip', .45)
def s46(t):
    v = europe.view(18, 46, 3.2, 0, 78, 36)
    europe.glow(v, 'eu', ['ALB', 'SRB', 'KOS', 'MKD', 'BGR'], eio(t, A(52), A(53)) * .5)
    say(v, t, 52, ['ثم نصل إلى *أوروبا*'], 1800, 240, size=72)
    source(v, t, A(52), A(53), SRC); return v
@shot(A(53) - .25, A(55) - .25, 'slab', .6)
def s47(t):
    v = europe.view(18, 46, 3.2, 0, 78, 36)
    count(v, t, A(53), Z(53), 0, 21, 1800, 280, 190, 'قرضاً فقط')
    count(v, t, A(54), Z(54), 0, 5, 1800, 540, 170, 'دول شرق أوروبا')
    source(v, t, A(53), A(55), SRC); return v
@shot(A(55) - .25, A(56) - .25, 'cut')
def s48(t):
    v = europe.view(18, 46, 3.2, 0, 78, 36)
    money(v, t, A(55), Z(55), 2, 1800, 320, 180, unit='مليارا ريال', cur='SAR', out=Z(55) + .4)
    source(v, t, A(55), A(56), SRC); return v
@shot(A(56) - .25, A(57) - .25, 'iris', .6, c=(.5, .5))
def s49(t):
    v = europe.view(19.8, 41.3, 2.9, 0, 80, 36)
    europe.route(v, t, A(56), Z(57), [TIR, (19.9, 41.0), BEL], w=6)
    europe.name(v, t, A(56) + .2, Z(57) + .4, *TIR, 'طريق تيرانا إلباسان', 'ألبانيا', dx=260, dy=-140, size=44)
    source(v, t, A(56), A(57), SRC); return v
@shot(A(57) - .25, A(58) - .25, 'slab', .6)
def s50(t):
    v = europe.view(19.8, 41.3, 2.9, 0, 80, 36)
    money(v, t, A(57), Z(57), 74, 1800, 320, 180, unit='مليون دولار', cur='$', out=Z(57) + .4)
    source(v, t, A(57), A(58), SRC); return v
@shot(A(58) - .25, A(59) - .25, 'cut')
def s51(t):
    v = europe.view(19.8, 41.3, 2.9, 0, 80, 36)
    europe.spot(v, t, A(58), *TIR, r=8); europe.spot(v, t, A(58), *BEL, r=8)
    say(v, t, 58, ['طرق وجسور تعيد ربط *المدن* ببعضها'], 1800, 260, size=60)
    source(v, t, A(58), A(59), SRC); return v
@shot(A(59) - .25, A(60) - .25, 'whip', .45)
def s52(t):
    v = europe.view(*BEL, 3.0, 0, 80, 36)
    europe.spot(v, t, A(59), *BEL, r=9)
    europe.name(v, t, A(59) + .2, Z(59) + .4, *BEL, 'صربيا', 'أول مرة 2024', dx=220, dy=-140, size=48)
    source(v, t, A(59), A(60), SRC); return v
@shot(A(60) - .25, A(62) - .25, 'slab', .6)
def s53(t):
    v = europe.view(*BEL, 3.0, 0, 80, 36)
    steps(v, t, [('زراعة', W(61, 'للزراعة')), ('تعليم', W(61, 'والتعليم')), ('طاقة', W(61, 'والطاقة'))], 1750, 650, out=A(62) - .3)
    money(v, t, A(60), Z(60), 205, 1800, 300, 170, unit='مليون دولار', cur='$', out=Z(61))
    source(v, t, A(60), A(62), SRC); return v
@shot(A(62) - .25, A(63) - .25, 'slab', .6)
def s54(t):
    v = _wk(t, A(62), A(63)); motes(v, t)
    say(v, t, 62, ['الآن اسألوا السؤال *الأهم*'], 1800, 300, size=70)
    return v
@shot(A(63) - .25, A(64) - .25, 'cut')
def s55(t):
    v = world.view(None, None, 4.4, 0, 62, 36)
    say(v, t, 63, ['أين ذهب المال داخل كل *دولة*'], 1800, 260, size=62)
    source(v, t, A(63), A(64), SRC); return v
@shot(A(64) - .25, A(65) - .25, 'push', .5)
def s56(t):
    v = sec_fund.view(None, None, 3.0, 0)
    say(v, t, 64, ['الجواب في *القطاعات*'], 1800, 200, size=68)
    source(v, t, A(64), A(65), SRC); return v
@shot(A(65) - .25, A(68) - .25, 'slab', .6)
def s57(t):
    v = sec_fund.view(None, None, 3.0, 0)
    sec_fund.cols(v, t, A(65), 'a', dt=(Z(67) - A(65)) / 5.0, size=38)
    count(v, t, A(66), Z(66), 0, 254, 1800, 220, 160, 'مشروعاً')
    source(v, t, A(65), A(68), SRC); return v
@shot(A(68) - .25, A(69) - .25, 'cut')
def s58(t):
    v = _bn(t, A(68), A(69))
    steps(v, t, [('مياه', W(68, 'مياه')), ('صرف', W(68, 'وصرف')), ('مدارس', W(68, 'ومدارس')), ('مستشفيات', W(68, 'ومستشفيات'))], 1750, 320, gap=110, out=A(69) - .3)
    say(v, t, 68, ['مياه وصرف ومدارس ومستشفيات و*مساكن*'], 1800, 200, size=58)
    return v
@shot(A(69) - .25, A(73) - .25, 'cut')
def s59(t):
    v = sec_fund.view(None, None, 3.0, 0)
    count(v, t, A(70), Z(70), 0, 234, 1800, 220, 160, 'مشروعاً')
    money(v, t, A(71), Z(71), 6, 1800, 460, 150, unit='مليارات دولار', cur='$', out=Z(71) + .3)
    say(v, t, 72, ['طرق وسكك وموانئ و*مطارات*'], 1800, 700, size=58)
    source(v, t, A(69), A(73), SRC); return v
@shot(A(73) - .25, A(76) - .25, 'cut')
def s60(t):
    v = sec_fund.view(None, None, 3.0, 0)
    count(v, t, A(74), Z(74), 0, 82, 1800, 220, 160, 'مشروعاً')
    money(v, t, A(75), Z(75), 4, 1800, 460, 150, unit='مليارات دولار', cur='$', out=Z(75) + .3)
    source(v, t, A(73), A(76), SRC); return v
@shot(A(76) - .25, A(80) - .25, 'cut')
def s61(t):
    v = sec_fund.view(None, None, 3.0, 0)
    count(v, t, A(77), Z(77), 0, 98, 1800, 220, 160, 'مشروعاً')
    money(v, t, A(78), Z(78), 3, 1800, 460, 150, unit='مليارات دولار', cur='$', out=Z(78) + .3)
    say(v, t, 79, ['لأن الأمن الغذائي يبدأ من *الماء والتربة*'], 1800, 700, size=58)
    source(v, t, A(76), A(80), SRC); return v
@shot(A(80) - .25, A(83) - .25, 'slab', .6)
def s62(t):
    v = sec_fund.view(None, None, 3.0, 0)
    count(v, t, A(81), Z(81), 0, 16, 1800, 220, 160, 'مشروعاً فقط')
    say(v, t, 82, ['لكنها في مصانع *السكر والقطن والأسمدة*'], 1800, 460, size=58)
    source(v, t, A(80), A(83), SRC); return v
@shot(A(83) - .25, A(86) - .25, 'push', .5)
def s63(t):
    v = _wk(t, A(83), A(86)); motes(v, t)
    money(v, t, A(84), Z(84), 1850, 1800, 300, 170, unit='مليون دولار', cur='$', out=Z(84) + .3)
    count(v, t, A(85), Z(85), 0, 75, 1800, 560, 160, 'مشروعاً صحياً')
    source(v, t, A(83), A(86), SRC); return v
@shot(A(86) - .25, A(88) - .25, 'cut')
def s64(t):
    v = africa.view(20, 5, 3.4, 0, 78, 36)
    tiles(v, t, A(86), 40, x=-.55, y=.66, z=.1, size=1.0)
    count(v, t, A(86), Z(86), 0, 40, 1800, 280, 170, 'مشروعاً في أفريقيا')
    count(v, t, A(87), Z(87), 0, 29, 1800, 520, 170, 'مشروعاً في آسيا')
    source(v, t, A(86), A(88), SRC); return v
@shot(A(88) - .25, A(89) - .25, 'cut')
def s65(t):
    v = africa.view(*KAM, 2.9, 0, 80, 36)
    africa.spot(v, t, A(88), *KAM, r=9)
    count(v, t, A(88), Z(88), 0, 62, 1800, 320, 180, 'ألف إنسان كل عام')
    source(v, t, A(88), A(89), SRC); return v
@shot(A(89) - .25, A(90) - .25, 'cut')
def s66(t):
    v = africa.view(*KIG, 2.9, 0, 80, 36)
    africa.spot(v, t, A(89), *KIG, r=9)
    years(v, t, A(89), A(90), ['1986', '2025'], 0, 1, y=760, size=140)
    source(v, t, A(89), A(90), SRC); return v
@shot(A(90) - .25, A(91) - .25, 'slab', .6)
def s67(t):
    v = world.view(None, None, 4.4, 0, 62, 36)
    count(v, t, A(90), Z(90), 0, 42, 1800, 300, 190, 'ألف ميغاواط مستدامة')
    source(v, t, A(90), A(91), SRC); return v
@shot(A(91) - .25, A(95) - .25, 'whip', .45)
def s68(t):
    v = arab.view(38, 27, 3.2, 0, 78, 36)
    arab.route(v, t, A(94), Z(94), [RIY, CAI, (45, 15), (30, 35)], w=5)
    say(v, t, 91, ['الآن نعود إلى *منطقتنا*'], 1800, 200, size=66)
    say(v, t, 94, ['ومن الرياض انطلقت القروض إلى كل *عاصمة عربية* تقريبا'], 1800, 780, size=56)
    source(v, t, A(91), A(95), SRC); return v
@shot(A(95) - .25, A(99) - .25, 'slab', .6)
def s69(t):
    v = arab.view(36, 27, 3.0, 0, 78, 36)
    compare(v, t, [('مصر', 31.47, '31.5', A(96), HERO), ('فلسطين', 18, '18', A(97), PAPER), ('المغرب', 13.5, '13.5', A(98), RIVAL)], 1800, 240, 1000, 150, out=Z(98) + .3, size=46)
    arab.spot(v, t, A(95), *CAI, r=8); arab.spot(v, t, A(97), *RAM, r=8); arab.spot(v, t, A(98), *RAB, r=8)
    source(v, t, A(95), A(99), SRC); return v
@shot(A(99) - .25, A(103) - .25, 'cut')
def s70(t):
    v = arab.view(36, 27, 3.0, 0, 78, 36)
    arab.glow(v, 'ar2', ['OMN', 'BHR', 'SDN', 'YEM', 'JOR', 'LBN', 'SYR'], eio(t, A(99), A(101)) * .5)
    steps(v, t, [('عمان والبحرين', A(99)), ('السودان واليمن', A(100)), ('الأردن ولبنان وسوريا', A(100))], 1750, 240, out=A(103) - .3)
    source(v, t, A(99), A(103), SRC); return v
@shot(A(103) - .25, A(110) - .25, 'slab', .6)
def s71(t):
    v = _wk(t, A(103), A(110)); motes(v, t)
    steps(v, t, [('سؤال القرض', A(105)), ('سؤال الصيانة', A(106)), ('الدول الأقل نموا', A(108))], 1750, 240, out=A(110) - .3)
    say(v, t, 103, ['لكن هل كل قصة نجاح بلا *أسئلة*'], 1800, 150, size=64)
    say(v, t, 107, ['يضع الصندوق *الاستدامة والشفافية* في قلب قيمه المعلنة'], 1800, 620, size=56)
    return v
@shot(A(110) - .25, A(114) - .25, 'cut')
def s72(t):
    v = world.view(None, None, 4.4, 0, 62, 36)
    money(v, t, A(110), Z(110), 800, 1800, 280, 170, unit='مليون دولار', cur='$', out=Z(110) + .3)
    count(v, t, A(112), Z(112), 0, 12, 1800, 540, 170, 'دولة أفريقية')
    source(v, t, A(110), A(114), SRC); return v
@shot(A(114) - .25, A(121) - .25, 'push', .5)
def s73(t):
    v = _wk(t, A(114), A(121)); motes(v, t)
    steps(v, t, [('أفريقيا مليار دولار', A(116)), ('الصندوق العالمي', A(117)), ('صندوق الجوائح', A(119))], 1750, 240, out=A(121) - .3)
    say(v, t, 114, ['ثم جاءت الجائحة فاختبرت *العالم كله*'], 1800, 150, size=60)
    source(v, t, A(114), A(121), SRC); return v
@shot(A(121) - .25, A(127) - .25, 'slab', .6)
def s74(t):
    v = _wk(t, A(121), A(127)); motes(v, t)
    count(v, t, A(122), Z(122), 0, 17, 1800, 240, 170, 'اتفاقية')
    count(v, t, A(123), Z(123), 0, 13, 1800, 460, 160, 'دولة')
    money(v, t, A(124), Z(124), 4, 1800, 680, 150, unit='مليارات ريال', cur='SAR', out=Z(124) + .3)
    source(v, t, A(121), A(127), SRC); return v
@shot(A(127) - .25, A(131) - .25, 'whip', .45)
def s75(t):
    v = world.view(None, None, 4.2, lerp(6, -6, eio(t, A(127), A(131))), 60, 36)
    world.spot(v, t, A(127), *PAR, r=8); world.spot(v, t, A(127), *HON, r=8); world.spot(v, t, A(127), *BRI, r=8)
    world.name(v, t, A(128), Z(130) + .4, *HON, 'جزر سليمان', 'أول مشروع', dx=220, dy=-130, size=46)
    money(v, t, A(129), Z(129), 25, 1800, 680, 150, unit='مليون دولار', cur='$', out=Z(130) + .3)
    source(v, t, A(127), A(131), SRC); return v
@shot(A(131) - .25, A(141) - .25, 'slab', .6)
def s76(t):
    v = _wk(t, A(131), A(141)); motes(v, t)
    say(v, t, 132, ['تبدأ من سؤال صغير طرحته الرياض على *نفسها*'], 1800, 180, size=58)
    say(v, t, 133, ['ماذا تفعل دولة غنية بالنفط بجيرانها *الفقراء*'], 1800, 300, size=58)
    say(v, t, 136, ['اختارت السعودية *الطريق الثاني*'], 1800, 540, size=62)
    say(v, t, 139, ['هذا هو *التعريف الدقيق* للصندوق'], 1800, 740, size=60)
    return v
@shot(A(141) - .25, A(148) - .25, 'cut')
def s77(t):
    v = _wk(t, A(141), A(148)); motes(v, t)
    count(v, t, A(144), Z(144), 0, 27, 1800, 260, 170, 'مشروعاً')
    count(v, t, A(144), Z(144), 0, 23, 1800, 500, 160, 'دولة')
    say(v, t, 145, ['ومع مؤسسة تمويل أفريقيا وقع *مذكرة تاريخية*'], 1800, 720, size=56)
    source(v, t, A(141), A(148), SRC); return v
@shot(A(148) - .25, A(154) - .25, 'push', .5)
def s78(t):
    v = sec_proj.view(None, None, 3.0, 0)
    sec_proj.cols(v, t, A(150), 'a', dt=(Z(153) - A(150)) / 5.0, size=38)
    say(v, t, 151, ['يعني *مدارس* تفتح أبوابها كل صباح'], 1800, 180, size=60)
    say(v, t, 152, ['و*مستشفيات* تستقبل مرضاها بلا موعد بعيد'], 1800, 300, size=58)
    say(v, t, 153, ['وشبكات مياه تصل إلى *أحياء* لم تصلها من قبل'], 1800, 420, size=58)
    source(v, t, A(148), A(154), SRC); return v
@shot(A(154) - .25, A(159) - .25, 'cut')
def s79(t):
    v = sec_proj.view(None, None, 3.0, 0)
    count(v, t, A(154), Z(154), 0, 234, 1800, 220, 150, 'مشروع نقل')
    count(v, t, A(155), Z(155), 0, 82, 1800, 440, 150, 'مشروع طاقة')
    count(v, t, A(156), Z(156), 0, 98, 1800, 660, 150, 'مشروعاً زراعياً')
    source(v, t, A(154), A(159), SRC); return v
@shot(A(159) - .25, A(170) - .25, 'slab', .6)
def s80(t):
    v = arab_sar.view(None, None, 3.1, 0)
    arab_sar.cols(v, t, A(160), 'a', dt=(Z(169) - A(160)) / 10.0, size=34)
    say(v, t, 159, ['والآن أعيدوا قراءة *الخريطة العربية* ببطء'], 1800, 170, size=60)
    source(v, t, A(159), A(170), SRC); return v
@shot(A(170) - .25, A(178) - .25, 'cut')
def s81(t):
    v = _wk(t, A(170), A(178)); motes(v, t)
    steps(v, t, [('سؤال القرض', A(171)), ('سؤال الأثر', A(174)), ('سؤال الصيانة', A(177))], 1750, 240, out=A(178) - .3)
    say(v, t, 170, ['لكن الأسئلة الصعبة لا تختفي لأن *الأرقام كبيرة*'], 1800, 150, size=58)
    return v
@shot(A(178) - .25, A(185) - .25, 'cut')
def s82(t):
    v = _wk(t, A(178), A(185)); motes(v, t)
    say(v, t, 182, ['يكتب *الاستدامة* في ورقة حقائقه أولا'], 1800, 300, size=58)
    say(v, t, 183, ['ويكتب *الشفافية* ثانيا'], 1800, 460, size=58)
    say(v, t, 184, ['ويكتب *التكيف* مع حاجة كل دولة ثالثا'], 1800, 620, size=58)
    return v
@shot(A(185) - .25, A(192) - .25, 'cut')
def s83(t):
    v = _wk(t, A(185), A(192)); motes(v, t)
    say(v, t, 185, ['تركز القروض على *الدول الأقل نموا*'], 1800, 240, size=60)
    say(v, t, 188, ['قرض بعد *ثوران بركاني*'], 1800, 420, size=58)
    say(v, t, 190, ['*طاقة نظيفة*'], 1800, 600, size=58)
    source(v, t, A(185), A(192), SRC); return v
@shot(A(192) - .25, A(205) - .25, 'slab', .6)
def s84(t):
    v = world.view(None, None, 4.2, lerp(4, -4, eio(t, A(192), A(204))), 60, 36)
    world.spot(v, t, A(198), *PAR, r=8); world.spot(v, t, A(199), *HON, r=8); world.spot(v, t, A(200), *BRI, r=8); world.spot(v, t, A(201), *BEL, r=8)
    count(v, t, A(193), Z(193), 0, 17, 1800, 240, 170, 'اتفاقية في سنة واحدة')
    money(v, t, A(203), Z(203), 205, 1800, 520, 160, unit='مليون دولار', cur='$', out=Z(204) + .3)
    source(v, t, A(192), A(205), SRC); return v
@shot(A(205) - .25, A(215) - .25, 'iris', .6, c=(.5, .5))
def s85(t):
    v = arab.view(*RIY, 3.0, 0, 80, 36)
    arab.spot(v, t, A(205), *RIY, r=9)
    say(v, t, 205, ['عودوا معي إلى الرياض عام ألف وتسعمائة وأربعة وسبعين'], 1800, 220, size=58)
    say(v, t, 206, ['إلى ذلك المرسوم الملكي رقم ثمانية وأربعين'], 1800, 360, size=58)
    count(v, t, A(207), Z(207), 0, 808, 1800, 540, 170, 'قرضاً موقّعاً')
    source(v, t, A(205), A(215), SRC); return v
@shot(A(215) - .25, A(226) - .25, 'slab', .6)
def s86(t):
    v = world.view(None, None, 4.0, lerp(-4, 3, eio(t, A(215), A(225))), 58, 36)
    world.glow(v, 'fin', ['SAU', 'EGY', 'MAR', 'NGA', 'PAK', 'CUB', 'ALB'], eio(t, A(217), A(221)) * .55)
    count(v, t, A(218), Z(218), 0, 101, 1800, 240, 170, 'دولة')
    count(v, t, A(219), Z(219), 0, 808, 1800, 460, 170, 'قرضاً')
    money(v, t, A(220), Z(220), 83, 1800, 680, 150, unit='مليار ريال', cur='SAR', out=Z(221))
    say(v, t, 214, ['هذا هو *صندوق التنمية السعودي*'], 1800, 880, size=62)
    source(v, t, A(215), A(226), SRC); return v
@shot(A(226) - .25, Z(232) + 1.2, 'cut')
def s87(t):
    v = _wk(t, A(226), Z(232)); motes(v, t)
    steps(v, t, [('سد في ليسوتو', A(228)), ('مستشفى في رواندا', A(229)), ('طريق في ألبانيا', A(230)), ('كوب ماء نقي', A(231))], 1750, 240, out=Z(232) + .6)
    say(v, t, 226, ['فمن يملك *قطعة التنمية* في يدك'], 1800, 150, size=64)
    say(v, t, 227, ['قد لا يكون *صندوقا* في الرياض'], 1800, 740, size=60)
    return v
def thumb(t):
    v = cam('workshop', (.3, 1.25, 1.9), (0, .8, -.05), 36, dof=4, focus=1.9, exposure=1.3)
    scrim(v, 'r', .62, .6)
    put(v, 'من الرياض', 1820, 300, 210, halo=.8, wt='k')
    put(v, 'إلى 101 دولة', 1820, 560, 230, HERO_T, halo=.8, wt='k')
    put(v, '808 قروض صنعت حياة', 1820, 800, 120, PAPER, halo=.8, wt='s')
    return v
