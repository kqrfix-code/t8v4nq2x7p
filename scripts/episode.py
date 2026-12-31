"""Saudi Fund for Development — investigative documentary. All times from the voice: A(i), Z(i), W(i)."""
from data import *
W = TM.W
SRC_SFD = 'صندوق التنمية السعودي'
RIY = (46.6753, 24.7136)
CAI = (31.2357, 30.0444)
RAB = (-6.8498, 34.0209)
RAM = (35.2024, 31.9043)
ISB = (73.1389, 33.7294)
KIG = (30.0619, -1.9403)
KAM = (32.5825, 0.3476)
HAV = (-82.3666, 23.1136)
CAS = (-60.9789, 13.9094)
TIR = (19.8187, 41.3275)
BEL = (20.4612, 44.8164)
HON = (159.9723, -9.443)
PAR = (-55.2038, 5.852)
BRI = (-59.5988, 13.0954)
KIN = (-61.2248, 13.1578)
MAS = (28.2336, -29.6167)

def build():
    global world, arab, africa, asia, amer, europe, sec_fund, sec_proj, arab_sar
    build_library(); build_gis(); build_data()
    world = World('world')
    arab = Map('arab', 38, 27, 5200)
    africa = Map('africa', 20, 5, 9000)
    asia = Map('asia', 75, 30, 9000)
    amer = Map('amer', -75, 18, 11000)
    europe = Map('europe', 18, 46, 6000)
    r = series('research/series/sector_funding_usd_billion_fact_sheet_2024.csv')
    sec_fund = Chart('secfund', {'a': [(i, q['value']) for i, q in enumerate(r)]}, 'تمويل القطاعات مليار دولار', 'مليار', r.source, xt={i: t for i, t in enumerate(['اجتماعية', 'نقل', 'طاقة', 'زراعة', 'صناعة'])}, dec=2)
    r2 = series('research/series/sector_projects_fact_sheet_2024.csv')
    sec_proj = Chart('secproj', {'a': [(i, q['value']) for i, q in enumerate(r2)]}, 'عدد مشاريع القطاعات', 'مشروع', r2.source, xt={i: t for i, t in enumerate(['اجتماعية', 'نقل', 'زراعة', 'طاقة', 'صناعة'])})
    r4 = series('research/series/arab_cumulative_sar_billion_2023.csv')
    arab_sar = Chart('arabsar', {'a': [(i, q['value']) for i, q in enumerate(r4)]}, 'تراكمي الدول العربية مليار ريال 2023', 'مليار ريال', r4.source, xt={i: t for i, t in enumerate(['مصر', 'فلسطين', 'المغرب', 'عمان', 'البحرين', 'السودان', 'اليمن', 'الأردن', 'لبنان', 'سوريا'])}, dec=1)

chapter(A(1) - .1, 1)
chapter(A(17) - .1, 2)
chapter(A(64) - .1, 3)
chapter(A(91) - .1, 4)
chapter(A(103) - .1, 5)
chapter(A(121) - .1, 6)
chapter(A(205) - .1, 7)

@shot(-PRE, A(7) - .25, 'cut')
def s01(t):
    v = arab.view(*RIY, lerp(3.2, 2.2, eio(t, -PRE, A(3))), lerp(-8, -4, eio(t, -PRE, A(3))), 44, 36)
    arab.border(v, t, A(1), Z(2) + .4, 'SAU', w=5)
    arab.pin(v, t, A(2), *RIY, 1.1)
    arab.name(v, t, A(2) + .2, Z(6), *RIY, 'الرياض', 'صندوق التنمية السعودي', dx=240, dy=-140)
    say(v, t, 1, ['في الأول من سبتمبر عام ألف وتسعمائة وأربعة وسبعين', 'صدر *مرسوم ملكي* رقم ثمانية وأربعين'], 1800, 220, b=Z(1) + .5, size=62)
    say(v, t, 2, ['وبهذا المرسوم وُلد *الصندوق السعودي للتنمية*'], 1800, 430, size=66)
    source(v, t, -PRE, Z(2) + .3, SRC_SFD); return v

@shot(A(7) - .25, A(13) - .25, 'push', .5)
def s02(t):
    k = eio(t, A(7), A(12)); v = cam('workshop', lerp3((.55, 1.35, 2.1), (.15, 1.05, 1.5), k), (0, .82, -.05), 36, dof=5, focus=lerp(2.2, 1.5, k))
    motes(v, t)
    years(v, t, A(7), A(13), ['1974', '1975', '2024', '2025'], 0, 3, move=(A(7) + .2, A(12)))
    say(v, t, 5, ['أن تأخذ السعودية قوتها المالية وتحولها إلى *طرق وموانئ وسدود ومدارس*'], 1800, 200, size=58)
    say(v, t, 6, ['وأن تمتد يدها من الرياض إلى *مئة دولة ودولة*'], 1800, 330, size=60)
    say(v, t, 7, ['بدأ الصندوق عملياته فعليا في الأول من مارس عام ألف وتسعمائة وخمسة وسبعين'], 1800, 460, size=56)
    return v

@shot(A(13) - .25, A(17) - .25, 'slab', .7)
def s03(t):
    v = world.view(None, None, 4.4, lerp(-6, 2, eio(t, A(13), A(16))), 52, 36)
    world.glow(v, 'all', ['SAU'], .55)
    count(v, t, A(8), Z(8), 0, 808, 1800, 250, 210, 'قرضاً')
    count(v, t, A(9), Z(9), 0, 101, 1800, 500, 190, 'دولة')
    money(v, t, A(10), Z(10), 83, 1800, 740, 170, unit='مليار ريال', cur='SAR', out=Z(11))
    money(v, t, A(11), Z(11), 20, 1800, 900, 140, unit='مليار', cur='$', out=A(13) - .4)
    source(v, t, A(13), A(16), SRC_SFD); return v

@shot(A(17) - .25, A(22) - .25, 'cut')
def s04(t):
    k = eio(t, A(17), A(21)); v = cam('bench', lerp3((.6, 1.6, 1.9), (.25, 1.35, 1.7), k), (0, .68, .05), 36, dof=4)
    say(v, t, 14, ['السؤال هو ماذا *بنى* بهذا المال'], 1800, 240, size=76)
    say(v, t, 15, ['وأين ذهبت كل هذه *القروض*'], 1800, 380, size=76)
    say(v, t, 16, ['تعالوا *نتتبع المال*'], 1800, 520, size=76)
    steps(v, t, [('أفريقيا', A(18)), ('آسيا', A(32)), ('الأمريكتان', A(44)), ('أوروبا', A(52))], 1750, 700, out=A(22) - .3)
    return v

@shot(A(22) - .25, A(32) - .25, 'push', .5)
def s05(t):
    v = africa.view(20, 4, 3.4, lerp(-6, 3, eio(t, A(22), A(31))), 50, 36)
    africa.glow(v, 'af', ['DZA', 'EGY', 'NGA', 'ETH', 'ZAF', 'KEN', 'TZA', 'MAR', 'AGO', 'SDN'], eio(t, A(18), A(20)) * .5)
    africa.pin(v, t, A(24), *MAS, 1.0)
    africa.name(v, t, A(24) + .2, Z(27), *MAS, 'ليسوتو', 'سد ميتولونغ', dx=200, dy=-120)
    africa.pin(v, t, A(28), *KIG, 1.0)
    africa.name(v, t, A(28) + .2, Z(29) + .6, *KIG, 'رواندا', 'مستشفى الملك فيصل', dx=200, dy=-110)
    africa.pin(v, t, A(30), *KAM, 1.0)
    africa.name(v, t, A(30) + .2, Z(31) + .6, *KAM, 'أوغندا', 'معهد القلب', dx=200, dy=110)
    count(v, t, A(20), Z(20), 0, 460, 1800, 230, 170, 'قرضاً')
    money(v, t, A(21), Z(21), 44, 1800, 450, 150, unit='مليار ريال', cur='SAR', out=Z(22))
    say(v, t, 18, ['*أفريقيا* أولا'], 1800, 640, size=72)
    say(v, t, 19, ['فهي القارة التي أخذت *النصيب الأكبر*'], 1800, 750, size=62)
    source(v, t, A(22), A(31), SRC_SFD); return v

@shot(A(32) - .25, A(44) - .25, 'whip', .45)
def s06(t):
    v = asia.view(72, 28, 3.6, lerp(4, -3, eio(t, A(32), A(43))), 50, 36)
    asia.pin(v, t, A(38), *ISB, 1.15)
    asia.name(v, t, A(38) + .2, Z(41) + .6, *ISB, 'باكستان', 'سد موهماند 800 ميغاواط', dx=220, dy=-130)
    count(v, t, A(33), Z(33), 0, 295, 1800, 230, 170, 'قرضاً')
    money(v, t, A(34), Z(34), 31, 1800, 450, 150, unit='مليار ريال', cur='SAR', out=Z(36))
    count(v, t, A(38), Z(38), 0, 800, 1800, 660, 160, 'ميغاواط')
    say(v, t, 32, ['ثم ننتقل إلى *آسيا والمحيط الهادئ*'], 1800, 840, size=66)
    source(v, t, A(32), A(43), SRC_SFD); return v

@shot(A(44) - .25, A(52) - .25, 'push', .5)
def s07(t):
    v = amer.view(-72, 16, 4.2, lerp(-4, 3, eio(t, A(44), A(51))), 50, 36)
    amer.pin(v, t, A(46), *HAV, 1.0)
    amer.name(v, t, A(46) + .2, Z(47) + .5, *HAV, 'هافانا', 'مياه وصرف صحي', dx=200, dy=-110)
    amer.pin(v, t, A(48), *CAS, 1.0)
    amer.name(v, t, A(48) + .2, Z(49) + .5, *CAS, 'سانت لوسيا', 'مستشفى سانت جود', dx=180, dy=-110)
    amer.pin(v, t, A(50), *KIN, 1.0)
    amer.name(v, t, A(50) + .2, Z(51) + .5, *KIN, 'سانت فنسنت', 'مرونة بعد ثوران بركاني', dx=180, dy=110)
    count(v, t, A(45), Z(45), 0, 30, 1800, 240, 170, 'قرضاً فقط')
    say(v, t, 44, ['ثم نعبر المحيط إلى *أمريكا اللاتينية والكاريبي*'], 1800, 460, size=62)
    source(v, t, A(44), A(51), SRC_SFD); return v

@shot(A(52) - .25, A(64) - .25, 'slab', .7)
def s08(t):
    v = europe.view(18, 46, 3.2, lerp(5, -3, eio(t, A(52), A(63))), 50, 36)
    europe.pin(v, t, A(56), *TIR, 1.0)
    europe.name(v, t, A(56) + .2, Z(58) + .5, *TIR, 'ألبانيا', 'طريق تيرانا إلباسان', dx=200, dy=-110)
    europe.pin(v, t, A(59), *BEL, 1.0)
    europe.name(v, t, A(59) + .2, Z(61) + .6, *BEL, 'صربيا', 'دخول أول 2024', dx=200, dy=-120)
    count(v, t, A(53), Z(53), 0, 21, 1800, 240, 170, 'قرضاً فقط')
    money(v, t, A(60), Z(60), 205, 1800, 480, 150, unit='مليون دولار', cur='$', out=Z(61))
    say(v, t, 52, ['ثم نصل إلى *أوروبا*'], 1800, 700, size=72)
    source(v, t, A(52), A(63), SRC_SFD); return v

@shot(A(64) - .25, A(83) - .25, 'cut')
def s09(t):
    v = sec_fund.view(None, None, 3.0, lerp(-8, 2, eio(t, A(64), A(82))))
    sec_fund.cols(v, t, A(65), 'a', dt=(Z(82) - A(65)) / 5.0, size=40)
    say(v, t, 62, ['الآن اسألوا السؤال *الأهم*'], 1800, 180, size=70)
    say(v, t, 63, ['أين ذهب المال داخل كل *دولة*'], 1800, 300, size=70)
    say(v, t, 64, ['الجواب في *القطاعات*'], 1800, 420, size=70)
    source(v, t, A(64), A(82), SRC_SFD); return v

@shot(A(83) - .25, A(91) - .25, 'push', .5)
def s10(t):
    v = africa.view(22, 6, 3.8, lerp(-5, 2, eio(t, A(83), A(90))), 52, 36)
    tiles(v, t, A(86), 40, x=-.55, y=.66, z=.1, size=1.0)
    money(v, t, A(84), Z(84), 1850, 1800, 240, 150, unit='مليون', cur='$', out=Z(85))
    count(v, t, A(85), Z(85), 0, 75, 1800, 460, 170, 'مشروعاً صحياً')
    say(v, t, 86, ['*أربعون* مشروعا صحيا في أفريقيا وحدها'], 1800, 660, size=60)
    say(v, t, 90, ['*اثنين وأربعين ألف ميغاواط* مستدامة'], 1800, 790, size=62)
    source(v, t, A(83), A(90), SRC_SFD); return v

@shot(A(91) - .25, A(103) - .25, 'slab', .7)
def s11(t):
    v = arab.view(36, 27, 3.0, lerp(-6, 2, eio(t, A(91), A(102))), 48, 36)
    arab.glow(v, 'ar', ['EGY', 'PSE', 'MAR', 'OMN', 'BHR', 'SDN', 'YEM', 'JOR', 'LBN', 'SYR'], eio(t, A(95), A(100)) * .55)
    for pt, nm_, a_, b_ in [(CAI, 'مصر', A(95), Z(96) + .4), (RAM, 'فلسطين', A(97), Z(97) + .4), (RAB, 'المغرب', A(98), Z(98) + .4)]:
        arab.spot(v, t, a_, *pt, r=8)
        arab.name(v, t, a_ + .2, b_, *pt, nm_, '', dx=190, dy=-110, size=46)
    compare(v, t, [('مصر', 31.47, '31.5', A(96), HERO), ('فلسطين', 18, '18', A(97), PAPER), ('المغرب', 13.5, '13.5', A(98), RIVAL)], 1800, 250, 1000, 150, out=Z(102), size=46)
    say(v, t, 94, ['ومن الرياض انطلقت القروض إلى كل *عاصمة عربية* تقريبا'], 1800, 760, size=60)
    source(v, t, A(91), A(102), SRC_SFD); return v

@shot(A(103) - .25, A(121) - .25, 'cut')
def s12(t):
    k = eio(t, A(103), A(120)); v = cam('workshop', lerp3((.5, 1.3, 2.0), (.1, 1.0, 1.5), k), (0, .82, -.05), 36, dof=5, focus=lerp(2.0, 1.4, k))
    motes(v, t)
    steps(v, t, [('سؤال الدين', A(105)), ('سؤال الأثر', A(174)), ('سؤال الصيانة', A(177))], 1750, 240, out=A(121) - .3)
    say(v, t, 103, ['لكن هل كل قصة نجاح بلا *أسئلة*'], 1800, 620, size=68)
    say(v, t, 107, ['يضع الصندوق *الاستدامة والشفافية* في قلب قيمه المعلنة'], 1800, 740, size=60)
    money(v, t, A(110), Z(110), 800, 1800, 880, 130, unit='مليون دولار', cur='$', out=Z(113))
    return v

@shot(A(121) - .25, A(148) - .25, 'push', .5)
def s13(t):
    v = world.view(None, None, 4.2, lerp(3, -4, eio(t, A(121), A(147))), 52, 36)
    world.spot(v, t, A(127), *HON, r=8)
    world.spot(v, t, A(127), *PAR, r=8)
    world.spot(v, t, A(127), *BRI, r=8)
    world.name(v, t, A(128), Z(130) + .5, *HON, 'جزر سليمان', 'أول مشروع 2024', dx=200, dy=-120, size=46)
    count(v, t, A(122), Z(122), 0, 17, 1800, 240, 180, 'اتفاقية')
    count(v, t, A(123), Z(123), 0, 13, 1800, 460, 160, 'دولة')
    money(v, t, A(124), Z(124), 3702, 1800, 680, 140, unit='مليون ريال', cur='SAR', out=Z(126))
    say(v, t, 127, ['دخلت *سورينام وجزر سليمان وباربادوس* المحفظة لأول مرة'], 1800, 880, size=58)
    source(v, t, A(121), A(147), SRC_SFD); return v

@shot(A(148) - .25, A(170) - .25, 'whip', .45)
def s14(t):
    v = sec_proj.view(None, None, 3.0, lerp(-7, 2, eio(t, A(148), A(169))))
    sec_proj.cols(v, t, A(150), 'a', dt=(Z(169) - A(150)) / 5.0, size=38)
    say(v, t, 148, ['انظروا إلى أرقام القطاعات *مرة أخرى*'], 1800, 180, size=66)
    say(v, t, 151, ['يعني *مدارس* تفتح أبوابها كل صباح'], 1800, 300, size=64)
    say(v, t, 152, ['و*مستشفيات* تستقبل مرضاها بلا موعد بعيد'], 1800, 420, size=62)
    source(v, t, A(148), A(169), SRC_SFD); return v

@shot(A(170) - .25, A(205) - .25, 'cut')
def s15(t):
    v = arab_sar.view(None, None, 3.1, lerp(-8, 2, eio(t, A(170), A(204))))
    arab_sar.cols(v, t, A(160), 'a', dt=(Z(169) - A(160)) / 10.0, size=34)
    say(v, t, 170, ['لكن الأسئلة الصعبة لا تختفي لأن *الأرقام كبيرة*'], 1800, 180, size=62)
    say(v, t, 171, ['أول سؤال هو سؤال *الدين*'], 1800, 300, size=66)
    say(v, t, 177, ['والسؤال الثالث هو سؤال *الصيانة*'], 1800, 420, size=66)
    source(v, t, A(170), A(204), SRC_SFD); return v

@shot(A(205) - .25, Z(232) + 1.2, 'slab', .7)
def s16(t):
    v = world.view(None, None, 4.0, lerp(-4, 3, eio(t, A(205), Z(232))), 52, 36)
    world.glow(v, 'fin', ['SAU', 'EGY', 'MAR', 'NGA', 'PAK', 'CUB', 'ALB'], eio(t, A(217), A(221)) * .55)
    world.spot(v, t, A(228), *MAS, r=8)
    world.spot(v, t, A(229), *KIG, r=8)
    world.spot(v, t, A(230), *TIR, r=8)
    count(v, t, A(219), Z(219), 0, 808, 1800, 240, 180, 'قرضاً')
    count(v, t, A(218), Z(218), 0, 101, 1800, 460, 160, 'دولة')
    money(v, t, A(220), Z(220), 83, 1800, 680, 150, unit='مليار ريال', cur='SAR', out=Z(221))
    say(v, t, 214, ['هذا هو *صندوق التنمية السعودي*'], 1800, 860, size=70)
    say(v, t, 226, ['فمن يملك *قطعة التنمية* في يدك'], 1800, 150, size=66)
    source(v, t, A(205), Z(232), SRC_SFD); return v

def thumb(t):
    v = cam('workshop', (.3, 1.25, 1.9), (0, .8, -.05), 36, dof=4, focus=1.9, exposure=1.3)
    scrim(v, 'r', .62, .6)
    put(v, 'من الرياض', 1820, 300, 210, halo=.8, wt='k')
    put(v, 'إلى 101 دولة', 1820, 560, 230, HERO_T, halo=.8, wt='k')
    put(v, '808 قروض صنعت حياة', 1820, 800, 120, PAPER, halo=.8, wt='s')
    return v
