# ================================================================== EPISODE 18 · THE EUROPEAN ANSWER
import datetime


def fmt(n): return f"{int(round(n)):,}"

def W_(line, key, frac=0.5, nth=1):
    return word_at(line, key, frac, nth)


RADIO_TAG = 'ON AIR'
for _i, _tag in dict(open='LOUDSPEAKER OF THE BASE', md1='THE LAST VOTE', se1='BY RADIO', km1='FRANZ JOSEF LAND', cn1='ON THE PHONE', us1='ON THE PHONE', fr1='THE ANSWER', se2='LOUDSPEAKER OF THE BASE', km2='AT THE OLD STATION', se3='BY RADIO', ne1='ON TELEVISION', ro1='CONSTANȚA', nl1='PORT OF ROTTERDAM').items():
    LN[_i]['meta']['tag'] = _tag

GREY, GREEN, AMBER = (110, 118, 132), (110, 220, 140), (240, 170, 70)
VBLUE, RED_, GOLD = (70, 135, 255), (235, 64, 52), (255, 205, 90)
EUC, ICE, WHT = (120, 170, 255), (190, 220, 245), (232, 238, 246)
CAP = {'BEL': (4.35, 50.85), 'LUX': (6.13, 49.61), 'DEU': (13.4, 52.52), 'ITA': (12.5, 41.9), 'ESP': (-3.7, 40.42), 'PRT': (-9.14, 38.72), 'GRC': (23.73, 37.98),
       'CYP': (33.38, 35.17), 'SVN': (14.51, 46.06), 'HRV': (15.98, 45.81), 'BGR': (23.32, 42.70), 'ROU': (26.10, 44.43), 'POL': (21.01, 52.23), 'LTU': (25.28, 54.69),
       'LVA': (24.11, 56.95), 'EST': (24.75, 59.44), 'FIN': (24.94, 60.17), 'SWE': (18.07, 59.33), 'FRA': (2.35, 48.86), 'HUN': (19.04, 47.50), 'MDA': (28.86, 47.01)}
FED = set(CAP); assert len(FED) == 21

# moments shared with make_audio.py
T_NOB = W_('c0b', 'forty', .40) - .5
T_MIC0 = W_('c0b', 'microphone', .72) - .8
T_VOTE = W_('n2', 'Ten', .42) - .3
T_NO = W_('n2', 'Ten', .60, 2) - .1
T_SIL = W_('n2', 'silent', .88) - .8
T_ASH = W_('n3', 'ash', .30) - .3
T_LAUGH = W_('n4', 'laugh', .40) - .3
T_FIND = W_('n4', 'map', .72) - .5
T_BASE = W_('n5', 'base', .40) - .4
T_TREE = W_('n5', 'tree', .95) - .4
T_BEARM = W_('n7', 'bear', .20) - .2
T_VEG = W_('n7', 'one', .78) - .3
T_JULY = W_('n8', 'July', .42) - .3
T_WHEEL = W_('n8', 'breaks', .66) - .1
T_GONE = S('n9') - .1
T_CALL = W_('n10', 'call', .36) - .2
T_CHESS = W_('n11', 'chess', .66) - .9
T_COLDW = W_('n12', 'answer', .82) - .2
T_MSG = W_('n13', 'You', .58) - .3
T_CMD = W_('n14', 'commander', .62) - .5
T_MNO = E('n14') - .55
T_WA = W_('n15', 'Washington', .42) - .3
T_BE = W_('n15', 'Beijing', .55) - .3
T_STOPW = W_('n15', 'Stop', .97) - .3
T_FIRE = W_('n17', 'fires', .32) - .1
T_CHAIN = W_('n18', 'fires', .42) - .3
T_HALF = W_('n19', 'half', .18) - .2
T_29 = W_('n19', 'twenty', .62) - .8
T_TWICE = W_('n19', 'Twice', .96) - .2
T_STORY = W_('n21', 'old', .20) - .7
T_MIC = W_('n21', 'takes', .42) - .3
T_RIDE = W_('n22', 'four', .35) - .5
T_SPACE = S('n23') - .1
T_148 = W_('n23', 'hundred', .55) - .2
T_150 = W_('n23', 'hundred', .84, 2) - .3
T_SEM = W_('n24', 'other', .36) - .3
T_DOOR = W_('n25', 'two', .60) - .5
T_KEY1 = W_('n26', 'turns', .05) + .1
T_KEY2 = W_('n26', 'turns', .14, 2) + .1
T_KEY3 = E('n26') - .55
T_WHISP = W_('n28', 'whispers', .85) - .3
T_BEAR = S('n29') - .1
T_TURN = W_('n30', 'turn', .20) - .2
T_WHITE = E('n31') + .75
T_COL = W_('n32', 'base', .24) - .5
T_RUN = W_('n32', 'bears', .46) - .4
T_COL2 = W_('n32', 'hundred', .62) - .5
T_FAR = W_('n33', 'very', .66) - .2
T_KNIGHT = S('se3') + .25
T_VID = W_('n34', 'hundred', .72) - .4
T_PARIS = W_('n35', 'Paris', .40) - .5
T_BED = W_('n35', 'Only', .74) - .2
T_NTV = W_('n36', 'Nelu', .34) - .4
T_SECOND = W_('n36', 'second', .92) - .3
T_FLASHB = W_('n37', 'Nine', .16) - .2
T_SIX = W_('n38', 'six', .95) - .5
T_PAGE = S('n40') - .1
T_QUOTE = S('n41') - .1
T_BOAT = S('n42') - .1
T_CALLS = W_('n43', 'calls', .74) - .6
T_FOUND = W_('n44', 'finds', .52) - .4
T_OPEN = W_('n44', 'police', .70) - .3
T_LAUGH2 = S('n45') + .1
T_BACK = W_('n45', 'calls', .34) - .3
T_ONEQ = W_('n45', 'forty', .78) - .6
T_SCALE = W_('n46', 'scale', .62, 2) - .1
T_WALL = W_('n47', 'wall', .40) - .7
T_HUM = W_('n47', 'humming', .92) - .5
T_COUNT = W_('n48', 'Femke', .46) - .3
T_MIH = W_('n48', 'Mihai', .90) - .4
T_BLACK = E('n49') + .35
T_BANG = E('n49') + 1.15
T_KM = W_('n50', 'forty', .42) - .5
T_FOURK = W_('n50', 'four', .84) - .4
T_NBODY = W_('n51', 'nobody', .78) - .2
T_NATO = W_('n52', 'NATO', .52) - .4
T_RING = W_('n52', 'Washington', .84) - .4


def _hd(d, m, y=2036):
    x = datetime.date(y, m, d)
    return dict(date=x.strftime('%d %b %Y').upper(), day=f'ARMISTICE + {(x - datetime.date(2031, 4, 15)).days} DAYS')


ESC = {0: 'PEACE', 1: 'TENSION', 2: 'CRISIS', 3: 'ULTIMATUM', 4: 'NUCLEAR ALERT', 5: 'NUCLEAR WAR', 6: 'COLD WAR'}
RH = dict(day='REAL HISTORY', clock='', dead=0, ref=0, nuc=0)
SIMD = dict(dead=40991, ref=600000, nuc=8)
EVENTS = [
    (0.0, dict(SIMD, **_hd(30, 6), clock='08:32', war=22, esc=5), False),
    (S('ch1'), dict(clock='05:30', esc=5), False),
    (S('n2'), dict(clock='05:38'), False),
    (S('md1'), dict(clock='05:41'), False),
    (S('n4'), dict(clock='05:43'), False),
    (S('n5'), dict(clock='06:10'), False),
    (S('ch2'), dict(RH, date='1943', esc=4, war=0), False),
    (S('n7'), dict(date='MAY 1944'), False),
    (T_JULY, dict(date='JUL 1944', esc=4), False),
    (S('ch3'), dict(SIMD, **_hd(30, 6), clock='07:00', war=22, esc=5), False),
    (S('n13'), dict(clock='07:03'), False),
    (S('n14'), dict(clock='07:10'), False),
    (S('ch4'), dict(clock='08:00', esc=5), False),
    (S('us1'), dict(clock='08:02'), False),
    (S('ch5'), dict(RH, date='JUN 1983', esc=6, war=0), False),
    (T_29, dict(date='DEC 2012', esc=0), False),
    (S('ch6'), dict(SIMD, **_hd(30, 6), clock='08:30', war=22, esc=5), False),
    (S('se2'), dict(clock='08:32'), False),
    (S('n22'), dict(clock='08:36'), False),
    (S('n23'), dict(clock='08:45'), False),
    (S('n24'), dict(clock='08:47'), False),
    (S('n25'), dict(clock='08:50'), False),
    (T_KEY3, dict(clock='08:52'), True),
    (S('ch7'), dict(clock='09:08'), False),
    (S('km2'), dict(clock='09:10'), False),
    (S('n29'), dict(clock='09:11'), False),
    (S('n31'), dict(clock='09:12'), False),
    (T_WHITE, dict(clock='09:12', nuc=9), True),
    (S('n33'), dict(clock='11:46'), False),
    (S('ch8'), dict(clock='21:00', esc=4), False),
    (S('n35'), dict(_hd(3, 7), clock='12:00', esc=2, war=0), False),
    (S('n36'), dict(_hd(9, 7), clock='07:50', esc=2), False),
    (S('n38'), dict(clock='07:55', esc=3), False),
    (S('ch9'), dict(RH, date='02 AUG 1939', esc=1), False),
    (S('ch10'), dict(SIMD, **_hd(9, 7), clock='07:10', war=0, esc=2, nuc=9), False),
    (S('n44'), dict(clock='07:12'), False),
    (S('n45'), dict(clock='07:20', esc=1), False),
    (S('n46'), dict(clock='07:26', esc=3), False),
    (S('n47'), dict(clock='07:30', esc=4), False),
    (S('nl1'), dict(clock='07:31', esc=5), True),
    (S('n48'), dict(clock='07:33'), False),
    (S('n49'), dict(clock='07:58'), False),
    (T_BANG, dict(clock='07:58', nuc=10), True),
    (S('tv1a'), dict(clock='08:10', ref=1100000), False),
    (T_FOURK, dict(dead=44991), False),
    (S('n51'), dict(clock='10:00'), False),
    (S('n52'), dict(clock='12:00'), False),
]
PILLS = {'moldova': ('3 HOURS EARLIER', 'a'), 'votes': ('A BOMB, YES OR NO?', 'r'), 'minister': ('MOLDOVA', 'b'), 'find': ('THE LONELIEST BASE', 'a'), 'fjl': ('A REAL PLACE', 'g'), 'basew': ('A REAL PLACE', 'g'), 'hut': ('REAL HISTORY', 'g'), 'eat': ('REAL HISTORY', 'g'), 'plane': ('REAL HISTORY', 'g'), 'empty': ('REAL HISTORY', 'g'),
         'keys': ('KEY ROOM · LUXEMBOURG', 'b'), 'jan': ('JĀNIS, 22 · LATVIA', 'b'), 'chess': ('ONE MOVE A DAY', 'b'), 'cold': ('SEMYON, 58', 'a'), 'jan2': ('TWO HOURS', 'r'), 'msgr': ('SEMYON, 58', 'a'), 'office': ('THE COMMANDER', 'r'), 'phones': ('2 PHONES, 1 WORD', 'a'),
         'game': ('REAL HISTORY', 'g'), 'gmsg': ('REAL HISTORY', 'g'), 'gchain': ('REAL HISTORY', 'g'), 'report': ('REAL HISTORY', 'g'), 'win': ('42 MINUTES', 'r'), 'story': ('1944', 'g'), 'mic': ('THE FIRST LIE', 'a'), 'ride': ('8 KILOMETRES', 'b'), 'sat': ('SEEN FROM SPACE', 'b'), 'office2': ('TWO ARE MISSING', 'r'), 'two': ('150 OF 150', 'b'), 'sat2': ('150 OF 150', 'b'), 'keys2': ('KEY ROOM · LUXEMBOURG', 'r'),
         'look': ('NO BEARS', 'a'), 'talk': ('2 MINUTES', 'r'), 'bears': ('THREE LITTLE BEARS', 'b'), 'backs': ('1 MINUTE', 'r'), 'column': ('NOBODY DIES', 'b'), 'brun': ('NOBODY DIES', 'b'), 'column2': ('NOBODY DIES', 'b'), 'wait': ('LATVIA', 'b'), 'chess2': ('SEMYON IS ALIVE', 'b'), 'tvgen': ('THE GENERAL', 'r'), 'video': ('150 VIDEOS', 'b'), 'tvtalk': ('DAY 4', 'b'), 'paris': ('DAY 4', 'b'), 'bed': ('KEY 3', 'a'), 'eatm': ('DAY 9 · CONSTANȚA', 'a'), 'tvnelu': ('DAY 9', 'a'), 'stopm': ('DAY 9 · CONSTANȚA', 'r'), 'flashb': ('9 DAYS AGO', 'a'), 'route': ('WHERE IS THE SHIP?', 'r'),
         'house': ('REAL HISTORY', 'g'), 'page': ('REAL HISTORY', 'g'), 'quote': ('A REAL LETTER', 'g'), 'boat': ('REAL HISTORY', 'g'), 'rott': ('ROTTERDAM', 'b'), 'pcall': ('CONSTANȚA IS CALLING', 'a'), 'femke': ('FEMKE, 51', 'b'), 'truck': ('6 MINUTES', 'a'), 'openb': ('ONLY ICE CREAM', 'b'), 'femke2': ('ONLY ICE CREAM', 'b'), 'mask': ('ONE QUESTION', 'a'), 'scale': ('TOO HEAVY', 'r'), 'wall': ('BEHIND THE ICE CREAM', 'r'), 'alarm': ('EVERYBODY OUT', 'r'), 'siren': ('EVERYBODY OUT', 'r'), 'count': ('STILL ON THE PHONE', 'r'), 'mcount': ('STILL ON THE PHONE', 'r'), 'rott2': ('WHO WAS IT?', 'r'), 'tvgen2': ('WHO WAS IT?', 'r'), 'nato': ('ONE FOR ALL', 'a'), 'ringw': ('WASHINGTON', 'r'), 'poll': ('A PHONE IS RINGING', 'r')}


def status_pill(fr, t, s):
    sc = next((o for o in SCENES if o['t0'] <= t < o['t1']), None)
    if sc is None or sc.get('card'): return
    if V and any(S(g[0]) - 0.35 <= t <= E(g[-1]) + 0.35 for g in GRIDS.values()): return
    sid = sc['id']; COL = dict(a=((20, 10, 0), (240, 170, 70)), r=((255, 255, 255), (150, 20, 20)), g=((255, 255, 255), (20, 100, 55)), b=((255, 255, 255), (30, 75, 170)))
    q = PILLS.get(sid)
    if sid == 'open': q = ('A NUCLEAR BOMB IS COMING', 'r') if t > T_NOB else ('NEAR THE NORTH POLE', 'b')
    elif sid == 'votes' and t > T_SIL: q = ('MOLDOVA IS SILENT', 'a')
    elif sid == 'minister' and t > S('md1'): q = ('11 AGAINST 10', 'b')
    elif sid == 'sat' and t > T_150: q = ('TWO ARE MISSING', 'r')
    elif sid == 'talk' and t < S('km2') - .2: q = ('NO BEARS', 'a')
    elif sid == 'jan2' and t < T_MSG: q = ('JĀNIS, 22 · LATVIA', 'b')
    elif sid == 'wait' and t > T_FAR: q = ('A SIGNAL', 'g')
    elif sid == 'scale' and t < T_SCALE + .9: q = ('ONE QUESTION', 'a')
    elif sid in ('flash', 'bang'): q = None
    if not q: return
    fg, bg = COL[q[1]]; x, y = (W // 2, 455) if V else (W - 30, 166)
    pill(fr, q[0], x, y, 26 if V else 22, fg, bg, 1, 'cm' if V else 'rm')
