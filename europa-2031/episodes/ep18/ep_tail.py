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


def draw_hud(fr, t):
    if os.environ.get('NOHUD'): return
    s = hud_state(t)
    spr = hud_sprite(s['date'], s['day'], s.get('clock', ''), int(s['dead']), int(s['ref']), int(round(s['nuc'])),
                     int(round(s['war'])), s['esc'], False)
    if V:
        blit(fr, spr, 40, 150)
    else:
        blit(fr, spr, 0, 0)
        blit(fr, text_spr('REAL HISTORY · DRAWN' if s['day'] == 'REAL HISTORY' else 'SIMULATION · NOT REAL', 'mono', 18, (240, 170, 70), 500), W - 30, 112, 1, 'rt')
    status_pill(fr, t, s)




# ------------------------------------------------------------------ places
MOSCOW = (37.62, 55.75); BRUX = (4.37, 50.84); LUXB = (6.17, 49.64); WASH = (-77.04, 38.90); BEIJ = (116.40, 39.90); FJL = (47.3, 80.8); LATV = (27.62, 56.88); POLE = (47.3, 84.9); ROTT, MAAS = (4.48, 51.92), (3.99, 51.95)
FIELD, CONS, CRIM = (28.80, 46.90), (28.64, 44.17), (33.3, 45.35)
ROUTE = [(28.8, 44.1), (29.3, 42.6), (29.15, 41.25), (28.4, 40.75), (26.2, 40.0), (25.2, 38.2), (23.2, 36.1), (18.0, 36.2), (11.6, 37.5), (5.0, 37.7), (-2.0, 36.2), (-5.6, 35.95), (-9.6, 36.9), (-10.2, 43.4), (-5.8, 48.8), (-1.5, 49.95), (1.4, 50.95), (3.3, 51.9)]
BASES = [(33.2, 68.4), (39.6, 64.3), (42.1, 52.0), (46.3, 51.4), (58.6, 58.7), (60.4, 55.2), (83.5, 56.0), (104.2, 52.9), (128.6, 51.4), (158.0, 53.2)]       # schematic: these are not real addresses


def kmv(h, v): return v if V else h


CHD = E('n18') - T_CHAIN
FLAT = cam(0, 0, 2000)
LUX_A, LUX_B = cam(kmv(6.9, 6.17), kmv(49.66, 49.55), kmv(230, 190)), cam(kmv(6.7, 6.17), kmv(49.65, 49.57), kmv(180, 150))
ART = ('open', 'minister', 'basew', 'hut', 'eat', 'plane', 'empty', 'jan', 'chess', 'cold', 'jan2', 'msgr', 'office', 'game', 'gmsg', 'gchain', 'report', 'win', 'story', 'mic', 'ride', 'sat', 'office2', 'two', 'sat2', 'look', 'talk', 'bears', 'backs', 'flash', 'column', 'brun', 'column2', 'wait', 'chess2', 'tvgen', 'video', 'tvtalk', 'paris', 'bed', 'eatm', 'tvnelu', 'stopm', 'flashb', 'house', 'page', 'quote', 'boat', 'pcall', 'femke', 'truck', 'openb', 'femke2', 'mask', 'scale', 'wall', 'alarm', 'siren', 'count', 'mcount', 'bang', 'tvgen2', 'ringw')      # drawn scenes: no map underneath
SCENES = [
    dict(id='open', t0=0.0, t1=S('title'), a=FLAT, b=FLAT),
    dict(id='title', t0=S('title'), t1=S('ch1'), card=True),
]
F_ = lambda sid, first: (sid, first, FLAT, FLAT)
_CH = [('ch1', [('moldova', 'n1', cam(kmv(33, 33.2), kmv(50.5, 50.9), kmv(1900, 1950)), cam(kmv(33, 33.2), kmv(50.3, 50.9), kmv(1750, 1850))), ('votes', 'n2', cam(kmv(20, 14), kmv(51.5, 51), kmv(4700, 3300)), cam(kmv(20, 14), kmv(51.5, 51), kmv(4400, 3100))), F_('minister', 'n3'), ('find', 'n4', cam(kmv(84, 58), kmv(69.5, 66.0), kmv(5200, 5200)), cam(kmv(80, 56), kmv(71.0, 68.5), kmv(4800, 4600))), ('fjl', 'n5', cam(kmv(50, 47.3), kmv(80.2, 80.2), kmv(1150, 760)), cam(kmv(50, 47.3), kmv(80.4, 80.5), kmv(900, 620))), F_('basew', T_BASE)]),
       ('ch2', [F_('hut', 'n6'), F_('eat', 'n7'), F_('plane', T_JULY), F_('empty', 'n9')]),
       ('ch3', [('keys', 'n10', LUX_A, LUX_B), F_('jan', 'n11'), F_('chess', T_CHESS), F_('cold', 'n12'), F_('jan2', 'n13'), F_('msgr', S('se1') - .3), F_('office', T_CMD)]),
       ('ch4', [('phones', 'n15', cam(kmv(20, 20), kmv(46, 47), kmv(11800, 11000)), cam(kmv(20, 20), kmv(46, 47), kmv(11200, 10500)))]),
       ('ch5', [F_('game', 'n16'), F_('gmsg', 'n17'), F_('gchain', 'n18'), F_('report', 'n19')]),
       ('ch6', [F_('win', 'n20'), F_('story', T_STORY), F_('mic', T_MIC), F_('ride', 'n22'), F_('sat', 'n23'), F_('office2', 'n24'), F_('two', 'n25'), F_('sat2', T_DOOR + 1.1), ('keys2', 'n26', LUX_A, LUX_B)]),
       ('ch7', [F_('look', 'n27'), F_('talk', 'km2'), F_('bears', 'n29'), F_('backs', 'n30'), F_('flash', 'n31'), F_('column', T_COL), F_('brun', T_RUN), F_('column2', T_COL2), F_('wait', 'n33'), F_('chess2', S('se3') - .35)]),
       ('ch8', [F_('tvgen', 'n34'), F_('video', T_VID), F_('tvtalk', 'n35'), F_('paris', T_PARIS), F_('bed', T_BED), F_('eatm', 'n36'), F_('tvnelu', T_NTV), F_('stopm', 'n37'), F_('flashb', T_FLASHB), ('route', 'n38', cam(kmv(9, 9), kmv(44.5, 44.5), kmv(3500, 3900)), cam(kmv(9, 9), kmv(44.8, 45.0), kmv(3300, 3700)))]),
       ('ch9', [F_('house', 'n39'), F_('page', 'n40'), F_('quote', 'n41'), F_('boat', 'n42')]),
       ('ch10', [('rott', 'n43', cam(kmv(4.9, 4.4), kmv(52.1, 52.05), kmv(430, 260)), cam(kmv(4.6, 4.3), kmv(52.0, 51.98), kmv(260, 170))), F_('pcall', T_CALLS), F_('femke', 'n44'), F_('truck', T_FOUND), F_('openb', T_OPEN), F_('femke2', T_BACK), F_('mask', T_ONEQ), F_('scale', 'n46'), F_('wall', 'n47'), F_('alarm', S('nl1') - .25), F_('siren', 'n48'), F_('count', T_COUNT), F_('mcount', T_MIH), F_('bang', T_BLACK),
                  ('rott2', S('tv1a') - .3, cam(kmv(4.45, 4.25), kmv(51.99, 51.97), kmv(120, 92)), cam(kmv(4.42, 4.25), kmv(51.98, 51.96), kmv(108, 84))), F_('tvgen2', 'n51'), ('nato', 'n52', cam(kmv(-26, -6), kmv(50, 51), kmv(8000, 6400)), cam(kmv(-28, -6), kmv(50, 51), kmv(7600, 6100))), F_('ringw', T_RING), ('poll', 'n53', cam(kmv(-26, -6), kmv(50, 51), kmv(8000, 6400)), cam(kmv(-24, -6), kmv(50, 51), kmv(7600, 6100)))])]
_T = lambda q: q if isinstance(q, float) else S(q)
for k, (ch, subs) in enumerate(_CH):
    nxt = _CH[k + 1][0] if k + 1 < len(_CH) else None
    SCENES.append(dict(id=ch, t0=S(ch), t1=_T(subs[0][1]), card=True))
    for q, (sid, first, a, b) in enumerate(subs):
        end = _T(subs[q + 1][1]) if q + 1 < len(subs) else (S(nxt) if nxt else TOTAL + 1)
        SCENES.append(dict(id=sid, t0=_T(first), t1=end, a=a, b=b, poi=None))


def blackout(c, t, sid):
    return np.ones((H, W), np.float32)


def hud_state(t):
    st, prev, tch = {}, {}, {}
    for te, vals, anim in EVENTS:
        if te > t: break
        for k, v in vals.items():
            prev[k] = st.get(k, v) if anim else v
            st[k] = v; tch[k] = te
    out = dict(st)
    for k in ('dead', 'ref', 'nuc', 'war'):
        if k in tch:
            u = ease((t - tch[k]) / 1.4)
            out[k] = prev[k] + (st[k] - prev[k]) * u
    return out


@lru_cache(maxsize=512)
def hud_sprite(date, day, clock, dead, ref, nuc, war, esc, blink):
    w, h = (1000, 270) if V else (1920, 104)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w, h], fill=(6, 9, 15, 205))
    d.line([0, h - 1, w, h - 1], fill=(120, 130, 150, 120), width=2)
    red, amber, yel, wht, grey = (235, 64, 52), (240, 170, 70), (255, 214, 92), (240, 242, 245), (140, 148, 160)
    lab = font('mono', 19 if V else 17, 500)

    def col(x, y, label, val, color, vs):
        d.text((x, y), label, font=lab, fill=grey)
        d.text((x, y + (24 if V else 20)), val, font=font('osw', vs, 600), fill=color)

    sub = (f'WAR DAY {day}' if isinstance(day, int) else str(day)) + (f' · {clock}' if clock else '')
    cols = [(255, 200, 80), (245, 160, 60), (240, 110, 50), (230, 60, 45), (200, 20, 30)]
    if V:
        d.text((28, 16), date, font=font('osw', 52, 600), fill=wht)
        d.text((30, 86), sub, font=font('mono', 26, 500), fill=red)
        tag = 'SIMULATION · NOT REAL'
        tw = font('mono', 18, 500).getlength(tag)
        d.rectangle([w - tw - 44, 22, w - 20, 54], outline=amber, width=2)
        d.text((w - tw - 32, 26), tag, font=font('mono', 18, 500), fill=amber)
        xs = [28, 268, 520, 760]
        col(xs[0], 128, 'DEAD', fmt(dead), wht, 40); col(xs[1], 128, 'REFUGEES', fmt(ref), amber, 40)
        col(xs[2], 128, 'NUCLEAR', fmt(nuc), yel, 40); col(xs[3], 128, 'AT WAR', fmt(war), red, 40)
        by, sx, sw = 222, 190, 108
        d.text((28, by + 2), 'ESCALATION', font=lab, fill=grey)
        for i in range(5):
            on = i < esc; c = cols[i]
            if on and i == esc - 1 and blink: c = tuple(min(255, int(v * 1.25)) for v in c)
            d.rectangle([sx + i * (sw + 6), by, sx + i * (sw + 6) + sw, by + 22], fill=c + (255,) if on else (40, 44, 52, 255))
        d.text((sx + 5 * (sw + 6) + 10, by - 2), f'{esc} · {ESC[esc]}', font=font('osw', 24, 600), fill=red if esc >= 4 else amber)
    else:
        d.text((26, 6), date, font=font('osw', 40, 600), fill=wht)
        d.text((28, 62), sub, font=font('mono', 18, 500), fill=red)
        xs = [350, 560, 800, 1050]
        col(xs[0], 14, 'DEAD', fmt(dead), wht, 42); col(xs[1], 14, 'REFUGEES', fmt(ref), amber, 42)
        col(xs[2], 14, 'NUCLEAR DETONATIONS', fmt(nuc), yel, 42); col(xs[3], 14, 'COUNTRIES AT WAR', fmt(war), red, 42)
        d.text((1340, 14), 'ESCALATION', font=lab, fill=grey)
        sx, sw = 1340, 96
        for i in range(5):
            on = i < esc; c = cols[i]
            if on and i == esc - 1 and blink: c = tuple(min(255, int(v * 1.25)) for v in c)
            d.rectangle([sx + i * (sw + 6), 40, sx + i * (sw + 6) + sw, 58], fill=c + (255,) if on else (40, 44, 52, 255))
        d.text((sx, 64), f'{esc} · {ESC[esc]}', font=font('osw', 24, 600), fill=red if esc >= 4 else amber)
    return np.array(im)


def hud_on(t):
    return True



def _load_rivers():
    out = []
    for fn in ('ne_10m_rivers.geojson', 'ne_10m_rivers_europe.geojson'):
        p = os.path.join(A, fn)
        if not os.path.exists(p): continue
        for ft in json.load(open(p))['features']:
            g = shape(ft['geometry'])
            if not g.intersects(box(-12, 34, 50, 72)): continue
            for ln in getattr(g, 'geoms', [g]):
                xy = np.asarray(ln.coords)
                x, y = merc(xy[:, 0], xy[:, 1])
                out.append((np.c_[x, y], ft['properties'].get('scalerank', 6) or 6))
    return out


RIVERS = _load_rivers()


def kmv(h, v): return v if V else h


def scene_map(sc):
    if sc.get('map') is None:
        for o in SCENES:
            if o is not sc and o.get('map') is not None:
                o['map'] = None
        import gc; gc.collect()
        print('scene', sc['id'], flush=True)
        cams = [sc['a'], sc['b']]
        if V and sc.get('poi'):
            cams.append(cam(*sc['poi']))
        sc['map'] = HiResMap(cams)
    return sc['map']


# ------------------------------------------------------------------ camera: never still
SHOT = 3.0          # vertical cut length (s): ~20 cuts a minute in the TikTok parts
_PUNCH = [(1.00, 0.00, 0.00), (1.32, 0.10, -0.06), (1.18, -0.12, 0.05), (1.45, 0.04, 0.10), (1.10, -0.06, -0.10)]


def shot_cam(sc, t):
    """Base move a->b with ease; whip-in at the start of each scene; punch-in cuts every SHOT seconds in 9:16;
    a close-up on a place for the first seconds of a TikTok part."""
    u = (t - sc['t0']) / max(sc['t1'] - sc['t0'], 0.01)
    c = lerp_cam(sc['a'], sc['b'], min(u, 1))
    w = t - sc['t0']
    if w < 0.45 and not V:  # whip: fast pan settling on the opening frame (16:9 only)
        k = (1 - ease(w / 0.45))
        c = c + np.array([k * 0.55 * W / c[2], -k * 0.12 * H / c[2], 0])
    if V:  # 9:16: one smooth, slow push-in per scene
        c = np.array([c[0], c[1], c[2] * (1 + 0.06 * ease(min(u, 1)))])
    return c


def scene_angle(sc, t):
    u = (t - sc['t0']) / max(sc['t1'] - sc['t0'], 0.01)
    return (-1.6 + 3.2 * ease(min(u, 1))) * (1 if sum(map(ord, sc['id'])) % 2 else -1)


def rotate(fr, ang):
    M = cv2.getRotationMatrix2D((W / 2, H * FY), ang, 1.07)
    return cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


YY, XX = np.mgrid[0:H, 0:W]
HATCH = (((XX + YY) % 26) < 3)
VIG = (1 - 0.5 * np.clip(((XX - W / 2) / (W * 0.75)) ** 2 + ((YY - H * 0.55) / (H * 0.8)) ** 2, 0, 1)).astype(np.float32)[..., None]
del XX, YY
BORDER = (92, 104, 128)
BLUE, REDC, ORANGE, CYAN = (45, 105, 225), (215, 38, 32), (235, 125, 35), (80, 220, 230)
P = 30 if V else 26


def fade_in(t, t0, d=0.6):
    return min(max((t - t0) / d, 0), 1)


def km_px(lat, c):
    return 1000 / (40075016.686 * math.cos(math.radians(lat)) / Z8) * c[2]


def draw_rivers(fr, c):
    for xy, rank in RIVERS:
        if rank > (8 if c[2] > 0.8 else 5): continue
        q = np.empty_like(xy)
        q[:, 0] = (xy[:, 0] - c[0]) * c[2] + W / 2; q[:, 1] = (xy[:, 1] - c[1]) * c[2] + H * FY
        if q[:, 0].max() < 0 or q[:, 0].min() > W or q[:, 1].max() < 0 or q[:, 1].min() > H: continue
        cv2.polylines(fr, [np.round(q).astype(np.int32)], False, (30, 52, 86), 2 if c[2] > 0.8 else 1, cv2.LINE_AA)


def dashed(fr, pts, color, w=2, seg=16):
    for i in range(len(pts) - 1):
        p0, p1 = np.array(pts[i], float), np.array(pts[i + 1], float)
        n = max(1, int(np.hypot(*(p1 - p0)) / seg))
        for j in range(0, n, 2):
            a0 = p0 + (p1 - p0) * j / n; a1 = p0 + (p1 - p0) * min(j + 1, n) / n
            cv2.line(fr, tuple(a0.astype(int)), tuple(a1.astype(int)), color, w, cv2.LINE_AA)


# ------------------------------------------------------------------ widgets
@lru_cache(maxsize=256)
def card_spr(w, h, r, fill, outline=None):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([0, 0, w - 1, h - 1], r, fill=fill, outline=outline, width=2 if outline else 0)
    return np.array(im)


@lru_cache(maxsize=128)
def notif_spr(app, when, title, body, accent):
    w = 900 if V else 680
    lines = wrap(body, 'mont', 22, w - 110)[:2]
    h = 96 + 30 * len(lines)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 22, fill=(28, 32, 42, 236), outline=(70, 78, 96, 255), width=2)
    d.rounded_rectangle([22, 22, 62, 62], 10, fill=accent + (255,))
    d.text((34, 22), '!', font=font('osw', 30, 700), fill=(255, 255, 255))
    d.text((78, 18), app, font=font('mono', 18, 500), fill=(150, 158, 172))
    d.text((w - 24 - font('mono', 18, 500).getlength(when), 18), when, font=font('mono', 18, 500), fill=(150, 158, 172))
    d.text((78, 42), title, font=font('mont', 23 if not V else 25, 800), fill=(245, 246, 248))
    for i, ln in enumerate(lines):
        d.text((78, 80 + 30 * i), ln, font=font('mont', 22, 500), fill=(200, 205, 214))
    return np.array(im)


def notif_stack(fr, t, items, t_end):
    """items: (t_appear, app, when, title, body, accent); newest on top, slides in."""
    shown = [it for it in items if it[0] <= t < t_end + 0.4]
    if not shown: return
    a_end = 1 - fade_in(t, t_end, 0.4)
    x0 = (W - 900) // 2 if V else W - 720
    y = 860 if V else 206
    for it in reversed(shown[-3:] if V else shown[-4:]):
        spr = notif_spr(*it[1:])
        u = ease((t - it[0]) / 0.45)
        dx = 0 if V else int((1 - u) * 760)
        dy = int((1 - u) * -60) if V else 0
        blit(fr, spr, x0 + dx, y + dy, u * a_end)
        y += spr.shape[0] + 14


def timeline_bar(fr, t, year, a=1.0):
    if a <= 0: return
    y = 300 if V else 42
    x0, x1 = (90, W - 90) if V else (420, W - 420)
    rect(fr, x0 - 30, y - 28, x1 + 30, y + 46, (6, 9, 15), 0.7 * a)
    cv2.line(fr, (x0, y), (x1, y), (120, 130, 150), 2, cv2.LINE_AA)
    for yr in range(2026, 2032):
        x = x0 + (x1 - x0) * (yr - 2026) / 5
        cv2.line(fr, (int(x), y - 8), (int(x), y + 8), (120, 130, 150), 2, cv2.LINE_AA)
        blit(fr, text_spr(str(yr), 'mono', 20, (190, 196, 206), 500), x, y + 14, a, 'ct')
    x = x0 + (x1 - x0) * (min(max(year, 2026), 2031) - 2026) / 5
    cv2.line(fr, (x0, y), (int(x), y), (235, 64, 52), 4, cv2.LINE_AA)
    cv2.circle(fr, (int(x), y), 10, (235, 64, 52), -1, cv2.LINE_AA)
    cv2.circle(fr, (int(x), y), 4, (255, 255, 255), -1, cv2.LINE_AA)


def army_panel(fr, t, title, rows, t0, t1, note='ESTIMATES · SIMULATED', side='r'):
    """rows: (flag or None, label, v0, v1, ta, tb, color, suffix)"""
    if not (t0 <= t <= t1 + 0.4): return
    a = fade_in(t, t0, 0.4) * (1 - fade_in(t, t1, 0.4))
    w = 1000 if V else 560
    x = 40 if V else (W - w - 40 if side == 'r' else 30)
    y = 500 if V else (206 if side == 'r' else 250)
    h = 74 + 76 * len(rows)
    rect(fr, x, y, x + w, y + h, (6, 9, 15), 0.84 * a)
    rect(fr, x, y, x + w, y + 5, (240, 170, 70), a)
    blit(fr, text_spr(title, 'osw', 30, (255, 255, 255), 600, track=1), x + 22, y + 16, a)
    blit(fr, text_spr(note, 'mono', 16, (150, 158, 172), 500), x + w - 20, y + 26, a, 'rt')
    a_all = a
    for i, (fl, lab, v0, v1, ta, tb, col, suf) in enumerate(rows):
        yy = y + 70 + 76 * i
        tx = x + 22
        a = a_all * fade_in(t, ta - 0.25, 0.25)      # rows appear when they are spoken
        if a <= 0: continue
        if fl:
            f = flag(fl, 40); blit(fr, f, tx, yy + 10, a); tx += f.shape[1] + 16
        blit(fr, text_spr(lab, 'mono', 20, (190, 196, 206), 500), tx, yy + 4, a)
        u = ease((t - ta) / max(tb - ta, 0.01))
        v = v0 + (v1 - v0) * u
        val = (f'{v / 1e6:.0f}M' if abs(v1) >= 1e7 else f'{v / 1e6:.2f}M' if abs(v1) >= 1e6 else f'{v:.1f}' if v1 != int(v1) else fmt(v)) + suf
        blit(fr, text_spr(val, 'osw', 40, col, 600), x + w - 22, yy - 2, a, 'rt')
        bw = (w - 44) * min(1, abs(v) / max(abs(v0), abs(v1), 1))
        rect(fr, x + 22, yy + 54, x + 22 + bw, yy + 60, col, 0.8 * a)


TICK = ['EU STOCKS −11.2%', 'GAS (TTF) +210%', 'BRENT +38%', 'GOLD +9.4%', 'EUR/USD −4.1%', 'RON/EUR −6.3%',
        'BLACK SEA WAR-RISK INSURANCE ×10', 'FLIGHTS CANCELLED 14,200', 'WHEAT +44%', 'DEFENCE STOCKS +31%']


def ticker(fr, t, t0, t1, items=TICK):
    if not (t0 <= t <= t1): return
    a = fade_in(t, t0, 0.4) * (1 - fade_in(t, t1 - 0.4, 0.4))
    y = 1620 if V else H - 48
    rect(fr, 0, y, W, y + 48, (8, 10, 16), 0.9 * a)
    rect(fr, 0, y, 170, y + 48, (200, 30, 40), a)
    blit(fr, text_spr('MARKETS', 'osw', 26, (255, 255, 255), 700), 85, y + 24, a, 'cm')
    xx = 190 - ((t - t0) * 110) % 3000
    while xx < W:
        for it in items:
            col = (235, 80, 70) if '−' in it or 'CANCEL' in it else (110, 220, 140) if '+' in it else (240, 170, 70)
            s_ = text_spr(it, 'mono', 24, col, 500)
            if xx + s_.shape[1] > 0: blit(fr, s_, xx, y + 24, a, 'lm')
            xx += s_.shape[1] + 60
            if xx > W: break
    rect(fr, 0, y, 170, y + 48, (200, 30, 40), a)
    blit(fr, text_spr('MARKETS', 'osw', 26, (255, 255, 255), 700), 85, y + 24, a, 'cm')



def big_title(fr, l1, l2, a, y=None):
    if a <= 0: return
    if V:
        y = min(y or 520, 980)
        blit(fr, text_spr(l1, 'osw', 112, (255, 255, 255), 700, stroke=4), W // 2, y, a, 'ct')
        blit(fr, text_spr(l2, 'osw', 84, (235, 64, 52), 700, stroke=4), W // 2, y + 134, a, 'ct')
    else:
        y = y or 330
        blit(fr, text_spr(l1, 'osw', 104, (255, 255, 255), 700, stroke=4), 80, y, a, 'lt')
        blit(fr, text_spr(l2, 'osw', 80, (235, 64, 52), 700, stroke=4), 80, y + 128, a, 'lt')


def glitch(fr, t, t0, d=0.35):
    if not (t0 <= t < t0 + d): return
    k = 1 - (t - t0) / d
    sh = int(18 * k)
    fr[:, :, 0] = np.roll(fr[:, :, 0], sh, 1)
    fr[:, :, 2] = np.roll(fr[:, :, 2], -sh, 1)
    rng = np.random.default_rng(int(t * 100))
    for _ in range(int(8 * k)):
        y = rng.integers(0, H - 20); h = rng.integers(4, 18)
        fr[y:y + h] = np.roll(fr[y:y + h], rng.integers(-60, 60), 1)



def poly_mask(isos, c, q=4):
    m = np.zeros((H // q, W // q), np.uint8)
    ps = scr_polys(isos, c)
    if ps:
        cv2.fillPoly(m, [np.round(p / q).astype(np.int32) for p in ps], 255, cv2.LINE_AA)
    return m.astype(np.float32) / 255


def draw_line_geo(fr, pts, c, col, w):
    q = np.array([scr(lo, la, c) for lo, la in pts], np.int32)
    cv2.polylines(fr, [q], False, col, w, cv2.LINE_AA)


def path_pt(pts, u):
    pts = np.asarray(pts, float)
    seg = np.hypot(*(pts[1:] - pts[:-1]).T); L = seg.sum(); d = min(max(u, 0), 1) * L
    for i, s in enumerate(seg):
        if d <= s or i == len(seg) - 1:
            return pts[i] + (pts[i + 1] - pts[i]) * min(d / max(s, 1e-9), 1)
        d -= s


def fire(fr, glow, x, y, t, size):
    fl = 0.75 + 0.25 * math.sin(t * 23) * math.sin(t * 7.3)
    cv2.circle(glow, (int(x), int(y)), int(size * 2.4 * fl), (255, 120, 30), -1, cv2.LINE_AA)
    cv2.circle(fr, (int(x), int(y)), int(size * 0.5), (255, 200, 120), -1, cv2.LINE_AA)


def on_screen(x, y, m=0):
    return -m <= x < W + m and -m <= y < H + m


def x_mark(fr, x, y, r, col=(235, 64, 52), w=4):
    cv2.line(fr, (int(x - r), int(y - r)), (int(x + r), int(y + r)), col, w, cv2.LINE_AA)
    cv2.line(fr, (int(x - r), int(y + r)), (int(x + r), int(y - r)), col, w, cv2.LINE_AA)


def plane_icon(fr, glow, x, y, ang, col=(250, 220, 90), s=None):
    s = s or (14 if V else 12)
    ca, sa = math.cos(ang), math.sin(ang)
    body = [(x + s * ca, y + s * sa), (x - s * ca, y - s * sa)]
    wing = [(x - 0.1 * s * ca - s * 0.9 * sa, y - 0.1 * s * sa + s * 0.9 * ca), (x - 0.1 * s * ca + s * 0.9 * sa, y - 0.1 * s * sa - s * 0.9 * ca)]
    cv2.line(fr, tuple(map(int, body[0])), tuple(map(int, body[1])), col, 3, cv2.LINE_AA)
    cv2.line(fr, tuple(map(int, wing[0])), tuple(map(int, wing[1])), col, 3, cv2.LINE_AA)
    cv2.circle(glow, (int(x), int(y)), 6, col, -1, cv2.LINE_AA)






# ================================================================== drawn scenes: the Kremlin tower, the clock room, the book, the room without windows, the briefcases, the red phone, the television, the belfry, the stairs, the forest
SS = 2
_ART = {}
YEL, SKIN, HAIR, INK = (250, 196, 40), (214, 168, 138), (38, 28, 30), (18, 22, 32)
HUF = ((206, 41, 57), (240, 240, 240), (71, 112, 80))                       # red, white, green


def art(name, fn):
    if name not in _ART: _ART[name] = fn()
    return _ART[name]


def _push(fr, p, cy=0.5, k=0.05):
    z = 1 + k * p; return cv2.warpAffine(fr, cv2.getRotationMatrix2D((W / 2, H * cy), 0, z), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def pg(fr, q, c, x=0, y=0, s=1.0, d=1):
    cv2.fillPoly(fr, [np.round(np.array([(x + a * s * d, y + b * s) for a, b in q])).astype(np.int32)], c, cv2.LINE_AA)


def ci(fr, a, b, r, c, x=0, y=0, s=1.0, d=1):
    cv2.circle(fr, (int(x + a * s * d), int(y + b * s)), max(1, int(r * s)), c, -1, cv2.LINE_AA)


def li(fr, a, b, c, w, x=0, y=0, s=1.0, d=1):
    cv2.line(fr, (int(x + a[0] * s * d), int(y + a[1] * s)), (int(x + b[0] * s * d), int(y + b[1] * s)), c, max(1, int(w * s)), cv2.LINE_AA)


def grad(h, w, c0, c1):
    g = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]; return np.repeat((np.array(c0, np.float32) * (1 - g) + np.array(c1, np.float32) * g), w, 1).clip(0, 255).astype(np.uint8)


def light(fr, x, y, rx, ry, col, k):
    """a soft pool of light"""
    m = np.zeros((H // 8, W // 8), np.float32); cv2.ellipse(m, (int(x / 8), int(y / 8)), (max(1, int(rx / 8)), max(1, int(ry / 8))), 0, 0, 360, 1.0, -1); m = cv2.resize(cv2.GaussianBlur(m, (0, 0), max(2, min(rx, ry) / 22)), (W, H))[..., None]
    return (fr.astype(np.float32) + m * np.array(col, np.float32) * k).clip(0, 255).astype(np.uint8)


# ---- people (flat, no faces)
def stander(fr, x, y, s, col, d=1, hair=(60, 44, 38), legs=(34, 40, 54), arm=None, cap=None, bun=False, tall=1.0):
    """a person seen from the side; x, y = the feet; d = the direction"""
    S_ = s * tall
    pg(fr, [(-24, 0), (-20, -120), (22, -120), (24, 0), (6, 0), (0, -96), (-8, 0)], legs, x, y, S_, d); pg(fr, [(-32, -112), (-34, -210), (-18, -238), (18, -238), (34, -208), (32, -112)], col, x, y, S_, d)
    if arm is None: pg(fr, [(-6, -226), (14, -226), (18, -118), (0, -118)], tuple(int(v * 0.82) for v in col), x, y, S_, d); ci(fr, 9, -112, 9, SKIN, x, y, S_, d)
    else: li(fr, (4, -218), (arm[0] * 0.55, (arm[1] - 200) / 2 - 4), tuple(int(v * 0.82) for v in col), 19, x, y, S_, d); li(fr, (arm[0] * 0.55, (arm[1] - 200) / 2 - 4), arm, tuple(int(v * 0.82) for v in col), 15, x, y, S_, d); ci(fr, arm[0], arm[1], 9, SKIN, x, y, S_, d)
    ci(fr, 4, -266, 26, SKIN, x, y, S_, d); pg(fr, [(-24, -252), (-26, -284), (-6, -300), (20, -296), (32, -276), (6, -278), (-6, -258), (-14, -240)], hair, x, y, S_, d)
    if bun: ci(fr, -24, -284, 13, hair, x, y, S_, d)
    if cap: pg(fr, [(-26, -278), (-22, -302), (22, -304), (30, -284), (52, -276), (28, -274)], cap, x, y, S_, d)


def _dancer(fr, x, y, s, a, col=(240, 244, 250)):
    """a dancer in a white tutu; a = the arms"""
    li(fr, (0, 0), (0, -92), col, 7, x, y, s); li(fr, (2, -86), (46 + 10 * a, -58 - 30 * a), col, 7, x, y, s); pg(fr, [(-58, -92), (58, -92), (40, -110), (12, -122), (-12, -122), (-40, -110)], col, x, y, s); pg(fr, [(-11, -118), (11, -118), (13, -164), (-13, -164)], col, x, y, s); ci(fr, 0, -184, 12, (222, 190, 168), x, y, s); ci(fr, 0, -192, 10, (30, 26, 30), x, y, s)
    for d in (-1, 1): li(fr, (d * 10, -158), (d * (44 - 8 * a), -170 - 34 * a), (226, 196, 176), 7, x, y, s); li(fr, (d * (44 - 8 * a), -170 - 34 * a), (d * (26 + 40 * (1 - a)), -196 - 44 * a), (226, 196, 176), 6, x, y, s)


def _swan(fr, x, y, s, d=1):
    c = (244, 247, 252); cv2.ellipse(fr, (int(x), int(y)), (int(46 * s), int(18 * s)), 0, 0, 360, c, -1, cv2.LINE_AA); pg(fr, [(-44, -4), (-66, -22), (-20, -26), (24, -10)], c, x, y, s, d); q = [(34, -4), (50, -26), (40, -48), (46, -64), (62, -62)]; [li(fr, q[i], q[i + 1], c, 9, x, y, s, d) for i in range(4)]; pg(fr, [(62, -68), (82, -58), (62, -56)], (230, 130, 50), x, y, s, d)


GOLD_, BRK, STONE = (232, 190, 92), (134, 48, 40), (206, 196, 180)


def fin(fr, glow, s=6):
    return cv2.add(fr, cv2.resize(cv2.GaussianBlur(cv2.resize(glow, (W // 4, H // 4)), (0, 0), s), (W, H)))


def mul(c, k): return tuple(int(min(255, v * k)) for v in c)


def gear(fr, x, y, R, n, a, c, w=0.13):
    q = []
    for k in range(n):
        b, d = a + k * math.tau / n, math.tau / n
        for f, r in ((0, 1 - w), (.24, 1 - w), (.34, 1), (.64, 1), (.74, 1 - w)): q.append((x + R * r * math.cos(b + d * f), y + R * r * math.sin(b + d * f)))
    q = np.array(q); cv2.fillPoly(fr, [np.round(q + (5, 8)).astype(np.int32)], mul(c, .35), cv2.LINE_AA); cv2.fillPoly(fr, [np.round(q).astype(np.int32)], c, cv2.LINE_AA)
    X, Y = int(x), int(y); cv2.circle(fr, (X, Y), int(R * .74), mul(c, .42), -1, cv2.LINE_AA)
    for k in range(6): b = a + k * math.tau / 6; cv2.line(fr, (X, Y), (int(x + R * .78 * math.cos(b)), int(y + R * .78 * math.sin(b))), c, max(3, int(R * .10)), cv2.LINE_AA)
    cv2.circle(fr, (X, Y), int(R * .20), mul(c, 1.25), -1, cv2.LINE_AA); cv2.circle(fr, (X, Y), int(R * .08), mul(c, .4), -1, cv2.LINE_AA)


ROM = ['XII', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI']


def _face(R):
    n = 2 * R + 24; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = n // 2; g = GOLD_ + (255,)
    d.ellipse([c - R, c - R, c + R, c + R], fill=(14, 16, 22, 255)); d.ellipse([c - R, c - R, c + R, c + R], outline=g, width=max(3, R // 13)); r = int(R * .60); d.ellipse([c - r, c - r, c + r, c + r], outline=g, width=max(1, R // 40))
    for k in range(60): a = k * math.tau / 60; r0, r1 = R * (.86 if k % 5 else .82), R * .91; d.line([c + r0 * math.sin(a), c - r0 * math.cos(a), c + r1 * math.sin(a), c - r1 * math.cos(a)], fill=g, width=max(1, R // (60 if k % 5 else 22)))
    f = font('osw', max(9, int(R * .23)), 700)
    for k, s in enumerate(ROM):
        t_ = Image.new('RGBA', (int(R * .5), int(R * .4)), (0, 0, 0, 0)); ImageDraw.Draw(t_).text((t_.width / 2, t_.height / 2), s, font=f, fill=g, anchor='mm'); t_ = t_.rotate(-30 * k, expand=True, resample=Image.BICUBIC); a = k * math.tau / 12; im.alpha_composite(t_, (max(0, int(c + R * .715 * math.sin(a) - t_.width / 2)), max(0, int(c - R * .715 * math.cos(a) - t_.height / 2))))
    return np.array(im)


def clockface(fr, glow, x, y, R, hm, lit=1.0):
    """hm = the time in hours (3.517 = 3:31)"""
    R = int(R); s = art(f'face{R}', lambda: _face(R)); k = 0.22 + 0.78 * lit
    if k < 0.99: s = s.copy(); s[..., :3] = (s[..., :3] * k).astype(np.uint8)
    blit(fr, s, x, y, 1, 'cm'); g = mul(GOLD_, k * 1.05)
    for a, L, w in ((hm / 12 * math.tau, .50, .055), (hm % 1 * math.tau, .80, .036)):
        q = [(-w, .14), (w, .14), (w * 1.5, -L * .62), (0, -L), (-w * 1.5, -L * .62)]; cv2.fillPoly(fr, [np.round([(x + R * (p * math.cos(a) - o * math.sin(a)), y + R * (p * math.sin(a) + o * math.cos(a))) for p, o in q]).astype(np.int32)], g, cv2.LINE_AA)
    cv2.circle(fr, (int(x), int(y)), max(2, int(R * .06)), g, -1, cv2.LINE_AA); cv2.circle(glow, (int(x), int(y)), int(R * .9), mul((92, 70, 28), lit), -1, cv2.LINE_AA)


def onion(im, x, y, s, c, c2):
    pg(im, [(-34, 0), (34, 0), (34, -120), (-34, -120)], mul(c2, .8), x, y, s); pg(im, [(-30, -120), (30, -120), (52, -152), (50, -186), (24, -216), (6, -238), (0, -262), (-6, -238), (-24, -216), (-50, -186), (-52, -152)], c, x, y, s)
    for k in range(3): li(im, (-34 + 26 * k, -122), (-12 + 14 * k, -222), mul(c, .62), 7, x, y, s)
    li(im, (0, -258), (0, -292), GOLD_, 5, x, y, s)


def _tower(u, cx, gy, sky, lit):
    c0, c1 = {'night': ((6, 9, 20), (30, 38, 62)), 'day': ((84, 128, 178), (186, 206, 222)), 'dawn': ((34, 40, 66), (208, 128, 92)), 'old': ((58, 54, 50), (128, 116, 98))}[sky]; im = np.zeros((H, W, 3), np.uint8); im[:] = grad(H, W, c0, c1); r = np.random.default_rng(31); amb = {'night': .40, 'day': 1.0, 'dawn': .55, 'old': .72}[sky]
    if sky == 'night':
        for _ in range(230): im[int(gy * .8 * r.random()), int(W * r.random())] = int(60 + 150 * r.random())
    k = amb; sky0 = im.copy()
    for dx, s, c, c2 in ((470, 1.5, (56, 120, 96), (150, 70, 58)), (620, 1.9, (60, 96, 160), (150, 70, 58)), (770, 1.45, (190, 150, 60), (150, 70, 58)), (560, 1.1, (170, 70, 60), (190, 180, 160))): onion(im, cx + dx * u, gy, s * u * 1.15, mul(c, k * .8), mul(c2, k * .8))
    b = BRK; wt = STONE; w0 = 210 * u
    cv2.rectangle(im, (0, int(gy - w0)), (W, int(gy)), mul(b, k * .74), -1)
    for q in range(-30, 40):                                       # the wall and its swallow-tail merlons
        x = cx + q * 58 * u
        if -60 < x < W + 60: pg(im, [(0, 0), (0, -58), (9, -66), (18, -52), (27, -66), (36, -58), (36, 0)], mul(b, k * .74), x, gy - w0 + 1, u)
    cv2.line(im, (0, int(gy - w0 * .82)), (W, int(gy - w0 * .82)), mul(wt, k * .42), max(2, int(6 * u)))
    P_ = lambda q, c, f=1.0: pg(im, q, mul(c, k * f), cx, gy, u); R_ = lambda x0, y0, x1, y1, c, f=1.0: P_([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], c, f)
    R_(-172, -400, 172, 0, b); R_(-182, -412, 182, -392, wt); [pg(im, [(0, 0), (0, -44), (8, -52), (16, -40), (24, -52), (32, -44), (32, 0)], mul(wt, k * .95), cx + (-180 + 46 * q) * u, gy - 410 * u, u) for q in range(8)]
    R_(-150, -640, 150, -410, b, .96); [R_(x, -636, x + 12, -414, wt, .92) for x in (-150, -96, -42, 30, 84, 138)]; [R_(x, -570, x + 26, -490, (24, 24, 32), 1.0) for x in (-78, 52)]
    [pg(im, [(-13, 0), (13, 0), (10, -58), (0, -98), (-10, -58)], mul(wt, k), cx + x * u, gy - 640 * u, u) for x in (-150, -118, 118, 150)]; R_(-160, -654, 160, -636, wt)
    R_(-128, -905, 128, -650, b, 1.02); R_(-128, -905, -112, -650, wt); R_(112, -905, 128, -650, wt); R_(-138, -918, 138, -900, wt)
    R_(-98, -1010, 98, -916, b, .95); [P_([(x - 17, -918), (x - 17, -972), (x, -992), (x + 17, -972), (x + 17, -918)], (255, 214, 140) if lit > .5 or sky != 'night' else (30, 30, 40), (1.0 if sky != 'night' else 2.4 * lit)) for x in (-62, 0, 62)]; R_(-104, -1020, 104, -1006, wt)
    P_([(-92, -1018), (92, -1018), (13, -1196), (-13, -1196)], (52, 108, 84)); [li(im, (x, -1020), (x * .14, -1194), mul((36, 78, 62), k), 4, cx, gy, u) for x in (-60, -30, 0, 30, 60)]; ci(im, 0, -1204, 11, mul(GOLD_, max(k, .7)), cx, gy, u)
    P_([(-74, 0), (-74, -140), (-46, -194), (0, -214), (46, -194), (74, -140), (74, 0)], wt); P_([(-58, 0), (-58, -134), (-36, -178), (0, -194), (36, -178), (58, -134), (58, 0)], (16, 14, 18), 1.0); R_(-22, -300, 22, -244, (220, 190, 120), .8)
    if lit > 0 and sky in ('night', 'dawn'):                                      # floodlights from below
        yy = np.arange(H, dtype=np.float32)[:, None]; xx = np.arange(W, dtype=np.float32)[None]; m = (np.abs(im.astype(np.int16) - sky0).max(2) > 2).astype(np.float32); m *= np.where(np.abs(xx - cx) < 186 * u, 1.0, .55 * np.exp(-((xx - cx) / (1000 * u)) ** 2)); f = (1.35 + 0.75 * np.clip(1 - (gy - yy) / (1100 * u), 0, 1)) * m.clip(0, 1) * lit; im = (im.astype(np.float32) * (1 + f[..., None] * np.array([1.0, .84, .62], np.float32))).clip(0, 255).astype(np.uint8)
    g0, g1 = {'night': ((46, 44, 52), (18, 19, 27)), 'day': ((132, 126, 120), (104, 100, 98)), 'dawn': ((92, 74, 74), (40, 38, 48)), 'old': ((96, 88, 76), (66, 60, 54))}[sky]
    if gy < H:
        im[int(gy):] = grad(H - int(gy), W, g0, g1)
        for q in range(1, 9): y = int(gy + (H - gy) * (q / 9) ** 1.6); cv2.line(im, (0, y), (W, y), mul(g1, 1.18), 2)
        for q in range(-14, 15): cv2.line(im, (int(cx + q * 74 * u), int(gy)), (int(cx + q * 270 * u), H), mul(g1, 1.14), 1, cv2.LINE_AA)
    return im


TV_H = (0.65, 0.60, 925) if not V else (0.68, 0.50, 1275)                                 # the usual view of the tower: scale, centre, ground


def tower(t, hm, u=None, cx=None, gy=None, sky='night', lit=1.0, ring=0.0):
    u = u or TV_H[0]; cx = (cx or TV_H[1]) * W; gy = gy or TV_H[2]; f = lambda l_: art(f'tw{u:.2f}{cx:.0f}{gy:.0f}{sky}{l_}', lambda: _tower(u, cx, gy, sky, l_))
    fr = f(1).copy() if lit > .99 else f(0).copy() if lit < .01 else cv2.addWeighted(f(1), lit, f(0), 1 - lit, 0); glow = np.zeros_like(fr); y = gy - 1238 * u
    st = [(cx + (36 if k % 2 == 0 else 14) * u * math.sin(k * math.pi / 5), y - (36 if k % 2 == 0 else 14) * u * math.cos(k * math.pi / 5)) for k in range(10)]; sl = lit if sky in ('night', 'dawn') else 1
    if sky == 'old':                                                   # before 1935 there was an eagle, not a star
        [pg(fr, [(0, 26), (10, 4), (40, 14), (52, -34), (26, -22), (18, -44), (6, -30), (0, -34)], mul(GOLD_, .62), cx, y, u, d_) for d_ in (-1, 1)]
    else: cv2.fillPoly(fr, [np.round(st).astype(np.int32)], mul((230, 40, 34), .35 + .65 * sl), cv2.LINE_AA); cv2.circle(glow, (int(cx), int(y)), int(46 * u), mul((140, 16, 12), sl), -1)
    clockface(fr, glow, cx, gy - 776 * u, 106 * u, hm, lit if sky in ('night', 'dawn') else 1.0 if sky == 'day' else .72)
    if ring > 0:
        for k in range(5): q = (t * 0.75 + k / 5) % 1; cv2.ellipse(fr, (int(cx), int(gy - 965 * u)), (int(120 * u + 900 * u * q), int(60 * u + 460 * u * q)), 0, 0, 360, tuple(int(a + (b - a) * ring * (1 - q) * .55) for a, b in zip((40, 40, 60), GOLD_)), 2 + int(3 * (1 - q)), cv2.LINE_AA)
    return fr, glow


def rusflag(fr, x, y, s, t, i=0):
    a = 5 * math.sin(t * 3 + i); li(fr, (0, 0), (0, -170), (150, 154, 160), 4, x, y, s)
    for q, c in enumerate(((226, 228, 232), (40, 70, 160), (190, 40, 44))): pg(fr, [(0, -170 + 18 * q), (76, -166 + a + 18 * q), (76, -148 + a + 18 * q), (0, -152 + 18 * q)], c, x, y, s)


def tank(fr, x, y, s, d, c=(74, 84, 66), up=0.0):
    pg(fr, [(-118, -10), (-104, -44), (104, -44), (120, -22), (104, 0), (-104, 0)], mul(c, .45), x, y, s, d); [ci(fr, -92 + 37 * k, -16, 15, mul(c, .75), x, y, s, d) for k in range(6)]
    pg(fr, [(-122, -44), (124, -44), (96, -70), (-112, -70)], c, x, y, s, d); pg(fr, [(-58, -70), (56, -70), (40, -106), (-44, -106)], mul(c, 1.14), x, y, s, d); li(fr, (44, -92), (176, -98 - 70 * up), mul(c, .82), 9, x, y, s, d); ci(fr, -12, -110, 10, mul(c, .8), x, y, s, d)


def soldier(fr, x, y, s, c, d=1, aim=True):
    stander(fr, x, y, s, c, d, mul(c, .6), mul(c, .8), arm=(46, -196) if aim else None); pg(fr, [(-28, -272), (-24, -300), (4, -312), (30, -298), (34, -274)], mul(c, .72), x, y, s, d); aim and li(fr, (18, -202), (104, -206), (26, 26, 28), 8, x, y, s, d)


def square(t, T0, T_CEASE, T_FIRE, near=False, push=0.0):
    """three armies in front of the tower; bells stop the shooting, one tank starts it again"""
    dead = t > T_FIRE; lit = 1.0 if not dead else max(0.0, 1 - (t - T_FIRE - 0.25) / 0.5) if t > T_FIRE + .25 else 1.0; ring = fade_in(t, T_CEASE, 0.3) * (1 if not dead else max(0, 1 - (t - T_FIRE) / .3)); hm = 3 + min(31, 20 + 11 * max(0, t - T0) / max(1, T_FIRE - T0)) / 60
    u, cx, gy = (TV_H if not near else ((.92, .60, 985) if not V else (0.86, .5, 1272))); fr, glow = tower(t, hm, u, cx, gy, 'night', lit, ring); X, s = cx * W, u * (0.86 if not near else .74); rng = np.random.default_rng(70); fight = (T0 + 1.0 < t < T_CEASE + .2)
    for q in range(3): rusflag(fr, X + ((-760, -235, 640) if not V else (-600, -235, 440))[q] * u, gy + 4, u * 1.75, t, q)
    ent = ease((t - T0) / 3.0); gx = lambda g: X + ((-20 if g == 0 else -590 if g == 1 else 560)) * u
    for i in range(9): soldier(fr, X + (-120 + 30 * i) * u, gy + 6 + 5 * (i % 2), s * .72, (52, 56, 70), -1 if i < 5 else 1, ring < .5)          # the guards at the gate
    for q in range(3): tank(fr, X - (1050 - 230 * q - 330 * ent) * u, gy + (46 + 20 * q) * u, s * 1.45, 1, up=0.0 if q < 2 else ease((t - T_FIRE + 1.2) / .9))
    for i in range(11): soldier(fr, X + (930 + 52 * i - 460 * ent - (i % 3) * 14) * u, gy + (34 + 16 * (i % 4)) * u, s, (150, 128, 88), -1, ring < .5)
    if fight:
        for k in range(7):
            f = int(t * 11) * 7 + k; r = np.random.default_rng(f)
            if r.random() < .34: side = k % 3; x = (X - 250 * u, X + 60 * u, X + 400 * u)[side] + 90 * u * r.random(); y = gy - (150 if side == 0 else 118) * u * (.8 + .3 * r.random()); cv2.circle(fr, (int(x), int(y)), int(9 * u), (255, 240, 190), -1, cv2.LINE_AA); cv2.circle(glow, (int(x), int(y)), int(60 * u), (190, 140, 60), -1); x2 = x + (260 if side != 2 else -260) * u; cv2.line(fr, (int(x), int(y)), (int(x2), int(y - 20 * u + 40 * u * r.random())), (255, 220, 140), 2, cv2.LINE_AA)
    k = t - T_FIRE
    if 0 <= k:
        bx, by = X - (1050 - 460 - 330 - 250) * u, gy - 130 * u; cl = (X, gy - 776 * u)
        if k < .30: cv2.circle(fr, (int(bx), int(by)), int(46 * u * (1 - k)), (255, 236, 180), -1, cv2.LINE_AA); cv2.circle(glow, (int(bx), int(by)), int(230 * u), (240, 180, 90), -1); q = min(1, k / .2); cv2.circle(fr, (int(bx + (cl[0] - bx) * q), int(by + (cl[1] - by) * q)), int(9 * u), (255, 240, 200), -1, cv2.LINE_AA)
        if k > .2:
            g = k - .2; e = math.exp(-g * 2.6); cv2.circle(glow, (int(cl[0]), int(cl[1])), int((60 + 240 * ease(g * 2)) * u), mul((255, 170, 80), e), -1); r = np.random.default_rng(5)
            for i in range(34): a, v = r.random() * math.tau, (90 + 300 * r.random()) * u; x, y = cl[0] + v * math.cos(a) * min(g, 1.6), cl[1] + v * math.sin(a) * min(g, 1.6) + 260 * u * g * g; y < gy and cv2.circle(fr, (int(x), int(y)), int((3 + 6 * r.random()) * u) + 1, mul((150, 96, 70), .5 + e), -1, cv2.LINE_AA)
            sm = np.zeros((H // 4, W // 4), np.float32)
            for i in range(9): cv2.circle(sm, (int((cl[0] + 40 * u * math.sin(i * 2 + t * .4) + 20 * u * g) / 4), int((cl[1] - (26 * i * min(1, g)) * u) / 4)), int((30 + 9 * i) * u * min(1, g * 1.3) / 4) + 1, 1.0, -1)
            sm = cv2.resize(cv2.GaussianBlur(sm, (0, 0), 9), (W, H))[..., None] * .55 * min(1, g); fr = (fr.astype(np.float32) * (1 - sm) + np.array([58, 54, 58], np.float32) * sm).astype(np.uint8)
    return _push(fin(fr, glow), push, .55)


# ---- busts, facing right
def _bust(kind):
    im = np.zeros((1120, 840, 3), np.uint8); m = np.zeros((1120, 840, 3), np.uint8); sk = {'pavel': (206, 160, 132), 'sonya': (222, 178, 150)}.get(kind, SKIN)
    def g(q, c): pg(im, q, c, 0, 0, 2); pg(m, q, (255, 255, 255), 0, 0, 2)
    def c_(a, b, r, c): ci(im, a, b, r, c, 0, 0, 2); ci(m, a, b, r, (255, 255, 255), 0, 0, 2)
    def l_(a, b, c, w): li(im, a, b, c, w, 0, 0, 2); li(m, a, b, (255, 255, 255), w, 0, 0, 2)
    coat = dict(pavel=(74, 92, 116), sonya=(206, 98, 66), general=(84, 96, 66), guard=(30, 33, 42), money=(150, 136, 112), janis=(64, 98, 88), janis0=(64, 98, 88), man=(58, 54, 56), beria=(44, 42, 46), rich=(150, 136, 112))[kind]
    g([(80, 560), (92, 340), (142, 280), (244, 280), (296, 340), (312, 560)], coat); g([(262, 340), (396, 446), (386, 488), (244, 424)], mul(coat, .82)); c_(396, 458, 24, sk); g([(172, 240), (228, 240), (232, 292), (168, 292)], mul(sk, .92)); c_(200, 192, 62, sk); g([(256, 186), (274, 206), (256, 212)], sk)
    if kind == 'pavel':
        g([(138, 200), (136, 160), (156, 140), (166, 176), (160, 214), (148, 226)], (214, 214, 218)); g([(212, 218), (262, 214), (272, 232), (236, 238), (208, 236)], (222, 222, 226)); l_((214, 186), (264, 184), (40, 40, 46), 4); c_(240, 190, 15, (40, 40, 46)); c_(240, 190, 11, (196, 214, 226)); l_((150, 184), (226, 186), (40, 40, 46), 3); g([(158, 280), (200, 330), (238, 280)], (206, 200, 184)); g([(108, 420), (170, 420), (166, 470), (112, 470)], mul(coat, .8)); l_((126, 414), (126, 440), GOLD_, 4)
    if kind == 'sonya':
        h = (104, 58, 40); g([(136, 216), (130, 146), (172, 104), (238, 110), (262, 158), (216, 152), (176, 176), (170, 240), (178, 330), (140, 372), (112, 340), (124, 260)], h); g([(150, 276), (250, 276), (232, 322), (166, 322)], mul(coat, .86)); l_((182, 316), (178, 380), (240, 236, 226), 4); l_((220, 316), (224, 372), (240, 236, 226), 4)
    if kind == 'general':
        g([(132, 176), (128, 138), (166, 116), (240, 116), (268, 142), (264, 166), (298, 180), (262, 186)], (70, 80, 56)); g([(130, 176), (132, 156), (264, 154), (266, 176)], (150, 36, 36)); g([(236, 172), (304, 182), (296, 194), (240, 190)], (22, 22, 26)); c_(222, 146, 10, GOLD_); g([(96, 330), (148, 284), (164, 300), (116, 346)], GOLD_); [g([(212 + 24 * q, 372), (230 + 24 * q, 372), (230 + 24 * q, 386), (212 + 24 * q, 386)], ((190, 40, 40), (60, 90, 170), (230, 190, 80))[q]) for q in range(3)]; g([(136, 186), (150, 182), (154, 226), (142, 226)], (120, 116, 112)); g([(170, 286), (200, 316), (234, 286), (226, 340), (180, 340)], (196, 190, 160)); g([(194, 306), (210, 306), (212, 380), (202, 392), (192, 380)], (40, 46, 34))
    if kind == 'guard':
        g([(136, 200), (134, 152), (172, 124), (236, 128), (258, 156), (180, 160), (160, 206)], (34, 30, 30)); g([(168, 284), (202, 372), (238, 284)], (236, 238, 242)); g([(194, 300), (212, 300), (214, 366), (203, 378), (192, 366)], (24, 26, 34)); c_(152, 200, 6, (230, 230, 230)); l_((152, 204), (146, 262), (220, 220, 220), 3)
    if kind == 'money':
        g([(134, 206), (128, 150), (170, 118), (244, 124), (264, 152), (190, 150), (166, 176), (158, 220)], (72, 60, 54)); g([(158, 282), (200, 350), (246, 282)], (240, 238, 232)); g([(186, 284), (200, 330), (216, 284)], sk); g([(366, 436), (384, 450), (374, 470), (356, 456)], GOLD_)
    if kind == 'janis0': g([(136, 206), (130, 146), (172, 108), (238, 112), (264, 154), (214, 148), (176, 168), (164, 220)], (196, 160, 96)); g([(134, 280), (254, 280), (238, 320), (150, 320)], mul(coat, .7)); l_((146, 286), (252, 290), (30, 32, 38), 13); c_(152, 306, 28, (30, 32, 38)); c_(152, 306, 18, (200, 60, 50)); c_(246, 312, 26, (30, 32, 38)); c_(246, 312, 17, (200, 60, 50))
    if kind == 'janis':
        g([(136, 206), (130, 146), (172, 108), (238, 112), (264, 154), (214, 148), (176, 168), (164, 220)], (196, 160, 96)); l_((160, 116), (222, 112), (30, 32, 38), 14); c_(170, 196, 30, (30, 32, 38)); c_(170, 196, 20, (200, 60, 50)); l_((150, 126), (158, 176), (30, 32, 38), 12); g([(134, 280), (254, 280), (238, 320), (150, 320)], mul(coat, .7))
    if kind in ('man', 'beria'):
        g([(136, 200), (132, 150), (172, 122), (238, 126), (260, 154), (184, 158), (160, 206)], (70, 62, 58) if kind == 'man' else (30, 26, 28)); g([(172, 284), (202, 350), (234, 284)], (226, 222, 210)); g([(196, 300), (210, 300), (211, 356), (203, 366), (194, 356)], (90, 40, 40))
        if kind == 'beria': l_((214, 186), (264, 184), (26, 26, 28), 5); c_(240, 190, 14, (26, 26, 28)); c_(240, 190, 9, (216, 222, 226))
    return np.dstack([im, m[..., 0]])


def bust(fr, kind, x, y, h, d=1, k=1.0, a=1.0):
    """x = the middle of the chest, y = the lower edge"""
    h = int(h); w = int(h * .75); s = art(f'b{kind}{h}', lambda: cv2.resize(art('B' + kind, lambda: _bust(kind)), (w, h), interpolation=cv2.INTER_AREA)); s = s if d > 0 else s[:, ::-1]
    if abs(k - 1) > .01: s = s.copy(); s[..., :3] = (s[..., :3] * k).clip(0, 255).astype(np.uint8)
    blit(fr, s, int(x - w * (.47 if d > 0 else .53)), int(y - h), a)


# ---- the clock room
def _clockroom():
    im = grad(H, W, (44, 34, 32), (26, 22, 24)); r = np.random.default_rng(4); bh = 30
    for j in range(H // bh + 1):
        for i in range(-1, W // 76 + 1): x = i * 76 + (38 if j % 2 else 0); c = mul((86, 50, 42), .55 + .16 * r.random()); cv2.rectangle(im, (x + 2, j * bh + 2), (x + 73, j * bh + bh - 2), c, -1)
    wx, wy, ww, wh = (int(W * .60), int(H * .15), 210, 330) if not V else (int(W * .66), int(H * .275), 230, 330); v = grad(wh, ww, (10, 16, 36), (50, 62, 96)); [cv2.rectangle(v, (int(ww * q / 7), int(wh * (.72 - .10 * r.random()))), (int(ww * q / 7) + 30, wh), (18, 24, 40), -1) for q in range(7)]; onion(v, ww * .34, wh, .62, (34, 60, 62), (30, 34, 50)); [cv2.circle(v, (int(ww * r.random()), int(wh * (.78 + .2 * r.random()))), 2, (255, 210, 130), -1) for _ in range(40)]
    m = np.zeros((wh, ww), np.uint8); cv2.rectangle(m, (0, ww // 2), (ww, wh), 255, -1); cv2.circle(m, (ww // 2, ww // 2), ww // 2, 255, -1); cv2.ellipse(im, (wx + ww // 2, wy + ww // 2), (ww // 2 + 16, ww // 2 + 16), 0, 180, 360, (120, 104, 90), -1, cv2.LINE_AA); cv2.rectangle(im, (wx - 16, wy + ww // 2), (wx + ww + 16, wy + wh + 14), (120, 104, 90), -1); p = im[wy:wy + wh, wx:wx + ww]; p[m > 0] = v[m > 0]; cv2.line(im, (wx + ww // 2, wy), (wx + ww // 2, wy + wh), (70, 60, 54), 6); cv2.line(im, (wx, wy + wh // 2), (wx + ww, wy + wh // 2), (70, 60, 54), 6)
    return im


CRD = dict(dx=.74, dy=.80, g=(.25, .47), s=1.0) if not V else dict(dx=.60, dy=.655, g=(.30, .40), s=.92)


def clockroom(t, ring=0.0, writing=0.0, sonya=0.0, phone=0.0, old=False, push=0.0, tea=0.0, run=1.0):
    fr = art('croom', _clockroom).copy(); glow = np.zeros_like(fr); gx, gy = W * CRD['g'][0], H * CRD['g'][1]; k = 1.0 if not V else .92; a = t * .22 * run; br = (176, 138, 74)
    cv2.rectangle(fr, (int(gx - 330 * k), int(gy + 250 * k)), (int(gx + 340 * k), int(gy + 286 * k)), (58, 58, 64), -1); [cv2.rectangle(fr, (int(gx + q * k - 16), int(gy - 250 * k)), (int(gx + q * k + 16), int(gy + 286 * k)), (46, 46, 52), -1) for q in (-290, 300)]
    pa = 0.16 * math.sin(t * math.pi / 1.5) * run; px, py = gx + 40 * k, gy - 210 * k; L = 560 * k; ex, ey = px + L * math.sin(pa), py + L * math.cos(pa); cv2.line(fr, (int(px), int(py)), (int(ex), int(ey)), (150, 140, 120), 10, cv2.LINE_AA)
    gear(fr, gx - 120 * k, gy - 20 * k, 176 * k, 36, a, br); gear(fr, gx + 98 * k, gy - 118 * k, 84 * k, 17, -a * 36 / 17 + .09, (196, 160, 96)); gear(fr, gx + 150 * k, gy + 70 * k, 112 * k, 23, a * 36 / 23 + .05, (150, 116, 66)); gear(fr, gx - 200 * k, gy + 176 * k, 70 * k, 14, -a * 36 / 14, (160, 128, 80))
    cv2.circle(fr, (int(ex), int(ey)), int(66 * k), (150, 112, 44), -1, cv2.LINE_AA); cv2.circle(fr, (int(ex - 6), int(ey - 6)), int(58 * k), GOLD_, -1, cv2.LINE_AA); cv2.circle(fr, (int(ex - 20 * k), int(ey - 20 * k)), int(16 * k), (255, 238, 180), -1, cv2.LINE_AA)
    dx, dy, s = W * CRD['dx'], H * CRD['dy'], CRD['s']
    if old:                                                            # 1918: a watchmaker on a ladder
        lx = gx + 330 * k; [li(fr, (q, 330), (q * .7, -330), (120, 84, 50), 13, lx, gy, k) for q in (-46, 46)]; [li(fr, (-42 + 3 * q, 260 - 90 * q), (42 - 3 * q, 260 - 90 * q), (120, 84, 50), 10, lx, gy, k) for q in range(7)]; stander(fr, lx, gy + 70 * k, 1.25 * k, (74, 66, 60), -1, (60, 48, 42), (48, 44, 44), arm=(92 + 8 * math.sin(t * 3), -230 + 10 * math.sin(t * 3)), cap=(50, 46, 46)); dy = H * 1.2
    else:
        bust(fr, 'pavel', dx + (60 if not V else 90) * s, dy + 34 * s + 2 * math.sin(t * 1.3), 500 * s, -1); sonya > 0 and bust(fr, 'sonya', dx - (520 if not V else 440) * s - 60 * (1 - sonya), dy + 40 * s + 2 * math.sin(t * 1.5 + 1), 480 * s, 1, a=sonya)
        cv2.rectangle(fr, (int(dx - 590 * s) if not V else 0, int(dy)), (int(dx + 340 * s) if V else W, int(dy + 34 * s)), (142, 98, 62), -1); cv2.rectangle(fr, (int(dx - 590 * s) if not V else 0, int(dy + 34 * s)), (W, H), (66, 46, 34), -1)
        if V: cv2.rectangle(fr, (0, int(dy)), (W, int(dy + 34 * s)), (142, 98, 62), -1)
        bx, by = dx - 120 * s, dy - 4 * s; pg(fr, [(-108, 0), (108, 0), (92, -26), (0, -14), (-92, -26)], (124, 40, 36), bx, by + 6, s); pg(fr, [(-96, -4), (0, -12), (0, -34), (-88, -28)], (240, 232, 210), bx, by, s); pg(fr, [(96, -4), (0, -12), (0, -34), (88, -28)], (228, 219, 196), bx, by, s); [li(fr, (-80, -24 + 5 * q), (-10, -29 + 5 * q), (70, 90, 160), 2, bx, by, s) for q in range(4)]
        if writing > 0: q = 14 * math.sin(t * 9); li(fr, (20 + q, -28), (52 + q, -84), (30, 34, 60), 6, bx, by, s); ci(fr, 48 + q, -72, 17, (206, 160, 132), bx, by, s); li(fr, (52 + q, -68), (128, -30), mul((74, 92, 116), .82), 26, bx, by, s)
        lx = dx - 300 * s; li(fr, (0, 0), (0, -190), (64, 104, 90), 9, lx, dy, s); li(fr, (0, -190), (70, -230), (64, 104, 90), 9, lx, dy, s); pg(fr, [(40, -196), (124, -196), (100, -250), (62, -250)], (70, 120, 100), lx, dy, s); ci(glow, 82, -192, 34, (255, 220, 150), lx, dy, s); pg(glow, [(46, -194), (118, -194), (330, -6), (-60, -6)], (52, 42, 22), lx, dy, s)
        x = dx + (250 if not V else 260) * s; sh = 5 * math.sin(t * 60) * ring; pg(fr, [(-62, 0), (62, 0), (50, -48), (-50, -48)], (28, 28, 34), x + sh, dy, s); ci(fr, 0, -26, 17, (200, 200, 206), x + sh, dy, s); up = 90 * phone + 7 * ring * abs(math.sin(t * 24)); pg(fr, [(-76, -54), (-44, -62), (44, -62), (76, -54), (72, -76), (-72, -76)], (40, 40, 48), x + sh, dy - up * s, s)
        if ring > 0: [cv2.ellipse(fr, (int(x), int(dy - 40 * s)), (int((90 + 34 * q) * s), int((80 + 30 * q) * s)), 0, 200, 340, mul((255, 210, 120), ring * (.4 + .6 * math.sin(t * 20 + q) ** 2)), 4, cv2.LINE_AA) for q in range(3)]
        if tea > 0: pg(fr, [(-24, 0), (24, 0), (28, -46), (-28, -46)], (214, 220, 226), dx - 220 * s, dy, s)
        if sonya > 0: pg(fr, [(-50, 0), (50, 0), (62, -40), (-62, -40)], (196, 74, 58), dx - 400 * s, dy, s, 1); [cv2.ellipse(fr, (int(dx - 400 * s + 10 * math.sin(t * 2 + q)), int(dy - (70 + 26 * q) * s)), (int(9 * s), int(16 * s)), 0, 0, 360, (92, 80, 74), 2, cv2.LINE_AA) for q in range(3)]
    fr = (fr.astype(np.float32) * .62).astype(np.uint8); fr = light(fr, dx - 120 * s, min(dy, H * .8) - 60 * s, 470 * s, 330 * s, (96, 72, 40), .62) if not old else light(fr, gx + 160 * k, gy, 620 * k, 480 * k, (96, 76, 44), .62)
    return _push(fin(fr, (glow * .7).astype(np.uint8)), push, .56)


def bookpage(t, lines, push=0.0, photo=0.0):
    """close-up of the clock book; lines = (moment, clock time, Russian handwriting, English)"""
    fr = art('desk15', lambda: grad(H, W, (58, 40, 30), (34, 24, 20))).copy(); w, h = (1240, 760) if not V else (980, 900); x, y = (W - w) // 2 + (110 if not V else 0), (190 if not V else 500); pg(fr, [(-26, -20), (w + 26, -20), (w + 26, h + 24), (-26, h + 24)], (110, 34, 32), x, y); rect(fr, x, y, x + w, y + h, (238, 230, 208), 1); mx = x + int(w * (.22 if not V else .26))
    st = 172 if not V else 206; n = int(h / 57)
    for q in range(1, n): cv2.line(fr, (x + 10, y + q * 57), (x + w - 10, y + q * 57), (196, 204, 216), 1, cv2.LINE_AA)
    cv2.line(fr, (mx, y), (mx, y + h), (220, 130, 120), 3); blit(fr, text_spr('19 ИЮНЯ 2036, ЧЕТВЕРГ', 'hand', 54 if not V else 50, (60, 60, 70), 700), x + w // 2, y + 14, 1, 'ct'); ink = (28, 50, 150)
    for i, (T, hm, ru, en) in enumerate(lines):
        u = min(1, max(0, (t - T) / 1.3)); yy = y + 102 + i * st
        if u <= 0: continue
        blit(fr, text_spr(hm, 'hand', 88, ink, 700), mx - 18, yy - 12, min(1, u * 3), 'rt'); s = text_spr(ru, 'hand', 76 if not V else 64, ink, 700); c = s[:, :max(2, int(s.shape[1] * u))]; blit(fr, c, mx + 26, yy, 1); blit(fr, text_spr(en, 'mono', 27, (120, 40, 36), 500), mx + 30, yy + 88, fade_in(t, T + .5, .4))
        if u < 1: px, py = mx + 26 + c.shape[1], yy + 52; li(fr, (0, 0), (70, -150), (40, 40, 52), 14, px, py)
    fr = light((fr.astype(np.float32) * .60).astype(np.uint8), x + w * .42, y + h * .40, w * .52, h * .60, (110, 92, 60), .62)
    if photo > 0:                                                    # the phone takes a picture
        k = max(0, 1 - photo * 3.2) if photo < .35 else 0; a = 26; [cv2.line(fr, p, q, (255, 255, 255), 6, cv2.LINE_AA) for p, q in (((x + a, y + a), (x + a + 90, y + a)), ((x + a, y + a), (x + a, y + a + 90)), ((x + w - a, y + h - a), (x + w - a - 90, y + h - a)), ((x + w - a, y + h - a), (x + w - a, y + h - a - 90)), ((x + w - a, y + a), (x + w - a - 90, y + a)), ((x + w - a, y + a), (x + w - a, y + a + 90)), ((x + a, y + h - a), (x + a + 90, y + h - a)), ((x + a, y + h - a), (x + a, y + h - a - 90)))]; fr = (fr.astype(np.float32) * (1 - k) + 255 * k).astype(np.uint8)
    return _push(fr, push, .5, .07)


# ---- the room without windows
def case(fr, x, y, s, op=0.0, screen=0.0, t=0.0):
    """a black briefcase from the front; op = the lid"""
    if op > 0:
        h = 150 * op; pg(fr, [(-120, -70), (120, -70), (112, -70 - h), (-112, -70 - h)], (34, 34, 40), x, y, s); pg(fr, [(-108, -76), (108, -76), (102, -66 - h + 12), (-102, -66 - h + 12)], (62, 66, 76), x, y, s)
        if op > .8: pg(fr, [(-84, -88), (84, -88), (80, -196), (-80, -196)], (12, 30, 26), x, y, s); [li(fr, (-70, -184 + 18 * q), (-70 + (90 + 37 * q) % 130, -184 + 18 * q), mul((90, 230, 150), .35 + .65 * screen * (.7 + .3 * math.sin(t * 5 + q))), 5, x, y, s) for q in range(5)]
    pg(fr, [(-124, 0), (124, 0), (120, -72), (-120, -72)], (22, 22, 27), x, y, s); pg(fr, [(-120, -72), (120, -72), (116, -60), (-116, -60)], (48, 48, 56), x, y, s); [pg(fr, [(q - 12, -46), (q + 12, -46), (q + 12, -30), (q - 12, -30)], GOLD_, x, y, s) for q in (-74, 74)]
    if op <= 0: li(fr, (-34, -72), (-28, -96), (30, 30, 36), 9, x, y, s); li(fr, (-28, -96), (28, -96), (30, 30, 36), 9, x, y, s); li(fr, (28, -96), (34, -72), (30, 30, 36), 9, x, y, s)


def bunker(t, hl=None, apart=0.0, push=0.0):
    """three men at a table; hl = who is in the light (0 guard, 1 general, 2 money, None = all)"""
    fr = art('bunk', lambda: _bunker()).copy(); ty = int(H * (.655 if not V else .60)); h0 = 520 if not V else 470; P_ = [(.235, 0, 1), (.50, -96 if not V else -190, 1), (.765, 0, -1)]
    for i, kd in ((1, 'general'), (0, 'guard'), (2, 'money')):
        x, o, d = P_[i]; d = -d if apart > .5 and i != 1 else d; k = .95 if hl is None else 1.12 if hl == i else .34; k *= (1 - .35 * apart); bust(fr, kd, W * x + (d * 0), ty + 36 + o * .25 + 2 * math.sin(t * 1.2 + i * 2), h0 * (1 if i != 1 else .90), d, k)
    m = fr.copy(); cv2.ellipse(m, (W // 2, ty + (120 if not V else 130)), (int(W * (.44 if not V else .56)), 128 if not V else 150), 0, 0, 360, (92, 62, 44), -1, cv2.LINE_AA); cv2.ellipse(m, (W // 2, ty + (110 if not V else 118)), (int(W * (.44 if not V else .56)), 124 if not V else 146), 0, 0, 360, (124, 86, 60), -1, cv2.LINE_AA); fr = m; s = 1.0 if not V else .80; yy = ty + 130
    q = lambda i: .95 if hl is None or hl == i else .4
    for i, X in ((0, .27), (1, .50)): o = fr.copy(); case(o, W * X, yy + (0 if i == 0 else -30), s * (1 if i == 0 else .9)); cv2.addWeighted(o, q(i), fr, 1 - q(i), 0, fr)
    o = fr.copy(); X = W * .74
    for k in range(6): pg(o, [(-60 + 5 * (k % 2), 0), (54 + 5 * (k % 2), 0), (54 + 5 * (k % 2), -12), (-60 + 5 * (k % 2), -12)], ((120, 156, 134), (98, 134, 112))[k % 2], X, yy - 12 * k * s, s)
    pg(o, [(80, 6), (120, 0), (128, -70), (88, -66)], (18, 20, 28), X, yy, s); pg(o, [(86, 0), (114, -5), (121, -62), (93, -59)], (110, 160, 220), X, yy, s); cv2.addWeighted(o, q(2), fr, 1 - q(2), 0, fr)
    ly = int(H * (.13 if not V else .255)); f = 1 + .04 * math.sin(t * 17) * math.sin(t * 3.1); cx = W * (.5 if hl is None else (.27, .5, .74)[hl]); mm = np.zeros((H // 4, W // 4), np.float32); hw = (840 if not V else 640) if hl is None else 330; cv2.fillPoly(mm, [np.array([(W / 2 - 50, ly), (W / 2 + 50, ly), (cx + hw, H * .92), (cx - hw, H * .92)]).astype(np.int32) // 4], 1.0); mm = cv2.resize(cv2.GaussianBlur(mm, (0, 0), 15), (W, H))[..., None]
    fr = (fr.astype(np.float32) * (.36 + .62 * mm * f) + np.array([30, 22, 9] if apart < .5 else [38, 8, 6], np.float32) * mm).clip(0, 255).astype(np.uint8); cv2.line(fr, (W // 2, 0), (W // 2, ly - 30), (18, 18, 20), 5); pg(fr, [(-24, -40), (24, -40), (70, 0), (-70, 0)], (90, 94, 100), W / 2, ly); g = np.zeros_like(fr); cv2.ellipse(g, (W // 2, ly + 4), (52, 13), 0, 0, 360, (255, 226, 160), -1); return _push(fin(cv2.add(fr, g), g), push, .55)


def _bunker():
    im = grad(H, W, (44, 50, 54), (24, 27, 32)); [cv2.line(im, (x, 0), (x, H), (34, 39, 44), 3) for x in range(0, W, 240)]; [cv2.line(im, (0, y), (W, y), (36, 41, 46), 3) for y in range(120, H, 210)]; r = np.random.default_rng(2); [cv2.circle(im, (x + 20, y + 20), 5, (30, 34, 40), -1) for x in range(0, W, 240) for y in range(120, H, 210)]
    X = int(W * (.80 if not V else .74)); Y = int(H * (.10 if not V else .27)); cv2.rectangle(im, (X, Y), (X + 230, Y + 90), (30, 34, 40), -1); [cv2.line(im, (X + 10, Y + 14 + 15 * q), (X + 220, Y + 14 + 15 * q), (56, 62, 70), 5) for q in range(5)]; return im          # an air duct, no window


def dacha(t, T_PH, push=0.0):
    """the country house of the prime minister: birches, a man at the window, somebody takes the phone"""
    fr = art('dacha', _dacha).copy(); g_ = int(H * (.80 if not V else .665)); s = 1.0 if not V else .82; cx = W * (.62 if not V else .56); u = ease((t - T_PH) / 1.2)
    stander(fr, cx - 330 * s, g_ + 16, 1.22 * s, (150, 160, 176), 1, (120, 116, 114), (70, 76, 90), arm=(84 - 30 * u, -186 + 30 * u)); stander(fr, cx - (90 + 80 * (1 - u) * 0) * s, g_ + 20, 1.34 * s, (30, 33, 42), -1, (34, 30, 30), (24, 26, 34), arm=(96 - 40 * u, -190)); stander(fr, cx + 420 * s, g_ + 8, 1.2 * s, (30, 33, 42), -1, (34, 30, 30), (24, 26, 34))
    x = cx - 330 * s + 104 * s + (cx - 90 * s - 74 * s - (cx - 330 * s + 104 * s)) * u; y = g_ + 16 - (228 + 12 * math.sin(u * 3)) * s; pg(fr, [(-12, 24), (12, 20), (12, -26), (-12, -22)], (16, 18, 24), x, y, s); pg(fr, [(-9, 18), (9, 15), (9, -21), (-9, -18)], (140, 190, 240) if u < .9 else (40, 46, 56), x, y, s); return _push(fr, push, .6)


def _dacha():
    im = grad(H, W, (92, 130, 160), (206, 200, 176)); g_ = int(H * (.80 if not V else .665)); r = np.random.default_rng(9); s = 1.0 if not V else .82; cx = W * (.62 if not V else .56)
    for q in range(46): x = W * r.random(); h = H * (.25 + .2 * r.random()); pg(im, [(-50, 0), (50, 0), (0, -h)], (44 + q % 3 * 8, 82 + q % 4 * 6, 60), x, g_ - 10)
    cv2.rectangle(im, (0, g_ - 30), (W, H), (96, 128, 72), -1); c = (150, 104, 66); X = lambda q, k: pg(im, q, k, cx, g_, s); X([(-20, 0), (520, 0), (520, -330), (-20, -330)], c); [li(im, (-20, -30 * q), (520, -30 * q), mul(c, .78), 4, cx, g_, s) for q in range(1, 11)]; X([(-70, -326), (570, -326), (420, -520), (80, -520)], (120, 58, 50)); X([(240, 0), (340, 0), (340, -210), (240, -210)], (86, 54, 38))
    for x in (50, 390): X([(x - 12, -120), (x + 112, -120), (x + 112, -260), (x - 12, -260)], (226, 222, 206)); X([(x, -130), (x + 100, -130), (x + 100, -250), (x, -250)], (90, 124, 150)); li(im, (x + 50, -130), (x + 50, -250), (226, 222, 206), 7, cx, g_, s)
    for q in range(9 if not V else 6):                                           # birches
        x = W * (.03 + .058 * q if q < 6 else .90 + .035 * (q - 6)) if not V else W * (.02 + .07 * q if q < 3 else .88 + .05 * (q - 3)); w = 13 + 6 * r.random(); cv2.rectangle(im, (int(x - w), 0), (int(x + w), g_ + 30), (226, 226, 220), -1); [cv2.line(im, (int(x - w), int(y)), (int(x - w + 2 * w * r.random()), int(y) + 4), (50, 50, 54), 5) for y in np.arange(20, g_, 46) + 20 * r.random()]
    return (cv2.GaussianBlur(im, (0, 0), 1.0) * .80).astype(np.uint8)


# ---- 1953
def corridor(t, T0, T_IN, push=0.0):
    """a closed door, two guards, and a clock that runs from noon to half past ten"""
    fr = grad(H, W, (74, 56, 42), (50, 38, 30)); fl = int(H * (.80 if not V else .66)); cx = W * (.62 if not V else .5); s = 1.0 if not V else .92; cv2.rectangle(fr, (0, fl), (W, H), (58, 30, 28), -1); cv2.rectangle(fr, (0, fl), (W, fl + 12), (96, 70, 50), -1)
    for x in range(0, W, 150): cv2.rectangle(fr, (x + 16, int(fl - 300 * s)), (x + 134, fl - 24), (62, 46, 34), 4)
    op = ease((t - T_IN) / 1.4); X = lambda q, k: pg(fr, q, k, cx, fl, s); X([(-150, 0), (150, 0), (150, -500), (-150, -500)], (110, 78, 52)); X([(-128, 0), (128, 0), (128, -478), (-128, -478)], (255, 214, 140) if op > 0 else (30, 22, 18)); X([(-128, 0), (128 - 214 * op, 24 * op), (128 - 214 * op, -478 - 24 * op), (-128, -478)], (92, 60, 40)); op < .1 and [X([(a, b), (a + 92, b), (a + 92, b - 180), (a, b - 180)], (80, 50, 34)) for a in (-108, 16) for b in (-40, -260)]; ci(fr, 104 - 206 * op, -240, 9, GOLD_, cx, fl, s)
    glow = np.zeros_like(fr); op > 0 and pg(glow, [(-86, 0), (128, 0), (330, H - fl), (-250, H - fl)], mul((120, 88, 40), op), cx, fl, 1)
    hm = 12 + 10.5 * ease((t - T0) / max(1, T_IN - T0)); cy = fl - 590 * s; clockface(fr, glow, cx, cy, 74 * s, hm % 12 if hm < 24 else 0, .9)
    for d in (-1, 1): stander(fr, cx + d * 260 * s, fl + 26, 1.42 * s, (92, 100, 76), -d, (70, 54, 44), (52, 58, 70), cap=(60, 80, 120))
    return _push(fin((fr.astype(np.float32) * .74).astype(np.uint8), glow), push, .5)


def table53(t, T_BTN, T_DOOR, push=0.0):
    """June 1953: a meeting, a button, a door"""
    fr = grad(H, W, (66, 58, 48), (44, 38, 34)); ty = int(H * (.70 if not V else .60)); s = 1.0 if not V else .80; dx = W * (.86 if not V else .84); op = ease((t - T_DOOR) / .6)
    cv2.rectangle(fr, (int(W * .08), int(ty - 520 * s)), (int(W * .30), int(ty - 300 * s)), (96, 84, 66), -1); cv2.rectangle(fr, (int(W * .09), int(ty - 508 * s)), (int(W * .29), int(ty - 312 * s)), (70, 86, 92), -1)
    pg(fr, [(-120, 60), (120, 60), (120, -430), (-120, -430)], (104, 74, 50), dx, ty, s); pg(fr, [(-102, 60), (102, 60), (102, -412), (-102, -412)], (250, 216, 150) if op > 0 else (74, 50, 36), dx, ty, s)
    for i in range(4): k = ease((t - T_DOOR - .25 - .35 * i) / 1.0); k > 0 and stander(fr, dx + (40 - (70 + 105 * i) * k + (105 * i) * 0) * s, ty + 40, 1.40 * s, (92, 104, 72) if i else (104, 116, 82), -1, (70, 60, 54), (60, 66, 52), arm=(70, -190), cap=(80, 92, 62))
    n = 6 if not V else 5
    for i in range(n): X = W * (.10 + (.105 if not V else .15) * i); b = i == (3 if not V else 2); k = (.42 if t > T_DOOR and not b else .9); bust(fr, 'beria' if b else 'man', X, ty + 60 + 2 * math.sin(t + i), 400 * s, 1 if i < 3 else -1, k * (1.15 if b else 1))
    cv2.rectangle(fr, (0, ty + 18), (int(W * .78), ty + 60), (60, 92, 66), -1); cv2.rectangle(fr, (0, ty + 60), (int(W * .78), H), (62, 42, 32), -1); glow = np.zeros_like(fr); bx, by = W * (.055 if not V else .07), ty + 14; on = 0 < t - T_BTN < 2.6; pg(fr, [(-40, 8), (40, 8), (34, -8), (-34, -8)], (40, 40, 44), bx, by, s); ci(fr, 0, -12 + 5 * on, 17, (240, 60, 46) if on else (150, 34, 30), bx, by, s); on and cv2.circle(glow, (int(bx), int(by - 12)), int(90 + 30 * math.sin(t * 12)), (190, 30, 20), -1)
    return _push(fin((fr.astype(np.float32) * .80).astype(np.uint8), glow), push, .5)


# ---- the three briefcases
def cases(t, marks, op, push=0.0):
    fr = art('casebg', lambda: grad(H, W, (28, 32, 44), (14, 16, 24))).copy(); glow = np.zeros_like(fr); L = [('PRESIDENT', 1), ('MINISTER OF DEFENCE', 2), ('CHIEF OF THE GENERAL STAFF', 3)]
    if not V: cv2.rectangle(fr, (0, int(H * .74)), (W, H), (52, 40, 34), -1); cv2.rectangle(fr, (0, int(H * .74)), (W, int(H * .74) + 10), (92, 72, 58), -1)
    for i, (n, k) in enumerate(L):
        a = fade_in(t, marks[i], .3); x, y, s = (W * (.19 + .31 * i), H * .80, 1.55) if not V else (W * .5, H * (.42 + .125 * i), .98)
        o = fr.copy(); case(o, x, y, s, op, op, t); k_ = .18 + .82 * a; cv2.addWeighted(o, k_, fr, 1 - k_, 0, fr); a > 0 and cv2.ellipse(glow, (int(x), int(y - 100 * s)), (int(150 * s), int(90 * s)), 0, 0, 360, mul((36, 34, 24) if op < .5 else (18, 46, 34), a), -1); blit(fr, text_spr(n, 'osw', 38 if not V else 34, (255, 255, 255), 700), x, y + (26 if not V else 12), a, 'ct')
    return _push(fin(fr, glow), push, .6)


# ---- the red phone in Brussels
def redphone(t, ring=0.0, lift=0.0, push=0.0):
    fr = art('rphone', _rphone).copy(); glow = np.zeros_like(fr); x, y, s = (W * .36, H * .72, 1.55) if not V else (W * .5, H * .645, 1.22); sh = 4 * math.sin(t * 60) * ring; c = (196, 34, 30); cv2.ellipse(fr, (int(x), int(y + 6)), (int(210 * s), int(26 * s)), 0, 0, 360, (30, 20, 16), -1, cv2.LINE_AA)
    pg(fr, [(-170, 0), (170, 0), (118, -124), (-118, -124)], c, x + sh, y, s); pg(fr, [(-170, 0), (170, 0), (166, 14), (-166, 14)], mul(c, .6), x + sh, y, s); ci(fr, 0, -56, 47, (236, 232, 222), x + sh, y, s); ci(fr, 0, -56, 19, c, x + sh, y, s); [ci(fr, 34 * math.cos(q * .56 - 2.6), -56 + 34 * math.sin(q * .56 - 2.6), 6.5, (90, 30, 28), x + sh, y, s) for q in range(10)]; [pg(fr, [(q - 20, -124), (q + 20, -124), (q + 14, -146), (q - 14, -146)], mul(c, .8), x + sh, y, s) for q in (-78, 78)]
    up = (118 if not V else 70) * lift + 12 * ring * abs(math.sin(t * 25)); hy = y - up * s; pg(fr, [(-176, -138), (-126, -168), (126, -168), (176, -138), (170, -196), (110, -206), (-110, -206), (-170, -196)], mul(c, 1.08), x + sh, hy, s); [pg(fr, [(q - 34, -132), (q + 34, -132), (q + 28, -160), (q - 28, -160)], mul(c, .74), x + sh, hy, s) for q in (-146, 146)]
    if lift > .5: pts = [(x + (150 + 16 * math.sin(k * .9 + 0)) * s, hy - 140 * s + (y - 20 * s - hy + 140 * s) * k / 22) for k in range(23)]; cv2.polylines(fr, [np.round(pts).astype(np.int32)], False, mul(c, .55), 7, cv2.LINE_AA)
    if ring > 0 or lift > .5: [cv2.ellipse(fr, (int(x + (0 if ring > 0 else 170 * s)), int(hy - 170 * s)), (int((150 if ring > 0 else 50) * s + 46 * q * s), int((90 if ring > 0 else 50) * s + 40 * q * s)), 0, 205 if ring > 0 else -60, 335 if ring > 0 else 60, mul((255, 206, 120), (.35 + .65 * math.sin(t * (18 if ring > 0 else 9) - q) ** 2) * max(ring, lift)), 6, cv2.LINE_AA) for q in range(3)]
    ring > 0 and cv2.circle(glow, (int(x), int(hy - 160 * s)), int(200 * s), mul((120, 20, 14), ring * (.5 + .5 * math.sin(t * 18))), -1); return _push(fin(fr, glow), push, .6)


def _rphone():
    im = grad(H, W, (26, 34, 60), (18, 22, 38)); ty = int(H * (.70 if not V else .63)); r = np.random.default_rng(6); x0, y0, x1, y1 = (int(W * .05), int(H * .12), int(W * .56), int(H * .50)) if not V else (int(W * .08), int(H * .255), int(W * .92), int(H * .455)); v = grad(y1 - y0, x1 - x0, (14, 20, 44), (60, 70, 104))
    for q in range(16): bx = int((x1 - x0) * q / 15) - 30; bh = int((y1 - y0) * (.2 + .4 * r.random())); cv2.rectangle(v, (bx, y1 - y0 - bh), (bx + 66, y1 - y0), (20, 26, 46), -1); [cv2.rectangle(v, (bx + 8 + 14 * (j % 4), y1 - y0 - bh + 12 + 20 * (j // 4)), (bx + 15 + 14 * (j % 4), y1 - y0 - bh + 22 + 20 * (j // 4)), (255, 214, 140), -1) for j in range(24) if r.random() < .4]
    im[y0:y1, x0:x1] = v; cv2.rectangle(im, (x0, y0), (x1, y1), (70, 78, 100), 10); [cv2.line(im, (x0 + (x1 - x0) * q // 3, y0), (x0 + (x1 - x0) * q // 3, y1), (70, 78, 100), 7) for q in (1, 2)]; cv2.rectangle(im, (0, ty), (W, H), (84, 58, 42), -1); cv2.rectangle(im, (0, ty), (W, ty + 12), (124, 88, 64), -1); return (im * .72).astype(np.uint8)


def vault(t, push=0.0):
    """a closed steel door"""
    fr = art('vault', _vault).copy(); glow = np.zeros_like(fr); cx, cy = int(W * (.62 if not V else .5)), int(H * (.50 if not V else .43)); k = .5 + .5 * math.sin(t * 3); R = 300 if not V else 320
    a = .12 * math.sin(t * .8); [cv2.line(fr, (int(cx + 34 * math.cos(a + q * math.tau / 5)), int(cy + 34 * math.sin(a + q * math.tau / 5))), (int(cx + 130 * math.cos(a + q * math.tau / 5)), int(cy + 130 * math.sin(a + q * math.tau / 5))), (176, 182, 190), 17, cv2.LINE_AA) for q in range(5)]; cv2.circle(fr, (cx, cy), 134, (176, 182, 190), 15, cv2.LINE_AA); cv2.circle(fr, (cx, cy), 40, (206, 210, 216), -1, cv2.LINE_AA)
    lx, ly = cx, cy - R - 74; cv2.circle(fr, (lx, ly), 24, mul((255, 60, 46), .45 + .55 * k), -1, cv2.LINE_AA); cv2.circle(glow, (lx, ly), 130, mul((190, 26, 18), k), -1); return _push(fin(fr, glow, 9), push, .5)


def _vault():
    im = grad(H, W, (58, 62, 66), (34, 37, 42)); cx, cy = int(W * (.62 if not V else .5)), int(H * (.50 if not V else .43)); R = 300 if not V else 320; r = np.random.default_rng(3); im = (im * (0.92 + .10 * cv2.GaussianBlur(r.random((H, W)).astype(np.float32), (0, 0), 7)[..., None] * 2)).clip(0, 255).astype(np.uint8); [cv2.line(im, (0, y), (W, y), (44, 47, 52), 4) for y in range(90, H, 230)]; cv2.circle(im, (cx + 10, cy + 16), R + 50, (22, 24, 28), -1, cv2.LINE_AA); cv2.circle(im, (cx, cy), R + 46, (92, 98, 106), -1, cv2.LINE_AA); cv2.circle(im, (cx, cy), R + 6, (40, 43, 48), -1, cv2.LINE_AA); cv2.circle(im, (cx, cy), R, (124, 131, 140), -1, cv2.LINE_AA); cv2.circle(im, (cx, cy), int(R * .74), (108, 115, 124), -1, cv2.LINE_AA); cv2.circle(im, (cx, cy), int(R * .74), (84, 90, 98), 5, cv2.LINE_AA)
    for q in range(16): a = q * math.tau / 16; cv2.circle(im, (int(cx + R * .87 * math.cos(a)), int(cy + R * .87 * math.sin(a))), 14, (76, 82, 90), -1, cv2.LINE_AA)
    cv2.rectangle(im, (0, int(H * (.90 if not V else .66))), (W, H), (28, 30, 35), -1); return (im * .80).astype(np.uint8)


# ---- the television
def tvset(t, kind, on=9.0, push=0.0):
    fr = grad(H, W, (36, 34, 40), (24, 22, 28)); fl = int(H * (0.66 if V else 0.82)); cv2.rectangle(fr, (0, fl), (W, H), (30, 22, 20), -1)
    for x in range(0, W, 110): [cv2.circle(fr, (x + (55 if (j % 2) else 0), 60 + j * 110), 12, (46, 42, 50), -1, cv2.LINE_AA) for j in range(int(fl / 110))]
    tw, th = (860, 580) if V else (900, 600); x0 = W // 2 - tw // 2 + (0 if V else 180); y0 = int(H * (0.262 if V else 0.135)); cv2.rectangle(fr, (x0 - 130, y0 + th + 64), (x0 + tw + 130, fl + 60), (58, 38, 28), -1); cv2.rectangle(fr, (x0 - 46, y0 - 40), (x0 + tw + 46, y0 + th + 64), (66, 48, 38), -1); cv2.rectangle(fr, (x0 - 14, y0 - 12), (x0 + tw + 14, y0 + th + 12), (16, 16, 20), -1); sc = np.zeros((th, tw, 3), np.uint8)
    if kind == 'news':
        sc[:] = grad(th, tw, (18, 26, 52), (8, 12, 26)); bx = tw // 2; cv2.rectangle(sc, (bx - 130, 60), (bx + 130, 380), (206, 206, 210), -1); cv2.rectangle(sc, (bx - 118, 72), (bx + 118, 368), (92, 98, 110), -1); pg(sc, [(-96, 0), (-84, -84), (-44, -112), (44, -112), (84, -84), (96, 0)], (44, 48, 58), bx, 368); cv2.circle(sc, (bx, 196), 58, (58, 62, 72), -1, cv2.LINE_AA); pg(sc, [(60, 0), (130, -70), (130, -34), (96, 0)], (10, 10, 12), bx, 380); blit_(sc, text_spr('20:40', 'osw', 84, (255, 255, 255), 700), bx, 398); cv2.rectangle(sc, (0, th - 76), (tw, th), (150, 26, 28), -1); blit_(sc, text_spr('ВО СНЕ · IN HIS SLEEP', 'osw', 42, (255, 255, 255), 700), bx, th - 66)
    elif kind == 'order':
        sc[:] = (26, 30, 44); pg(sc, [(0, 0), (tw - 260, 0), (tw - 260, th - 40), (0, th - 40)], (238, 234, 224), 130, 20); blit_(sc, text_spr('ПРИКАЗ', 'osw', 58, (30, 30, 36), 700), tw // 2, 34); [cv2.rectangle(sc, (180, 130 + 36 * q), (tw - 180 - (70 * (q % 3)), 154 + 36 * q), (16, 16, 20), -1) for q in range(6)]; k = fade_in(on, 0, .4)
        if k > 0: blit_(sc, text_spr('21 ИЮНЯ · СУББОТА', 'osw', 46, (190, 26, 28), 700), tw // 2 - 60, th - 214); p = [(int(tw * .56 + 7 * q), int(th - 96 + 26 * math.sin(q * 1.1) * math.exp(-q * .05))) for q in range(int(26 * min(1, on / .8)) + 2)]; cv2.polylines(sc, [np.array(p)], False, (28, 50, 150), 5, cv2.LINE_AA)
    elif kind == 'news16':
        sc[:] = grad(th, tw, (60, 20, 24), (22, 10, 14)); b_ = art('Bgeneral', lambda: _bust('general')); q_ = cv2.resize(b_, (420, 560), interpolation=cv2.INTER_AREA); m_ = q_[:th - 40, :, 3:4].astype(np.float32) / 255; x_ = tw // 2 - 200; r_ = sc[40:, x_:x_ + 420]; sc[40:, x_:x_ + 420] = (r_ * (1 - m_) + q_[:th - 40, :, :3] * m_).astype(np.uint8); cv2.rectangle(sc, (0, th - 76), (tw, th), (150, 26, 28), -1); blit_(sc, text_spr('ГЕНЕРАЛ · THE GENERAL', 'osw', 42, (255, 255, 255), 700), tw // 2, th - 66)
    elif kind == 'nelu18': _nelutv(sc, t); cv2.rectangle(sc, (0, th - 76), (tw, th), (30, 75, 170), -1); blit_(sc, text_spr('NELU · MOLDOVA', 'osw', 42, (255, 255, 255), 700), tw // 2, th - 66)
    elif kind == 'icecar': _icecar(sc, t); cv2.rectangle(sc, (0, th - 76), (tw, th), (150, 26, 28), -1); blit_(sc, text_spr('МОЛДАВИЯ · MOLDOVA', 'osw', 42, (255, 255, 255), 700), tw // 2, th - 66)
    elif kind == 'thief': _thief(sc, t); cv2.rectangle(sc, (0, th - 76), (tw, th), (150, 26, 28), -1); blit_(sc, text_spr('ВОР · THE THIEF', 'osw', 42, (255, 255, 255), 700), tw // 2, th - 66)
    else:
        hz = int(th * .52); sc[:hz] = grad(hz, tw, (12, 24, 66), (60, 96, 160)); sc[hz:] = grad(th - hz, tw, (40, 70, 124), (12, 22, 52)); cv2.circle(sc, (int(tw * .74), int(th * .20)), 44, (238, 242, 236), -1, cv2.LINE_AA); r = np.random.default_rng(6)
        for i in range(16): pg(sc, [(-26, 0), (26, 0), (0, -70 - 50 * r.random())], (10, 18, 40), int(tw * i / 15), hz + 4)
        for i in range(3): _swan(sc, ((t * 26 + i * 250) % (tw + 160)) - 80, hz + 34 + 14 * i, 0.62 + 0.10 * i)
        a = 0.5 + 0.5 * math.sin(t * 1.5); [_dancer(sc, tw * x + 16 * math.sin(t * 0.75), th * .96 - (8 if i % 2 else 0), 1.02 + (0.16 if i == 2 else 0), a if i % 2 == 0 else 1 - a) for i, x in enumerate((.18, .34, .50, .66, .82))]
    sc[::3] = (sc[::3] * 0.86).astype(np.uint8); fr[y0:y0 + th, x0:x0 + tw] = sc; g = np.zeros_like(fr); g[y0:y0 + th, x0:x0 + tw] = sc // 2; fr = cv2.add(fr, cv2.resize(cv2.GaussianBlur(cv2.resize(g, (W // 8, H // 8)), (0, 0), 14), (W, H)))
    ty = int(H * (0.735 if V else 0.93)); cv2.rectangle(fr, (0, ty), (W, H), (52, 36, 30), -1); cv2.rectangle(fr, (0, ty), (W, ty + 10), (104, 78, 60), -1); return _push(fr, push, 0.42 if V else 0.40, 0.08)


def blit_(sc, s, x, y):
    """text on a small picture (centred)"""
    h, w = s.shape[:2]; x, y = int(x - w / 2), int(y); a = s[..., 3:4].astype(np.float32) / 255; h = min(h, sc.shape[0] - y); r = sc[y:y + h, x:x + w].astype(np.float32); sc[y:y + h, x:x + w] = (r * (1 - a[:h, :r.shape[1]]) + s[:h, :r.shape[1], :3] * a[:h, :r.shape[1]]).astype(np.uint8)


# ---- the belfry
def bellp(fr, glow, x, y, s, a, c=(168, 126, 66)):
    R = lambda q: [(p * math.cos(a) - o * math.sin(a), p * math.sin(a) + o * math.cos(a)) for p, o in q]
    pg(fr, R([(-16, 0), (16, 0), (16, 26), (-16, 26)]), mul(c, .6), x, y, s); pg(fr, R([(-30, 24), (30, 24), (52, 48), (62, 110), (76, 160), (104, 196), (104, 212), (-104, 212), (-104, 196), (-76, 160), (-62, 110), (-52, 48)]), c, x, y, s); pg(fr, R([(-104, 196), (104, 196), (104, 212), (-104, 212)]), mul(c, 1.3), x, y, s); pg(fr, R([(-40, 50), (-24, 40), (-34, 120), (-46, 176), (-64, 178), (-50, 110)]), mul(c, 1.45), x, y, s); q = R([(0, 216)])[0]; b = a * 1.6; ci(fr, q[0] - 30 * math.sin(b), q[1] + 6, 19, mul(c, .5), x, y, s)


def bells(t, T_ON, push=0.0, song=False):
    fr = art('belfry', _belfry).copy(); glow = np.zeros_like(fr); rg = np.zeros_like(fr); on = min(1, max(0, (t - T_ON) / 1.0)); on = 1.0 if song else on; k = 1.0 if not V else .82; cx = W * (.56 if not V else .5); y0 = H * (.13 if not V else .27)
    cv2.rectangle(fr, (0, int(y0 - 40)), (W, int(y0 + 6)), (74, 50, 36), -1); cv2.rectangle(fr, (0, int(y0 - 40)), (W, int(y0 - 30)), (110, 78, 56), -1); L = [(-470, .82, 2.3), (-250, 1.05, 1.9), (30, 1.62, 1.35), (330, 1.15, 1.75), (570, .78, 2.5)] if not V else [(-400, .80, 2.3), (-205, .98, 1.9), (30, 1.50, 1.35), (270, 1.02, 1.75), (440, .74, 2.5)]
    for i, (x, s, w) in enumerate(L): a = .30 * on * math.sin((t - T_ON) * w * 2.1 + i); bellp(fr, glow, cx + x * k, y0, s * k * 1.12, a, ((168, 126, 66), (150, 118, 74))[i % 2]); on > 0 and [cv2.ellipse(rg, (int(cx + x * k), int(y0 + 170 * s * k)), (int((130 + 150 * q_) * s * k), int((110 + 120 * q_) * s * k)), 0, 0, 360, mul(GOLD_, on * .38 * (1 - q_)), 3, cv2.LINE_AA) for q_ in ((t * .9 + i * .23) % 1, (t * .9 + i * .23 + .5) % 1)]
    fr = cv2.add(fr, rg)
    if not song:
        fy = H * (.90 if not V else .655); s = 1.55 if not V else 1.30; px = W * (.20 if not V else .22); pull = ease((t - T_ON + .5) / .6); li(fr, (66, 0), (66, -150), (70, 74, 82), 15, px, fy, s); li(fr, (66, -150), (66 + 80 * (1 - 2 * pull), -250 + 40 * pull), (190, 60, 46), 13, px, fy, s); stander(fr, px - 34 * s, fy + 4, s, (74, 92, 116), 1, (214, 214, 218), (46, 52, 66), arm=(96 + 70 * (1 - 2 * pull), -240 + 40 * pull)); stander(fr, W * (.88 if not V else .82), fy + 4, s * .98, (206, 98, 66), -1, (104, 58, 40), (52, 60, 84), bun=True)
        fr = light((fr.astype(np.float32) * .74).astype(np.uint8), px + 60, fy - 200, 300, 330, (80, 60, 34), .5)
    return _push(fr, push, .45)


def _belfry():
    im = grad(H, W, (10, 15, 34), (44, 54, 88)); r = np.random.default_rng(12); hz = int(H * (.80 if not V else .60))
    for q in range(50): x = int(W * r.random()); h = int(H * (.04 + .12 * r.random())); cv2.rectangle(im, (x, hz - h), (x + 50, hz), mul((26, 34, 56), .8 + .4 * r.random()), -1); [cv2.rectangle(im, (x + 6 + 12 * (j % 4), hz - h + 8 + 16 * (j // 4)), (x + 11 + 12 * (j % 4), hz - h + 15 + 16 * (j // 4)), (240, 196, 120), -1) for j in range(16) if r.random() < .35 and 8 + 16 * (j // 4) < h]
    fl = int(H * (.90 if not V else .655)); cv2.rectangle(im, (0, hz), (W, fl), (92, 40, 36), -1); [cv2.line(im, (0, y), (W, y), (70, 30, 28), 2) for y in range(hz, fl, 22)]; cv2.rectangle(im, (0, hz - 12), (W, hz + 8), (160, 150, 134), -1); cv2.rectangle(im, (0, fl), (W, H), (50, 40, 40), -1)
    for x in ((-.02, .10), (.34, .385), (.70, .745), (.93, 1.02)) if not V else ((-.02, .06), (.47, .53), (.94, 1.02)): cv2.rectangle(im, (int(W * x[0]), 0), (int(W * x[1]), fl), (104, 46, 40), -1); cv2.rectangle(im, (int(W * x[0]), 0), (int(W * x[0]) + 8, fl), (150, 78, 66), -1)
    return (im * .84).astype(np.uint8)


# ---- the stairs of the tower, after the shot
def dust(t, T_LIGHT, push=0.0):
    fr = art('dustbg', _dust).copy(); s = 1.45 if not V else 1.32; gy = int(H * (.86 if not V else .66)); X, Y = W * (.60 if not V else .58), gy - (120 if not V else 118); br = 1.6 * math.sin(t * 1.5)
    c, w_ = (150, 158, 168), (222, 222, 224); pg(fr, [(30, 4), (-50, -30), (-66, -16), (-58, 66), (-34, 66), (-30, 12), (20, 34)], (108, 112, 120), X, Y, s); pg(fr, [(34, 0), (30, -40), (-40, -56), (-62, -40), (-40, 90), (-16, 90), (-22, -10), (10, 10)], (124, 128, 136), X, Y, s); pg(fr, [(42, 2), (50, -92), (28, -140 + br), (-12, -142 + br), (-28, -108), (-10, -30), (0, 2)], c, X, Y, s)
    ci(fr, -8, -172 + br, 27, (214, 186, 168), X, Y, s); pg(fr, [(24, -170 + br), (24, -192 + br), (8, -198 + br), (8, -176 + br), (14, -154 + br)], w_, X, Y, s); pg(fr, [(-36, -160 + br), (-10, -162 + br), (-8, -150 + br), (-34, -150 + br)], w_, X, Y, s); pg(fr, [(-60, -36), (4, -44), (6, -108), (-58, -100)], (150, 58, 52), X, Y + br, s); pg(fr, [(-56, -40), (0, -47), (2, -104), (-54, -97)], (178, 78, 68), X, Y + br, s); li(fr, (12, -120 + br), (-14, -70), mul(c, .85), 19, X, Y, s); li(fr, (-14, -70), (-44, -66), mul(c, .85), 15, X, Y, s); ci(fr, -46, -66, 9, (214, 186, 168), X, Y, s)
    k = ease((t - T_LIGHT) / .9); sx = W * (.16 if not V else .13) + (W * (.10 if not V else .10)) * k; stander(fr, sx, gy + 6, s * .98, (206, 98, 66), 1, (104, 58, 40), (52, 60, 84), arm=(84, -196), bun=True); hx, hy = sx + 94 * s, gy - 196 * s; m = np.zeros((H // 4, W // 4), np.float32); cv2.fillPoly(m, [np.array([(hx, hy - 8), (hx, hy + 8), (X + 200 * s, Y + 40 * s), (X + 200 * s, Y - 250 * s)]).astype(np.int32) // 4], 1.0); m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 7), (W, H))[..., None] * k; fr = (fr.astype(np.float32) * (.34 + .74 * m) + np.array([44, 42, 34], np.float32) * m).clip(0, 255).astype(np.uint8); cv2.circle(fr, (int(hx), int(hy)), 9, (255, 250, 230), -1, cv2.LINE_AA)
    r = np.random.default_rng(1)
    for i in range(150): x = (W * r.random() + 14 * math.sin(t * .6 + i)) % W; y = (H * r.random() + t * (14 + 22 * r.random())) % H; b = .22 + .78 * float(m[int(y), int(x), 0]); cv2.circle(fr, (int(x), int(y)), 2 if i % 3 else 3, mul((200, 196, 188), b), -1, cv2.LINE_AA)
    return _push(fr, push, .55)


def _dust():
    im = grad(H, W, (70, 60, 58), (52, 46, 48)); r = np.random.default_rng(8); gy = int(H * (.86 if not V else .66)); bh = 58
    for j in range(H // bh + 1): [cv2.rectangle(im, (i * 128 + (64 if j % 2 else 0) + 2, j * bh + 2), (i * 128 + (64 if j % 2 else 0) + 125, j * bh + bh - 2), mul((112, 98, 92), .72 + .22 * r.random()), -1) for i in range(-1, W // 128 + 1)]
    cv2.rectangle(im, (0, gy), (W, H), (76, 70, 70), -1); x0 = int(W * (.50 if not V else .44)); [(cv2.rectangle(im, (x0 + i * 150, gy - (i + 1) * 60), (W, gy - i * 60), mul((148, 140, 136), 1 - .06 * i), -1), cv2.rectangle(im, (x0 + i * 150 - 6, gy - (i + 1) * 60), (W, gy - (i + 1) * 60 + 11), (182, 174, 168), -1)) for i in range(8)]
    for _ in range(36): x = W * r.random(); q = 8 + 26 * r.random(); pg(im, [(-q, 0), (q, 0), (q * .5, -q), (-q * .6, -q * .8)], mul((132, 100, 90), .7 + .4 * r.random()), x, gy + 10 + (H - gy) * .3 * r.random())
    return im


# ---- the forest at the border
def forest(t, T_OFF, push=0.0):
    """Jānis listens; the lamp of the train goes out when the generator stops"""
    fr = art('forbg', _forest).copy(); glow = np.zeros_like(fr); on = 1.0 if t < T_OFF else max(0, 1 - (t - T_OFF) / .5); on *= 1 if t < T_OFF - 1.2 else (.55 + .45 * math.sin(t * 40)); gy = int(H * (.74 if not V else .60)); x, s = W * (.70 if not V else .62), 1.0 if not V else .80
    for q in range(3): pg(fr, [(-150, 0), (150, 0), (150, -96), (-150, -96)], mul((58, 70, 60), .62), x + (q - 1) * 316 * s, gy - 16, s); [ci(fr, d, 0, 15, (16, 18, 20), x + (q - 1) * 316 * s, gy - 16, s) for d in (-104, -66, 66, 104)]
    for q in (-1, 0, 1): lx = x + q * 316 * s; cv2.circle(fr, (int(lx), int(gy - 128 * s)), 8, mul((255, 214, 130), .12 + .88 * on), -1, cv2.LINE_AA); cv2.circle(glow, (int(lx), int(gy - 120 * s)), int(78 * s), mul((170, 116, 46), on), -1)
    fr2 = art('forfr', _forest_front); a = fr2[..., 3:4].astype(np.float32) / 255; fr = (fr * (1 - a) + fr2[..., :3] * a).astype(np.uint8)
    for k in range(3): mx = W * (.36 + .10 * k) if not V else W * (.50 + .16 * k); my = gy + (100 + 30 * k) * s; li(fr, (0, 0), (0, -150), (120, 128, 136), 7, mx, my, s); cv2.ellipse(fr, (int(mx), int(my - 160 * s)), (int(24 * s), int(34 * s)), 0, 0, 360, (62, 70, 80), -1, cv2.LINE_AA); cv2.circle(fr, (int(mx), int(my - 160 * s)), 5, mul((90, 230, 140), .4 + .6 * (int(t * 2 + k) % 2)), -1, cv2.LINE_AA)
    by = H * (1.02 if not V else .70); bust(fr, 'janis', W * (.17 if not V else .20), by, 620 if not V else 500, 1, .80)
    if V: fr[int(by):] = (fr[int(by):] * .8).astype(np.uint8); cv2.rectangle(fr, (0, int(by) - 26), (int(W * .56), int(by) + 8), (74, 66, 58), -1)
    wx, wy, ww = (int(W * .40), int(H * .22), int(W * .54)) if not V else (70, 572, W - 140); rect(fr, wx, wy - 62, wx + ww, wy + 62, (6, 12, 14), .72); xs = np.linspace(0, 1, 260); tt = t - (1 - xs) * 3.2; am = np.where(tt < T_OFF, 1.0, np.maximum(0, 1 - (tt - T_OFF) / .35)); yy = wy + 40 * am * np.sin(tt * 34) * (.75 + .25 * np.sin(tt * 5.1)) + 2 * np.sin(tt * 90 + xs * 40)
    cv2.polylines(fr, [np.stack([wx + xs * ww, yy], 1).astype(np.int32)], False, (110, 240, 160) if t < T_OFF + .4 else (255, 90, 70), 4, cv2.LINE_AA); blit(fr, text_spr('GENERATOR' if t < T_OFF + .4 else 'NO SOUND', 'mono', 24, (110, 240, 160) if t < T_OFF + .4 else (255, 90, 70), 500), wx + 16, wy - 56, 1); return _push(fin(fr, glow), push, .6)


def _pines(im, r, y, n, h0, c, mask=None):
    for _ in range(n):
        x = W * r.random(); h = h0 * (.75 + .5 * r.random()); w = h * .20
        for q in range(4): a, b = y - h * (.12 + .22 * q), y - h * (.12 + .22 * q) - h * .34; T_ = np.array([(x - w * (1 - .2 * q), a), (x + w * (1 - .2 * q), a), (x, b)]).astype(np.int32); cv2.fillPoly(im, [T_], mul(c, .85 + .06 * q), cv2.LINE_AA); mask is not None and cv2.fillPoly(mask, [T_], 255, cv2.LINE_AA)


def _forest():
    im = grad(H, W, (8, 14, 28), (40, 56, 72)); r = np.random.default_rng(22); gy = int(H * (.74 if not V else .60)); [im.__setitem__((int(gy * .6 * r.random()), int(W * r.random())), int(60 + 130 * r.random())) for _ in range(200)]; _pines(im, r, gy - 30, 60, H * .30, (22, 38, 42)); _pines(im, r, gy - 10, 44, H * .34, (16, 30, 32)); cv2.rectangle(im, (0, gy - 14), (W, H), (18, 28, 26), -1); return im


def _forest_front():
    im = np.zeros((H, W, 3), np.uint8); m = np.zeros((H, W), np.uint8); r = np.random.default_rng(5); gy = int(H * (.74 if not V else .60))
    for x, h in ((.44, .50), (.535, .44), (.66, .56), (.80, .47), (.91, .55), (.985, .5)) if not V else ((.40, .30), (.56, .27), (.74, .33), (.92, .30)):
        X = W * x; w = H * h * .16; cv2.rectangle(im, (int(X - 7), int(gy - 40)), (int(X + 7), int(gy + 50)), (20, 18, 18), -1); cv2.rectangle(m, (int(X - 7), int(gy - 40)), (int(X + 7), int(gy + 50)), 255, -1)
        for q in range(5): a = gy - 60 - H * h * .16 * q; T_ = np.array([(X - w * (1 - .17 * q), a), (X + w * (1 - .17 * q), a), (X, a - H * h * .26)]).astype(np.int32); cv2.fillPoly(im, [T_], (9, 18, 20), cv2.LINE_AA); cv2.fillPoly(m, [T_], 255, cv2.LINE_AA)
    fy = int(gy + 70); im[fy:] = (12, 20, 20); m[fy:] = 255
    for x in range(0, W, 64): cv2.line(im, (x, fy - 70), (x, fy + 10), (70, 78, 84), 5); cv2.line(m, (x, fy - 70), (x, fy + 10), 255, 5)
    for q in range(4): cv2.line(im, (0, fy - 64 + 20 * q), (W, fy - 64 + 20 * q), (70, 78, 84), 2); cv2.line(m, (0, fy - 64 + 20 * q), (W, fy - 64 + 20 * q), 255, 2)
    return np.dstack([im, m])


# ---- small stories in front of the tower
def redsq(t, kind, push=0.0, T_A=0.0):
    """ambulance = the night of 19 June, morning = silent bells, 1917 = the shell, dawn = the general walks in"""
    u, cx, gy = TV_H
    if kind == 'ambulance':
        fr, glow = tower(t, 3 + 40 / 60); X = cx * W; q = max(0, t - T_A); x = X + 40 * u - (20 + 46 * q) * (1.6 if not V else 1.0); y = gy + 60 * u; s = 1.35 * u * 1.3; pg(fr, [(-150, -20), (96, -20), (96, -140), (-150, -140)], (226, 230, 234), x, y, s, -1); pg(fr, [(96, -20), (150, -20), (146, -74), (116, -124), (96, -130)], (214, 219, 224), x, y, s, -1); pg(fr, [(104, -76), (138, -76), (114, -118), (104, -120)], (60, 80, 100), x, y, s, -1); pg(fr, [(-150, -64), (96, -64), (96, -50), (-150, -50)], (190, 40, 40), x, y, s, -1); pg(fr, [(-46, -122), (-28, -122), (-28, -76), (-46, -76)], (190, 40, 40), x, y, s, -1); pg(fr, [(-60, -108), (-14, -108), (-14, -90), (-60, -90)], (190, 40, 40), x, y, s, -1); pg(fr, [(-20, -140), (30, -140), (26, -156), (-16, -156)], (44, 58, 96), x, y, s, -1); [ci(fr, d, -20, 24, (18, 20, 24), x, y, s, -1) for d in (-96, 98)]; [ci(fr, d, -20, 10, (130, 136, 142), x, y, s, -1) for d in (-96, 98)]; pg(glow, [(150, -56), (520, -100), (520, 20)], (66, 60, 42), x, y, s, -1)
        for d in (-130, 130): soldier(fr, X + d * u, gy + 8, 1.0 * u, (52, 56, 70), -1 if d > 0 else 1, False)
    elif kind == 'morning':
        fr, glow = tower(t, 9.02, sky='day', lit=1.0); glow[:] = 0; X = cx * W; rng = np.random.default_rng(17); n = 13 if not V else 9
        for i in range(n): c = [(90, 110, 150), (160, 92, 80), (110, 140, 110), (180, 160, 120), (120, 96, 130)][i % 5]; k = (i + .5) / n; st = i % 3; x = W * (k * .96 + .02) + (26 * math.sin(t * .3 + i) if st else 0); d = 1 if x < X else -1; stander(fr, x, gy + (50 + 90 * ((i * 37 % 10) / 10)) * u, (1.0 + .4 * ((i * 37 % 10) / 10)) * u * 1.05, c, d, [(60, 44, 38), (150, 120, 80), (40, 34, 36)][i % 3], (50, 56, 72))
        fr = (fr * .86).astype(np.uint8)
    elif kind == '1917':
        k = t - T_A; fr, glow = tower(t, 11 + (30 + min(8, 2 * max(0, 5 + min(k, 0)))) / 60, sky='old', lit=1.0); X, Y = cx * W, gy - 776 * u; r = np.random.default_rng(6)
        for i in range(12): soldier(fr, W * (.02 + .028 * i) if i < 7 else W * (.90 + .025 * (i - 7)), gy + (20 + 22 * (i % 4)) * u, 1.0 * u, (96, 86, 70), 1 if i < 7 else -1)
        if 0 < k < 5: e = math.exp(-k * 1.8); cv2.circle(glow, (int(X), int(Y)), int((70 + 200 * ease(k * 2)) * u), mul((255, 180, 90), e), -1); [cv2.circle(fr, (int(X + (r.random() - .5) * 700 * u * min(k, 1.5)), int(Y + (-160 * r.random() * k + 230 * k * k) * u)), 5, (90, 70, 56), -1, cv2.LINE_AA) for i in range(26)]
        if k > 0: cv2.line(fr, (int(X - 60 * u), int(Y - 40 * u)), (int(X + 20 * u), int(Y + 10 * u)), (40, 36, 32), 4, cv2.LINE_AA); cv2.line(fr, (int(X + 20 * u), int(Y + 10 * u)), (int(X + 66 * u), int(Y + 52 * u)), (40, 36, 32), 4, cv2.LINE_AA)
    else:
        fr, glow = tower(t, 3 + 31 / 60, sky='dawn', lit=0.0); X = cx * W; r = np.random.default_rng(3); [tank(fr, X + d * u, gy + 40 * u, 1.5 * u, 1 if d < 0 else -1) for d in (-640, 610)]; [soldier(fr, X + d * u, gy + 14, .98 * u, (84, 96, 66), 1 if d < 0 else -1, False) for d in (-330, -270, -210, -150, 150, 210, 270, 330)]; q = min(1, max(0, (t - T_A) / 6)); stander(fr, X - 20 * u, gy + (150 * (1 - q)) * u, (1.95 - .75 * q) * u, (84, 96, 66), 1, (120, 116, 112), (60, 70, 50), cap=(70, 80, 56)); fr = (fr * .92).astype(np.uint8)
        sm = np.zeros((H // 4, W // 4), np.float32); [cv2.circle(sm, (int((X + (30 * i + 26 * math.sin(t * .3 + i)) * u) / 4), int((gy - (800 + 60 * i) * u) / 4)), int((50 + 22 * i) * u / 4), 1.0, -1) for i in range(8)]; sm = cv2.resize(cv2.GaussianBlur(sm, (0, 0), 14), (W, H))[..., None] * .5; fr = (fr * (1 - sm) + np.array([70, 62, 66], np.float32) * sm).astype(np.uint8)
    return _push(fin(fr, glow), push, .5)


# ================================================================== drawn scenes of episode 16: the train, the wagon, the padlocks, the shipyard, the pot of soup, the barrels, the handcar, the bomber, the petrol station
KH, WHB, BRASS, STEEL = (88, 100, 70), (226, 230, 234), (206, 164, 78), (150, 156, 164)
gyo = lambda h=.80, v=.64: int(H * (h if not V else v))


def _nightwood(day=False):
    im = grad(H, W, (8, 14, 30), (38, 54, 74)) if not day else grad(H, W, (96, 122, 142), (206, 196, 176)); r = np.random.default_rng(31); gy = gyo()
    if not day: [im.__setitem__((int(gy * .6 * r.random()), int(W * r.random())), int(60 + 130 * r.random())) for _ in range(220)]; cv2.circle(im, (int(W * (.67 if not V else .16)), int(H * (.17 if not V else .30))), 40, (226, 230, 222), -1, cv2.LINE_AA)
    a, b = ((22, 38, 44), (15, 28, 32)) if not day else ((92, 118, 104), (58, 84, 70)); _pines(im, r, gy - 40, 60, H * .30, a); _pines(im, r, gy - 14, 46, H * .36, b); cv2.rectangle(im, (0, gy - 18), (W, H), (17, 27, 26) if not day else (92, 108, 78), -1); return im


def rails(fr, y, day=False):
    c = (38, 44, 48) if not day else (96, 88, 80); cv2.rectangle(fr, (0, int(y)), (W, int(y) + 26), c, -1); [cv2.rectangle(fr, (x, int(y) + 6), (x + 34, int(y) + 20), mul(c, .6), -1) for x in range(-20, W, 74)]; cv2.line(fr, (0, int(y) + 3), (W, int(y) + 3), (120, 128, 136), 5)


def wagon(fr, glow, x, y, s, lamp=1.0, open_=0.0, day=False, lock=0.0):
    """a long green wagon, x = the middle, y = the rail; open_ = the sliding door"""
    c = mul(KH, .62 if not day else 1.0); [ci(fr, d, -24, 24, (20, 22, 24), x, y, s) for d in (-370, -310, 310, 370)]; [ci(fr, d, -24, 10, (90, 96, 102), x, y, s) for d in (-370, -310, 310, 370)]
    pg(fr, [(-450, -48), (450, -48), (450, -330), (-450, -330)], c, x, y, s); pg(fr, [(-462, -326), (462, -326), (440, -356), (-440, -356)], mul(c, .72), x, y, s); [li(fr, (-450 + 60 * k, -52), (-450 + 60 * k, -326), mul(c, .86), 4, x, y, s) for k in range(1, 15)]; pg(fr, [(-450, -48), (450, -48), (450, -64), (-450, -64)], mul(c, .6), x, y, s)
    warm = tuple(int(a * (.12 + .88 * lamp)) for a in (250, 190, 104)); pg(fr, [(-92, -64), (92, -64), (92, -312), (-92, -312)], warm if open_ > .02 else c, x, y, s)
    if open_ > .02:
        for q in range(2): pg(fr, [(-70 + 74 * q, -64), (-8 + 74 * q, -64), (-8 + 74 * q, -176), (-70 + 74 * q, -176)], tuple(int(v * (.25 + .75 * lamp)) for v in WHB), x, y, s)
        gx, gy_ = int(x), int(y - 180 * s); cv2.circle(glow, (gx, gy_), int(150 * s * open_), mul((96, 58, 22), lamp), -1)
    dx = -184 * open_; pg(fr, [(-94 + dx, -60), (94 + dx, -60), (94 + dx, -316), (-94 + dx, -316)], mul(c, 1.12), x, y, s); li(fr, (-94 + dx, -60), (94 + dx, -316), mul(c, .9), 6, x, y, s); li(fr, (-94 + dx, -316), (94 + dx, -60), mul(c, .9), 6, x, y, s)
    if lock > 0: ci(fr, 84, -186, 13, BRASS, x, y, s); ci(fr, 84, -204, 9, (190, 196, 204), x, y, s); cv2.circle(glow, (int(x + 84 * s), int(y - 190 * s)), int(60 * s * lock), (190, 150, 60), -1)


def icetruck(fr, glow, x, y, s, d=1, lamps=1.0, sign=False, back=0.0):
    c = (232, 234, 236); [ci(fr, q, -30, 32, (22, 24, 28), x, y, s, d) for q in (-150, 170)]; [ci(fr, q, -30, 14, (120, 126, 134), x, y, s, d) for q in (-150, 170)]
    pg(fr, [(-250, -44), (90, -44), (90, -280), (-250, -280)], c, x, y, s, d); pg(fr, [(98, -44), (246, -44), (246, -130), (204, -224), (98, -224)], mul(c, .92), x, y, s, d); pg(fr, [(128, -140), (226, -140), (196, -210), (128, -210)], (60, 84, 104), x, y, s, d); pg(fr, [(-250, -44), (246, -44), (246, -62), (-250, -62)], (70, 76, 84), x, y, s, d)
    if back > 0: pg(fr, [(-250, -62), (-250 - 70 * back, -84), (-250 - 70 * back, -262), (-250, -276)], mul(c, .8), x, y, s, d)
    if sign: pg(fr, [(-110, -84), (-138, -168), (-82, -168)], (226, 170, 96), x, y, s, d); ci(fr, -124, -184, 24, (244, 150, 176), x, y, s, d); ci(fr, -96, -184, 24, (250, 240, 214), x, y, s, d); ci(fr, -110, -212, 24, (170, 104, 74), x, y, s, d); pg(fr, [(-250, -76), (90, -76), (90, -92), (-250, -92)], (240, 130, 160), x, y, s, d) if False else li(fr, (-248, -260), (88, -260), (240, 130, 160), 14, x, y, s, d)
    if lamps > 0: cv2.circle(fr, (int(x + 242 * s * d), int(y - 84 * s)), int(9 * s) + 1, (255, 246, 214), -1, cv2.LINE_AA); cv2.circle(glow, (int(x + 262 * s * d), int(y - 80 * s)), int(80 * s), mul((210, 180, 120), lamps), -1)


def wbox(fr, x, y, s, k=1.0, a=1.0):
    """a white box, as big as a fridge"""
    c = mul(WHB, k); pg(fr, [(-58, 0), (58, 0), (58, -186), (-58, -186)], c, x, y, s); pg(fr, [(-58, 0), (58, 0), (58, -10), (-58, -10)], mul(c, .55), x, y, s); pg(fr, [(-58, -186), (58, -186), (66, -198), (-46, -198)], mul(c, .84), x, y, s); [li(fr, (-46, q), (46, q), mul(c, .78), 3, x, y, s) for q in (-60, -132)]; pg(fr, [(34, -80), (44, -80), (44, -112), (34, -112)], mul(c, .5), x, y, s); pg(fr, [(-40, -146), (-12, -146), (-26, -170)], (236, 176, 40), x, y, s)


def dog(fr, x, y, s, t, d=1):
    c = (142, 104, 70); w = 10 * math.sin(t * 9); [li(fr, (q, -34), (q, 0), mul(c, .8), 9, x, y, s, d) for q in (-34, -22, 24, 34)]; cv2.ellipse(fr, (int(x), int(y - 46 * s)), (int(48 * s), int(20 * s)), 0, 0, 360, c, -1, cv2.LINE_AA); li(fr, (-44, -52), (-70, -84 + w), c, 8, x, y, s, d); ci(fr, 54, -72, 20, c, x, y, s, d); pg(fr, [(58, -82), (92, -70), (90, -60), (58, -58)], mul(c, .92), x, y, s, d); pg(fr, [(40, -84), (52, -92), (46, -58), (36, -60)], mul(c, .6), x, y, s, d); ci(fr, 90, -67, 4, (20, 18, 18), x, y, s, d)


JAN = dict(col=(64, 98, 88), hair=(196, 160, 96)); KOS = dict(col=(104, 116, 82), hair=(84, 66, 50), legs=(74, 84, 58))


def handcar_(fr, x, y, s, ph, rider=True, d=1):
    k = math.sin(ph); [ci(fr, q, -20, 22, (30, 32, 36), x, y, s, d) for q in (-80, 80)]; [ci(fr, q, -20, 9, (130, 136, 142), x, y, s, d) for q in (-80, 80)]; pg(fr, [(-128, -38), (128, -38), (128, -54), (-128, -54)], (120, 84, 54), x, y, s, d); li(fr, (10, -54), (10, -150), (90, 96, 104), 12, x, y, s, d); a = 30 * k; li(fr, (-68, -150 + a), (88, -150 - a), (176, 60, 48), 11, x, y, s, d); li(fr, (-68, -164 + a), (-68, -136 + a), (190, 196, 202), 8, x, y, s, d)
    if rider: stander(fr, x - 128 * s * d, y - 54 * s, s * (1.02 + .02 * k), JAN['col'], d, JAN['hair'], arm=(60, -112 + a))


def trainsc(t, kind, T=0.0, push=0.0, **k_):
    """the train in the forest: cold / leave / arrive / truck / close"""
    day = kind == 'leave'; fr = art('nw' + str(day), lambda: _nightwood(day)).copy(); glow = np.zeros_like(fr); gy = gyo(); s = 1.22 if not V else (1.18 if kind != 'truck' else .98); X = W * (.56 if not V else (.52 if kind != 'truck' else .40)); rails(fr, gy, day)
    if kind == 'cold':
        wagon(fr, glow, X - 940 * s, gy, s, 0); wagon(fr, glow, X + 940 * s, gy, s, 0); wagon(fr, glow, X, gy, s, 1, 1); stander(fr, X + 8 * s, gy - 60 * s, .78 * s, JAN['col'], 1, JAN['hair'], arm=(62, -182 + 5 * math.sin(t * 2)))
        lx, ly = X + 8 * s + 62 * .78 * s, gy - 60 * s - 176 * .78 * s; cv2.circle(fr, (int(lx), int(ly)), 9, (255, 250, 226), -1, cv2.LINE_AA); cv2.circle(glow, (int(lx), int(ly)), 46, (120, 100, 60), -1)
    if kind == 'leave':
        for q in (-1, 0, 1): wagon(fr, glow, X + (q * 940 + 60) * s, gy, s, .10, 1.0, True)
        p = max(0, t - T)
        for i in range(17): xx = X + (430 - 95 * i - 62 * p) * s; b = 5 * abs(math.sin(t * 5 + i)); stander(fr, xx, gy + (100 + 13 * (i % 3)) * s - b, .84 * s, (112, 122, 88), -1, (74, 60, 48), (84, 94, 66), cap=(78, 88, 60) if i % 3 else None); pg(fr, [(4, -150), (52, -146), (52, -214), (4, -218)], (92, 80, 58), xx, gy + (100 + 13 * (i % 3)) * s - b, .84 * s)
    if kind == 'arrive':
        o_ = 0 if not V else 130; wagon(fr, glow, X + (200 + o_) * s, gy, s, 1, .85); wagon(fr, glow, X + (1140 + o_) * s, gy, s, 0); u = ease((t - T) / 4.0); handcar_(fr, -160 + (X - (330 - .85 * o_) * s + 160) * u, gy, s, (t - T) * 4.4 * (1 - .8 * u))
    if kind == 'truck':
        wagon(fr, glow, X + 480 * s, gy - 8, s, 1, 1); wagon(fr, glow, X - 460 * s, gy - 8, s, 0); y2 = gy + (120 if not V else 150) * s; icetruck(fr, glow, X - (330 if not V else 170) * s, y2, 1.02 * s, -1, 1, back=1.0); q = ease((t - T) / 4.5); bx = X + (460 - (320 if not V else 170) * q) * s
        for i, dx in enumerate((-116, 116)): stander(fr, bx + dx * s, y2 + 6, .90 * s, KOS['col'], 1 if dx < 0 else -1, (74, 60, 48), KOS['legs'], arm=(54, -110), cap=(78, 88, 60))
        wbox(fr, bx, y2 - 26 * s, .86 * s); [stander(fr, X + a * s, y2 + 34 * s, .98 * s, (30, 32, 40), d, (30, 28, 30), (22, 24, 30), arm=(66, -190) if j == 0 else None) for j, (a, d) in enumerate(((620, -1), (-10, 1), (-640 if not V else -430, 1), (330, -1)) if not V else ((590, -1), (60, 1), (-420, 1)))]
        px, py = X + (620 if not V else 590) * s - 78 * s, y2 - 158 * s; pg(fr, [(-26, 18), (26, 12), (22, -58), (-30, -50)], (240, 236, 222), px, py, s); [li(fr, (-20, -40 + 12 * z), (14, -43 + 12 * z), (90, 90, 96), 3, px, py, s) for z in range(3)]; li(fr, (-14, 4), (12, -2), (40, 70, 180), 4, px, py, s)
    if kind == 'close':
        c = ease((t - T) / 1.3); wagon(fr, glow, X - 940 * s, gy, s, 0); wagon(fr, glow, X + 940 * s, gy, s, 0); wagon(fr, glow, X, gy, s, 1, 1 - c, lock=fade_in(t, T + 1.9, .2) * max(.25, 1 - (t - T - 1.9) / 2)); hx = X + (150 - 30 * c) * s; stander(fr, hx + 60 * s, gy + 40 * s, .98 * s, JAN['col'], -1, JAN['hair'], arm=(70, -190)); stander(fr, X + 330 * s, gy + 44 * s, .98 * s, KOS['col'], -1, KOS['hair'], KOS['legs']); dog(fr, X + 440 * s, gy + 46 * s, 1.1 * s, t, -1)
    if kind == 'run':
        wagon(fr, glow, X + 330 * s, gy, s, 0, 0, lock=.3); stander(fr, X + 110 * s, gy + 44 * s, .98 * s, KOS['col'], -1, KOS['hair'], KOS['legs'], arm=(76, -226)); dog(fr, X + 230 * s, gy + 46 * s, 1.1 * s, t, -1); u = ease((t - T) / 4.0); handcar_(fr, X - (250 + 700 * u) * s, gy, s, (t - T) * 6, d=-1); fr, glow = beams(fr, glow, t, .8)
    return _push(fin(fr, glow, 9), push, .6)


def beams(fr, glow, t, k=1.0):
    """search lights from helicopters"""
    m = np.zeros((H // 4, W // 4), np.float32)
    for i in range(3):
        x = W * (.2 + .32 * i) + 90 * math.sin(t * .5 + i * 2); y = H * (.13 if not V else .28) + 16 * math.sin(t + i); gx = x + 420 * math.sin(t * .8 + 2.1 * i) * (1 if not V else .6); yb = H * (.92 if not V else .74); cv2.fillPoly(m, [(np.array([(x - 6, y), (x + 6, y), (gx + 120, yb), (gx - 120, yb)]) / 4).astype(np.int32)], .55); pg(fr, [(-56, -8), (30, -16), (52, 0), (30, 16), (-30, 14), (-110, -2), (-112, -12)], (58, 66, 78), x, y); w = 90 * abs(math.sin(t * 22 + i)); cv2.line(fr, (int(x - w), int(y - 24)), (int(x + w), int(y - 24)), (70, 76, 84), 3); cv2.circle(glow, (int(x), int(y + 16)), 22, (150, 160, 170), -1)
    m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 5), (W, H))[..., None] * k; return (fr.astype(np.float32) * (1 + .9 * m) + np.array([92, 102, 112], np.float32) * m).clip(0, 255).astype(np.uint8), glow


def _inwagon():
    im = grad(H, W, (74, 80, 62), (54, 58, 46)); [cv2.line(im, (x, 0), (x, H), (46, 50, 40), 5) for x in range(40, W, 120)]; fy = gyo(.71, .565); cv2.rectangle(im, (0, fy), (W, H), (46, 40, 36), -1); [cv2.line(im, (0, y), (W, y), (36, 32, 28), 4) for y in range(fy + 40, H, 60)]; cv2.rectangle(im, (0, fy - 12), (W, fy), (34, 36, 30), -1); return im


BOXES = lambda: [((W * (.335 + .073 * i) if not V else 262 + 146 * i), 0 if j == 0 else 1, i) for j in range(2) for i in range(6)]


def inwagon(t, marks, lamp2=0.0, push=0.0, list_=0.0, kos=0.0, jan=True):
    """marks = moments when the boxes are counted; one place on the floor is empty"""
    fr = art('inw', _inwagon).copy(); glow = np.zeros_like(fr); fy = gyo(.71, .565); s = 1.06 if not V else 1.08
    for n, (x, j, i) in enumerate(BOXES()):
        y = fy - 2 if j == 0 else fy + (150 if not V else 170); sz = s * (.86 if j == 0 else 1.0); on = n < len(marks) and t > marks[n]
        if n == 11:
            for z in range(4): p = [(-58, 0), (58, 0), (40, -44), (-40, -44)]; a, b = p[z], p[(z + 1) % 4]; li(fr, a, b, mul((235, 70, 56), .6 + .4 * math.sin(t * 5)), 6, x, y, sz)
            blit(fr, text_spr('?', 'osw', int(110 * sz), (235, 70, 56), 700), x, y - 110 * sz, .65 + .35 * math.sin(t * 5), 'cm'); continue
        wbox(fr, x, y, sz, 1.0 if on else .66)
        if on: k = max(0, 1 - (t - marks[n]) / .5); blit(fr, text_spr(str(n + 1), 'osw', int(74 * sz), (30, 90, 60), 700), x, y - (96 if j else 122) * sz, 1, 'cm'); k > 0 and cv2.circle(glow, (int(x), int(y - 96 * sz)), int(100 * sz), mul((120, 200, 140), k), -1)
    # the list on the wall
    lx, ly, ls = (W * .845, H * .195, .92) if not V else (W * .5, H * .262, 1.02); pg(fr, [(-112, 0), (112, 0), (112, 330), (-112, 330)], (236, 230, 212), lx, ly, ls); blit(fr, text_spr('СПИСОК · LIST', 'osw', 32, (40, 40, 46), 700), lx, ly + 12, 1, 'ct'); [(li(fr, (-92, 66 + 21 * q), (-60, 66 + 21 * q), (50, 80, 170), 5, lx, ly, ls), li(fr, (-48, 66 + 21 * q), (88 - 12 * (q % 3), 66 + 21 * q), (110, 110, 116), 5, lx, ly, ls)) for q in range(12)]
    if list_ > 0: cv2.ellipse(fr, (int(lx), int(ly + 298 * ls)), (int(126 * ls), int(20 * ls)), 0, 0, 360 * list_, (235, 64, 52), 6, cv2.LINE_AA)
    tx = W * (.075 if not V else -.5); pg(fr, [(-90, 0), (90, 0), (90, -10), (-90, -10)], (110, 78, 52), tx, fy + 40 - 110 * s, s); [li(fr, (q, 0), (q, 112), (90, 62, 42), 9, tx, fy + 40 - 110 * s, s) for q in (-76, 76)]; pg(fr, [(-20, -10), (16, -10), (20, -52), (-24, -52)], (196, 70, 56), tx, fy + 40 - 110 * s, s); [li(fr, (-6 + 12 * q, -62 - 10 * q), (-2 + 12 * q + 6 * math.sin(t * 2 + q), -96 - 10 * q), (150, 146, 138), 3, tx, fy + 40 - 110 * s, s) for q in range(2)]
    jy = fy + (190 if not V else 330)
    if jan: jx = W * (.215 if not V else .10); stander(fr, jx, jy, 1.45 * s if not V else 1.36 * s, JAN['col'], 1, JAN['hair'], arm=(78, -206 + 6 * math.sin(t * 1.7))); k = (1.45 if not V else 1.36) * s; hx, hy = jx + 80 * k, jy - 208 * k; cv2.circle(fr, (int(hx), int(hy)), 13, (255, 250, 226), -1, cv2.LINE_AA); cv2.circle(glow, (int(hx), int(hy)), 80, (120, 100, 60), -1)
    if kos > 0:
        kx = W * (.915 if not V else .92) + (1 - kos) * 260; k = (1.45 if not V else 1.36) * s; stander(fr, kx, jy, k, KOS['col'], -1, KOS['hair'], KOS['legs'], arm=(72, -214)); dog(fr, kx - 128 * k, jy + 8, 1.2 * s, t, -1); hx, hy = kx - 74 * k, jy - 218 * k; cv2.circle(fr, (int(hx), int(hy)), 14, (255, 226, 160), -1, cv2.LINE_AA); cv2.circle(glow, (int(hx), int(hy)), int(110 * lamp2) + 1, (120, 84, 40), -1)
    d = .86 + .30 * lamp2; m = art('inm', lambda: cv2.GaussianBlur(cv2.ellipse(np.zeros((H, W), np.float32), (int(W * (.52 if not V else .5)), int(fy - 20)), (int(W * (.42 if not V else .56)), int(H * (.46 if not V else .24))), 0, 0, 360, 1.0, -1), (0, 0), 90)[..., None]); fr = (fr.astype(np.float32) * (d * .45 + (.75 * d) * m) * np.array([1.05, 1.0, .90], np.float32)).clip(0, 255).astype(np.uint8); return _push(fin(fr, glow, 11), push, .55)


def padlock(t, kind, T=0.0, push=0.0):
    """close-up of a padlock: saw (1993), old (1994), new (2036)"""
    fr = art('pl' + kind, lambda: _lockbg(kind)).copy(); glow = np.zeros_like(fr); X, Y, s = W * .5, H * (.55 if not V else .52), 1.95 if not V else 1.6; k = t - T
    body, sh = dict(saw=((112, 104, 98), (134, 130, 126)), old=((104, 78, 54), (90, 84, 80)), new=(BRASS, (196, 202, 210)))[kind]; up = 0.0; cutx = None; sway = 0.0
    if kind == 'new': up = 46 * (1 - ease(k / .35)) if k < .5 else 0.0
    if kind == 'saw': cut = min(1, max(0, k / 2.6)); up = 60 * ease((k - 2.7) / .5); sway = 20 * ease((k - 2.7) / .8)
    y1 = -150 - up
    for d in (-1, 1): li(fr, (62 * d + sway, y1 + 10), (62 * d + sway, (-40 if d < 0 or kind != 'saw' or up == 0 else y1 + 60) - (up if d > 0 and kind == 'new' else 0)), sh, 27, X, Y, s)
    cv2.ellipse(fr, (int(X + sway * s), int(Y + (y1 + 12) * s)), (int(62 * s), int(66 * s)), 0, 180, 360, sh, int(27 * s), cv2.LINE_AA)
    pg(fr, [(-112, -46), (112, -46), (120, 30), (104, 122), (-104, 122), (-120, 30)] if kind != 'old' else [(-100, -46), (100, -46), (118, 40), (0, 150), (-118, 40)], body, X, Y, s); pg(fr, [(-112, -46), (112, -46), (110, -30), (-110, -30)], mul(body, 1.18), X, Y, s); ci(fr, 0, 24, 21, (24, 22, 22), X, Y, s); pg(fr, [(-8, 26), (8, 26), (14, 74), (-14, 74)], (24, 22, 22), X, Y, s)
    if kind == 'old': [ci(fr, a, b, 8, mul(body, 1.5), X, Y, s) for a, b in ((-84, -24), (84, -24), (-94, 36), (94, 36), (0, 126))]; r = np.random.default_rng(3); [ci(fr, -80 + 160 * r.random(), -30 + 90 * r.random(), 3 + 7 * r.random(), (134, 82, 48), X, Y, s) for _ in range(40)]
    if kind == 'saw' and k < 2.7:
        q = 46 * math.sin(t * 13) if k > 0 else 0; yy = -104 + 13 * cut; li(fr, (-30 + q, yy), (330 + q, yy - 34), (196, 202, 208), 8, X, Y, s); li(fr, (-30 + q, yy - 2), (-26 + q, yy - 78), (60, 90, 150), 11, X, Y, s); li(fr, (-26 + q, yy - 78), (330 + q, yy - 112), (60, 90, 150), 13, X, Y, s); li(fr, (330 + q, yy - 112), (350 + q, yy - 10), (120, 60, 44), 26, X, Y, s); ci(fr, 346 + q, yy - 50, 34, (40, 44, 56), X, Y, s); r = np.random.default_rng(int(t * 18))
        if k > 0: [cv2.circle(fr, (int(X + (62 + 40 * r.random()) * s), int(Y + (yy + 120 * r.random() ** 2) * s)), 3, (255, 210, 120), -1, cv2.LINE_AA) for _ in range(12)]; cv2.circle(glow, (int(X + 62 * s), int(Y + yy * s)), 50, (150, 100, 40), -1)
    if kind == 'new':
        f = max(0, 1 - abs(k - .4) / .5); cv2.circle(glow, (int(X), int(Y - 40 * s)), int(150 * f) + 1, mul((130, 104, 50), f), -1); a = fade_in(t, T - 9, .1); tx, ty = X + 176 * s, Y + 70 * s; li(fr, (92 , 60), (150, 74), (220, 214, 200), 4, X, Y, s); pg(fr, [(-40, 0), (0, -44), (118, -44), (118, 44), (0, 44)], (244, 240, 226), tx, ty, s); blit(fr, text_spr('€11', 'osw', int(62 * s), (190, 40, 36), 700), tx + 60 * s, ty, 1, 'cm')
    return _push(fin(fr, glow, 9), push, .5, .08)


def _lockbg(kind):
    c = dict(saw=(84, 104, 118), old=(120, 92, 66), new=mul(KH, .8))[kind]; im = np.zeros((H, W, 3), np.uint8); im[:] = c; r = np.random.default_rng(12); n = 230
    for x in range(0, W + n, n): cv2.rectangle(im, (x, 0), (x + n - 8, H), mul(c, .82 + .3 * r.random()), -1); [cv2.line(im, (int(x + n * r.random()), int(H * r.random())), (int(x + n * r.random()), int(H * r.random())), mul(c, .9), 2) for _ in range(4)] if kind != 'new' else None
    Y = int(H * (.55 if not V else .52)); cv2.rectangle(im, (0, Y - 136), (W, Y - 46), mul((90, 94, 100), 1), -1); cv2.rectangle(im, (0, Y - 52), (W, Y - 46), (50, 52, 56), -1); [cv2.circle(im, (x, Y - 92), 15, (128, 134, 142), -1, cv2.LINE_AA) for x in range(80, W, 260)]; v = cv2.GaussianBlur(cv2.ellipse(np.zeros((H, W), np.float32), (W // 2, Y), (int(W * .42), int(H * .42)), 0, 0, 360, 1.0, -1), (0, 0), 130)[..., None]; return (im * (.30 + .70 * v)).astype(np.uint8)


def _yard():
    im = grad(H, W, (14, 22, 42), (46, 62, 88)); gy = gyo(.80, .62); r = np.random.default_rng(17); x0 = W * (.60 if not V else .50)
    for q in range(5): x = W * (.06 + .2 * q); cv2.line(im, (int(x), gy), (int(x), int(gy - H * .34)), (30, 40, 54), 14); cv2.line(im, (int(x), int(gy - H * .34)), (int(x + 190), int(gy - H * .30)), (30, 40, 54), 10)          # cranes
    cv2.rectangle(im, (0, gy - 10), (W, H), (150, 164, 184), -1); s = 1.15 if not V else 1.0; pg(im, [(-60, 0), (640, 0), (640, -340), (-60, -340)], (82, 78, 84), x0, gy, s); pg(im, [(-90, -334), (670, -334), (640, -372), (-60, -372)], (190, 202, 216), x0, gy, s); [li(im, (-60, -40 * q), (640, -40 * q), (70, 66, 72), 3, x0, gy, s) for q in range(1, 9)]; return im


def yard(t, T_IN, T_DOOR, push=0.0):
    """Murmansk 1993: a hole in the fence, a man, a back door that stays open"""
    fr = art('yard', _yard).copy(); glow = np.zeros_like(fr); gy = gyo(.80, .62); s = 1.15 if not V else 1.0; x0 = W * (.60 if not V else .50); out = t > T_DOOR; dx = x0 + 150 * s; pg(fr, [(-70, 0), (70, 0), (70, -250), (-70, -250)], (22, 20, 24) if out else (104, 72, 54), dx, gy, s)
    if out: pg(fr, [(-70, 0), (-150, 24), (-150, -262), (-70, -250)], (104, 72, 54), dx, gy, s)
    lx, ly = dx, gy - 292 * s; cv2.circle(fr, (int(lx), int(ly)), 10, (255, 226, 160), -1, cv2.LINE_AA); cv2.circle(glow, (int(lx), int(ly + 40)), 110, (74, 56, 28), -1)
    fx = W * (.27 if not V else .20); fy = gy + 60 * s; u = ease((t - T_IN) / 3.2)
    if not out: px = fx - 190 * s + (dx - 120 * s - fx + 190 * s) * u; duck = math.exp(-((px - fx) / (70 * s)) ** 2); stander(fr, px, fy - 6 + 4 * math.sin(t * 8) * (u < .98), (1.05 - .28 * duck) * s, (34, 40, 58), 1, (40, 34, 34), (24, 28, 40), cap=(22, 26, 40))
    else: q = ease((t - T_DOOR) / 4.0); px = dx - 200 * s - (dx - 200 * s + 200) * q; stander(fr, px, fy - 6 + 4 * math.sin(t * 8), 1.05 * s, (34, 40, 58), -1, (40, 34, 34), (24, 28, 40), cap=(22, 26, 40)); pg(fr, [(-34, 0), (34, 0), (30, -52), (-30, -52)], (120, 104, 72), px - 6, fy - 70 * s, s)
    for x in np.arange(-40, W + 60, 92 * s):                                    # the fence, with a hole
        cv2.line(fr, (int(x), int(fy + 6)), (int(x), int(fy - 210 * s)), (92, 104, 122), 8)
    for q in range(9):
        y = fy - (12 + 24 * q) * s; hole = 88 * s * math.sqrt(max(0, 1 - ((q - 3.2) / 3.6) ** 2)); cv2.line(fr, (0, int(y)), (int(fx - hole), int(y)), (112, 126, 144), 2, cv2.LINE_AA); cv2.line(fr, (int(fx + hole), int(y)), (W, int(y)), (112, 126, 144), 2, cv2.LINE_AA)
    r = np.random.default_rng(2)
    for i in range(170): x = (W * r.random() + 50 * t * (.4 + r.random())) % W; y = (H * r.random() + 90 * t * (.5 + r.random())) % H; cv2.circle(fr, (int(x), int(y)), 2 + i % 3, (206, 216, 230), -1, cv2.LINE_AA)
    return _push(fin(fr, glow, 9), push, .6)


def garage(t, T_P, push=0.0):
    """a sack of potatoes behind a chain, and a small box that nobody guards"""
    fr = art('gar', lambda: _lockbg('saw')).copy(); fr = (fr * .55).astype(np.uint8); glow = np.zeros_like(fr); fy = gyo(.80, .62); cv2.rectangle(fr, (0, fy), (W, H), (52, 46, 44), -1); s = 1.35 if not V else 1.05; xl, xr = W * (.36 if not V else .27), W * (.70 if not V else .75); a = fade_in(t, T_P, .5)
    fr = light(fr, xl, fy - 140, 330 * s, 260 * s, (120, 90, 50), .5 + .5 * a); fr = light(fr, xr, fy - 60, 200 * s, 130 * s, (60, 110, 80), .8)
    pg(fr, [(-120, 0), (120, 0), (136, -110), (96, -230), (-96, -230), (-136, -110)], (150, 118, 78), xl, fy + 40, s); r = np.random.default_rng(6); [ci(fr, -80 + 160 * (i % 6) / 5, -232 - 26 * (i % 3) - 10 * r.random(), 34, mul((186, 146, 92), .8 + .3 * r.random()), xl, fy + 40, s) for i in range(12)]; blit(fr, text_spr('POTATOES', 'osw', int(44 * s), (70, 50, 34), 700), xl, fy + 40 - 42 * s, 1, 'cm')
    if a > 0: [ci(fr, -140 + 280 * k * (1), -150 + 20 * math.sin(k * 3.14), 11, (190, 196, 204), xl, fy + 40, s) for k in np.linspace(0, a, 18)]; pg(fr, [(-30, -132), (30, -132), (30, -80), (-30, -80)], BRASS, xl, fy + 24, s); cv2.ellipse(fr, (int(xl), int(fy + 24 - 132 * s)), (int(20 * s), int(24 * s)), 0, 180, 360, (200, 206, 212), int(8 * s), cv2.LINE_AA)
    pg(fr, [(-74, 0), (74, 0), (74, -84), (-74, -84)], (118, 126, 116), xr, fy + 40, s); pg(fr, [(-80, -84), (80, -84), (74, -100), (-74, -100)], (140, 148, 138), xr, fy + 40, s); blit(fr, text_spr('URANIUM', 'osw', int(32 * s), (236, 200, 60), 700), xr, fy + 40 - 42 * s, 1, 'cm'); [li(fr, (-140 + 60 * k, -230), (-150 + 60 * k + 26, -190), (84, 88, 92), 2, xr, fy + 40, s) for k in range(5)]; cv2.circle(glow, (int(xr), int(fy)), int(90 * s), (24, 80, 40), -1); return _push(fin(fr, glow, 9), push, .55)


def gate(t, T, push=0.0):
    """Sonya with a pot of soup, two guards at a gate"""
    fr = art('dacha', _dacha).copy(); gy = gyo(.80, .665); s = 1.18 if not V else .96; gx = W * (.60 if not V else .60); u = ease((t - T) / 3.4)
    for d in (-1, 1): pg(fr, [(d * 118, 20), (d * 158, 20), (d * 158, -330), (d * 118, -330)], (126, 92, 66), gx, gy, s); [li(fr, (d * q, 14), (d * q, -290), (64, 70, 78), 9, gx, gy, s) for q in range(12, 118, 26)]
    li(fr, (-118, -300), (118, -300), (64, 70, 78), 12, gx, gy, s)
    for d in (-1, 1): stander(fr, gx + d * 230 * s, gy + 46 * s, 1.08 * s, (62, 74, 58), -1, (50, 42, 38), (46, 54, 44), cap=(48, 58, 46)); li(fr, (-30, -210), (34, -120), (24, 24, 26), 9, gx + d * 230 * s, gy + 46 * s, 1.08 * s)
    x = -120 + ((gx - (500 if not V else 420) * s) + 120) * u; y = gy + 60 * s - 5 * abs(math.sin(t * 6)) * (u < .98); stander(fr, x, y, 1.04 * s, (206, 98, 66), 1, (104, 58, 40), (52, 60, 84), arm=(66, -150), bun=True); pot(fr, x + 88 * s, y - 128 * s, .52 * s, t); return _push(fr, push, .6)


def pot(fr, x, y, s, t, cut=0.0):
    """a pot; cut = we look through the side"""
    c = (190, 56, 46); pg(fr, [(-120, -110), (120, -110), (112, 60), (-112, 60)], c, x, y, s); [li(fr, (d * 120, -70), (d * 156, -70), (60, 60, 64), 16, x, y, s) for d in (-1, 1)]
    if cut > 0:
        k = cut; pg(fr, [(-104, -100), (104, -100), (100, 48), (-100, 48)], tuple(int(a * (1 - k) + b * k) for a, b in zip(c, (30, 26, 28))), x, y, s); pg(fr, [(-102, -78), (102, -78), (101, -26), (-101, -26)], (214, 104, 48), x, y, s); [ci(fr, q, -70 + 6 * math.sin(t * 2 + q), 11, (240, 196, 90) if q % 40 else (90, 150, 70), x, y, s) for q in (-80, -50, -10, 30, 70)]; pg(fr, [(-102, -26), (102, -26), (102, -16), (-102, -16)], (150, 156, 164), x, y, s); pg(fr, [(-40, 34), (48, 34), (48, -4), (-40, -4)], (20, 22, 28), x, y, s); pg(fr, [(-34, 29), (42, 29), (42, 1), (-34, 1)], (130, 190, 250), x, y, s)
    for q in range(3): pts = [(x + (-50 + 50 * q + 12 * math.sin(t * 1.6 + q + j * .7)) * s, y - (122 + 22 * j) * s) for j in range(6)]; cv2.polylines(fr, [np.array(pts).astype(np.int32)], False, (206, 208, 206), max(1, int(5 * s)), cv2.LINE_AA)


def soup(t, T_CUT, push=0.0):
    fr = grad(H, W, (86, 108, 96), (54, 70, 62)); r = np.random.default_rng(4); [cv2.circle(fr, (int(W * r.random()), int(H * r.random())), int(40 + 90 * r.random()), mul((104, 132, 104), .7 + .4 * r.random()), -1) for _ in range(50)]; fr = cv2.resize(cv2.GaussianBlur(cv2.resize(fr, (W // 8, H // 8)), (0, 0), 7), (W, H)); y, s = H * (.55 if not V else .56), 2.7 if not V else 2.3; k = ease((t - T_CUT) / .7)
    for d in (-1, 1): X = W / 2 + d * W * (.40 if not V else .52); pg(fr, [(-90, 420), (90, 420), (100, -190), (54, -250), (-54, -250), (-100, -190)], (62, 74, 58), X, y, 1.25); ci(fr, 0, -310, 66, SKIN, X, y, 1.25); pg(fr, [(-76, -320), (-60, -396), (60, -396), (76, -320), (d * -112, -306)], (48, 58, 46), X, y, 1.25)
    glow = np.zeros_like(fr); pot(fr, W / 2, y, s, t, k); k > 0 and cv2.circle(glow, (int(W / 2), int(y + 14 * s)), int(66 * s * .7), mul((34, 54, 84), k), -1); return _push(fin(fr, glow, 9), push, .55, .07)


def pmroom(t, T, push=0.0):
    """the prime minister at a kitchen table, with the phone from the pot"""
    fr = grad(H, W, (120, 92, 66), (84, 62, 46)); [cv2.line(fr, (0, y), (W, y), (92, 68, 48), 4) for y in range(60, H, 84)]; ty = int(H * (.80 if not V else .66)); glow = np.zeros_like(fr); wx = int(W * (.70 if not V else .70)); wy = int(H * (.16 if not V else .29)); cv2.rectangle(fr, (wx - 170, wy), (wx + 170, wy + 340), (222, 214, 196), -1); cv2.rectangle(fr, (wx - 152, wy + 18), (wx + 152, wy + 322), (150, 182, 196), -1); r = np.random.default_rng(1); [cv2.line(fr, (wx - 130 + 52 * q, wy + 18), (wx - 130 + 52 * q, wy + 322), (232, 232, 226), 11) for q in range(6)]; cv2.line(fr, (wx, wy + 18), (wx, wy + 322), (222, 214, 196), 13); gx = wx + 90 * math.sin(t * .35); ci(fr, gx, wy + 262, 25, (52, 58, 60)); cv2.rectangle(fr, (int(gx - 40), wy + 284), (int(gx + 40), wy + 322), (30, 33, 42), -1)
    h = 760 if not V else 620; X = W * (.36 if not V else .36); bust(fr, 'man', X, ty + 10, h, 1); cv2.rectangle(fr, (0, ty), (W, H), (132, 92, 58), -1); cv2.rectangle(fr, (0, ty), (W, ty + 14), (166, 120, 80), -1); k = h / 1120 * 2; hx, hy = X + (396 - 200) * k, ty + 10 - (560 - 446) * k; pg(fr, [(-20, 34), (20, 30), (20, -46), (-20, -42)], (18, 20, 26), hx, hy, 1.3); pg(fr, [(-16, 26), (16, 23), (16, -38), (-16, -35)], (150, 200, 250), hx, hy, 1.3); cv2.circle(glow, (int(hx), int(hy)), 110, (40, 70, 110), -1); pot(fr, W * (.72 if not V else .76), ty - 58 * .95, .95 if not V else .84, t)
    q = min(1, max(0, (t - T) / 60)); return _push(fin(fr, glow, 9), push, .55)


def barrels(t, u, push=0.0):
    """1994: white barrels, a team in blue, one after the other"""
    fr = art('bar', lambda: (_lockbg('old') * .72).astype(np.uint8)).copy(); fy = gyo(.80, .625); cv2.rectangle(fr, (0, fy - 210), (W, fy), mul((120, 92, 66), .42), -1); cv2.rectangle(fr, (0, fy), (W, H), (70, 62, 56), -1); glow = np.zeros_like(fr); s = 1.1 if not V else .95; n = 14 if not V else 8
    for x in (W * .2, W * .5, W * .8): cv2.line(fr, (int(x), 0), (int(x), int(H * (.16 if not V else .27))), (30, 28, 28), 5); cv2.circle(fr, (int(x), int(H * (.17 if not V else .28))), 18, (255, 236, 190), -1, cv2.LINE_AA); cv2.circle(glow, (int(x), int(H * (.19 if not V else .30))), 90, (70, 54, 28), -1)
    for i in range(n * 2):
        j, q = divmod(i, n); x = W * (q + .5) / n; y = fy - 6 + 86 * j * s; k = fade_in(u * n * 2, i, .8)
        if k > 0: y -= 60 * (1 - k); pg(fr, [(-46, 0), (46, 0), (46, -118), (-46, -118)], (190, 196, 200), x, y, s); cv2.ellipse(fr, (int(x), int(y - 118 * s)), (int(46 * s), int(11 * s)), 0, 0, 360, (216, 220, 224), -1, cv2.LINE_AA); [li(fr, (-46, z), (46, z), (150, 156, 162), 4, x, y, s) for z in (-40, -80)]
    for i in range(4 if not V else 3): x = W * (.14 + .25 * i if not V else .2 + .3 * i) + 40 * math.sin(t * .7 + i * 2); stander(fr, x, fy + (180 if not V else 210) * s, 1.12 * s, (52, 86, 140), 1 if math.cos(t * .7 + i * 2) > 0 else -1, ((60, 44, 38), (150, 110, 60), (40, 34, 34), (90, 60, 44))[i], (44, 72, 118), arm=(60, -130))
    return _push(fin(fr, glow, 9), push, .55)


def bigplane(fr, x, y, s, d=1, c=(120, 130, 142)):
    """a giant transport plane in the air, seen from the side"""
    pg(fr, [(-330, -20), (-300, -52), (250, -60), (330, -30), (352, 0), (320, 22), (180, 34), (-180, 30)], c, x, y, s, d); pg(fr, [(-330, -20), (-372, -190), (-300, -190), (-226, -52)], mul(c, .9), x, y, s, d); pg(fr, [(-400, -186), (-268, -186), (-290, -204), (-390, -204)], mul(c, 1.1), x, y, s, d); pg(fr, [(90, -44), (-30, -44), (-150, 62), (-96, 62)], mul(c, .74), x, y, s, d); [pg(fr, [(a, b), (a + 74, b), (a + 74, b + 30), (a, b + 30)], mul(c, .6), x, y, s, d) for a, b in ((-30, 0), (-92, 40))]; pg(fr, [(286, -44), (322, -28), (300, -24), (278, -30)], (30, 40, 54), x, y, s, d)


def planes3(t, T, push=0.0):
    fr = grad(H, W, (28, 40, 74), (206, 150, 110)); r = np.random.default_rng(8); gy = gyo(.86, .70)
    for q in range(10): pg(fr, [(-W * .16, 0), (W * .16, 0), (0, -H * (.10 + .12 * r.random()))], (82, 84, 110), W * q / 9, gy)
    cv2.rectangle(fr, (0, gy), (W, H), (196, 200, 212), -1); k = t - T
    for i in range(3): u = k * .055 + .30 - .27 * i if not V else k * .075 + .42 - .42 * i; s = (.86 - .12 * i) * (1.0 if not V else .80); x = W * (u + .10); y = H * ((.42 if not V else .44) - .16 * (u) + .035 * i); bigplane(fr, x, y, s)
    return _push(fr, push, .5)


def bordercar(t, T_G, push=0.0):
    """the border at night: Lena, Jānis, a car and a handcar"""
    fr = art('nwFalse', lambda: _nightwood(False)).copy(); glow = np.zeros_like(fr); gy = gyo(); s = 1.22 if not V else 1.0; X = W * (.56 if not V else .54); rails(fr, gy); handcar_(fr, X + 330 * s, gy, s, 0, False)
    pg(fr, [(-210, 0), (150, 0), (160, -60), (90, -74), (40, -134), (-110, -134), (-160, -76), (-214, -64)], (74, 88, 116), X - 420 * s, gy + 70 * s, s); pg(fr, [(-96, -78), (62, -78), (30, -122), (-92, -122)], (30, 40, 56), X - 420 * s, gy + 70 * s, s); [ci(fr, q, 0, 31, (18, 20, 24), X - 420 * s, gy + 70 * s, s) for q in (-130, 86)]; cv2.circle(glow, (int(X - 262 * s), int(gy + 26 * s)), int(66 * s), (130, 116, 80), -1); cv2.circle(fr, (int(X - 262 * s), int(gy + 26 * s)), 11, (255, 250, 226), -1, cv2.LINE_AA)
    for q in range(5): pg(fr, [(0, -44 * q), (22, -44 * q), (22, -44 * q - 44), (0, -44 * q - 44)], (222, 60, 54) if q % 2 else (232, 234, 236), X + 170 * s, gy + 30, s)
    k = ease((t - T_G) / 1.0); stander(fr, X - 130 * s, gy + 84 * s, 1.1 * s, (58, 74, 104), 1, (180, 146, 92), (44, 54, 78), arm=(66, -178), bun=True); stander(fr, X + 74 * s, gy + 84 * s, 1.1 * s, JAN['col'], -1, JAN['hair'], arm=(66, -178) if k > .3 else None)
    x, y = X + (-52 + 50 * k) * s, gy - 108 * s; pg(fr, [(-20, 0), (20, 0), (20, 30), (-20, 30)], BRASS, x, y, 1.3 * s); cv2.ellipse(fr, (int(x), int(y)), (int(17 * s), int(24 * s)), 0, 180, 360, (206, 212, 218), int(7 * s), cv2.LINE_AA); cv2.circle(glow, (int(x), int(y + 14)), int(60 * s), (130, 100, 40), -1); return _push(fin(fr, glow, 10), push, .6)


def handcar(t, chase=False, push=0.0, morning=0.0):
    """thirty kilometres through the forest; chase = search lights"""
    d = -1 if chase else 1; sp = 330 if not chase else 520; bg = art('hbg', _hbg); fr = grad(H, W, (8, 14, 30), (38, 54, 74)) if morning <= 0 else grad(H, W, tuple(int(8 + 80 * morning) for _ in 'abc'), (int(38 + 170 * morning), int(54 + 90 * morning), int(74 + 50 * morning))); glow = np.zeros_like(fr); gy = gyo(); cv2.circle(fr, (int(W * .78), int(H * (.18 if not V else .30))), 52, (228, 232, 224), -1, cv2.LINE_AA)
    for i, (im, k) in enumerate(bg): im = im[-min(im.shape[0], gy + 6):]; o = int(t * sp * k * d) % im.shape[1]; w = np.take(im, (np.arange(W) + o) % im.shape[1], axis=1); y0 = gy - im.shape[0] + 10; a = w[..., 3:4].astype(np.float32) / 255; fr[y0:y0 + im.shape[0]] = (fr[y0:y0 + im.shape[0]] * (1 - a) + w[..., :3] * (1 + .9 * morning) * a).clip(0, 255).astype(np.uint8)
    cv2.rectangle(fr, (0, gy - 4), (W, H), (17, 27, 26), -1); cv2.rectangle(fr, (0, gy), (W, gy + 26), (38, 44, 48), -1); [cv2.rectangle(fr, (int(x), gy + 6), (int(x) + 34, gy + 20), (22, 26, 28), -1) for x in np.arange(-80 - (t * sp * d) % 74, W + 40, 74)]; cv2.line(fr, (0, gy + 3), (W, gy + 3), (120, 128, 136), 5); s = 1.5 if not V else 1.35; x = W * (.52 if not V else .54); handcar_(fr, x, gy, s, t * (4.6 if not chase else 7.4), d=d)
    lx, ly = x + 126 * s * d, gy - 66 * s; cv2.circle(fr, (int(lx), int(ly)), 11, (255, 250, 220), -1, cv2.LINE_AA); m = np.zeros((H // 8, W // 8), np.float32); cv2.fillPoly(m, [(np.array([(lx, ly - 6), (lx, ly + 6), (lx + 900 * d, ly + 170), (lx + 900 * d, ly - 170)]) / 8).astype(np.int32)], 1.0); m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 4), (W, H))[..., None] * .5; fr = (fr.astype(np.float32) * (1 + .8 * m) + np.array([60, 54, 34], np.float32) * m).clip(0, 255).astype(np.uint8); cv2.circle(glow, (int(lx), int(ly)), 70, (190, 160, 100), -1)
    if chase and morning <= .4: fr, glow = beams(fr, glow, t, 1.0)
    for i in range(7): x = (W + 300) * ((i * .37 - t * sp * 1.9 * d / W) % 1.0) - 150; cv2.rectangle(fr, (int(x), gy + 60), (int(x) + 26, H), (8, 13, 14), -1) if not V else None
    return _push(fin(fr, glow, 9), push, .6)


def _hbg():
    o = []
    for k, (hh, n, c) in ((.16, (.34, 46, (22, 38, 44))), (.42, (.44, 30, (15, 28, 32))), (.8, (.58, 11, (9, 18, 21)))):
        h, w = int(H * hh * 1.25), 2400; im = np.zeros((h, w, 3), np.uint8); m = np.zeros((h, w), np.uint8); r = np.random.default_rng(int(n * 7))
        for _ in range(n):
            x = r.random() * w; z = H * hh * (.75 + .4 * r.random()) * (.8 if V else 1); wd = z * .19
            for q in range(5):
                a, b = h - z * (.08 + .17 * q), h - z * (.08 + .17 * q) - z * .32
                for sh in (-w, 0, w): T_ = np.array([(x + sh - wd * (1 - .17 * q), a), (x + sh + wd * (1 - .17 * q), a), (x + sh, b)]).astype(np.int32); cv2.fillPoly(im, [T_], mul(c, .9 + .05 * q), cv2.LINE_AA); cv2.fillPoly(m, [T_], 255, cv2.LINE_AA)
            for sh in (-w, 0, w): cv2.rectangle(im, (int(x + sh - 5), int(h - z * .1)), (int(x + sh + 5), h), mul(c, .7), -1); cv2.rectangle(m, (int(x + sh - 5), int(h - z * .1)), (int(x + sh + 5), h), 255, -1)
        o.append((np.dstack([im, m]), k))
    return o


def bomber(t, kind, T=0.0, push=0.0):
    """night: a bomber with missiles under the wing; look = one man with a flashlight"""
    fr = grad(H, W, (10, 16, 34), (42, 54, 78)); r = np.random.default_rng(9); [fr.__setitem__((int(H * .5 * r.random()), int(W * r.random())), int(80 + 120 * r.random())) for _ in range(160)]; gy = gyo(.82, .64); cv2.rectangle(fr, (0, gy), (W, H), (44, 48, 56), -1); [cv2.line(fr, (int(x), gy + 60), (int(x + 120), gy + 60), (150, 146, 110), 7) for x in range(0, W, 240)]; glow = np.zeros_like(fr); s = 1.32 if not V else .82; X = W * (.50 if not V else .52); c = (84, 94, 108); y = gy - 210 * s
    pg(fr, [(-700, -40), (-640, -74), (560, -84), (650, -50), (690, 0), (640, 34), (400, 48), (-420, 40)], c, X, y, s); pg(fr, [(-700, -40), (-740, -270), (-660, -270), (-500, -72)], mul(c, .9), X, y, s); pg(fr, [(590, -62), (640, -44), (612, -36), (574, -48)], (24, 32, 44), X, y, s); [(li(fr, (q, 40), (q, 170), (60, 66, 74), 12, X, y, s), ci(fr, q - 18, 186, 24, (18, 20, 24), X, y, s), ci(fr, q + 24, 186, 24, (18, 20, 24), X, y, s)) for q in (-330, 330)]
    pg(fr, [(-250, -20), (300, -28), (260, 22), (-300, 34)], mul(c, .72), X, y, s); u = t - T
    for i in range(6):
        a, b = -214 + 160 * (i % 3), 62 + 44 * (i // 3); on = u > .22 * i if kind == 'night' else u > 0; cc = (236, 236, 238) if not on else (240, 110, 80); pg(fr, [(0, 0), (126, 0), (150, 9), (126, 18), (0, 18)], cc, X + a * s, y + b * s, s); pg(fr, [(0, 0), (-16, -14), (12, 0)], mul(cc, .8), X + a * s, y + b * s, s); on and cv2.circle(glow, (int(X + (a + 130) * s), int(y + (b + 9) * s)), int(34 * s), (190, 50, 26), -1); li(fr, (a + 60, 24), (a + 60, b), (60, 66, 74), 6, X, y, s)
    if kind == 'look':
        q = ease(u / 1.6 + 1); fx = X + (-430 if not V else -470) * s; stander(fr, fx, gy + 40, 1.0 if not V else .95, (84, 96, 70), 1, (60, 44, 38), (70, 82, 58), arm=(70, -214), cap=(64, 76, 54)); hs = 1.0 if not V else .95; hx, hy = fx + 74 * hs, gy + 40 - 216 * hs; m = np.zeros((H // 4, W // 4), np.float32); ex, ey = X + 30 * s, y + 84 * s; w = 100 * s; cv2.fillPoly(m, [(np.array([(hx, hy - 6), (hx, hy + 6), (ex, ey + w), (ex, ey - w)]) / 4).astype(np.int32)], 1.0); m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 5), (W, H))[..., None] * .8; fr = (fr.astype(np.float32) * (.62 + .9 * m) + np.array([70, 66, 48], np.float32) * m).clip(0, 255).astype(np.uint8); cv2.circle(fr, (int(hx), int(hy)), 9, (255, 250, 226), -1, cv2.LINE_AA)
    return _push(fin(fr, glow, 9), push, .55)


def petrol(t, T, push=0.0):
    """one camera, one petrol station: a truck with an ice cream, and a boy who waves"""
    fr = grad(H, W, (120, 158, 184), (222, 206, 180)); r = np.random.default_rng(14); gy = gyo(.80, .635); _pines(fr, r, gy - 6, 30, H * .20, (84, 116, 98)); cv2.rectangle(fr, (0, gy - 10), (W, H), (104, 106, 112), -1); s = 1.2 if not V else .94; X = W * .52
    pg(fr, [(-560, -430), (330, -430), (330, -372), (-560, -372)], (220, 224, 228), X, gy, s); pg(fr, [(-560, -390), (330, -390), (330, -372), (-560, -372)], (60, 130, 190), X, gy, s); [li(fr, (q, 0), (q, -380), (176, 182, 188), 20, X, gy, s) for q in (-440, 220)]; [(pg(fr, [(q - 34, 0), (q + 34, 0), (q + 34, -170), (q - 34, -170)], (206, 210, 214), X, gy, s), pg(fr, [(q - 24, -100), (q + 24, -100), (q + 24, -150), (q - 24, -150)], (40, 56, 70), X, gy, s)) for q in (-440, 220)]
    u = ease((t - T) / 2.6); glow = np.zeros_like(fr); v = max(0, t - T - 6.5) if False else 0; icetruck(fr, glow, X + (-1250 + 1180 * u) * s if not V else X + (-900 + 830 * u) * s, gy + 80 * s, 1.18 * s, 1, 0, sign=True)
    bx = X + (410 if not V else 430) * s; stander(fr, bx, gy + 110 * s, .66 * s, (224, 186, 60), -1, (120, 80, 46), (60, 90, 150), arm=(48 + 14 * math.sin(t * 8), -300)); g = fr.mean(2, keepdims=True); fr = (fr * .62 + g * np.array([.80, 1.0, .92], np.float32) * .32).clip(0, 255).astype(np.uint8); fr[::4] = (fr[::4] * .86).astype(np.uint8)
    x, y = (60, 210) if not V else (60, 560); blit(fr, text_spr('CAM 07 · 22 JUN 2036 · 06:42', 'mono', 30 if not V else 32, (240, 250, 244), 500, stroke=2), x, y, 1); (int(t * 1.6) % 2) and cv2.circle(fr, (int(x + (560 if not V else 610)), y + 18), 11, (235, 50, 40), -1, cv2.LINE_AA); return _push(fr, push, .6)


def _thief(sc, t):
    """the picture that the general shows"""
    h, w = sc.shape[:2]; sc[:] = grad(h, w, (30, 44, 40), (16, 24, 22)); gy = int(h * .86); cv2.rectangle(sc, (0, gy), (w, h), (22, 30, 28), -1); cv2.rectangle(sc, (int(w * .30), int(h * .10)), (w, gy), (56, 72, 58), -1); cv2.rectangle(sc, (int(w * .44), int(h * .17)), (int(w * .72), gy), (178, 190, 150), -1); [cv2.rectangle(sc, (int(w * (.60 + .055 * q)), int(h * .48)), (int(w * (.60 + .055 * q)) + 42, gy), (214, 224, 210), -1) for q in range(2)]; stander(sc, w * .52, gy + 6, 1.18 * h / 600, (72, 100, 90), 1, (170, 160, 120), arm=(66, -190)); sc[::4] = (sc[::4] * .8).astype(np.uint8); cv2.circle(sc, (int(w * .53), int(h * .48)), int(h * .34), (235, 60, 48), 8, cv2.LINE_AA)


def twopics(t, T, push=0.0):
    """two pictures, two halves of the world"""
    fr = grad(H, W, (24, 28, 44), (12, 14, 24)); w, h = (700, 470) if not V else (480, 420); y = int(H * (.20 if not V else .36)); xs = (W // 2 - w - 40, W // 2 + 40) if not V else (W // 2 - w - 16, W // 2 + 16); r_ = ease((t - T) / .6)
    a = np.zeros((h, w, 3), np.uint8); a[:] = (36, 40, 56); pw = int(w * .62); x0 = (w - pw) // 2; cv2.rectangle(a, (x0, 20), (x0 + pw, h), (238, 232, 216), -1); blit_(a, text_spr('ПРИКАЗ', 'osw', 44, (30, 30, 36), 700), w // 2, 36); [cv2.rectangle(a, (x0 + 36, 116 + 34 * q), (x0 + pw - 36 - 50 * (q % 2), 130 + 34 * q), (120, 118, 116), -1) for q in range(5)]; blit_(a, text_spr('1 ×', 'osw', 60, (190, 40, 36), 700), int(x0 + pw * .30), h - 160); wbox(a, x0 + pw * .62, h - 88, .42); p = [(int(x0 + pw * .30 + 6 * q), int(h - 46 + 18 * math.sin(q * 1.1) * math.exp(-q * .05))) for q in range(26)]; cv2.polylines(a, [np.array(p)], False, (28, 50, 150), 4, cv2.LINE_AA)
    b = np.zeros((h, w, 3), np.uint8); _thief(b, t)
    for im, x, c, tx in ((a, xs[0], EUC, 'BRUSSELS SHOWS THIS'), (b, xs[1], (235, 80, 64), 'MOSCOW SHOWS THIS')): cv2.rectangle(fr, (x - 8, y - 8), (x + w + 8, y + h + 8), c, -1); fr[y:y + h, x:x + w] = im; blit(fr, text_spr(tx, 'osw', 40 if not V else 36, (255, 255, 255), 700), x + w / 2, y - 66, 1, 'ct')
    bw = xs[1] + w - xs[0]; by = y + h + 60; m = .5 * r_; k = .012 * math.sin(t * 2.4); cv2.rectangle(fr, (xs[0], by), (xs[0] + bw, by + 64), (36, 40, 52), -1); cv2.rectangle(fr, (xs[0], by), (int(xs[0] + bw * (m + k * r_)), by + 64), mul(EUC, .8), -1); cv2.rectangle(fr, (int(xs[0] + bw * (1 - m + k * r_)), by), (xs[0] + bw, by + 64), (196, 56, 46), -1); blit(fr, text_spr('HALF OF THE WORLD', 'osw', 34, (255, 255, 255), 700), xs[0] + 24, by + 10, r_); blit(fr, text_spr('THE OTHER HALF', 'osw', 34, (255, 255, 255), 700), xs[0] + bw - 24, by + 10, r_, 'rt'); return _push(fr, push, .5)


def headset(t, T, push=0.0):
    """Jānis takes off the headphones and calls"""
    fr = art('nwFalse', lambda: _nightwood(False)).copy() if False else art('nwTrue', lambda: _nightwood(True)).copy(); fr = (fr * .78).astype(np.uint8); by = H * (1.02 if not V else .70); k = ease((t - T) / .8); s = 1.0 if not V else .84
    gy = gyo(.80, .64); [(li(fr, (0, 0), (0, -150), (70, 78, 86), 8, W * x, gy + 60, s), cv2.ellipse(fr, (int(W * x), int(gy + 60 - 170 * s)), (int(30 * s), int(42 * s)), 0, 0, 360, (50, 58, 66), -1, cv2.LINE_AA)) for x in (.58, .72, .86)]; bust(fr, 'janis' if k < .3 else 'janis0', W * (.32 if not V else .40), by, 860 if not V else 640, 1)
    if V: cv2.rectangle(fr, (0, int(by) - 20), (W, H), (52, 60, 48), -1)
    h = 860 if not V else 640; q = h / 560; X = W * (.32 if not V else .40) + (396 - 200) * q * .98; Y = by - (560 - 440) * q; pg(fr, [(-20, 34), (20, 30), (20, -46), (-20, -42)], (18, 20, 26), X, Y, 1.5); pg(fr, [(-16, 26), (16, 23), (16, -38), (-16, -35)], (150, 200, 250), X, Y, 1.5); return _push(fr, push, .5)


# ================================================================== drawn scenes of episode 17: the ice cream truck, the village, the platform, the drinking enemies, the depot, the barn, the party, box number four, the steppe of 1954, the camp, the cellar, the crane, the grey morning
PINK, SUNF, HAN = (240, 130, 160), (236, 180, 50), dict(col=(74, 92, 82), hair=(176, 140, 88), legs=(58, 72, 64))
CAMO = ((92, 104, 72), (78, 96, 104), (110, 102, 78), (70, 92, 74), (98, 96, 90))


def _stars(im, gy, n=240, seed=31, k=1.0):
    r = np.random.default_rng(seed); [im.__setitem__((int(gy * .9 * r.random()), int(W * r.random())), int((60 + 130 * r.random()) * k)) for _ in range(n)]; return im


def note(fr, x, y, s, c, kind=0, a=1.0):
    if a < .08: return
    c = mul(c, a); w = max(2, int(6 * s)); cv2.ellipse(fr, (int(x), int(y)), (int(15 * s), int(11 * s)), -20, 0, 360, c, -1, cv2.LINE_AA); cv2.line(fr, (int(x + 13 * s), int(y - 3 * s)), (int(x + 13 * s), int(y - 58 * s)), c, w, cv2.LINE_AA)
    if kind: cv2.ellipse(fr, (int(x + 48 * s), int(y - 8 * s)), (int(15 * s), int(11 * s)), -20, 0, 360, c, -1, cv2.LINE_AA); cv2.line(fr, (int(x + 61 * s), int(y - 11 * s)), (int(x + 61 * s), int(y - 66 * s)), c, w, cv2.LINE_AA); cv2.line(fr, (int(x + 13 * s), int(y - 57 * s)), (int(x + 61 * s), int(y - 65 * s)), c, w * 2, cv2.LINE_AA)
    else: cv2.line(fr, (int(x + 13 * s), int(y - 57 * s)), (int(x + 32 * s), int(y - 36 * s)), c, w, cv2.LINE_AA)


def notes(fr, glow, x, y, s, t, k=1.0, d=-1, c=(255, 214, 120), n=6, wob=0.0):
    """the song: notes fly out of the loudspeaker and stay behind"""
    if k <= 0: return
    for i in range(n):
        u = (t * .34 + i / n) % 1; px = x + d * u * 430 * s; py = y - 150 * s * math.sin(u * 1.9) - 26 * s * math.sin(u * 9 + i) + wob * 40 * s * math.sin(i * 2.3 + t); a = min(1, u * 6) * (1 - u) ** .7 * k; note(fr, px, py, s * (.62 + .5 * u), c, i % 2, min(1, a * 1.5)); cv2.circle(glow, (int(px), int(py - 20 * s)), int(34 * s), mul(c, .30 * a), -1)


def ntruck(fr, glow, x, y, s, d=1, lamps=0.0, back=0.0, hatch=1.0, dirt=0.0):
    """Nelu's truck: ice cream on the side, a window with a striped roof, a loudspeaker"""
    icetruck(fr, glow, x, y, s, d, lamps, sign=True, back=back); q = -20; pg(fr, [(q - 40, -130), (q + 90, -130), (q + 90, -226), (q - 40, -226)], (70, 60, 58) if lamps <= 0 else (255, 220, 150), x, y, s, d)
    for i in range(6): pg(fr, [(q - 48 + 24.5 * i, -230), (q - 48 + 24.5 * (i + 1), -230), (q - 56 + 27 * (i + 1), -196), (q - 56 + 27 * i, -196)], PINK if i % 2 else (246, 244, 240), x, y, s, d)
    pg(fr, [(-60, -280), (-40, -280), (-40, -300), (-60, -300)], (80, 84, 90), x, y, s, d); pg(fr, [(-62, -304), (-38, -318), (-38, -284)], (150, 156, 164), x, y, s, d); pg(fr, [(-62, -302), (-104, -334), (-104, -268), (-62, -298)], (190, 196, 204), x, y, s, d)


def runner(fr, x, y, s, c, ph, d=1, pack=True):
    a, b = math.sin(ph), math.cos(ph); y = y - 10 * s * abs(a); k = mul(c, .72)
    for q, h in ((a, k), (-a, mul(c, .55))): kx, ky = 34 * q + 8, -62; li(fr, (0, -112), (kx, ky), h, 21, x, y, s, d); li(fr, (kx, ky), (kx - 26 - 20 * max(0, -q) + 14 * q, -4 - 26 * max(0, -q)), h, 17, x, y, s, d)
    pg(fr, [(-20, -106), (-8, -208), (4, -232), (36, -226), (44, -200), (24, -104)], c, x, y, s, d); pack and pg(fr, [(-44, -130), (-12, -126), (0, -214), (-34, -214)], mul(c, .62), x, y, s, d)
    li(fr, (22, -212), (22 - 34 * a, -168), mul(c, .84), 16, x, y, s, d); li(fr, (22 - 34 * a, -168), (54 - 34 * a, -160 - 10 * b), mul(c, .84), 13, x, y, s, d); ci(fr, 34, -256, 24, SKIN, x, y, s, d); pg(fr, [(4, -254), (8, -284), (34, -294), (62, -278), (64, -260)], mul(c, .78), x, y, s, d)


def _sunfl(fr, x, y, s, k=1.0, bend=0.0):
    li(fr, (0, 0), (bend, -170), mul((62, 104, 54), k), 9, x, y, s); [pg(fr, [(0, -70 - 34 * j), (dd * 52, -92 - 34 * j), (dd * 20, -60 - 34 * j)], mul((66, 116, 58), k), x, y, s) for j, dd in enumerate((1, -1))]; [pg(fr, [(bend + 24 * math.cos(q), -178 + 24 * math.sin(q)), (bend + 46 * math.cos(q + .2), -178 + 46 * math.sin(q + .2)), (bend + 24 * math.cos(q + .5), -178 + 24 * math.sin(q + .5))], mul(SUNF, k), x, y, s) for q in np.arange(0, 6.2, .45)]; ci(fr, bend, -178, 27, mul((84, 54, 34), k), x, y, s)


def _strip(day):
    """two layers for the parallax: low hills with a village light, and sunflowers"""
    o = []; w = 2600; r = np.random.default_rng(17)
    h = int(H * .16); im = np.zeros((h, w, 4), np.uint8); p = [(x, int(h * (.45 + .18 * math.sin(x / w * math.tau * 2) + .12 * math.sin(x / w * math.tau * 5 + 1)))) for x in range(0, w + 1, 20)]; cv2.fillPoly(im, [np.array(p + [(w, h), (0, h)])], (*((20, 34, 42) if not day else (120, 146, 96)), 255), cv2.LINE_AA)
    for _ in range(13): x = int(r.random() * w); cv2.circle(im, (x, int(h * .8)), 3, (250, 210, 130, 255), -1) if not day else None
    o.append((im, .12)); h = int(230 * (1.0 if not V else 1.1)); im = np.zeros((h, w, 3), np.uint8)
    for i in range(76):
        x_, z_, b_ = w * i / 76 + 12 * r.random(), (.86 + .30 * r.random()) * (1.0 if not V else 1.1), 8 * r.random(); [_sunfl(im, x_ + q, h + 6, z_, .54 if not day else 1.0, b_) for q in ((0, -w, w) if i < 3 or i > 72 else (0,))]
    m = (im.max(2) > 0).astype(np.uint8) * 255; o.append((np.dstack([im, m]), .72)); return o


def _roll(fr, im, off, ybase):
    o = int(off) % im.shape[1]; w = np.take(im, (np.arange(W) + o) % im.shape[1], axis=1); y0 = int(ybase - im.shape[0]); a = w[..., 3:4].astype(np.float32) / 255; b = fr[y0:y0 + im.shape[0]]; fr[y0:y0 + im.shape[0]] = (b * (1 - a) + w[..., :3][:b.shape[0]] * a).astype(np.uint8)


def run17(t, kind='many', push=0.0, music=1.0, T=0.0):
    """the field at night: many = soldiers run after the truck; alone = the truck goes back; load = the last soldiers climb in"""
    gy = gyo(.80, .635); sky = art('rsky', lambda: _stars(grad(H, W, (7, 12, 30), (44, 52, 84)), gyo(.80, .635))); fr = sky.copy(); glow = np.zeros_like(fr); d = -1 if kind == 'alone' else 1; sp = 0 if kind == 'load' else 420; s = 1.06 if not V else .92; hills, sun = art('rst', lambda: _strip(False)); _roll(fr, hills[0], t * sp * hills[1] * d + 500, gy + 6); _roll(fr, sun[0], t * sp * sun[1] * d, gy + 16); cv2.rectangle(fr, (0, gy), (W, H), (24, 26, 28), -1); cv2.rectangle(fr, (0, gy + 8), (W, gy + int(150 * s)), (46, 44, 44), -1)
    for x in np.arange(-200 - (t * sp * d) % 260, W + 200, 260): cv2.ellipse(fr, (int(x), int(gy + 84 * s)), (60, 5), 0, 0, 360, (60, 57, 54), -1)
    tx = W * (.70 if not V else .66) if kind == 'many' else W * (.52 if not V else .50); ty = gy + 92 * s; b = 4 * math.sin(t * 17) * (sp > 0)
    if kind == 'many':
        n = 19 if not V else 12; r = np.random.default_rng(4)
        for row, (yy, k, z) in enumerate(((gy + 44 * s, .62, .72), (gy + 86 * s, .80, .84), (gy + 142 * s, 1.0, 1.0))):
            for i in range(n):
                x = tx - (330 + 40 * row) * s - i * (112 if row else 92) * s - 30 * r.random(); x += 16 * math.sin(t * .8 + i + row)
                if x > -120: runner(fr, x, yy, s * z, mul(CAMO[(i * 2 + row) % 5], .55 + .35 * k), t * 9.5 + i * 1.7 + row, 1)
    if kind == 'load':
        for i in range(6): x = tx - (330 + 78 * i) * s + ease((t - T) / 3.0) * 60 * s; stander(fr, x, gy + (96 + 10 * (i % 2)) * s, .92 * s, CAMO[i % 5], 1, (60, 44, 38), mul(CAMO[i % 5], .7), arm=(60, -170) if i == 0 else None, cap=mul(CAMO[i % 5], .7))
        tank(fr, tx + 620 * s if not V else tx + 480 * s, gy + 60 * s, 1.3 * s, -1, (52, 62, 58))
    ntruck(fr, glow, tx, ty + b, s * 1.12, d, .5 if kind != 'many' else .35, back=1.0 if kind == 'load' else 0); notes(fr, glow, tx - 100 * s * d, ty - 360 * s, s * 1.15, t, music, -d, n=7 if not V else 6); return _push(fin(fr, glow, 9), push, .6)


def nelu(fr, x, y, s, d=1, arm=None): stander(fr, x, y, s, (238, 238, 236), d, (190, 190, 194), (70, 80, 104), arm=arm, cap=(240, 130, 160)); pg(fr, [(8, -252), (32, -252), (30, -244), (10, -244)], (190, 190, 194), x, y, s, d)


def cone(fr, x, y, s, c): pg(fr, [(-11, 0), (11, 0), (0, 36)], (226, 170, 96), x, y, s); ci(fr, 0, -8, 15, c, x, y, s)


def _village():
    im = grad(H, W, (106, 160, 206), (240, 214, 170)); gy = gyo(.80, .635); r = np.random.default_rng(12); p = [(x, int(gy - H * (.12 + .04 * math.sin(x * .004) + .02 * math.sin(x * .011)))) for x in range(0, W + 20, 20)]; cv2.fillPoly(im, [np.array(p + [(W, H), (0, H)])], (142, 168, 104), cv2.LINE_AA); s = 1.0 if not V else .9
    for i, x in enumerate(np.linspace(.08, .95, 5 if not V else 3) * W):
        c = ((90, 170, 190), (236, 226, 200), (120, 150, 210), (232, 200, 150), (150, 190, 160))[i % 5]; pg(im, [(-130, 0), (130, 0), (130, -150), (-130, -150)], c, x, gy, s); pg(im, [(-154, -146), (154, -146), (96, -236), (-96, -236)], (150, 74, 56), x, gy, s); [(pg(im, [(q - 26, -46), (q + 26, -46), (q + 26, -112), (q - 26, -112)], (246, 246, 244), x, gy, s), pg(im, [(q - 19, -52), (q + 19, -52), (q + 19, -106), (q - 19, -106)], (74, 98, 120), x, gy, s)) for q in (-72, 72)]; pg(im, [(-22, 0), (22, 0), (22, -98), (-22, -98)], (110, 74, 50), x, gy, s)
    for x in np.arange(0, W, 52): pg(im, [(0, 0), (30, 0), (30, -60), (15, -76), (0, -60)], (70, 120, 160), x, gy + 16, .9 * s)
    cv2.rectangle(im, (0, gy + 14), (W, H), (178, 160, 130), -1); return im


def village(t, kind='sell', push=0.0, T=0.0):
    """day: Nelu sells ice cream; police = the back door is open and every policeman gets one"""
    fr = art('vil', _village).copy(); glow = np.zeros_like(fr); gy = gyo(.80, .635); s = 1.22 if not V else .98; X = W * (.50 if not V else .52); y = gy + 110 * s
    ntruck(fr, glow, X, y, 1.12 * s, 1, 0, back=1.0 if kind == 'police' else 0)
    if kind == 'sell':
        nelu(fr, X + 24 * s, y + 6 * s, 1.0 * s, -1, arm=(64, -196)); cone(fr, X + (24 - 72) * s, y - 208 * s, s, (250, 240, 214)); C = ((224, 96, 70), (80, 130, 190), (236, 190, 70), (120, 170, 110), (180, 110, 170))
        for i in range(5 if not V else 3): stander(fr, X - (190 + 92 * i) * s, y + (22 + 8 * (i % 2)) * s - 14 * s * abs(math.sin(t * 5 + i * 1.3)), (.62 + .05 * (i % 3)) * s, C[i], 1, ((110, 74, 46), (50, 38, 34), (170, 130, 80))[i % 3], (70, 80, 110), arm=(46, -270 + 20 * math.sin(t * 5 + i)))
    else:
        for i in range(4 if not V else 3):
            x = X + ((-470, -640, 420, 590)[i] if not V else (-380, 360, 470)[i]) * s; d = 1 if x < X else -1; k = fade_in(t, T + .55 * i, .3); stander(fr, x, y + (24 + 10 * (i % 2)) * s, 1.04 * s, (40, 62, 112), d, (50, 38, 34), (28, 36, 62), arm=(56, -206) if k > 0 else None, cap=(30, 44, 84)); k > 0 and cone(fr, x + 58 * s * d, y - (196 - 10 * (i % 2)) * s, 1.0 * s, ((250, 240, 214), (110, 66, 46), (214, 50, 70), (250, 240, 214))[i])
        nelu(fr, X - 250 * s, y + 34 * s, 1.04 * s, -1 if (t - T) % 1.6 < .8 else 1, arm=(60, -190)); [cone(fr, X - (262 + 17 * q) * 1.12 * s, y - (120 + 46 * (q % 3)) * s, .7 * s, ((250, 240, 214), (110, 66, 46), (214, 50, 70))[q % 3]) for q in range(4)]
    not V and notes(fr, glow, X - 112 * s, y - 360 * s, s, t, 1.0 if kind == 'sell' else 0, -1, (230, 80, 120), 5); return _push(fr if kind != 'sell' else fr, push, .55)


def _icecar(sc, t):
    """the picture of the general: Nelu's truck in a village, with a red ring"""
    h, w = sc.shape[:2]; v = art('icv%d%d' % (h, w), lambda: _icepic(h, w)); sc[:] = v; cv2.ellipse(sc, (int(w * .5), int(h * .55)), (int(w * .37), int(h * .33)), 0, 0, 360 * min(1, .2 + (t % 6) * .8), (235, 60, 48), 9, cv2.LINE_AA)


def _icepic(h, w):
    v = village(0.0, 'sell'); X, Y = W * (.50 if not V else .52), gyo(.80, .635) - 40; hh = 330 if not V else 300; ww = hh * w / h; q = v[int(max(0, Y - hh)):int(Y + hh), int(max(0, X - ww)):int(min(W, X + ww))]; q = cv2.resize(q, (w, h), interpolation=cv2.INTER_AREA); g = q.mean(2, keepdims=True); q = (q * .5 + g * .45).clip(0, 255).astype(np.uint8); q[::4] = (q[::4] * .84).astype(np.uint8); return q


def _sea(fr, y0, t, c0, c1, k=1.0, seed=3):
    fr[y0:] = grad(H - y0, W, c0, c1); r = np.random.default_rng(seed)
    for _ in range(150): u = r.random() ** 1.6; y = y0 + 6 + (H - y0) * u; x = (W * r.random() + t * 26 * (.4 + u)) % (W + 200) - 100; w = 14 + 90 * u * r.random(); cv2.line(fr, (int(x), int(y)), (int(x + w), int(y)), mul(c0, 1.35 * k), 2, cv2.LINE_AA)


def platform(t, T, push=0.0):
    """a gas platform at night: the lights go out, one after the other"""
    y0 = gyo(.72, .60); fr = _stars(grad(H, W, (8, 14, 32), (46, 58, 86)), y0, 200, 6); glow = np.zeros_like(fr); _sea(fr, y0, t, (24, 40, 62), (8, 16, 30)); s = 1.25 if not V else .92; X = W * .52; c = (70, 78, 88); y = y0 + 40 * s
    for q in (-230, -80, 80, 230): li(fr, (q, 0), (q, -210), c, 20, X, y, s)
    for a, b in ((-230, -80), (80, 230)): li(fr, (a, -10), (b, -200), mul(c, .8), 9, X, y, s); li(fr, (b, -10), (a, -200), mul(c, .8), 9, X, y, s)
    pg(fr, [(-290, -200), (290, -200), (290, -246), (-290, -246)], (196, 150, 50), X, y, s); pg(fr, [(-250, -246), (-60, -246), (-60, -350), (-250, -350)], mul(c, 1.3), X, y, s); pg(fr, [(-20, -246), (120, -246), (120, -310), (-20, -310)], mul(c, 1.1), X, y, s); [li(fr, (q, -246), (190, -560), mul(c, 1.2), 9, X, y, s) for q in (150, 230)]; [li(fr, (150 + 40 * j / 5 * .98, -246 - 63 * j), (230 - 40 * j / 5 * .98, -246 - 63 * j), mul(c, 1.2), 5, X, y, s) for j in range(5)]; li(fr, (-250, -330), (-420, -470), mul(c, 1.1), 12, X, y, s)
    L = [(-230 + 34 * i, -320) for i in range(5)] + [(-230 + 34 * i, -284) for i in range(5)] + [(-270 + 60 * i, -222) for i in range(10)] + [(0 + 34 * i, -280) for i in range(4)] + [(190, -400), (190, -480), (190, -560)]
    for i, (a, b) in enumerate(L):
        on = 1 - fade_in(t, T + .10 * i, .12)
        if on > .05: x_, y_ = X + a * s, y + b * s; cv2.circle(fr, (int(x_), int(y_)), int(7 * s), mul((255, 226, 160), on), -1, cv2.LINE_AA); cv2.circle(glow, (int(x_), int(y_)), int(26 * s), mul((170, 130, 70), on), -1)
    f = 1 - fade_in(t, T + 1.2, .8); fx, fy = X - 420 * s, y - 470 * s
    if f > .03: h = (90 + 14 * math.sin(t * 11)) * f; pg(fr, [(-16 * f, 0), (16 * f, 0), (20 * f, -h * .5), (6 * math.sin(t * 7), -h), (-20 * f, -h * .45)], (255, 170, 60), fx, fy, s); cv2.circle(glow, (int(fx), int(fy - 40 * s)), int(100 * s * f) + 1, mul((220, 120, 40), f), -1)
    return _push(fin(fr, glow, 9), push, .5)


def bottle(fr, x, y, s, c=(60, 110, 70)): pg(fr, [(-9, 0), (9, 0), (9, -34), (4, -46), (4, -60), (-4, -60), (-4, -46), (-9, -34)], c, x, y, s); pg(fr, [(-9, -10), (9, -10), (9, -26), (-9, -26)], (232, 224, 200), x, y, s)


def party92(t, n, push=0.0):
    """n = 0: by day they shoot; n = 1: at night they drink together"""
    gy = gyo(.80, .635); d_, n_ = art('p92d', lambda: grad(H, W, (150, 176, 190), (222, 206, 172))), art('p92n', lambda: _stars(grad(H, W, (8, 12, 28), (40, 42, 66)), gyo(.80, .635))); fr = cv2.addWeighted(d_, 1 - n, n_, n, 0); glow = np.zeros_like(fr); s = 1.15 if not V else .86; X = W * .5; k = 1 - .55 * n
    p = [(x, int(gy - H * (.06 + .025 * math.sin(x * .006)))) for x in range(0, W + 20, 20)]; cv2.fillPoly(fr, [np.array(p + [(W, H), (0, H)])], mul((110, 130, 88), k), cv2.LINE_AA); cv2.rectangle(fr, (0, gy), (W, H), mul((132, 118, 88), k), -1); m1, m2 = (86, 104, 74), (124, 104, 74)
    if n < .5:
        for q, c in ((-1, m1), (1, m2)):
            bx = X + q * (560 if not V else 400) * s
            for j in range(3): [cv2.ellipse(fr, (int(bx + (i - (2 - j / 2)) * 62 * s), int(gy + 40 * s - 34 * s * j)), (int(36 * s), int(19 * s)), 0, 0, 360, mul((176, 160, 122), .9 + .05 * ((i + j) % 3)), -1, cv2.LINE_AA) for i in range(5 - j)]
            for i in range(2): xx = bx + q * (70 + 110 * i) * s; soldier(fr, xx, gy + 70 * s, 1.0 * s, c, -q)
            for i in range(3):
                u = (t * 1.5 + i * .37 + (q > 0) * .2) % 1; a = bx - q * 40 * s; e = X + q * 60 * s; xx = a + (X * 2 - bx + q * 60 * s - a) * u; yy = gy - (142 + 14 * i) * s - 26 * s * math.sin(u * math.pi); li(fr, (0, 0), (-q * 64, 0), (255, 232, 150), 5, xx, yy, s); cv2.circle(glow, (int(xx), int(yy)), int(24 * s), (120, 90, 40), -1)
    else:
        a = (n - .5) * 2; fx, fy = X, gy + 60 * s; fr = light(fr, fx, fy - 80 * s, 700 * s, 330 * s, (120, 74, 30), .8 * a); glow = np.zeros_like(fr); S_ = ((-330, m1, 1), (-210, m2, 1), (-430, m2, 1), (215, m1, -1), (335, m2, -1), (440, m1, -1)) if not V else ((-300, m1, 1), (-180, m2, 1), (190, m1, -1), (310, m2, -1))
        for i, (q, c, d) in enumerate(S_): lift = max(0, math.sin(t * 1.6 + i * 1.1)); ax, ay = 62, -170 - 50 * lift; yy = gy + (62 + 12 * (i % 2)) * s; stander(fr, X + q * s, yy, 1.02 * s, c, d, (60, 44, 38), mul(c, .75), arm=(ax, ay)); bottle(fr, X + (q + d * ax) * s, yy + (ay + 26) * 1.02 * s, 1.05 * s, (60, 110, 70) if i % 2 else (150, 90, 50))
        [li(fr, (-60 + 20 * j, 6), (50 - 26 * j, -16), (84, 54, 36), 14, fx, fy, s) for j in range(3)]; h = 1 + .12 * math.sin(t * 9); [pg(fr, [(-44 * z, -8), (44 * z, -8), (22 * z, -70 * z * h), (4 * math.sin(t * 6), -130 * z * h), (-26 * z, -64 * z * h)], c, fx, fy, s) for z, c in ((1.0, (232, 104, 40)), (.66, (250, 170, 60)), (.36, (255, 236, 170)))]; cv2.circle(glow, (int(fx), int(fy - 60 * s)), int(90 * s), (110, 56, 20), -1)
    return _push(fin(fr, glow, 9), push, .6)


def _depot():
    im = np.zeros((H, W, 3), np.uint8); im[:] = (62, 60, 56); gy = gyo(.80, .635); [cv2.line(im, (x, 0), (x, gy), (50, 48, 46), 6) for x in range(30, W, 90)]; s = 1.0 if not V else .86; r = np.random.default_rng(22); n = 13 if not V else 9
    for j in range(6 if not V else 7):
        for i in range(n):
            if i in (n // 2 - 1, n // 2, n // 2 + 1) and j > (0 if not V else 1): continue
            x = W * (i + .5) / n + 6 * (r.random() - .5); y = gy - 66 * s * j; w = W / n * .47; c = mul((104, 112, 76), .62 + .3 * r.random()); cv2.rectangle(im, (int(x - w), int(y - 60 * s)), (int(x + w), int(y)), c, -1); cv2.rectangle(im, (int(x - w), int(y - 60 * s)), (int(x + w), int(y)), mul(c, .6), 4); [cv2.line(im, (int(x + q * w * .6), int(y - 60 * s)), (int(x + q * w * .6), int(y)), mul(c, .72), 7) for q in (-1, 1)]; (i + j) % 3 == 0 and cv2.rectangle(im, (int(x - w * .35), int(y - 40 * s)), (int(x + w * .35), int(y - 20 * s)), mul((210, 200, 170), .7), -1)
    cv2.rectangle(im, (0, gy), (W, H), (74, 70, 66), -1); return im


def depot(t, T=None, push=0.0):
    """old crates to the ceiling; T = somebody tries one shell: click"""
    fr = art('dep', _depot).copy(); glow = np.zeros_like(fr); gy = gyo(.80, .635); s = 1.2 if not V else 1.0; X = W * .5; sw = 30 * math.sin(t * .8); lx, ly = X + sw, H * (.17 if not V else .30); cv2.line(fr, (int(X), 0), (int(lx), int(ly)), (24, 24, 26), 5); cv2.circle(fr, (int(lx), int(ly)), 16, (255, 236, 190), -1, cv2.LINE_AA); cv2.circle(glow, (int(lx), int(ly)), 90, (120, 90, 50), -1)
    if T is None:
        for i, q in enumerate((-150, 150)): stander(fr, X + q * s, gy + 120 * s, 1.1 * s, (58, 86, 130) if i == 0 else (120, 92, 60), 1 - 2 * i, (60, 44, 38), (44, 52, 78), arm=(58, -176))
        pg(fr, [(-40, 0), (40, 0), (40, -56), (-40, -56)], (240, 236, 222), X, gy - 60 * s, s); [li(fr, (-28, -44 + 13 * j), (24 - 8 * (j % 2), -44 + 13 * j), (90, 90, 96), 4, X, gy - 60 * s, s) for j in range(3)]
    else:
        k = fade_in(t, T, .15); sh = 5 * math.exp(-max(0, t - T) * 5) * math.sin(t * 60) * (t > T); [soldier(fr, X + q * s, gy + (118 + 10 * (i % 2)) * s, 1.05 * s, (104, 112, 76), 1 if q < 0 else -1, aim=False) for i, q in enumerate((-420, -290, 290, 420) if not V else (-300, 290))]; pg(fr, [(-170, 0), (170, 0), (170, -70), (-170, -70)], (112, 104, 70), X, gy + 120 * s, s); pg(fr, [(-170, -70), (170, -70), (150, -84), (-150, -84)], (84, 78, 54), X, gy + 120 * s, s); pg(fr, [(-120, 0), (60, 0), (120, -17), (60, -36), (-120, -36)], (150, 122, 66), X + sh, gy + 28 * s, s); pg(fr, [(60, 0), (120, -17), (60, -36)], (120, 60, 46), X + sh, gy + 28 * s, s); [ci(fr, -110 + 230 * u, -30 * v, 5, (120, 82, 48), X + sh, gy + 28 * s, s) for u, v in ((.1, .3), (.3, .8), (.42, .2), (.6, .6))]
        if k > 0: u = min(1, (t - T) / 2.2); [cv2.circle(fr, (int(X + (150 + 34 * j) * s + 40 * u * s), int(gy + (6 - 70 * u - 14 * j) * s)), int((8 + 20 * u + 5 * j) * s), mul((150, 146, 138), 1 - .45 * u), 3, cv2.LINE_AA) for j in range(3)] if u < 1 else None
    fr = (fr.astype(np.float32) * np.array([1.0, .96, .86], np.float32)).clip(0, 255).astype(np.uint8); return _push(fin(fr, glow, 11), push, .6)


def quad(fr, glow, x, y, s, t, i):
    c = (28, 34, 44); w = 13 * abs(math.sin(t * 40 + i)); li(fr, (-24, 0), (24, 0), c, 7, x, y, s); [li(fr, (q - w, -9), (q + w, -9), (120, 130, 142), 4, x, y, s) for q in (-24, 24)]; ci(fr, 0, 3, 8, c, x, y, s); cv2.circle(fr, (int(x), int(y + 8 * s)), max(1, int(3 * s)), (120, 190, 255), -1); s > .5 and cv2.circle(glow, (int(x), int(y + 8 * s)), int(12 * s), (30, 70, 130), -1)


def swarm(t, T, push=0.0):
    """dawn: drones rise out of a barn and from a car park"""
    gy = gyo(.82, .645); fr = grad(H, W, (52, 74, 118), (244, 176, 116)); glow = np.zeros_like(fr); p = [(x, int(gy - H * (.05 + .02 * math.sin(x * .005)))) for x in range(0, W + 20, 20)]; cv2.fillPoly(fr, [np.array(p + [(W, H), (0, H)])], (62, 72, 66), cv2.LINE_AA); cv2.rectangle(fr, (0, gy), (W, H), (52, 54, 52), -1); s = 1.2 if not V else .92; bx = W * (.26 if not V else .30); cx = W * (.76 if not V else .78)
    pg(fr, [(-230, 0), (230, 0), (230, -190), (0, -320), (-230, -190)], (110, 62, 50), bx, gy + 20, s); pg(fr, [(-250, -184), (0, -334), (250, -184), (250, -206), (0, -360), (-250, -206)], (64, 48, 46), bx, gy + 20, s); pg(fr, [(-110, 0), (110, 0), (110, -170), (-110, -170)], (24, 22, 26), bx, gy + 20, s)
    for i in range(4 if not V else 3): x = cx + (-210 + 140 * i) * s * (1 if not V else .9); pg(fr, [(-64, 0), (64, 0), (66, -26), (40, -32), (22, -56), (-34, -56), (-52, -30), (-66, -26)], ((150, 60, 54), (196, 200, 206), (60, 90, 140), (90, 96, 104))[i], x, gy + 60 * s, s); [ci(fr, q, 0, 13, (20, 22, 26), x, gy + 60 * s, s) for q in (-38, 38)]
    r = np.random.default_rng(2)
    for i in range(170 if not V else 120):
        t0 = T + .035 * i; u = t - t0
        if u <= 0: continue
        a = i % 5 < 3; x0, y0 = (bx + (r.random() - .5) * 150 * s, gy - 60 * s) if a else (cx + (r.random() - .5) * 480 * s, gy + 10 * s); vx = (170 + 110 * r.random()) if a else (-60 + 220 * r.random()); vy = 120 + 130 * r.random(); x = x0 + vx * u * .8 + 20 * math.sin(u * 2 + i); y = y0 - vy * u ** 1.05 - 30; z = max(.32, 1.2 - .20 * u)
        if -50 < x < W + 50 and y > -50: quad(fr, glow, x, y, s * z, t, i)
    return _push(fin(fr, glow, 6), push, .55)


def _firework(fr, glow, x, y, u, c, R):
    if not 0 < u < 1: return
    for i in range(22): a = i * math.tau / 22; r1, r0 = R * (1 - (1 - u) ** 3), R * (1 - (1 - u) ** 3) * .74; k = (1 - u) ** .8; y2 = 60 * u * u; cv2.line(fr, (int(x + r0 * math.cos(a)), int(y + r0 * math.sin(a) + y2)), (int(x + r1 * math.cos(a)), int(y + r1 * math.sin(a) + y2)), mul(c, k), 4, cv2.LINE_AA); cv2.circle(glow, (int(x + r1 * math.cos(a)), int(y + r1 * math.sin(a) + y2)), 14, mul(c, .4 * k), -1)


def _fworks(fr, glow, t, x0, x1, y0, y1, R, n=4):
    for i in range(n): q = t * .42 + i / n * 1.0; c = int(q); r = np.random.default_rng(c * 13 + i * 7 + 1); _firework(fr, glow, x0 + (x1 - x0) * r.random(), y0 + (y1 - y0) * r.random(), (q % 1) * 1.15, ((120, 170, 255), (255, 205, 90), (240, 90, 80), (240, 240, 250))[(c + i) % 4], R * (.7 + .5 * r.random()))


def dance(t, kind='street', push=0.0):
    """street = Chișinău dances; hanna = the colonel looks at it from far away"""
    gy = gyo(.80, .635); fr = _stars(grad(H, W, (14, 16, 44), (74, 54, 84)), gy, 140, 12); glow = np.zeros_like(fr); s = 1.1 if not V else .95
    if kind == 'street':
        _fworks(fr, glow, t, W * .1, W * .9, H * (.12 if not V else .30), H * (.32 if not V else .40), 170 * s); r = np.random.default_rng(40)
        for i, x in enumerate(range(-40, W, 170 if not V else 150)): h = H * (.26 + .14 * r.random()) * (1 if not V else .62); cv2.rectangle(fr, (x, int(gy - h)), (x + 164, gy + 10), mul((64, 62, 84), .7 + .4 * r.random()), -1); [cv2.rectangle(fr, (x + 20 + 44 * a, int(gy - h + 24 + 52 * b)), (x + 44 + 44 * a, int(gy - h + 54 + 52 * b)), (246, 206, 126) if r.random() > .4 else (44, 44, 62), -1) for a in range(3) for b in range(int(h / 58))]
        cv2.rectangle(fr, (0, gy), (W, H), (58, 52, 62), -1); q = [(x, int(gy - H * .10 + 46 * math.sin(math.pi * ((x % 480) / 480)))) for x in range(0, W + 1, 16)]; cv2.polylines(fr, [np.array(q)], False, (30, 28, 36), 3, cv2.LINE_AA); [(cv2.circle(fr, p, 7, c, -1, cv2.LINE_AA), cv2.circle(glow, p, 22, mul(c, .4), -1)) for i, p in enumerate(q[::3]) for c in [((255, 205, 90), (240, 100, 90), (120, 190, 255), (120, 220, 140))[i % 4]]]
        ntruck(fr, glow, W * (.80 if not V else .74), gy + 40 * s, .92 * s, -1, .4); C = ((214, 90, 70), (70, 120, 190), (236, 186, 70), (110, 160, 100), (190, 110, 170), (230, 230, 226), *CAMO[:2])
        for i in range(12 if not V else 7): x = W * (.06 + .080 * i if not V else .08 + .135 * i); a = math.sin(t * 4.4 + i * 1.7); stander(fr, x + 20 * a, gy + (108 + 34 * (i % 3)) * s - 16 * s * abs(math.sin(t * 4.4 + i)), (.95 + .06 * (i % 3)) * s, C[i % 8], 1 if a > 0 else -1, ((60, 44, 38), (170, 130, 80), (40, 34, 34))[i % 3], (50, 56, 84), arm=(50 + 16 * a, -274 + 24 * a), bun=i % 3 == 1)
        if not V: notes(fr, glow, W * .80 + 90 * s, gy - 260 * s, s, t, 1, -1, n=6)
    else:
        h0 = gy - int(H * .015); x0 = W * (.30 if not V else .28); [cv2.rectangle(fr, (int(x0 + (i - 6) * 34 * s), int(h0 - (24 + 40 * ((i * 7) % 5) / 4) * s)), (int(x0 + (i - 6) * 34 * s + 28 * s), h0 + 6), (30, 32, 52), -1) for i in range(13)]; [cv2.circle(fr, (int(x0 + (i - 10) * 21 * s), int(h0 - 14 * s - 12 * (i % 3))), 2, (250, 210, 130), -1) for i in range(20)]; cv2.circle(glow, (int(x0), int(h0)), int(200 * s), (60, 44, 30), -1); _fworks(fr, glow, t, x0 - 150 * s, x0 + 150 * s, h0 - 230 * s, h0 - 130 * s, 60 * s, 3); hills, sun = art('rst', lambda: _strip(False)); _roll(fr, sun[0], 300, gy + 40); cv2.rectangle(fr, (0, gy + 30), (W, H), (22, 26, 28), -1); X = W * (.72 if not V else .72); tank(fr, X + 60 * s, gy + 130 * s, 1.9 * s, -1, (52, 64, 60)); stander(fr, X - (330 if not V else 300) * s, gy + 170 * s, 1.35 * s, HAN['col'], -1, HAN['hair'], HAN['legs'], bun=True)
    return _push(fin(fr, glow, 7), push, .55)


def chalkdog(fr, x, y, s, c=(120, 150, 190), u=1.0):
    q = [[(-50, 0), (-50, -34), (-44, -44), (30, -44), (38, -70), (30, -84), (40, -78), (56, -80), (66, -66), (84, -62), (82, -54), (62, -50), (54, -38), (52, 0)], [(36, 0), (34, -22), (-30, -22), (-34, 0)], [(-48, -40), (-68, -66), (-60, -74)]]; L = sum(len(p) - 1 for p in q); n = L * u; k = 0
    for p in q:
        for a, b in zip(p, p[1:]):
            if k < n: li(fr, a, b, c, 5, x, y, s); li(fr, (a[0] + 1, a[1] + 2), (b[0] + 2, b[1] + 1), mul(c, .8), 2, x, y, s)
            k += 1
    u >= 1 and ci(fr, 58, -68, 4, c, x, y, s)


def launcher(fr, glow, x, y, s, up=0.0, d=-1):
    c = (66, 76, 60); [ci(fr, q, -20, 22, (18, 20, 22), x, y, s, d) for q in (-200, -140, -80, 80, 140)]; pg(fr, [(-250, -36), (190, -36), (190, -60), (-250, -60)], mul(c, .8), x, y, s, d); pg(fr, [(110, -60), (196, -60), (196, -120), (176, -150), (110, -150)], c, x, y, s, d); pg(fr, [(150, -104), (190, -104), (176, -140), (150, -140)], (40, 54, 66), x, y, s, d); a = math.radians(88 * up); bx, by = -230, -66; L = 330
    R = lambda q, w: (bx + q * math.cos(a) - w * math.sin(a) * 1, by - q * math.sin(a) - w * math.cos(a)); pg(fr, [R(0, 0), R(L - 60, 0), R(L, 19), R(L - 60, 38), R(0, 38)], (196, 200, 196), x, y, s, d); pg(fr, [R(L - 60, 0), R(L, 19), R(L - 60, 38)], (190, 60, 50), x, y, s, d); pg(fr, [R(0, -14), R(40, 0), R(40, 38), R(0, 52)], mul((196, 200, 196), .7), x, y, s, d); li(fr, (-60, -60), R(150, 0), mul(c, 1.3), 10, x, y, s, d)


def box4(t, kind, T=0.0, push=0.0):
    """Crimea, a wood at night: the white box; lid = close, with the chalk dog; open = the box is empty; tracks = to the missile; radio"""
    fr = art('nwFalse', lambda: _nightwood(False)).copy(); glow = np.zeros_like(fr); gy = gyo(); s = 1.25 if not V else 1.05; cv2.rectangle(fr, (0, gy - 18), (W, H), (24, 34, 30), -1)
    if kind == 'lid':
        X, Y, z = W * .5, H * (.94 if not V else .72), 4.0 if not V else 3.4; fr = cv2.GaussianBlur(fr, (0, 0), 7); wbox(fr, X, Y, z, .92); blit(fr, text_spr('4', 'osw', int(66 * z), (30, 90, 60), 700), X + 26 * z, Y - 172 * z, 1, 'ct') if False else None; chalkdog(fr, X - 6 * z, Y - 84 * z, .56 * z, (70, 110, 170), min(1, max(0, (t - T) / 1.6))); blit(fr, text_spr('4', 'osw', int(40 * z), (30, 90, 60), 700), X - 30 * z, Y - 46 * z, 1, 'cm'); return _push(fr, push, .5)
    X = W * (.40 if not V else .42) if kind != 'tracks' else W * (.17 if not V else .16); y = gy + 100 * s; k = 1.0; op = kind in ('open', 'tracks', 'radio')
    wbox(fr, X, y, k * s * 1.25)
    if op:
        z = 1.25 * s; pg(fr, [(-50, -6), (50, -6), (50, -180), (-50, -180)], (30, 32, 36), X, y, z); pg(fr, [(-50, -6), (50, -6), (34, -26), (-34, -26)], (70, 72, 78), X, y, z); pg(fr, [(-34, -26), (34, -26), (34, -164), (-34, -164)], (18, 19, 23), X, y, z); pg(fr, [(-58, 0), (-58, -186), (-140, -176), (-140, 14)], mul(WHB, .84), X, y, z); chalkdog(fr, X - 104 * z, y - 74 * z, .36 * z, (70, 110, 170)); kind == 'open' and [li(fr, (-34 * dd, -60), (34 * dd, -130), mul((235, 70, 56), fade_in(t, T, .4)), 6, X, y, z) for dd in (-1, 1)]
    else: chalkdog(fr, X - 4 * s, y - 104 * s, .62 * s, (70, 110, 170)); blit(fr, text_spr('4', 'osw', int(44 * s), (30, 90, 60), 700), X, y - 60 * s, 1, 'cm')
    if kind == 'tracks':
        u = ease((t - T) / 2.4); x1 = W * (.76 if not V else .74); a = X + 90 * s
        for j in (0, 1): yy = y + (-10 + 34 * j) * s; n = 40; m = int(n * u); [cv2.ellipse(fr, (int(a + (x1 - 260 * s - a) * i / n), int(yy - 20 * s * i / n)), (int(12 * s), int(5 * s)), 0, 0, 360, (92, 104, 80), -1, cv2.LINE_AA) for i in range(m)]
        w = fade_in(t, T + 1.7, .6); f0 = fr.copy(); launcher(f0, glow, x1, y - 10 * s, 1.15 * s if not V else .98 * s, 0.0); fr = cv2.addWeighted(f0, .25 + .75 * w, fr, .75 - .75 * w, 0); fr = light(fr, x1, y - 90 * s, 330 * s, 200 * s, (90, 80, 50), .55 * w)
        stander(fr, X + 170 * s, y + 24 * s, 1.1 * s, KOS['col'], 1, KOS['hair'], KOS['legs'], arm=(60, -190)); hx, hy = X + 236 * s, y - 185 * s; cv2.circle(glow, (int(hx), int(hy)), int(60 * s), (120, 100, 60), -1); cv2.circle(fr, (int(hx), int(hy)), 9, (255, 250, 226), -1, cv2.LINE_AA)
    else:
        arm = (52, -238) if kind == 'radio' else (56, -120) if kind == 'guard' else (64, -196); kx = X + 210 * s; stander(fr, kx, y + 18 * s, 1.18 * s, KOS['col'], -1, KOS['hair'], KOS['legs'], arm=arm, cap=(78, 88, 60) if kind == 'guard' else None); lx, ly = kx - arm[0] * 1.18 * s, y + 18 * s + arm[1] * 1.18 * s
        if kind == 'radio': pg(fr, [(-10, 24), (10, 24), (10, -24), (-10, -24)], (26, 28, 32), lx, ly, s); li(fr, (6, -24), (6, -78), (120, 126, 134), 4, lx, ly, s); q = (t * 1.4) % 1; [cv2.ellipse(fr, (int(lx), int(ly - 70 * s)), (int((40 + 60 * ((q + j / 3) % 1)) * s),) * 2, 0, 200, 340, mul((120, 190, 255), 1 - (q + j / 3) % 1), 4, cv2.LINE_AA) for j in range(3)]
        else: cv2.circle(fr, (int(lx), int(ly)), 10, (255, 250, 226), -1, cv2.LINE_AA); cv2.circle(glow, (int(lx), int(ly)), int(80 * s), (130, 110, 64), -1)
        fr = light(fr, X + 60 * s, y - 100 * s, 360 * s, 240 * s, (70, 64, 44), .6)
    return _push(fin(fr, glow, 9), push, .6)


def cup(t, T, push=0.0):
    """Jānis with his headphones; the cup falls"""
    fr = art('nwFalse', lambda: _nightwood(False)).copy(); fr = (fr * .7).astype(np.uint8); by = H * (1.02 if not V else .72); h = 860 if not V else 640; bust(fr, 'janis', W * (.36 if not V else .42), by, h, 1); V and cv2.rectangle(fr, (0, int(by) - 20), (W, H), (28, 34, 32), -1); s = 1.5 if not V else 1.2; k = max(0, t - T); x0, y0 = W * (.36 if not V else .42) + h * .345, by - h * .24; x, y = x0 + 60 * k, min(y0 - 30 * k + 700 * k * k, by - 30 if V else H + 200); a = 200 * k; pts = [(-26, -30), (26, -30), (22, 34), (-22, 34)]; c_, s_ = math.cos(math.radians(a)), math.sin(math.radians(a)); pg(fr, [(p[0] * c_ - p[1] * s_, p[0] * s_ + p[1] * c_) for p in pts], (206, 80, 60), x, y, s)
    if 0 < k < 1.2: r = np.random.default_rng(3); [ci(fr, 0, 0, 5 + 5 * r.random(), (150, 96, 50), x0 + (r.random() - .3) * 200 * k * s, y0 - 60 * k + 640 * k * k * (.7 + .6 * r.random()), s) for _ in range(14)]
    r_ = (t * .9) % 1; [cv2.ellipse(fr, (int(W * (.36 if not V else .42) - h * .02), int(by - h * .66)), (int((60 + 200 * ((r_ + j / 3) % 1)) * s),) * 2, 0, 120, 240, mul((120, 190, 255), .8 * (1 - (r_ + j / 3) % 1)), 5, cv2.LINE_AA) for j in range(3)]; return _push(fr, push, .5)


def _steppe():
    im = grad(H, W, (120, 160, 196), (236, 216, 176)); gy = gyo(.66, .56); cv2.rectangle(im, (0, gy), (W, H), (170, 146, 98), -1); r = np.random.default_rng(54); [cv2.line(im, (int(x), int(y)), (int(x + 26), int(y)), (150, 126, 82), 3) for x, y in zip(r.random(160) * W, gy + 8 + r.random(160) * (H - gy))]; [cv2.circle(im, (int(W * x), int(gy - 4)), int(10 + 14 * r.random()), (112, 126, 84), -1, cv2.LINE_AA) for x in r.random(26)]; return im


def test54(t, T_D, T_B, T_W, T_F, push=0.0):
    """1954: the plane, the bomb, the wall of dust, forward"""
    fr = art('stp', _steppe).copy(); gy = gyo(.66, .56); s = 1.0 if not V else .86; cx, cy = W * (.66 if not V else .62), gy - H * (.17 if not V else .10); k = t - T_B; glow = np.zeros_like(fr)
    if t < T_B + .3: u = (t - T_D) / 6.0; px, py = W * (-.05 + .62 * u + .10), H * (.16 if not V else .30); bigplane(fr, px, py, .42 * s, 1, (110, 118, 130)); q = (t - (T_B - 1.6)) / 1.6; 0 < q < 1 and cv2.ellipse(fr, (int(px + (cx - px) * q), int(py + 30 + (cy - py - 30) * q * q)), (7, 13), 0, 0, 360, (30, 32, 38), -1, cv2.LINE_AA)
    if k > 0:
        g = 1 - math.exp(-k * .8); R = 150 * s * (.35 + 1.0 * g); yc = cy - 170 * s * g; r = np.random.default_rng(6); hot = math.exp(-k * .9); c = tuple(int(a * (1 - hot) + b * hot) for a, b in zip((150, 128, 112), (255, 214, 130)))
        pg(fr, [(-46, 0), (46, 0), (30, -(gy - yc) / s), (-30, -(gy - yc) / s)], mul(c, .9), cx, gy, s); [cv2.circle(fr, (int(cx + R * .75 * math.cos(a)), int(yc + R * .36 * math.sin(a))), int(R * (.42 + .14 * r.random())), mul(c, .82 + .3 * r.random()), -1, cv2.LINE_AA) for a in np.arange(0, 6.28, .42)]; cv2.circle(fr, (int(cx), int(yc - R * .15)), int(R * .62), mul(c, 1.08), -1, cv2.LINE_AA)
    w = ease((t - T_W) / 3.2)
    if w > 0: r = np.random.default_rng(15); hh = H * (.34 if not V else .20) * w; [cv2.circle(fr, (int(W * i / 21 + 14 * math.sin(t + i)), int(gy - hh * (.35 + .5 * r.random()))), int(hh * (.34 + .22 * r.random())) + 1, mul((62, 54, 50), .75 + .5 * r.random()), -1, cv2.LINE_AA) for i in range(22)]; cv2.rectangle(fr, (0, int(gy - hh * .5)), (W, gy), (50, 44, 42), -1)
    ty = gyo(.86, .655); f = t > T_F
    if not f: cv2.rectangle(fr, (0, ty), (W, H), (120, 98, 66), -1); pg(fr, [(0, 0), (W, 0), (W, 60), (0, 60)], (72, 56, 42), 0, ty + 18, 1)
    n = 13 if not V else 8
    for i in range(n):
        x = W * (i + .5) / n; c = (112, 108, 72)
        if not f: duck = 26 * s * (ease((t - T_B + .25) / .3) * (1 - ease((t - T_W - 1.2) / .8))); y = ty + 34 + duck; ci(fr, 0, -34, 25, SKIN, x, y, s); pg(fr, [(-34, -34), (-30, -62), (0, -76), (30, -62), (34, -34)], (84, 88, 62), x, y, s); pg(fr, [(-36, 0), (36, 0), (30, -18), (-30, -18)], c, x, y, s); cv2.rectangle(fr, (int(x - 60 * s), int(ty + 32)), (int(x + 60 * s), int(ty + 78)), (72, 56, 42), -1)
        else: runner(fr, x - 60 + (t - T_F) * 50, ty + (30 + 34 * (i % 3)) * s, 1.05 * s, c, (t - T_F) * 6 + i * 1.6, 1)
    if k > 0: a = .93 * math.exp(-k * 1.5) * min(1, k / .10); fr = (fr.astype(np.float32) * (1 - a) + np.array([255, 246, 224], np.float32) * a).astype(np.uint8)
    return _push(fr, push, .6)


def melon(t, T_S, push=0.0):
    """a table, a watermelon, and a paper: not one word"""
    fr = grad(H, W, (150, 142, 116), (108, 98, 78)); ty = gyo(.60, .53); cv2.rectangle(fr, (0, ty), (W, H), (124, 84, 54), -1); [cv2.line(fr, (0, y), (W, y), (104, 70, 44), 5) for y in range(ty + 50, H, 90)]; cv2.rectangle(fr, (0, ty), (W, ty + 12), (150, 106, 70), -1); s = 1.25 if not V else 1.0; mx, my = W * (.28 if not V else .32), ty + (230 if not V else 210) * s
    cv2.ellipse(fr, (int(mx), int(my + 6 * s)), (int(235 * s), int(44 * s)), 0, 0, 360, (96, 62, 40), -1, cv2.LINE_AA); cv2.ellipse(fr, (int(mx - 20 * s), int(my - 100 * s)), (int(180 * s), int(140 * s)), 0, 0, 360, (44, 96, 52), -1, cv2.LINE_AA); [cv2.ellipse(fr, (int(mx - 20 * s), int(my - 100 * s)), (int(abs(180 * math.cos(a)) * s), int(140 * s)), 0, 90 if a < 1.57 else -90, 270 if a < 1.57 else 90, (28, 66, 36), int(10 * s), cv2.LINE_AA) for a in (.5, 1.1, 2.0, 2.6)]
    for i in range(3): x, y = mx + (70 + 120 * i) * s, my + (6 + 26 * i) * s; [cv2.ellipse(fr, (int(x), int(y - 70 * s)), (int(q * s), int(q * .92 * s)), 0, 0, 180, c, -1, cv2.LINE_AA) for q, c in ((104, (44, 96, 52)), (94, (226, 232, 200)), (84, (222, 56, 62)))]; [ci(fr, (j - 2) * 28, -52 + 14 * ((j * 2) % 3), 5, (30, 22, 22), x, y, s) for j in range(5)]
    px, py = W * (.72 if not V else .60), ty + (-190 if not V else 330) * s; q = np.array([(px - 170 * s, py), (px + 190 * s, py + 20 * s), (px + 170 * s, py + 440 * s), (px - 210 * s, py + 420 * s)]); cv2.fillPoly(fr, [(q + 10).astype(np.int32)], (84, 56, 36), cv2.LINE_AA); cv2.fillPoly(fr, [q.astype(np.int32)], (238, 230, 208), cv2.LINE_AA); blit(fr, text_spr('СЕКРЕТНО', 'osw', int(52 * s), (180, 40, 36), 700), px, py + 36 * s, 1, 'ct'); [cv2.line(fr, (int(px - 150 * s), int(py + (130 + 34 * i) * s)), (int(px + (130 - 60 * (i % 2)) * s), int(py + (138 + 34 * i) * s)), (120, 114, 100), int(9 * s), cv2.LINE_AA) for i in range(4)]
    a = fade_in(t, T_S + .9, .3); blit(fr, text_spr('25 ЛЕТ · 25 YEARS', 'osw', int(39 * s), (180, 40, 36), 700), px - 12 * s, py + 280 * s, a, 'ct'); u = min(1, max(0, (t - T_S) / 1.4)); m = int(40 * u); p = [(int(px + (-110 + 6 * j) * s), int(py + (376 + 24 * math.sin(j * .8) * math.exp(-j * .03)) * s)) for j in range(m + 1)]
    if m > 1: cv2.polylines(fr, [np.array(p)], False, (30, 52, 150), int(6 * s), cv2.LINE_AA)
    if 0 < u: x, y = p[-1]; li(fr, (0, 0), (90, -150), (36, 40, 52), 13, x, y, s); li(fr, (90, -150), (150, -110), (112, 108, 72), 60, x, y, s); ci(fr, 74, -112, 30, SKIN, x, y, s)
    return _push(fr, push, .5)


def tent(fr, x, y, s, c=(66, 78, 62)): pg(fr, [(-130, 0), (130, 0), (0, -120)], c, x, y, s); pg(fr, [(-26, 0), (26, 0), (0, -92)], mul(c, .5), x, y, s); pg(fr, [(130, 0), (0, -120), (60, -116), (186, -6)], mul(c, .8), x, y, s)


def camp(t, kind, T=0.0, push=0.0):
    """the brigade sleeps in a field; idea = Nelu raises his hand; radar = the last company"""
    gy = gyo(.78, .625); fr = art('csky', lambda: _stars(grad(H, W, (7, 12, 30), (40, 50, 82)), gyo(.78, .625), 300, 44)).copy(); glow = np.zeros_like(fr); s = 1.1 if not V else .92; hills, sun = art('rst', lambda: _strip(False)); _roll(fr, hills[0], 200, gy + 6); _roll(fr, sun[0], 900, gy + 24); cv2.rectangle(fr, (0, gy + 14), (W, H), (26, 34, 32), -1)
    if kind == 'sleep':
        [tent(fr, W * (i + .5) / (6 if not V else 4) + 40 * (j % 2), gy + (60 + 92 * j) * s, (.72 + .22 * j) * s, mul((66, 80, 64), .75 + .15 * j)) for j in range(3) for i in range(6 if not V else 4)]; [blit(fr, text_spr('z', 'hand', int((40 + 14 * j) * s), (170, 190, 220), 700), W * x + 26 * j * s, gy + (yy - 40 * j) * s - 10 * math.sin(t * 1.5 + j), .8, 'cm') for x, yy in ((.22, 10), (.62, 80)) for j in range(3)]
    if kind == 'idea':
        X = W * .5; k = ease((t - T) / .5); ntruck(fr, glow, X + (440 if not V else 270) * s, gy + 100 * s, 1.0 * s, -1, .35); [tent(fr, W * x, gy + 44 * s, .8 * s) for x in ((.08, .24) if not V else (.10,))]; stander(fr, X - 250 * s, gy + 150 * s, 1.18 * s, HAN['col'], 1, HAN['hair'], HAN['legs'], arm=(60, -150), bun=True); [stander(fr, X - (370 + 104 * i) * s, gy + (140 + 10 * (i % 2)) * s, 1.14 * s, CAMO[i], 1, (60, 44, 38), mul(CAMO[i], .7), cap=mul(CAMO[i], .7)) for i in range(3 if not V else 1)]; nelu(fr, X + 20 * s, gy + 156 * s, 1.12 * s, -1, arm=(30, -210 - 96 * k)); fr = light(fr, X - 60 * s, gy + 20 * s, 480 * s, 230 * s, (70, 58, 36), .6)
    if kind == 'radar':
        X = W * (.62 if not V else .58); c = (70, 84, 78); pg(fr, [(-190, -30), (190, -30), (190, -110), (-190, -110)], c, X, gy + 110 * s, s); [ci(fr, q, -20, 26, (18, 20, 22), X, gy + 110 * s, s) for q in (-140, -60, 60, 140)]; li(fr, (0, -110), (0, -210), mul(c, 1.2), 16, X, gy + 110 * s, s); w = math.cos(t * 2.2); pg(fr, [(-120 * w, -214), (120 * w, -206), (120 * w, -306), (-120 * w, -314)], mul(c, 1.5 if w > 0 else 1.1), X, gy + 110 * s, s); q = (t * .7) % 1; [cv2.ellipse(fr, (int(X), int(gy - 150 * s)), (int(560 * ((q + j / 3) % 1) * s),) * 2, 0, 190, 350, mul((110, 220, 140), .7 * (1 - (q + j / 3) % 1)), 3, cv2.LINE_AA) for j in range(3)]; stander(fr, X - 330 * s, gy + 150 * s, 1.25 * s, HAN['col'], 1, HAN['hair'], HAN['legs'], arm=(62, -170), bun=True); [stander(fr, X - (430 + 100 * i) * s, gy + (134 + 12 * (i % 2)) * s, 1.12 * s, CAMO[i], 1, (60, 44, 38), mul(CAMO[i], .7), cap=mul(CAMO[i], .7)) for i in range(3 if not V else 1)]; not V and tank(fr, X + 420 * s, gy + 130 * s, 1.5 * s, 1, (52, 64, 60)); V and tank(fr, X + 300 * s, gy + 170 * s, 1.1 * s, 1, (52, 64, 60))
    return _push(fin(fr, glow, 9), push, .55)


def missile17(t, T, push=0.0):
    """the missile stands up between the trees"""
    fr = art('nwFalse', lambda: _nightwood(False)).copy(); glow = np.zeros_like(fr); gy = gyo(); s = 1.5 if not V else 1.25; cv2.rectangle(fr, (0, gy - 18), (W, H), (24, 34, 30), -1); launcher(fr, glow, W * .52, gy + 80 * s, s, ease((t - T) / 3.2)); fr = light(fr, W * .56, gy - 80 * s, 420 * s, 340 * s, (90, 80, 56), .5); g = fr.mean(2, keepdims=True); fr = (fr * .35 + g * np.array([.62, .86, .72], np.float32)).clip(0, 255).astype(np.uint8); fr[::3] = (fr[::3] * .86).astype(np.uint8); return _push(fr, push, .55)


def _tunnel():
    im = np.zeros((H, W, 3), np.uint8); cx, cy = W / 2, H * (.47 if not V else .52); im[:] = (28, 22, 20); n = 26; a0 = 1.0 if not V else 1.0
    for i in range(n):
        z = 1.0 / (.10 + .045 * (n - i) * (1 + .05 * (n - i))); w, h = (W * .115 * z, H * .15 * z) if not V else (W * .16 * z, H * .068 * z); k = .16 + .84 * (i / n) ** 1.2; c = mul((196, 170, 132), k * (.94 if i % 2 else 1.0)); P_ = [(cx - w, cy + h), (cx - w, cy - h * .25)] + [(cx - w * math.cos(q), cy - h * .25 - h * .85 * math.sin(q)) for q in np.linspace(0, math.pi, 24)] + [(cx + w, cy - h * .25), (cx + w, cy + h)]; cv2.polylines(im, [np.array(P_).astype(np.int32)], False, c, max(3, int(26 * z * .5)), cv2.LINE_AA)
    return im


def cellar(t, push=0.0, truck_=0.0, still=0.0):
    """a street under the ground: barrels, a sign with the name of a wine, people running into the light"""
    cx, cy = W / 2, H * (.47 if not V else .52); hw, hh = (W * .115, H * .15) if not V else (W * .16, H * .068); fr = art('tun17', _tun17).copy(); glow = np.zeros_like(fr); g = lambda z: (1.0 / z)
    Z = [6.5 - .62 * i for i in range(10)]
    for z in Z:                                                         # lamps and barrels, far to near
        k = min(1, 1.15 / z + .16); f = 1.0 / z
        for d in (-1, 1): x = cx + d * hw * 5.2 * f; y = cy + hh * 5.6 * f; r_ = 118 * f * (1.9 if not V else 1.5); cv2.ellipse(fr, (int(x + d * r_ * .3), int(y - r_)), (int(r_ * .92), int(r_)), 0, 0, 360, mul((124, 78, 46), k), -1, cv2.LINE_AA); cv2.ellipse(fr, (int(x + d * r_ * .3), int(y - r_)), (int(r_ * .92), int(r_)), 0, 0, 360, mul((70, 64, 62), k), max(2, int(13 * f)), cv2.LINE_AA); cv2.ellipse(fr, (int(x + d * r_ * .3), int(y - r_)), (int(r_ * .6), int(r_ * .66)), 0, 0, 360, mul((150, 98, 60), k), -1, cv2.LINE_AA)
        x, y = cx, cy - hh * 5.4 * f; cv2.circle(fr, (int(x), int(y)), max(2, int(16 * f)), (255, 232, 180), -1, cv2.LINE_AA); cv2.circle(glow, (int(x), int(y)), int(90 * f) + 2, mul((150, 112, 60), .8), -1)
    n = 22 if not V else 14; r = np.random.default_rng(8); q = []
    for i in range(n): z0 = r.random(); u = (z0 + t * .16 * (1 - still)) % 1; z = 1.15 + 5.4 * u ** 1.3; q.append((z, r.uniform(-.62, .62), i, u))
    for z, xr, i, u in sorted(q, reverse=True): f = 1 / z; k = min(1, 1.2 / z + .2); runner(fr, cx + xr * hw * 5.0 * f, cy + hh * 5.9 * f, 2.05 * f * (1 if not V else .92), mul(CAMO[i % 5], k), t * 9 + i * 1.3 if not still else i, 1 if xr < 0 else -1)
    sx, sy = W * (.79 if not V else .70), H * (.235 if not V else .415); w = 300 if not V else 280; pg(fr, [(-w * .62, -50), (w * .62, -50), (w * .62, 50), (-w * .62, 50)], (30, 74, 150), sx, sy, 1); pg(fr, [(-w * .62 + 8, -42), (w * .62 - 8, -42), (w * .62 - 8, 42), (-w * .62 + 8, 42)], (240, 240, 236), sx, sy, 1); pg(fr, [(-w * .62 + 14, -36), (w * .62 - 14, -36), (w * .62 - 14, 36), (-w * .62 + 14, 36)], (30, 74, 150), sx, sy, 1); blit(fr, text_spr('STR. CABERNET', 'osw', 48, (255, 255, 255), 700), sx, sy, 1, 'cm')
    return _push(fin(fr, glow, 9), push, .5)


def _tun17():
    cx, cy = W / 2, H * (.47 if not V else .52); hw, hh = (W * .115, H * .15) if not V else (W * .16, H * .068); im = np.zeros((H, W, 3), np.uint8); im[:] = (120, 102, 80)
    for i in range(34):                                                  # rings from near to far: rock vault
        f = 1.0 / (.62 + .19 * i); k = max(.12, min(.95, 1.25 * f)); w, h = hw * 7.4 * f, hh * 7.4 * f; P_ = [(cx - w, cy + h * .86), (cx - w, cy - h * .15)] + [(cx - w * math.cos(q), cy - h * .15 - h * .80 * math.sin(q)) for q in np.linspace(0, math.pi, 24)] + [(cx + w, cy - h * .15), (cx + w, cy + h * .86)]; cv2.fillPoly(im, [np.array(P_).astype(np.int32)], mul((188, 160, 124) if i % 2 else (172, 146, 112), k), cv2.LINE_AA); cv2.fillPoly(im, [np.array([(cx - w, cy + h * .86), (cx + w, cy + h * .86), (cx + w * .93, cy + h * .80), (cx - w * .93, cy + h * .80)]).astype(np.int32)], mul((120, 108, 96), k), cv2.LINE_AA)
    r = np.random.default_rng(1); nz = cv2.resize(r.normal(0, 7, (H // 6, W // 6)).astype(np.float32), (W, H)); return (im + nz[..., None]).clip(0, 255).astype(np.uint8)


def door17(t, music=1.0, people=True, push=0.0, far=0.0, dark=0.0):
    """the door of the cellar: a stone gate in a hill; music = how near the truck is"""
    gy = gyo(.80, .635); fr = art('csky2', lambda: _stars(grad(H, W, (7, 12, 30), (40, 50, 82)), gyo(.80, .635), 260, 45)).copy(); glow = np.zeros_like(fr); s = 1.2 if not V else 1.0; X = W * (.70 if not V else .66); p = [(x, int(gy - H * (.10 if not V else .06) - 330 * s * math.exp(-((x - X - 60) / (420 * s)) ** 2))) for x in range(0, W + 20, 16)]; cv2.fillPoly(fr, [np.array(p + [(W, H), (0, H)])], (34, 46, 42), cv2.LINE_AA); cv2.rectangle(fr, (0, gy + 10), (W, H), (40, 42, 42), -1)
    c = (150, 134, 108); pg(fr, [(-190, 0), (190, 0), (190, -250), (120, -310), (-120, -310), (-190, -250)], c, X, gy + 20, s); r = np.random.default_rng(3); [li(fr, (-190, -40 * j), (190, -40 * j), mul(c, .8), 3, X, gy + 20, s) for j in range(1, 7)]; q = [(-118, 0), (-118, -150)] + [(-118 * math.cos(a), -150 - 88 * math.sin(a)) for a in np.linspace(0, math.pi, 16)] + [(118, -150), (118, 0)]; L = 1 - dark; pg(fr, q, mul((255, 206, 130), max(.10, L)), X, gy + 20, s); pg(fr, [(a * .62, b * .8) for a, b in q], mul((214, 160, 96), max(.10, L)), X, gy + 20, s); cv2.ellipse(glow, (int(X), int(gy - 90 * s)), (int(150 * s), int(170 * s)), 0, 0, 360, mul((120, 84, 40), L), -1); blit(fr, text_spr('1969', 'osw', int(34 * s), (90, 78, 60), 700), X, gy + 20 - 282 * s, 1, 'cm') if False else None
    if people:
        for i in range(10 if not V else 7): u = (i / 10 + t * .16) % 1; x = -100 + (X + 60) * u; runner(fr, x, gy + (64 - 40 * u + 16 * (i % 3)) * s, (.92 - .12 * u) * s, mul(CAMO[i % 5], .65 + .35 * u), t * 9 + i * 1.7, 1)
    else: [stander(fr, X + a * s, gy + (50 + 14 * (i % 2)) * s, 1.0 * s, mul(CAMO[i], .8), -1, (60, 44, 38), mul(CAMO[i], .55), cap=mul(CAMO[i], .6), arm=(26, -262) if i == 1 else None) for i, a in enumerate((-250, -160, 170) if not V else (-250, -160))]
    if music > 0: k = .35 + .65 * music; notes(fr, glow, W * .02, gy - (40 + 120 * music) * s, s * (.45 + .9 * music), t, k, 1, n=5)
    return _push(fin(fr, glow, 10), push, .6)


def white17(t, T, push=0.0):
    """three twelve: a second of dark, then white, then grey dust"""
    k = t - T; fr = art('csky', lambda: _stars(grad(H, W, (7, 12, 30), (40, 50, 82)), gyo(.78, .625), 300, 44)).copy(); gy = gyo(.78, .625); hills, sun = art('rst', lambda: _strip(False)); _roll(fr, hills[0], 200, gy + 6); _roll(fr, sun[0], 900, gy + 24); cv2.rectangle(fr, (0, gy + 14), (W, H), (26, 34, 32), -1)
    if k > 0:
        w = min(1, k / .25); sil = np.zeros((H, W), np.float32); m = art('sil', lambda: cv2.GaussianBlur((lambda q: (cv2.fillPoly(q, [np.array([(0, gyo(.78, .625)), (W, gyo(.78, .625)), (W, H), (0, H)])], 1.0), q)[1])(np.zeros((H, W), np.float32)), (0, 0), 3))[..., None]; out = math.exp(-max(0, k - 1.1) * .75); wh = np.array([255, 250, 236], np.float32); gr = art('dust', _dust17).astype(np.float32); tgt = gr * (1 - out) + wh * out; tgt = tgt * (1 - m * .35 * (1 - out)); fr = (fr.astype(np.float32) * (1 - w) + tgt * w).clip(0, 255).astype(np.uint8)
    return _push(fr, push, .5)


def _dust17():
    r = np.random.default_rng(10); n = sum(cv2.resize(r.random((H // q + 2, W // q + 2)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC) * a for q, a in ((420, .5), (200, .3), (90, .2))); return ((np.array([128, 122, 114], np.float32) * (.55 + .7 * n[..., None]))).clip(0, 255).astype(np.uint8)


def _port(dawn):
    im = grad(H, W, (10, 16, 36), (52, 62, 92)) if not dawn else grad(H, W, (84, 104, 142), (246, 186, 140)); y0 = gyo(.70, .60); (not dawn) and _stars(im, y0, 200, 9); r = np.random.default_rng(5); c = (24, 30, 44) if not dawn else (78, 84, 104); s = 1.0 if not V else .8
    for x in (np.array((.10, .24, .87)) if not V else np.array((.88,))) * W: [li(im, (q, 0), (q, -300), c, 13, x, y0, s) for q in (-50, 50)]; li(im, (-150, -300), (280, -300), c, 16, x, y0, s); li(im, (0, -300), (0, -400), c, 12, x, y0, s); li(im, (0, -400), (270, -302), c, 5, x, y0, s); li(im, (0, -400), (-140, -302), c, 5, x, y0, s)
    return im


def shipc(fr, x, y, s, k=1.0, cargo=True):
    pg(fr, [(-520, -90), (520, -90), (450, 0), (-470, 0)], mul((46, 60, 88), k), x, y, s); pg(fr, [(-520, -90), (520, -90), (514, -74), (-516, -74)], mul((190, 70, 56), k), x, y, s); pg(fr, [(-470, -90), (-300, -90), (-300, -270), (-440, -270)], mul((222, 224, 226), k), x, y, s); [pg(fr, [(q, -226), (q + 24, -226), (q + 24, -250), (q, -250)], mul((250, 210, 130), k), x, y, s) for q in (-424, -386, -348)]
    if cargo: r = np.random.default_rng(2); [pg(fr, [(-270 + 118 * i, -92 - 58 * j), (-160 + 118 * i, -92 - 58 * j), (-160 + 118 * i, -146 - 58 * j), (-270 + 118 * i, -146 - 58 * j)], mul(((176, 70, 54), (60, 110, 150), (196, 150, 60), (90, 120, 90))[int(r.integers(4))], k), x, y, s) for i in range(6) for j in range(2 if i not in (3, 4) else 0)]


def crane17(t, kind, T=0.0, push=0.0):
    """Mihai in his crane; glow = the night turns white in the north; truck = the last load; gone = the ship leaves"""
    dawn = kind != 'glow'; fr = art('port%d' % dawn, lambda: _port(dawn)).copy(); glow = np.zeros_like(fr); y0 = gyo(.70, .60); s = 1.0 if not V else .78
    if kind == 'glow':
        k = t - T; a = min(1, max(0, k) / .5) * (.35 + .65 * math.exp(-max(0, k - 1.2) * .35)); X = W * (.60 if not V else .52)
        if a > .01: m = art('gl', lambda: cv2.GaussianBlur(cv2.ellipse(np.zeros((H // 4, W // 4), np.float32), (int(W * (.60 if not V else .52) / 4), int(gyo(.70, .60) / 4)), (int(W * .16), int(H * (.13 if not V else .07))), 0, 0, 360, 1.0, -1), (0, 0), 46)); m = cv2.resize(m, (W, H))[..., None]; m[y0:] *= .4; fr = (fr.astype(np.float32) * (1 + .5 * a) + m * np.array([250, 240, 214], np.float32) * a * .85).clip(0, 255).astype(np.uint8)
    _s = fr[y0:].copy(); _sea(fr, y0, t, (28, 42, 66) if not dawn else (120, 128, 150), (8, 14, 28) if not dawn else (52, 66, 96)); 
    if kind == 'glow' and t > T: a = min(1, (t - T) / .5) * (.35 + .65 * math.exp(-max(0, t - T - 1.2) * .35)); fr[y0:] = (fr[y0:].astype(np.float32) * (1 + 1.3 * a) + 26 * a).clip(0, 255).astype(np.uint8)
    if kind == 'glow':
        cx, cy = W * (.24 if not V else .30), H * (1.0 if not V else .72); z = 1.5 if not V else 1.05; c = (20, 24, 32); pg(fr, [(-420, 0), (330, 0), (330, -70), (-420, -70)], c, cx, cy, z); li(fr, (310, -70), (310, -640), c, 26, cx, cy, z); li(fr, (-420, -640), (320, -640), c, 40, cx, cy, z); li(fr, (-300, -70), (-300, -640), c, 26, cx, cy, z); li(fr, (310, -330), (-300, -640), c, 8, cx, cy, z) if False else None; stander(fr, cx - 30 * z, cy - 40 * z, 1.75 * z, (46, 66, 92), 1, (60, 56, 58), (24, 28, 38), arm=(62, -170)); li(fr, (90, -70), (90, -190), (60, 66, 76), 12, cx, cy, z); ci(fr, 90, -198, 14, (190, 60, 50), cx, cy, z); V and cv2.rectangle(fr, (0, int(cy) - 4), (W, H), (14, 18, 26), -1)
    else:
        sx = W * (.56 if not V else .50); y = y0 + 90 * s; u = ease((t - T) / 4.5) if kind == 'truck' else 1.0; off = 0 if kind == 'truck' else 80 + 46 * (t - T); shipc(fr, sx + off, y, 1.12 * s if kind == 'truck' else 1.05 * s, 1.0); dx = sx + off + 150 * s; hy = y - (100 + (1 - u) * (330 if not V else 330)) * s * 1.0
        if kind == 'truck': top = H * (.0); [li(fr, (q, 0), (0, -150), (40, 44, 54), 5, dx, hy - 180 * s, s) for q in (-140, 150)]; cv2.line(fr, (int(dx), int(top)), (int(dx), int(hy - 330 * s)), (40, 44, 54), 7, cv2.LINE_AA); pg(fr, [(-26, 0), (26, 0), (26, -34), (-26, -34)], (230, 170, 50), dx, hy - 322 * s, s)
        icetruck(fr, glow, dx, hy, .62 * s, 1, 0, sign=True); q = gyo(.90, .72)
        if kind == 'truck': cv2.rectangle(fr, (0, q), (W, H), (70, 72, 82), -1); cv2.rectangle(fr, (0, q), (W, q + 12), (214, 170, 60), -1)
    return _push(fin(fr, glow, 9), push, .5)


def ash17(t, kind, T=0.0, push=0.0):
    """four in the morning: door = grey outside; ditch = the truck; twelve = eleven people and one empty place"""
    fr = (art('dust', _dust17) * .92).astype(np.uint8).copy(); gy = gyo(.80, .635); glow = np.zeros_like(fr); s = 1.2 if not V else .98; r = np.random.default_rng(33); p = [(x, int(gy - 24 - 16 * math.sin(x * .01) - 9 * math.sin(x * .031))) for x in range(0, W + 20, 20)]; cv2.fillPoly(fr, [np.array(p + [(W, H), (0, H)])], (88, 84, 80), cv2.LINE_AA)
    for i in range(24): x = W * i / 23; li(fr, (0, 0), (12 * (r.random() - .2), -40 - 50 * r.random()), (62, 58, 54), 7, x, gy - 10, s)
    G = (150, 146, 140)
    if kind == 'far': X = W * (.70 if not V else .66); im = np.zeros_like(fr); notes(fr, glow, X - 40 * s, gy - 170 * s, .9 * s, t * .6, fade_in(t, T, .8), -1, (236, 220, 180), 5, wob=1.0); pg(fr, [(-90, 0), (60, -30), (90, 10), (-70, 40)], (120, 116, 112), X, gy - 10, s * .7); [stander(fr, W * a, gy + 130 * s, 1.15 * s, mul(CAMO[i], .7), 1, (60, 50, 46), mul(CAMO[i], .5), cap=mul(CAMO[i], .55)) for i, a in enumerate((.12, .20, .30) if not V else (.12, .30))]
    if kind == 'ditch':
        X = W * (.54 if not V else .52); sp = art('tilt', lambda: _tilt(1.15 * (1.2 if not V else .98))); blit(fr, sp, X, gy + 150 * s, 1, 'cb') if False else None; h, w = sp.shape[:2]; x0, y0 = int(X - w / 2), int(gy + 120 * s - h * .80); sp = sp[:max(1, min(h, H - y0))]; h = sp.shape[0]; a = sp[..., 3:4].astype(np.float32) / 255; x1, x2 = max(0, x0), min(W, x0 + w); fr[y0:y0 + h, x1:x2] = (fr[y0:y0 + h, x1:x2] * (1 - a[:, x1 - x0:x2 - x0]) + sp[:, x1 - x0:x2 - x0, :3] * a[:, x1 - x0:x2 - x0]).astype(np.uint8); pg(fr, [(-W, 70), (-300, 60), (-180, 120), (200, 130), (330, 60), (W, 50), (W, H), (-W, H)], (74, 70, 66), X, gy + 10 * s, s if s < 1 else 1); notes(fr, glow, X - 150 * s, gy - 260 * s, s, t * .6, 1, -1, (236, 220, 180), 5, wob=1.0)
    if kind == 'twelve':
        n = 13; k = fade_in(t, T, .5)
        for i in range(n):
            x, yy, z = (W * (.08 + .070 * i), gy + 110 * s, 1.0 * s) if not V else (W * (.10 + .133 * (i % 7) + .06 * (i // 7)), gy + (-170 + 215 * (i // 7)) * s, .76 * s)
            if i == 8:
                q = [(-24, 0), (-34, -210), (-18, -238), (-26, -284), (4, -300), (32, -280), (22, -238), (34, -208), (24, 0), (-24, 0)]; [li(fr, (a[0] + (b[0] - a[0]) * j / 6, a[1] + (b[1] - a[1]) * j / 6), (a[0] + (b[0] - a[0]) * (j + .5) / 6, a[1] + (b[1] - a[1]) * (j + .5) / 6), (250, 236, 200), 6, x, yy, z) for a, b in zip(q, q[1:]) for j in range(6)] if k > .3 else None; cv2.ellipse(glow, (int(x), int(yy - 150 * z)), (int(60 * z), int(170 * z)), 0, 0, 360, mul((90, 76, 44), k), -1); continue
            if i == 0: nelu(fr, x, yy, z, 1)
            elif i == 7: stander(fr, x, yy, z, (236, 236, 232), 1, (60, 44, 38), (90, 92, 100), arm=None, cap=(244, 244, 240))
            else: stander(fr, x, yy, z, mul(CAMO[i % 5], .95), 1, (60, 44, 38), mul(CAMO[i % 5], .65), cap=mul(CAMO[i % 5], .7))
    fr = _push(fin(fr, glow, 9), push, .55); r = np.random.default_rng(4)
    for _ in range(90): x = (W * r.random() + 30 * math.sin(t * .4 + _)) % W; y = (H * r.random() + t * (26 + 40 * r.random())) % H; cv2.circle(fr, (int(x), int(y)), 1 + int(3 * r.random()), (196, 192, 186), -1, cv2.LINE_AA)
    return fr


def _tilt(z):
    m = 760; a = np.zeros((m, m, 3), np.uint8); g = np.zeros_like(a); ntruck(a, g, m / 2, m * .72, z, 1, 0, back=1.0, dirt=1.0); b = np.full((m, m, 3), 255, np.uint8); ntruck(b, g, m / 2, m * .72, z, 1, 0, back=1.0, dirt=1.0); al = 255 - np.abs(b.astype(int) - a.astype(int)).max(2); n_ = np.random.default_rng(5); q = cv2.resize(n_.random((m // 26 + 1, m // 26 + 1)).astype(np.float32), (m, m), interpolation=cv2.INTER_CUBIC)[..., None]; q = np.clip((q - .35) * 2.2, 0, 1) * .75; a = ((a.astype(np.float32) * .8 + 14) * (1 - q) + np.array([104, 98, 90], np.float32) * q).clip(0, 255).astype(np.uint8); im = np.dstack([a, al.clip(0, 255).astype(np.uint8)]); return cv2.warpAffine(im, cv2.getRotationMatrix2D((m / 2, m * .6), 13, 1), (m, m), flags=cv2.INTER_LINEAR)


def cal17(t, T, push=0.0):
    """the same date, ninety-six years later"""
    fr = grad(H, W, (44, 40, 44), (22, 20, 26)); u = ease((t - T) / .7); w, h = (620, 640) if not V else (760, 760); X, Y = W * .5 if V else W * .60, H * (.50 if not V else .50); x0, y0 = int(X - w / 2), int(Y - h / 2)
    cv2.rectangle(fr, (x0 + 14, y0 + 18), (x0 + w + 14, y0 + h + 18), (12, 11, 14), -1)
    def page(y, paper, ink): 
        im = np.zeros((h, w, 3), np.uint8); im[:] = paper; cv2.rectangle(im, (0, 0), (w, 120), (186, 40, 36), -1); blit_(im, text_spr('ИЮНЬ · JUNE', 'osw', 62, (255, 255, 255), 700), w // 2, 18); blit_(im, text_spr('28', 'osw', 330 if not V else 420, ink, 700), w // 2, 110 if not V else 116); blit_(im, text_spr(y, 'osw', 84, (186, 40, 36), 700), w // 2, h - 128); return im
    old, new = art('cp0', lambda: page('1940', (226, 206, 166), (70, 58, 46))), art('cp1', lambda: page('2036', (240, 240, 238), (26, 30, 40))); fr[y0:y0 + h, x0:x0 + w] = new if u > 0 else old
    if 0 < u < 1: q = cv2.warpPerspective(old, cv2.getPerspectiveTransform(np.float32([(0, 0), (w, 0), (w, h), (0, h)]), np.float32([(0, 0), (w, 0), (w - 60 * u, max(8, h * (1 - u))), (60 * u, max(8, h * (1 - u)))])), (w, h)); m = q.max(2, keepdims=True) > 0; r = fr[y0:y0 + h, x0:x0 + w]; fr[y0:y0 + h, x0:x0 + w] = np.where(m, (q * (1 - .4 * u)).astype(np.uint8), r)
    [cv2.circle(fr, (int(x0 + w * (i + .5) / 8), y0 - 2), 15, (150, 154, 162), 6, cv2.LINE_AA) for i in range(8)]; return _push(fr, push, .5)


def dots17(t, T, push=0.0):
    """4,000 people, one light each; 871 go out"""
    fr = grad(H, W, (14, 18, 32), (8, 10, 18)); glow = np.zeros_like(fr); nx, ny = (100, 40) if not V else (80, 50); x0, y0, sx, sy = (190, 330, 15.5, 15.0) if not V else (82, 740, 11.6, 10.6); s = art('dt', lambda: np.random.default_rng(871).permutation(4000)); u = ease((t - T) / 2.6); off = int(871 * u); a0 = int(4000 * min(1, .25 + (t - S('n49') + .2) / 1.6))
    for i in range(4000):
        q = divmod(i, nx)
        if i > a0: break
        dead = s[i] < off; c = (52, 56, 70) if dead else (255, 214, 130); x, y = int(x0 + sx * q[1]), int(y0 + sy * q[0]); cv2.circle(fr, (x, y), 4 if not V else 3, c, -1, cv2.LINE_AA); (not dead and i % 3 == 0) and cv2.circle(glow, (x, y), 9, (70, 50, 20), -1)
    return _push(fin(fr, glow, 5), push * .5, .5)


# ================================================================== drawn scenes of episode 18: the base in the snow, the weatherman, the chess board, the cook of 1944, the war game, the three bears, the kitchen in Constanța, the letter of 1939, the port and the scale
CHD = 11.0      # seconds from the first answer to the end of the game (set in places18.py)
PARK = ((70, 96, 122), (92, 104, 84), (112, 96, 78), (84, 92, 112), (120, 78, 66)); SNOW, SNSH, BEARC = (230, 237, 246), (178, 198, 224), (236, 222, 184)


def _fnt(size): return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', size)


def _bust18(kind):
    im = np.zeros((1120, 840, 3), np.uint8); m = np.zeros((1120, 840, 3), np.uint8); sk = {'semyon': (214, 164, 136), 'femke': (228, 184, 158), 'mihai': (208, 162, 132)}.get(kind, SKIN)
    def g(q, c): pg(im, q, c, 0, 0, 2); pg(m, q, (255, 255, 255), 0, 0, 2)
    def c_(a, b, r, c): ci(im, a, b, r, c, 0, 0, 2); ci(m, a, b, r, (255, 255, 255), 0, 0, 2)
    def l_(a, b, c, w): li(im, a, b, c, w, 0, 0, 2); li(m, a, b, (255, 255, 255), w, 0, 0, 2)
    coat = dict(semyon=(158, 58, 52), komm=(74, 88, 78), femke=(242, 120, 34), mihai=(62, 84, 108), minister=(44, 50, 66))[kind]
    g([(80, 560), (92, 340), (142, 280), (244, 280), (296, 340), (312, 560)], coat); g([(262, 340), (396, 446), (386, 488), (244, 424)], mul(coat, .82)); c_(396, 458, 24, sk); g([(172, 240), (228, 240), (232, 292), (168, 292)], mul(sk, .92)); c_(200, 192, 62, sk); g([(256, 186), (274, 206), (256, 212)], sk)
    if kind == 'semyon':
        g([(146, 214), (262, 220), (258, 262), (226, 290), (180, 286), (152, 254)], (206, 206, 210)); g([(214, 218), (262, 214), (268, 230), (214, 236)], (224, 224, 228)); g([(130, 178), (134, 128), (172, 98), (232, 98), (264, 130), (270, 172)], (52, 92, 128)); g([(126, 160), (272, 154), (274, 182), (126, 188)], (232, 226, 210)); c_(200, 92, 20, (232, 226, 210)); g([(140, 278), (252, 278), (246, 312), (146, 312)], mul(coat, .78))
        for q in range(5): [g([(100 + 34 * j + (17 if q % 2 else 0), 340 + 40 * q), (110 + 34 * j + (17 if q % 2 else 0), 330 + 40 * q), (120 + 34 * j + (17 if q % 2 else 0), 340 + 40 * q), (110 + 34 * j + (17 if q % 2 else 0), 350 + 40 * q)], (232, 226, 210)) for j in range(6)]
    if kind == 'komm':
        g([(124, 180), (128, 118), (170, 92), (236, 92), (270, 118), (276, 176)], (96, 90, 84)); g([(126, 140), (272, 140), (274, 184), (124, 188)], (126, 118, 108)); c_(236, 150, 10, (200, 40, 36)); g([(128, 176), (152, 180), (156, 240), (138, 246)], (112, 104, 96)); g([(96, 330), (148, 284), (164, 300), (116, 346)], (150, 160, 120)); g([(170, 286), (200, 316), (234, 286), (226, 340), (180, 340)], (150, 156, 130)); g([(194, 306), (210, 306), (212, 380), (202, 392), (192, 380)], (40, 46, 34)); l_((222, 184), (262, 180), (60, 48, 42), 7)
    if kind == 'femke':
        g([(134, 226), (128, 150), (170, 106), (240, 108), (266, 156), (220, 150), (178, 170), (166, 236), (172, 300), (140, 306)], (226, 190, 110)); g([(120, 158), (130, 112), (170, 84), (236, 84), (270, 116), (290, 150), (290, 162), (120, 166)], (246, 246, 244)); [g([(92, 400 + 80 * q), (302, 400 + 80 * q), (304, 426 + 80 * q), (90, 426 + 80 * q)], (236, 240, 214)) for q in range(2)]; g([(130, 292), (156, 282), (150, 560), (122, 560)], (236, 240, 214)); g([(238, 282), (262, 296), (274, 560), (246, 560)], (236, 240, 214))
    if kind == 'mihai':
        g([(214, 214), (264, 210), (272, 228), (238, 236), (212, 232)], (150, 146, 144)); g([(136, 200), (134, 170), (156, 160), (160, 214), (148, 226)], (140, 136, 136)); g([(128, 172), (136, 128), (176, 108), (240, 110), (268, 140), (304, 166), (300, 176), (128, 178)], (52, 56, 66)); g([(158, 280), (200, 324), (240, 280)], (214, 208, 190))
    if kind == 'minister':
        g([(136, 206), (130, 146), (172, 110), (238, 112), (264, 152), (200, 146), (170, 176), (160, 216)], (58, 46, 42)); g([(166, 282), (202, 362), (238, 282)], (232, 234, 238)); g([(194, 300), (212, 300), (214, 372), (203, 384), (192, 372)], (60, 90, 160)); r = np.random.default_rng(3)
        for _ in range(170): a, b = 90 + 210 * r.random(), 285 + 270 * r.random() ** 1.7; w = abs(a - 195) < (105 if b > 340 else 60); w and c_(a, b, 1.5 + 4.5 * r.random(), (168, 164, 160))
        [c_(150 + 100 * r.random(), 118 + 24 * r.random(), 3, (168, 164, 160)) for _ in range(16)]
    return np.dstack([im, m[..., 0]])


for _k in ('semyon', 'komm', 'femke', 'mihai', 'minister'): art('B' + _k, lambda: _bust18(_k))


# ---- outside, in the snow
def _arctic():
    gy = gyo(.66, .56); im = grad(H, W, (112, 164, 210), (226, 234, 240)); im = light(im, W * .80, gy - H * .10, W * .22, W * .22, (255, 226, 170), .16); cv2.circle(im, (int(W * .80), int(gy - H * .085)), 34, (255, 248, 226), -1, cv2.LINE_AA); r = np.random.default_rng(8)
    for q, c, a in ((0, (186, 204, 224), .11), (1, (206, 220, 236), .065)): p = [(x, int(gy - H * a * (.55 + .30 * math.sin(x * .0042 + q * 2) + .20 * math.sin(x * .011 + q)))) for x in range(0, W + 20, 20)]; cv2.fillPoly(im, [np.array(p + [(W, H), (0, H)])], c, cv2.LINE_AA)
    im[gy:] = grad(H - gy, W, (214, 226, 240), (240, 244, 250))
    for _ in range(90): u = r.random() ** 1.5; y = gy + 6 + (H - gy) * u; x = W * r.random(); w = 30 + 220 * u * r.random(); cv2.line(im, (int(x), int(y)), (int(x + w), int(y - 3)), (196, 212, 232), 2, cv2.LINE_AA)
    return im


def trefoil(fr, glow, x, y, s, flagt=0.0):
    """the base: three wings in white, blue and red, a glass dome in the middle"""
    W_h, B_, R_c = (240, 242, 246), (48, 92, 178), (204, 52, 46)
    pg(fr, [(-480, 6), (480, 6), (430, 24), (-420, 24)], SNSH, x, y, s); [pg(fr, [(q - 7, 0), (q + 7, 0), (q + 7, -44), (q - 7, -44)], (86, 96, 112), x, y, s) for q in range(-430, 431, 72)]
    for d in (-1, 1):
        for a0, a1, c in ((0, 1, W_h), (.34, .67, B_), (.67, 1, R_c)): h = lambda u, v: -186 + 146 * v + 10 * u * (1 - v); pg(fr, [(60, h(0, a0)), (450, h(1, a0)), (450, h(1, a1)), (60, h(0, a1))], mul(c, .92 if d < 0 else 1), x, y, s, d)
        [pg(fr, [(q, -168), (q + 26, -168), (q + 26, -146), (q, -146)], (60, 80, 104), x, y, s, d) for q in range(150, 430, 46)]
    pg(fr, [(-128, -30), (128, -30), (150, -210), (-150, -210)], W_h, x, y, s); pg(fr, [(-136, -90), (136, -90), (143, -148), (-143, -148)], B_, x, y, s); pg(fr, [(-128, -30), (128, -30), (136, -90), (-136, -90)], R_c, x, y, s); [pg(fr, [(q, -196), (q + 32, -196), (q + 32, -164), (q, -164)], (255, 226, 160), x, y, s) for q in range(-122, 110, 48)]
    cv2.ellipse(fr, (int(x), int(y - 210 * s)), (int(104 * s), int(70 * s)), 0, 180, 360, (120, 156, 186), -1, cv2.LINE_AA); [cv2.ellipse(fr, (int(x), int(y - 210 * s)), (int(104 * s * abs(math.cos(q))), int(70 * s)), 0, 180, 360, (220, 232, 242), 3, cv2.LINE_AA) for q in (0, .7, 1.1)]; li(fr, (0, -280), (0, -400), (90, 98, 112), 8, x, y, s); rusflag(fr, int(x), int(y - 400 * s), .55 * s, flagt)
    li(fr, (-330, -186), (-330, -330), (90, 98, 112), 10, x, y, s); [pg(fr, [(-330, -318), (-330 + dd * 58, -346), (-330 + dd * 58, -290)], (120, 128, 140), x, y, s) for dd in (-1, 1)]


def skidoo(fr, x, y, s, c, t, i=0, d=1, two=False, spray=1.0):
    y = y + 5 * s * math.sin(t * 13 + i * 2.1); r = np.random.default_rng(int(t * 30) * 31 + i)
    if spray: [ci(fr, -150 - 190 * r.random(), -6 - 86 * r.random(), 7 + 17 * r.random(), (250, 252, 255), x, y, s, d) for _ in range(9)]
    pg(fr, [(-130, 0), (20, 0), (34, -20), (-120, -26)], (38, 42, 52), x, y, s, d); li(fr, (40, -2), (150, -4), (60, 66, 78), 9, x, y, s, d); li(fr, (150, -4), (168, -20), (60, 66, 78), 9, x, y, s, d); li(fr, (70, -40), (110, -6), (60, 66, 78), 8, x, y, s, d); pg(fr, [(-124, -26), (10, -24), (120, -34), (96, -76), (44, -94), (20, -58), (-118, -58)], c, x, y, s, d); pg(fr, [(44, -94), (60, -126), (74, -124), (84, -80)], (170, 200, 222), x, y, s, d)
    for q in ((0, -62) if two else (0,)):
        p = PARK[(i + (2 if q else 0)) % 5]; li(fr, (-28 + q, -64), (24 + q, -72), mul(p, .55), 24, x, y, s, d); li(fr, (24 + q, -72), (30 + q, -30), mul(p, .5), 20, x, y, s, d); pg(fr, [(-52 + q, -62), (-42 + q, -156), (-14 + q, -174), (16 + q, -156), (0 + q, -62)], p, x, y, s, d); li(fr, (-6 + q, -148), (52 + q, -104), mul(p, .8), 16, x, y, s, d); ci(fr, 0 + q, -192, 25, mul(p, .74), x, y, s, d); ci(fr, 10 + q, -190, 16, SKIN, x, y, s, d); li(fr, (4 + q, -196), (26 + q, -196), (30, 34, 44), 9, x, y, s, d)


def bear(fr, x, y, s, d=1, ph=0.0, c=BEARC, run=0.0, up=0.0):
    k = mul(c, .84); b = 14 * run
    for i, q in enumerate((-78, -48, 44, 76)): z = math.sin(ph + i * 1.7) * (8 + 22 * run); li(fr, (q, -64), (q + z, 0), k if i % 2 else c, 30, x, y, s, d)
    cv2.ellipse(fr, (int(x), int(y - 96 * s)), (int(120 * s), int(56 * s)), 0, 0, 360, c, -1, cv2.LINE_AA); pg(fr, [(70, -140), (118, -152 - 40 * up), (150, -120 - 40 * up), (90, -76)], c, x, y, s, d); hx, hy = 140, -138 - 44 * up; ci(fr, hx, hy, 34, c, x, y, s, d); pg(fr, [(hx + 14, hy - 20), (hx + 62, hy + 2), (hx + 58, hy + 18), (hx + 8, hy + 28)], c, x, y, s, d); ci(fr, hx + 60, hy + 5, 7, (30, 28, 30), x, y, s, d); ci(fr, hx + 22, hy - 8, 4.5, (30, 28, 30), x, y, s, d); ci(fr, hx - 14, hy - 30, 11, k, x, y, s, d); cv2.ellipse(fr, (int(x), int(y + 4 * s)), (int(140 * s), int(11 * s)), 0, 0, 360, SNSH, -1, cv2.LINE_AA) if False else None


def back_(fr, x, y, s, c):
    """a person in a winter coat, seen from behind"""
    pg(fr, [(-24, 0), (-22, -80), (22, -80), (24, 0), (5, 0), (0, -60), (-5, 0)], mul(c, .5), x, y, s); pg(fr, [(-36, -66), (-40, -170), (-22, -206), (22, -206), (40, -170), (36, -66)], c, x, y, s); [li(fr, (dd * 34, -186), (dd * 46, -96), mul(c, .82), 17, x, y, s) for dd in (-1, 1)]; ci(fr, 0, -224, 27, mul(c, .8), x, y, s); ci(fr, 0, -224, 27, mul(c, .8), x, y, s)


def ice18(t, kind='wide', push=0.0, T=0.0):
    fr = art('arc', _arctic).copy(); glow = np.zeros_like(fr); gy = gyo(.66, .56); s = 1.05 if not V else .74; bx, by = (W * .40, gy + 90) if not V else (W * .50, gy + 70)
    if kind == 'ride': bx = W * (.24 if not V else .34)
    trefoil(fr, glow, bx, by, s if kind != 'ride' else .8 * s, t)
    r = np.random.default_rng(2)
    if kind == 'ride':
        sp = 330 * (1 if not V else .7)
        for row, (yy, z) in enumerate(((.10, .50), (.17, .72), (.27, 1.02)) if not V else ((.045, .44), (.085, .60), (.135, .80))):
            n = 6 if not V else 5; w = W + 700
            for i in range(n): x = (i * w / n + 190 * row + 60 * r.random() + t * sp * (.8 + .4 * row)) % w - 340; skidoo(fr, x, gy + H * yy, z, ((206, 60, 48), (52, 96, 176), (236, 180, 60))[(i + row) % 3], t, i + row * 7, 1, (i + row) % 2 == 0)
    if kind == 'two':
        u = (t - T) * (190 if not V else 100); skidoo(fr, bx + 250 * s + u * .9, gy + H * (.17 if not V else .09), 1.0 if not V else .74, (52, 96, 176), t, 3, 1, True)
        for i in range(26): ci(fr, 0, 0, 4, (168, 188, 214), bx + 250 * s + u * .9 * i / 26, gy + H * (.172 if not V else .092))
    if kind == 'wide':
        for i in range(3): x = W * (.70 + .07 * i) if not V else W * (.30 + .22 * i); stander(fr, x, gy + H * (.23 if not V else .13), .72, PARK[i], (1, -1, 1)[i], mul(PARK[i], .74), mul(PARK[i], .5))
    for i in range(70): x = (W * r.random() + t * (40 + 60 * r.random())) % W; y = (H * r.random() + t * (24 + 40 * r.random())) % H; cv2.circle(fr, (int(x), int(y)), 1 + int(2.6 * r.random()), (252, 253, 255), -1, cv2.LINE_AA)
    return _push(fin(fr, glow, 8), push, .56)


def sat18(t, T0, T1, T2, push=0.0):
    """from space: the base like a clover, the dots drive to the old station; at T2 two more"""
    im = art('sat', _sat); fr = im.copy(); glow = np.zeros_like(fr); (bx, by), (ox, oy) = satp(); r = np.random.default_rng(18); u = min(1, max(0, (t - T0) / max(.5, T1 - T0)))
    for i in range(150):
        a, b, q = r.normal() * 46, r.normal() * 34, r.random(); k = min(1, max(0, u * 1.35 - .35 * q)) if i < 148 else min(1, max(0, (t - T2) / 1.6)) * .30
        if i >= 148 and t < T2: continue
        k = ease(k); x = bx + (ox + a - bx) * k; y = by + (oy + b - by) * k + 60 * math.sin(k * math.pi) * (q - .5) + 40 * math.sin(k * math.pi); c = (214, 40, 34) if i < 148 else (235, 140, 20); cv2.circle(fr, (int(x), int(y)), 5 if i < 148 else 9, c, -1, cv2.LINE_AA)
        if i >= 148: cv2.circle(fr, (int(x), int(y)), int(18 + 14 * ((t * 1.4) % 1)), c, 3, cv2.LINE_AA)
    fr = _push(fr, push, .5); m = 60; c = (40, 52, 74); L = 70; q = [(m, H * .13 if V else m + 40), (W - m, H * .13 if V else m + 40), (m, H - (H * .335 if V else m + 40)), (W - m, H - (H * .335 if V else m + 40))]
    [(cv2.line(fr, (int(a), int(b)), (int(a + dx * L), int(b)), c, 4), cv2.line(fr, (int(a), int(b)), (int(a), int(b + dy * L)), c, 4)) for (a, b), dx, dy in zip(q, (1, -1, 1, -1), (1, 1, -1, -1))]; return fr


def satp(): return ((W * .24, H * .50), (W * .64, H * .74)) if not V else ((W * .28, H * .565), (W * .74, H * .475))


def _sat():
    r = np.random.default_rng(4); n = sum(cv2.resize(r.random((H // q + 2, W // q + 2)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC) * a for q, a in ((340, .5), (120, .3), (40, .2)))[..., None]; im = (np.array([208, 220, 236], np.float32) * (.84 + .28 * n)).clip(0, 255).astype(np.uint8); (bx, by), (ox, oy) = satp(); p = [(x, int(H * (.24 if not V else .30) + 40 * math.sin(x * .006) + 22 * math.sin(x * .019))) for x in range(0, W + 20, 20)]; cv2.fillPoly(im, [np.array(p + [(W, 0), (0, 0)])], (44, 66, 96), cv2.LINE_AA)
    for _ in range(46): x, y = W * r.random(), H * (.20 if not V else .27) * r.random(); cv2.ellipse(im, (int(x), int(y)), (int(10 + 44 * r.random()), int(6 + 18 * r.random())), int(180 * r.random()), 0, 360, (222, 232, 242), -1, cv2.LINE_AA)
    cv2.line(im, (int(bx - 260), int(by + 150)), (int(bx + 330), int(by + 220)), (150, 158, 170), 26, cv2.LINE_AA); cv2.line(im, (int(bx - 240), int(by + 152)), (int(bx + 310), int(by + 218)), (240, 240, 240), 2, cv2.LINE_AA)
    for a, c in ((-90, (240, 242, 246)), (30, (48, 92, 178)), (150, (204, 52, 46))): q = math.radians(a); e = (int(bx + 62 * math.cos(q)), int(by + 62 * math.sin(q))); cv2.line(im, (int(bx + 6), int(by + 10)), (e[0] + 6, e[1] + 10), (150, 168, 194), 40, cv2.LINE_AA); cv2.line(im, (int(bx), int(by)), e, c, 38, cv2.LINE_AA)
    cv2.circle(im, (int(bx), int(by)), 26, (120, 156, 186), -1, cv2.LINE_AA); [pg(im, [(-34, -14), (34, -14), (34, 14), (-34, 14)], (110, 92, 74), ox + a, oy + b, z) for a, b, z in ((-110, -60, 1), (-60, -96, .7), (96, 70, .8))]; return im


# ---- the old German station
def _ruin(im, x, y, s):
    c = (104, 82, 62); pg(im, [(-200, 0), (190, 0), (190, -110), (110, -96), (60, -150), (-200, -138)], c, x, y, s); [li(im, (-200, -26 * q), (190, -26 * q), mul(c, .7), 4, x, y, s) for q in range(1, 5)]; pg(im, [(-70, 0), (-10, 0), (-10, -92), (-70, -92)], (40, 34, 32), x, y, s); pg(im, [(60, -44), (120, -44), (120, -88), (60, -88)], (40, 34, 32), x, y, s); pg(im, [(-230, -132), (-40, -206), (74, -146), (60, -138), (-40, -184), (-214, -120)], mul(c, .8), x, y, s); li(im, (250, 10), (236, -330), (84, 70, 58), 11, x, y, s); [li(im, (238, -316 + 60 * q), (300 - 30 * q, -300 + 60 * q), (84, 70, 58), 7, x, y, s) for q in range(2)]; pg(im, [(-240, 6), (230, 6), (200, -16), (120, -4), (20, -18), (-90, -4), (-200, -20)], SNOW, x, y, s)
    [pg(im, [(a - 20, 14), (a + 20, 14), (a + 20, -34), (a - 20, -34)], (92, 60, 44), x, y, s) for a in (-280, -236)]


def old18(t, kind='look', push=0.0, T=0.0):
    fr = art('arc', _arctic).copy(); glow = np.zeros_like(fr); gy = gyo(.66, .56); s = 1.0 if not V else .72; r = np.random.default_rng(6)
    if kind in ('look', 'talk'):
        _ruin(fr, W * (.24 if not V else .32), gy + 60 * s, 1.25 * s)
        if kind == 'look':
            sw = 1 if (t * .55) % 2 < 1 else -1
            for row, (yy, z) in enumerate(((.07, .52), (.13, .68), (.215, .92)) if not V else ((.035, .40), (.07, .52), (.115, .68))):
                n = (22, 17, 12)[row] if not V else (13, 10, 7)[row]
                for i in range(n): x = W * (.04 + .94 * (i + .5 * (row % 2)) / n) + 16 * r.normal(); q = r.random(); d = sw if q < .72 else -sw; p = PARK[(i * 3 + row) % 5]; (row == 0 and x < W * .42) or stander(fr, x, gy + H * yy, z, p, d, mul(p, .74), mul(p, .5), arm=(38, -268) if q > .86 else None)
        else:
            for x, k, d in ((.42, 'komm', 1), (.80, 'semyon', -1)) if not V else ((.23, 'komm', 1), (.79, 'semyon', -1)): bust(fr, k, W * x, H * (.99 if not V else .665), H * (.78 if not V else .285), d)
    if kind in ('bears', 'run'):
        cv2.rectangle(fr, (0, gy - 4), (W, gy + 30), (92, 130, 168), -1); [cv2.ellipse(fr, (int((W * r.random())), int(gy + 14)), (int(30 + 90 * r.random()), 9), 0, 0, 360, (236, 242, 248), -1, cv2.LINE_AA) for _ in range(12)]
        k = fade_in(t, T, .4) if kind == 'bears' else 1; run = 1.0 if kind == 'run' else 0.0; X = W * (.42 if not V else .46) + (0 if not run else (t - T) * 150); y = gy + H * (.20 if not V else .115); z = 1.5 if not V else 1.02; ph = t * (3 if not run else 14); X += 14 * (t - T) if not run else 0; bear(fr, X, y, z, 1, ph, run=run, up=0 if run else .5 + .5 * math.sin(t * .8))
        for i in range(3): a = fade_in(t, T + (.9 + .55 * i if kind == 'bears' else 0), .25); a > .5 and bear(fr, X - (290 + 150 * i) * z * .82, y + (12 + 14 * (i % 2)) * z - 16 * z * abs(math.sin(t * 5 + i * 1.4)) * (1 if i == 1 or run else .3), z * .46, 1, ph * 1.4 + i, run=run, up=.4)
    if kind in ('back', 'flash'):
        k = max(0.0, t - T) if kind == 'flash' else 0.0; f = min(1, k / .18) if k > 0 else 0.0
        by, bz = gy + (52 if not V else 40), .56 if not V else .42; run = 1 if k > .8 else 0; bx = W * .52 + (90 * (k - .8) if run else 0)
        if f > 0:                                          # light from behind the camera: the snow is white, the shadows run away from us
            fr = (fr.astype(np.float32) * (1 - .55 * f) + np.array([255, 250, 238], np.float32) * .55 * f).astype(np.uint8)
        P_ = []
        for row, (yy, z) in enumerate(((.10, .62), (.19, .92), (.33, 1.36)) if not V else ((.045, .46), (.085, .66), (.14, .96))):
            n = (17, 12, 8)[row] if not V else (14, 10, 7)[row]; P_ += [(W * (.03 + .96 * (i + .5 * (row % 2)) / n) + 12 * r.normal(), gy + H * yy, z, PARK[(i * 2 + row) % 5]) for i in range(n)]
        P_ = [q for q in P_ if abs(q[0] - W * (.50 if not V else .48)) > (W * (.185 if not V else .25) * (1 - .55 * (q[2] > (1.2 if not V else .9))))]
        if f > 0:
            sh = fr.copy(); [cv2.fillPoly(sh, [np.array([(x - 26 * z, y), (x + 26 * z, y), (x + (W * .5 - x) * -.10 + 14 * z, gy + 8), (x + (W * .5 - x) * -.10 - 14 * z, gy + 8)]).astype(np.int32)], (120, 132, 156), cv2.LINE_AA) for x, y, z, _ in P_ if y > gy + 60]; fr = cv2.addWeighted(sh, .8 * f, fr, 1 - .8 * f, 0)
        bear(fr, bx, by, bz, 1, t * (3 if not run else 14), run=run, up=.3, c=BEARC if not f else mul(BEARC, .9)); [bear(fr, bx - (92 + 44 * i) * (bz / .34), by + 9 * i, bz * .46, 1, t * 4 + i, run=run, c=BEARC if not f else mul(BEARC, .9)) for i in range(3)]
        for x, y, z, p in P_: back_(fr, x, y, z, p)
        if k > .22: w = min(1, (k - .22) / .3) * math.exp(-max(0, k - 1.0) * 1.25); fr = (fr.astype(np.float32) * (1 - w) + np.array([255, 253, 246], np.float32) * w).astype(np.uint8)
    if kind == 'column':
        k = max(0.0, t - T); X = W * (.60 if not V else .56); hh = H * (.34 if not V else .15) * (.55 + .45 * ease(k / 7)); c = (176, 170, 166)
        ly = np.zeros_like(fr); mk = np.zeros((H, W), np.uint8); hc = 1.0 if not V else .74
        def puff(a, b, rr, cc): cv2.circle(ly, (int(a), int(b)), int(rr), cc, -1, cv2.LINE_AA); cv2.circle(mk, (int(a), int(b)), int(rr), 255, -1, cv2.LINE_AA)
        for q in range(26): u = q / 25; puff(X + 5 * math.sin(q * 1.1 + t * .4), gy - hh * u, (30 + 60 * (1 - u) ** 5 + 16 * u) * hc, mul((222, 212, 204), .84 + .10 * math.sin(q * .9)))
        for q in range(30): a = q * 2.4; rr = .25 + .75 * math.sqrt(q / 30); puff(X + 165 * hc * rr * math.cos(a) , gy - hh - 44 * hc - 58 * hc * rr * math.sin(a), (64 - 14 * rr) * hc, mul((236, 226, 216), .80 + .20 * (.5 + .5 * math.sin(a))))
        [puff(X + dd * (60 + 46 * q) * hc, gy - 6 - 10 * hc * math.sin(q), (34 - 3 * q) * hc, (226, 222, 222)) for q in range(6) for dd in (-1, 1)]
        ly = cv2.GaussianBlur(ly, (0, 0), 7); m_ = cv2.GaussianBlur(mk, (0, 0), 7).astype(np.float32)[..., None] / 255; fr = (fr * (1 - m_) + ly).clip(0, 255).astype(np.uint8)
        for i in range(12 if not V else 7): x = W * (.05 + .90 * i / (11 if not V else 6)); p = PARK[(i * 2) % 5]; back_(fr, x, gy + H * (.33 if not V else .14) + 10 * (i % 2), (1.30 if not V else .92), p)
    for i in range(60): x = (W * r.random() + t * (40 + 60 * r.random())) % W; y = (H * r.random() + t * (24 + 40 * r.random())) % H; cv2.circle(fr, (int(x), int(y)), 1 + int(2.6 * r.random()), (252, 253, 255), -1, cv2.LINE_AA)
    return _push(fin(fr, glow, 8), push, .56)


# ---- rooms with a desk
def _room(wall, floor, win, snow=False):
    im = grad(H, W, wall, mul(wall, .72)); ty = gyo(.80, .635); x0, y0, x1, y1 = (int(W * .60), int(H * .20), int(W * .92), int(H * .58)) if not V else (int(W * .56), int(H * .39), int(W * .94), int(H * .52)); im[y0:y1, x0:x1] = grad(y1 - y0, x1 - x0, *win)
    if snow: cv2.rectangle(im, (x0, int(y1 - (y1 - y0) * .30)), (x1, y1), (236, 242, 248), -1)
    else: r = np.random.default_rng(5); [pg(im, [(-26, 0), (26, 0), (0, -90 - 60 * r.random())], mul((40, 74, 56), .8 + .4 * r.random()), x0 + (x1 - x0) * (i + .5) / 9, y1, .95 if not V else .8) for i in range(9)]
    cv2.rectangle(im, (x0, y0), (x1, y1), (222, 216, 204), 14); cv2.line(im, ((x0 + x1) // 2, y0), ((x0 + x1) // 2, y1), (222, 216, 204), 9); cv2.rectangle(im, (0, ty), (W, H), floor, -1); cv2.rectangle(im, (0, ty), (W, ty + 12), mul(floor, 1.4), -1); return im


def radio18(fr, glow, x, y, s, t, on=1.0):
    pg(fr, [(-190, 0), (190, 0), (190, -170), (-190, -170)], (58, 66, 72), x, y, s); pg(fr, [(-176, -96), (60, -96), (60, -156), (-176, -156)], (18, 40, 34), x, y, s); q = [(-172 + 6 * i, -126 + (22 * math.sin(i * .9 + t * 13) * math.exp(-((i - 19) / 9) ** 2) * on)) for i in range(39)]; cv2.polylines(fr, [np.array([(x + a * s, y + b * s) for a, b in q]).astype(np.int32)], False, (120, 240, 170), 3, cv2.LINE_AA); [ci(fr, 104 + 52 * i, -126, 20, (176, 182, 186), x, y, s) for i in range(2)]; [li(fr, (104 + 52 * i, -126), (104 + 52 * i + 12 * math.cos(t * .3 + i), -126 + 12 * math.sin(t * .3 + i)), (40, 44, 50), 5, x, y, s) for i in range(2)]; [li(fr, (-170, -20 - 14 * j), (40, -20 - 14 * j), (40, 46, 52), 5, x, y, s) for j in range(5)]; ci(fr, 120, -50, 10, (235, 70, 50) if on > .3 and (t * 2) % 1 < .6 else (90, 40, 36), x, y, s); on > .3 and cv2.circle(glow, (int(x + 120 * s), int(y - 50 * s)), int(40 * s), (110, 26, 18), -1)


def mic18(fr, x, y, s): cv2.ellipse(fr, (int(x), int(y)), (int(60 * s), int(12 * s)), 0, 0, 360, (40, 44, 52), -1, cv2.LINE_AA); li(fr, (0, 0), (0, -150), (70, 76, 86), 12, x, y, s); li(fr, (0, -150), (-40, -200), (70, 76, 86), 12, x, y, s); cv2.ellipse(fr, (int(x - 54 * s), int(y - 222 * s)), (int(30 * s), int(42 * s)), -38, 0, 360, (150, 156, 166), -1, cv2.LINE_AA); [li(fr, (-80 + 8 * q, -232 + 12 * q), (-46 + 8 * q, -252 + 12 * q), (96, 102, 112), 4, x, y, s) for q in range(4)]


def board3(fr, x, y, s, r_=5):
    """a small chess board on the desk, from the side"""
    pg(fr, [(-120, 0), (120, 0), (84, -46), (-84, -46)], (214, 184, 140), x, y, s); [pg(fr, [(-120 + 30 * i + 4.5 * j, -5.75 * j), (-90 + 30 * i + (4.5 - 1.1) * j, -5.75 * j), (-90 + 30 * i + 3.4 * (j + 1), -5.75 * (j + 1)), (-120 + 30 * i + 4.5 * (j + 1), -5.75 * (j + 1))], (120, 84, 58), x, y, s) for i in range(8) for j in range(8) if (i + j) % 2 == 0]; r = np.random.default_rng(r_)
    for i in range(12): a, b, c = -92 + 184 * r.random(), -4 - 36 * r.random(), (240, 234, 220) if i % 2 else (40, 34, 34); h = 18 + 18 * r.random(); pg(fr, [(-7, 0), (7, 0), (3, -h), (-3, -h)], c, x + a * s, y + b * s, s); ci(fr, 0, -h - 4, 6, c, x + a * s, y + b * s, s)


def desk18(t, kind, push=0.0, T=0.0):
    """janis = Latvia, green window; mic / cold / msg / win = Semyon's weather room, white window; office = the commander"""
    jan = kind.startswith('janis'); off = kind.startswith('office'); fr = (art('rmJ', lambda: _room((92, 104, 98), (96, 70, 52), ((150, 196, 226), (226, 226, 200)))) if jan else art('rmO', lambda: _room((128, 122, 108), (84, 58, 42), ((206, 222, 238), (236, 242, 248)), True)) if off else art('rmS', lambda: _room((92, 122, 144), (112, 92, 74), ((206, 222, 238), (236, 242, 248)), True))).copy(); glow = np.zeros_like(fr); ty = gyo(.80, .635); s = 1.0 if not V else .74; bh = H * (.70 if not V else .30)
    if jan:
        bust(fr, 'janis', W * (.45 if not V else .32), ty + 6, bh); radio18(fr, glow, W * (.77 if not V else .71), ty + 34 * s, 1.35 * s, t, 1.0 if kind == 'janis' else fade_in(t, T, .3)); board3(fr, W * (.22 if not V else .46), ty + 120 * s, 1.5 * s)
    elif off:
        x0, y0 = (W * .12, H * .17) if not V else (W * .10, H * .39); z = 1.0 if not V else .8; pg(fr, [(0, 0), (190, 0), (190, 240), (0, 240)], (150, 120, 70), x0, y0, z); pg(fr, [(12, 12), (178, 12), (178, 228), (12, 228)], (196, 190, 176), x0, y0, z)     # an empty frame: no portrait
        bust(fr, 'komm', W * (.44 if not V else .34), ty + 6, bh); X, Y = W * (.66 if not V else .66), ty + 44 * s; z = .62 * s; c = (196, 34, 30); lift = fade_in(t, T, .4) if kind == 'office' else 0; pg(fr, [(-170, 0), (170, 0), (118, -124), (-118, -124)], c, X, Y, z); ci(fr, 0, -56, 47, (236, 232, 222), X, Y, z); hy = Y - 130 * lift * z; pg(fr, [(-176, -138), (-126, -168), (126, -168), (176, -138), (170, -196), (-170, -196)], mul(c, 1.08), X, hy, z)
        if kind == 'office2': u = fade_in(t, T, .8); bust(fr, 'semyon', W * (.86 if not V else .88) + (1 - u) * W * .3, ty + 6, bh * .96, -1); pg(fr, [(-110, 30), (110, 24), (120, -2), (-100, 4)], (238, 236, 228), W * (.53 if not V else .47), ty + 60 * s, s); [li(fr, (-86, 18 - 7 * j), (60, 14 - 7 * j), (120, 120, 126), 3, W * (.53 if not V else .47), ty + 60 * s, s) for j in range(3)]
    else:
        X = W * (.44 if not V else .33); talk = 7 * abs(math.sin(t * 9)) if kind == 'mic' else 0; bust(fr, 'semyon', X, ty + 6 - talk, bh); mic18(fr, W * (.655 if not V else .60), ty + 34 * s, 1.35 * s); radio18(fr, glow, W * (.84 if not V else .82), ty + 44 * s, 1.0 * s, t, 1.0 if kind in ('msg', 'mic') else .2); board3(fr, W * (.17 if not V else .22), ty + 130 * s, 1.35 * s)
        if kind == 'mic': [cv2.ellipse(fr, (int(W * (.52 if not V else .54)), int(ty - 290 * s)), (int((60 + 44 * q) * s), int((60 + 44 * q) * s)), 0, 130, 230, mul((255, 236, 180), .4 + .6 * abs(math.sin(t * 7 - q))), 6, cv2.LINE_AA) for q in range(3)] if False else None
        if kind == 'cold':
            x0, y0 = (W * .64, H * .24) if not V else (W * .60, H * .395); z = 1.0 if not V else .72; q = int((t - T) / .8) % 5
            pg(fr, [(0, 0), (500, 0), (500, 330), (0, 330)], (36, 74, 60), x0, y0, z); blit(fr, text_spr('ПОГОДА · WEATHER', 'osw', int(38 * z), (236, 240, 230), 600), x0 + 250 * z, y0 + 14 * z, 1, 'ct')
            for i, d_ in enumerate(('MON', 'TUE', 'WED', 'THU', 'FRI')): i <= max(q, 0 if t - T < 4 else 5) and (blit(fr, text_spr(d_, 'mono', int(26 * z), (200, 220, 206), 500), x0 + 40 * z, y0 + (76 + 48 * i) * z), blit(fr, text_spr('COLD', 'hand', int(50 * z), (250, 252, 246), 700), x0 + 250 * z, y0 + (62 + 48 * i) * z))
    return _push(fin(fr, glow, 7), push, .55)


def chess18(t, T_MOVE, push=0.0, big=''):
    """the board from above: white opened with the pawn to d4; the black knight answers on f6"""
    fr = grad(H, W, (62, 48, 40), (34, 26, 24)); n = 744 if not V else 536; q = n // 8; x0, y0 = (int(W * .55), 226) if not V else ((W - n) // 2, 744); glow = np.zeros_like(fr); cv2.rectangle(fr, (x0 - 26, y0 - 26), (x0 + n + 26, y0 + n + 26), (92, 62, 42), -1); [cv2.rectangle(fr, (x0 + i * q, y0 + j * q), (x0 + i * q + q, y0 + j * q + q), (226, 204, 168) if (i + j) % 2 == 0 else (150, 104, 70), -1) for i in range(8) for j in range(8)]
    gl = lambda ch, w: art(f'cg{ch}{w}{n}', lambda: _glyph(ch, q, w)); R = '♜♞♝♛♚♝♞♜'
    u = ease((t - T_MOVE) / .9); k = fade_in(t, T_MOVE, .2)
    for i in range(8):
        i == 6 or blit(fr, gl(R[i], 0), x0 + i * q, y0); blit(fr, gl('♟', 0), x0 + i * q, y0 + q); blit(fr, gl('♟', 1), x0 + i * q, y0 + (6 if i != 3 else 4) * q); blit(fr, gl(R[i], 1), x0 + i * q, y0 + 7 * q)
    if k > 0: ov = fr.copy(); [cv2.rectangle(ov, (x0 + a * q, y0 + b * q), (x0 + a * q + q, y0 + b * q + q), (250, 210, 80), -1) for a, b in ((6, 0), (5, 2))]; fr = cv2.addWeighted(ov, .45 * k, fr, 1 - .45 * k, 0)
    blit(fr, gl('♞', 0), x0 + (6 - u) * q, y0 + 2 * u * q - 40 * math.sin(u * math.pi)); return _push(fr, push * .5, .5)


def _glyph(ch, q, white):
    im = Image.new('RGBA', (q, q), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = _fnt(int(q * .82)); d.text((q / 2, q / 2), ch, font=f, anchor='mm', fill=(250, 246, 236, 255) if white else (30, 26, 28, 255), stroke_width=3, stroke_fill=(60, 44, 36, 255) if white else (210, 190, 160, 255)); return np.asarray(im).copy()


def minister18(t, push=0.0):
    """a meeting room: Moldova is on the big screen"""
    fr = grad(H, W, (24, 32, 54), (14, 18, 32)); glow = np.zeros_like(fr); w, h = (1000, 600) if not V else (860, 520); X, Y = (W - w) // 2 + (260 if not V else 0), int(H * (.18 if not V else .39)); sc = grad(h, w, (92, 90, 92), (56, 54, 58)); r = np.random.default_rng(5)
    q_ = art('mnB', lambda: cv2.resize(art('Bminister', None), (int(h * .92 * .75), int(h * .92)), interpolation=cv2.INTER_AREA)); hh, ww = q_.shape[:2]; a = q_[..., 3:4].astype(np.float32) / 255; ox = w // 2 - int(ww * .47); reg = sc[h - hh:, ox:ox + ww]; sc[h - hh:, ox:ox + ww] = (reg * (1 - a) + q_[..., :3] * a).astype(np.uint8)
    for i in range(70): x = (w * r.random() + 20 * math.sin(t * .5 + i)) % w; y = (h * r.random() + t * (20 + 34 * r.random())) % h; cv2.circle(sc, (int(x), int(y)), 1 + int(3 * r.random()), (186, 182, 178), -1, cv2.LINE_AA)
    cv2.rectangle(sc, (0, h - 54), (w, h), (12, 16, 28), -1); blit_(sc, text_spr('CHIȘINĂU · LIVE', 'mono', 28, (230, 234, 240), 500), w // 2, h - 46); sc[::3] = (sc[::3] * .9).astype(np.uint8); fr[Y:Y + h, X:X + w] = sc; cv2.rectangle(fr, (X, Y), (X + w, Y + h), (90, 104, 136), 8); cv2.rectangle(glow, (X, Y), (X + w, Y + h), (40, 44, 60), 40); gy = gyo(.98, .775)
    for i in range(11 if not V else 6): x = W * (.02 + .096 * i) if not V else W * (.03 + .19 * i); ci(fr, 0, -196, 40, (8, 11, 20), x, gy, 1.0 if not V else .9); pg(fr, [(-74, 40), (-66, -110), (-28, -152), (28, -152), (66, -110), (74, 40)], (8, 11, 20), x, gy, 1.0 if not V else .9)
    cv2.rectangle(fr, (0, gy + 20), (W, H), (8, 11, 20), -1); return _push(fin(fr, glow, 10), push, .45)


# ---- 1944
def st44(t, kind, push=0.0, T=0.0):
    s = 1.0 if not V else .74
    if kind in ('hut', 'plane', 'gone'):
        fr = art('arc', _arctic).copy(); glow = np.zeros_like(fr); gy = gyo(.66, .56); X = W * (.36 if not V else .42); y = gy + 80 * s; c = (120, 88, 62); pg(fr, [(-210, 0), (210, 0), (210, -140), (-210, -140)], c, X, y, 1.2 * s); [li(fr, (-210, -28 * q), (210, -28 * q), mul(c, .75), 4, X, y, 1.2 * s) for q in range(1, 5)]; pg(fr, [(-240, -134), (0, -234), (240, -134), (226, -120), (0, -214), (-226, -120)], SNOW, X, y, 1.2 * s); pg(fr, [(-210, -138), (0, -222), (210, -138)], mul(c, .85), X, y, 1.2 * s); [pg(fr, [(a, -50), (a + 66, -50), (a + 66, -102), (a, -102)], (255, 214, 140) if kind != 'gone' else (50, 50, 58), X, y, 1.2 * s) for a in (-170, 96)]; pg(fr, [(-36, 0), (36, 0), (36, -108), (-36, -108)], mul(c, .6) if kind != 'gone' else (30, 28, 30), X, y, 1.2 * s); li(fr, (290, 0), (290, -420), (90, 84, 80), 9, X, y, s); [li(fr, (290, -410), (290 + a, 0), (120, 116, 112), 3, X, y, s) for a in (-90, 90)]
        if kind == 'hut': [cv2.ellipse(fr, (int(X + 290 * s), int(y - 420 * s)), (int((40 + 40 * q + 20 * (t % 1)) * s),) * 2, 0, 200, 340, (120, 150, 190), 4, cv2.LINE_AA) for q in range(3)]; [stander(fr, X + a * s, y + (46 + 12 * (i % 2)) * s, .84 * s, (96, 104, 100), (1, -1, 1, -1, 1, -1)[i], (70, 74, 72), (54, 58, 60), arm=(44, -230) if i == 2 else None) for i, a in enumerate((-420, -330, 60, 420, 520, 610) if not V else (-330, -230, 90, 400))]
        if kind == 'plane':
            u = ease((t - T + 3.0) / 3.0); br = fade_in(t, T, .2); px = W * (1.25 - .52 * u) if not V else W * (1.5 - .84 * u); py = gy + (-260 + 300 * u) * s + 30 * br * s; bigplane(fr, px, py, 1.15 * s, -1, (96, 106, 112)); [li(fr, (a, 20), (a, 76), (60, 64, 70), 9, px, py, 1.15 * s) for a in ((-60, 110) if br < .5 else (110,))]; [ci(fr, a, 84, 24, (34, 36, 42), px, py, 1.15 * s) for a in ((-60, 110) if br < .5 else (110,))]
            if br > .5: ci(fr, 0, 0, 27 * s, (34, 36, 42), px - 340 * s - 240 * s * min(1, (t - T) / 1.4), py + 90 * s - 90 * s * abs(math.sin(min(1, (t - T) / 1.4) * math.pi * 2)) * (1 - min(1, (t - T) / 1.4))); [ci(fr, 0, 0, (14 + 20 * abs(math.sin(q))) * s, (250, 252, 255), px + (-160 + 34 * q) * s, py + 86 * s + 10 * math.sin(t * 9 + q)) for q in range(11)]
        if kind == 'gone': bear(fr, W * (.70 if not V else .74), y + 80 * s, 1.0 * s, -1, t * 2.4, up=.3 + .3 * math.sin(t))
        r = np.random.default_rng(3); [cv2.circle(fr, (int((W * r.random() + t * 50) % W), int((H * r.random() + t * 40) % H)), 2, (252, 253, 255), -1) for _ in range(60)]; return _push(fin(fr, glow, 8), push, .55)
    fr = grad(H, W, (104, 76, 54), (64, 46, 36)); [cv2.line(fr, (0, y), (W, y), (84, 60, 44), 4) for y in range(40, H, 74)]; ty = gyo(.74, .60); glow = np.zeros_like(fr); cv2.circle(fr, (int(W * .5), int(H * (.10 if not V else .36))), 26, (255, 226, 150), -1, cv2.LINE_AA); fr = light(fr, W * .5, H * (.40 if not V else .50), W * .42, H * (.42 if not V else .16), (255, 200, 120), .30)
    n = 9 if not V else 5; k = fade_in(t, T, .4); ve = n - 2
    for i in range(n):
        x = W * (.13 + .092 * i) if not V else W * (.12 + .19 * i); g_ = (i == ve); c = (96, 104, 100) if not g_ else (150, 150, 140); d = 1 if i < n / 2 else -1; b = 6 * abs(math.sin(t * 6 + i)) if not g_ and kind == 'eat' else 0; stander(fr, x, ty + 150 * s + b, 1.35 * s, c, d, ((150, 110, 60), (80, 60, 44), (190, 160, 100))[i % 3], arm=(44, -226 - 24 * abs(math.sin(t * 6 + i))) if not g_ else ((58, -250) if k > .5 else None))
    x = W * (.93 if not V else .5); not V and (stander(fr, x, ty + 170 * s, 1.5 * s, (238, 238, 234), -1, (150, 110, 60), arm=(70, -190)), pg(fr, [(-34, -290), (30, -290), (44, -360), (10, -380), (-40, -372), (-52, -340)], (246, 246, 244), x, ty + 170 * s, 1.5 * s, -1)); cv2.rectangle(fr, (0, ty), (W, ty + int(70 * s)), (150, 112, 76), -1); cv2.rectangle(fr, (0, ty + int(70 * s)), (W, H), (52, 38, 30), -1); [cv2.rectangle(fr, (int(a * W), ty + int(70 * s)), (int(a * W) + 34, H), (110, 80, 54), -1) for a in (.06, .92)]
    for i in range(n):
        x = W * (.13 + .092 * i) + (40 if i < n / 2 else -40) * s if not V else W * (.12 + .19 * i) + 20; cv2.ellipse(fr, (int(x), ty + int(20 * s)), (int(52 * s), int(14 * s)), 0, 0, 360, (236, 236, 230), -1, cv2.LINE_AA)
        if i == ve and k > .5: li(fr, (-30, 14), (20, 6), (240, 140, 40), 13, x, ty, s); li(fr, (20, 6), (40, -4), (80, 150, 60), 6, x, ty, s)
        else: cv2.ellipse(fr, (int(x), ty + int(12 * s)), (int(30 * s), int(14 * s)), 0, 0, 360, (186, 44, 48), -1, cv2.LINE_AA); ci(fr, 0, 4, 8, (250, 200, 60), x, ty, s)
    return _push(fin(fr, glow, 8), push, .55)


# ---- 1983
def game83(t, kind, push=0.0, T=0.0):
    fr = grad(H, W, (44, 50, 54), (22, 26, 30)); glow = np.zeros_like(fr); s = 1.0 if not V else .72
    if kind == 'report':
        x0, y0, w, h = (int(W * .55), 206, 660, 760) if not V else (int(W * .5) - 300, 744, 600, 540); fr[:] = grad(H, W, (74, 60, 48), (44, 36, 30)); cv2.rectangle(fr, (x0 + 14, y0 + 16), (x0 + w + 14, y0 + h + 16), (26, 20, 18), -1); cv2.rectangle(fr, (x0, y0), (x0 + w, y0 + h), (232, 224, 204), -1); blit(fr, text_spr('PROUD PROPHET', 'mono', 50, (40, 38, 40), 500), x0 + 40, y0 + 46); blit(fr, text_spr('JUNE 1983', 'mono', 30, (90, 84, 80), 500), x0 + 40, y0 + 116); r = np.random.default_rng(7)
        for j in range((h - 220) // 38): x = x0 + 40; [cv2.rectangle(fr, (int(x + a), y0 + 180 + 38 * j), (int(x + a + b), y0 + 204 + 38 * j), (24, 22, 24) if r.random() < .62 else (176, 168, 152), -1) for a, b in ((0, 150 + 100 * r.random()), (280, 90 + 60 * r.random()), (460, 100))]
        u = min(1, max(0, (t - T) / 2.2)); st = text_spr('SECRET', 'osw', 120, (200, 34, 30), 700); a = 1 - fade_in(t, T + 2.2, .3) * .75; blit(fr, st, x0 + w / 2, y0 + h * .52, a, 'cm'); return _push(fr, push, .5)
    ty = gyo(.60, .53); poly = [(int(W * .06), H), (int(W * .20), ty), (int(W * .80), ty), (int(W * .94), H)] if not V else [(0, int(H * .74)), (int(W * .10), ty), (int(W * .90), ty), (W, int(H * .74))]
    for i in range(9 if not V else 5):
        x = W * (.14 + .09 * i) if not V else W * (.10 + .20 * i); c = ((86, 98, 78), (62, 74, 104), (96, 96, 90))[i % 3]; stander(fr, x, ty + 150 * s, 1.42 * s, c, 1 if i < (4 if not V else 2) else -1, ((90, 64, 46), (60, 50, 46), (150, 130, 100))[i % 3], arm=(60, -176) if i % 3 == 1 else None, cap=mul(c, .8) if i % 3 == 0 else None)
    cv2.fillPoly(fr, [np.array(poly)], (40, 66, 78), cv2.LINE_AA); cv2.polylines(fr, [np.array(poly)], True, (150, 116, 76), 14, cv2.LINE_AA); M = cv2.getPerspectiveTransform(np.float32([(0, 0), (1000, 0), (1000, 500), (0, 500)]), np.float32([poly[1], poly[2], poly[3], poly[0]])); pt = lambda a, b: tuple(cv2.perspectiveTransform(np.float32([[(a, b)]]), M)[0, 0])
    for q in range(1, 10): cv2.line(fr, tuple(map(int, pt(100 * q, 0))), tuple(map(int, pt(100 * q, 500))), (52, 82, 94), 2, cv2.LINE_AA); q < 5 and cv2.line(fr, tuple(map(int, pt(0, 100 * q))), tuple(map(int, pt(1000, 100 * q))), (52, 82, 94), 2, cv2.LINE_AA)
    r = np.random.default_rng(83); p = [pt(500 + 60 * math.sin(b * .013) + 26 * math.sin(b * .05), b) for b in range(0, 501, 20)]; cv2.polylines(fr, [np.array(p).astype(np.int32)], False, (236, 220, 170), 5, cv2.LINE_AA)
    if kind != 'chain' or t < T: [(lambda x, y, z: pg(fr, [(-22, 0), (22, 0), (22, -30), (-22, -30)], (70, 130, 240) if i % 2 else (226, 70, 56), x, y, z))(*pt((250 + 180 * r.random()) if i % 2 else (580 + 190 * r.random()), 60 + 400 * r.random()), .8 * s + .5 * s * (i % 3) / 2) for i in range(22)]
    if kind == 'msg':
        for i in range(3): u = (t - T - .35 * i); x, y = pt(600 + 40 * i, 160 + 90 * i); u > 0 and (ci(fr, 0, 0, (12 + 26 * min(1, u * 3)) * s, (255, 214, 120), x, y - 10), cv2.circle(glow, (int(x), int(y)), int(80 * s), mul((210, 140, 50), .4 + .6 * math.exp(-u)), -1))
    if kind == 'chain':
        dur = max(3.0, CHD); n = int(3 * 1.9 ** min(7.2, max(0, (t - T) / dur * 7.2)))
        for i in range(min(n, 230)):
            a, b, z = 40 + 920 * r.random(), 20 + 460 * r.random(), .5 + 1.4 * min(1, i / 60) * r.random() + .4; x, y = pt(a, b); f = .75 + .25 * math.sin(t * 9 + i); ci(fr, 0, 0, 17 * z * s, (255, 226, 150) if i % 3 else (255, 150, 70), x, y - 6); cv2.circle(glow, (int(x), int(y)), int(44 * z * s), mul((190, 84, 24), f), -1)
    return _push(fin(fr, glow, 10), push, .55)


# ---- the quiet days
def quiet18(t, kind, push=0.0, T=0.0):
    s = 1.0 if not V else .78
    if kind == 'phone':
        fr = grad(H, W, (58, 74, 104), (28, 34, 54)); w, h = (420, 720) if not V else (330, 520); X, Y = (int(W * .66), 246) if not V else (int(W / 2 - w / 2), 760); v = cv2.resize(art('arc', _arctic)[int(H * .25):int(H * .95), int(W * .30):int(W * .30) + int(H * .70 * w / h) if not V else int(W * .8)], (w, h), interpolation=cv2.INTER_AREA); yb = int(h * .70); b_ = (t % 6) * 9; bear(v, w * .56 + b_, yb, .78, 1, t * 3, up=.5 + .5 * math.sin(t)); [bear(v, w * (.20 - .02 * q) + b_ + 34 * q, yb + 50 + 44 * q - 12 * abs(math.sin(t * 5 + q)), .40, 1, t * 5 + q, up=.4) for q in range(3)]; cv2.rectangle(v, (0, h - 74), (w, h), (18, 22, 30), -1); blit_(v, text_spr('FRANZ JOSEF LAND', 'mono', 26, (230, 234, 240), 500), w // 2, h - 56)
        cv2.rectangle(fr, (X - 20, Y - 40), (X + w + 20, Y + h + 40), (12, 14, 18), -1); fr[Y:Y + h, X:X + w] = v; li(fr, (X + w - 46, Y + h * .52), (X + w - 46, Y + h * .52 + 1), (255, 255, 255), 1); [cv2.circle(fr, (X + w - 44, int(Y + h * (.50 + .11 * q))), 25, (250, 250, 252), 4, cv2.LINE_AA) for q in range(3)]; pg(fr, [(-12, -4), (0, -14), (12, -4), (0, 14)], (240, 60, 70), X + w - 44, int(Y + h * .50), 1.3); r = np.random.default_rng(1)
        for i in range(9): u = (t * .5 + i / 9) % 1; ci(fr, 0, 0, 13 * (1 - u) + 2, mul((240, 70, 90), 1), X + w - 44 + 26 * math.sin(i * 2 + t * 2), Y + h * .50 - 330 * u)
        return _push(fr, push, .5)
    if kind == 'paris':
        gy = gyo(.80, .635); fr = grad(H, W, (110, 176, 226), (250, 234, 204)); r = np.random.default_rng(9); c = (214, 204, 186)
        for i in range(9 if not V else 6): x = i * W / (9 if not V else 6); w = W / (9 if not V else 6); h = H * ((.50 + .08 * r.random()) if not V else (.26 + .04 * r.random())); q = mul(c, .92 + .14 * r.random()); cv2.rectangle(fr, (int(x), int(gy - h)), (int(x + w), gy), q, -1); pg(fr, [(0, 0), (w, 0), (w - 20, -60), (20, -60)], (92, 104, 122), x, gy - h, 1); [cv2.rectangle(fr, (int(x + w * a), int(gy - h * b)), (int(x + w * a + w * .16), int(gy - h * b + h * .15)), (110, 130, 150), -1) for a in (.14, .42, .70) for b in (.90, .66)]
        [pg(fr, [(j * 40, 0), (j * 40 + 40, 0), (j * 40 + 46, 34), (j * 40 - 6, 34)], (206, 52, 46) if j % 2 else (250, 246, 238), 0, gy - H * (.20 if not V else .10), 1.0) for j in range(W // 40 + 1)]; cv2.rectangle(fr, (0, gy), (W, H), (196, 184, 166), -1); C = ((224, 96, 70), (80, 130, 190), (236, 190, 70), (120, 170, 110), (180, 110, 170))
        for i in range(6 if not V else 3):
            x, y, z = (W * (.10 + .165 * i), gy + 60 * s, 1.12 * s) if not V else (W * (.20 + .31 * i), gy + 40 * s, 1.05 * s)
            for d in (-1, 1): c_ = C[(i * 2 + (d > 0)) % 5]; X = x - d * 86 * z; b = 3 * math.sin(t * 2.4 + i + d); li(fr, (-6, -66), (44, -66), (70, 80, 110), 24, X, y, z, d); li(fr, (44, -66), (44, 0), (60, 70, 96), 20, X, y, z, d); pg(fr, [(-26, -58), (-30, -156), (-12, -178), (18, -178), (30, -152), (24, -58)], c_, X, y + b, z, d); li(fr, (8, -160), (52, -112 - 16 * abs(math.sin(t * 1.3 + i))), mul(c_, .8), 14, X, y + b, z, d); ci(fr, 4, -204, 25, SKIN, X, y + b, z, d); pg(fr, [(-24, -194), (-26, -224), (-4, -238), (24, -232), (30, -212), (0, -212), (-12, -186)], ((110, 74, 46), (50, 38, 34), (190, 150, 90))[(i + (d > 0)) % 3], X, y + b, z, d); li(fr, (-34, 0), (-34, -60), (60, 60, 66), 6, X, y, z, d)
            cv2.ellipse(fr, (int(x), int(y - 100 * z)), (int(58 * z), int(12 * z)), 0, 0, 360, (246, 244, 240), -1, cv2.LINE_AA); li(fr, (0, -94), (0, 0), (80, 84, 92), 8, x, y, z); [ci(fr, a, -112, 9, (250, 250, 250), x, y, z) for a in (-20, 22)]
        return _push(light(fr, W * .8, H * (.1 if not V else .3), W * .4, H * .3, (255, 220, 140), .25), push, .55)
    fr = grad(H, W, (26, 34, 62), (14, 18, 34)); glow = np.zeros_like(fr); gy = gyo(.78, .62); x0, y0, x1, y1 = (int(W * .62), int(H * .16), int(W * .88), int(H * .50)) if not V else (int(W * .56), int(H * .39), int(W * .92), int(H * .49)); fr[y0:y1, x0:x1] = _stars(grad(y1 - y0, x1 - x0, (16, 26, 66), (60, 76, 124)).copy(), 1, 0); cv2.circle(fr, (int(x0 + (x1 - x0) * .7), int(y0 + (y1 - y0) * .3)), 26, (240, 240, 226), -1, cv2.LINE_AA); cv2.rectangle(fr, (x0, y0), (x1, y1), (86, 96, 124), 10); X = W * .42; b = 3 * math.sin(t * 1.4)       # Rūta asleep, the phone beside her
    pg(fr, [(-420, 60), (420, 60), (420, -30), (-420, -30)], (112, 80, 60), X, gy, s); pg(fr, [(-440, 80), (-400, 80), (-400, -170), (-440, -170)], (134, 96, 70), X, gy, s); pg(fr, [(-390, -30), (-220, -30), (-230, -86), (-380, -86)], (226, 230, 240), X, gy, s); ci(fr, -290, -104, 36, SKIN, X, gy, s); pg(fr, [(-330, -96), (-332, -140), (-290, -152), (-250, -132), (-262, -118), (-306, -116), (-316, -74), (-350, -70)], (150, 96, 56), X, gy, s); pg(fr, [(-236, -30), (-230, -92 + b), (-120, -128 + b), (90, -112 + b), (400, -78), (420, -30)], (92, 116, 176), X, gy, s); X2 = X + 560 * s if not V else X + 470 * s; pg(fr, [(-90, 90), (90, 90), (90, -20), (-90, -20)], (112, 80, 60), X2, gy, s); c = (196, 34, 30); pg(fr, [(-60, -20), (60, -20), (42, -64), (-42, -64)], c, X2, gy, s); pg(fr, [(-66, -66), (-46, -84), (46, -84), (66, -66), (60, -94), (-60, -94)], mul(c, 1.1), X2, gy, s); cv2.rectangle(fr, (0, int(gy + 86 * s)), (W, H), (18, 20, 32), -1); cv2.circle(glow, (int(X2), int(gy - 60 * s)), int(110 * s), mul((120, 24, 18), .5 + .3 * math.sin(t * 2)), -1); return _push(fin(fr, glow, 9), push, .55)


def cat18(fr, x, y, s, t, d=1, c=(220, 150, 80)):
    q = [(-50, -6), (-80, -20), (-92, -50 + 10 * math.sin(t * 2)), (-80, -80 + 10 * math.sin(t * 2))]; [li(fr, a, b, c, 13, x, y, s, d) for a, b in zip(q, q[1:])]; pg(fr, [(-56, 0), (44, 0), (40, -60), (18, -86), (-30, -66)], c, x, y, s, d); ci(fr, 30, -104, 32, c, x, y, s, d); [pg(fr, [(a, -122), (a + 24, -126), (a + 14, -154)], c, x, y, s, d) for a in (4, 34)]; [ci(fr, a, -106, 4.5, (30, 40, 30), x, y, s, d) for a in (30, 50)]; [li(fr, (-30 + 18 * j, -60), (-26 + 18 * j, -24), mul(c, .78), 7, x, y, s, d) for j in range(3)]


def kitchen18(t, kind, push=0.0, T=0.0):
    """Mihai at breakfast: eat, stop (the bread stays in the air), count (on the phone)"""
    fr = art('kt', _kitchen).copy(); glow = np.zeros_like(fr); ty = gyo(.80, .635); s = 1.0 if not V else .76; st = kind != 'eat'; bust(fr, 'mihai', W * (.47 if not V else .40), ty + 8 - (0 if st else 6 * abs(math.sin(t * 4))), H * (.72 if not V else .31)); hx, hy = (W * .47 + H * .72 * .75 * .50, ty - H * .72 * .19) if not V else (W * .40 + H * .31 * .75 * .50, ty - H * .31 * .19)
    if kind == 'count': pg(fr, [(-24, 60), (24, 60), (24, -60), (-24, -60)], (24, 28, 38), hx, hy, 1.1 * s); pg(fr, [(-19, 46), (19, 46), (19, -46), (-19, -46)], (150, 200, 250), hx, hy, 1.1 * s); cv2.circle(glow, (int(hx), int(hy)), int(120 * s), (40, 60, 90), -1)
    else: pg(fr, [(-60, 10), (56, 10), (62, -22), (40, -46), (-44, -46), (-66, -20)], (206, 150, 86), hx, hy - 4, .9 * s); pg(fr, [(-52, 2), (48, 2), (52, -18), (-56, -18)], (246, 226, 180), hx, hy - 4, .9 * s)
    x = W * (.72 if not V else .68); pg(fr, [(-40, 0), (40, 0), (46, -76), (-46, -76)], (236, 236, 232), x, ty + 60 * s, s); cv2.ellipse(fr, (int(x), int(ty + 60 * s - 76 * s)), (int(46 * s), int(10 * s)), 0, 0, 360, (70, 46, 34), -1, cv2.LINE_AA); [cv2.polylines(fr, [np.array([(x + (a + 9 * math.sin(b * .06 + t * 3 + a)) * s, ty - (30 + b) * s) for b in range(0, 100, 8)]).astype(np.int32)], False, (150, 156, 160), 4, cv2.LINE_AA) for a in (-14, 14)]
    cv2.ellipse(fr, (int(W * (.22 if not V else .19)), int(ty + 56 * s)), (int(110 * s), int(22 * s)), 0, 0, 360, (240, 240, 236), -1, cv2.LINE_AA); [ci(fr, a, 46 + 6 * (a % 2), 17, c, W * (.22 if not V else .19), ty, s) for a, c in ((-50, (210, 50, 44)), (-14, (246, 246, 240)), (22, (210, 50, 44)), (54, (90, 150, 70)))]; cat18(fr, W * (.86 if not V else .87), ty + 40 * s, 1.35 * s, t, -1); return _push(fin(fr, glow, 9), push, .55)


def _kitchen():
    im = grad(H, W, (222, 206, 170), (184, 164, 130)); ty = gyo(.80, .635); x0, y0, x1, y1 = (int(W * .60), int(H * .14), int(W * .92), int(H * .54)) if not V else (int(W * .56), int(H * .39), int(W * .94), int(H * .52)); im[y0:y1, x0:x1] = grad(y1 - y0, x1 - x0, (150, 200, 232), (250, 226, 190)); z = (y1 - y0) / 420; b = int(y1 - 90 * z); cv2.rectangle(im, (x0, b), (x1, y1), (96, 130, 164), -1); [(li(im, (q, 0), (q, -220), (90, 100, 120), 9, x0 + (x1 - x0) * a, b, z), li(im, (q - 70, -220), (q + 150, -220), (90, 100, 120), 11, x0 + (x1 - x0) * a, b, z)) for a in (.22, .62) for q in (0, 36)]; cv2.rectangle(im, (x0, y0), (x1, y1), (246, 244, 238), 16); cv2.line(im, ((x0 + x1) // 2, y0), ((x0 + x1) // 2, y1), (246, 244, 238), 10)
    for i in range(3): x = W * (.06 + .09 * i) if not V else W * (.07 + .14 * i); y = H * (.24 if not V else .42); cv2.circle(im, (int(x + 40), int(y)), 44 if not V else 40, (240, 238, 230), -1, cv2.LINE_AA); cv2.circle(im, (int(x + 40), int(y)), 30 if not V else 27, (70, 110, 160), 4, cv2.LINE_AA)
    cv2.rectangle(im, (0, ty), (W, H), (150, 100, 66), -1); cv2.rectangle(im, (0, ty), (W, ty + 14), (190, 136, 94), -1); return im


def _nelutv(sc, t):
    """television: Nelu, the medal, and the only truck, still in its ditch"""
    h, w = sc.shape[:2]; sc[:] = grad(h, w, (120, 170, 214), (236, 220, 180)); z = h / 600; gy = int(h * .74); cv2.rectangle(sc, (0, gy), (w, h), (132, 150, 96), -1); u = np.zeros_like(sc); g = np.zeros_like(sc); ntruck(sc, g, w * .62, gy + 34 * z, .84 * z, 1, 0, dirt=1.0); pg(sc, [(-300, 40), (-250, 8), (-60, 26), (180, 4), (330, 40), (330, 90), (-300, 90)], (108, 122, 82), w * .62, gy, z); stander(sc, w * .27, gy + 96 * z, 1.35 * z, (238, 238, 236), 1, (190, 190, 194), (70, 80, 104), arm=(70, -170), cap=(240, 130, 160)); x, y = w * .27 + 6 * z, gy + (96 - 1.35 * 170) * z; li(sc, (-12, -44), (0, 0), (60, 90, 200), 9, x, y, z); li(sc, (14, -44), (0, 0), (220, 60, 50), 9, x, y, z); ci(sc, 0, 10, 17, (250, 204, 80), x, y, z); mx = w * .27 + 104 * z; li(sc, (0, 0), (60, 90), (40, 44, 54), 13, mx, gy + (96 - 1.35 * 170) * z, z); ci(sc, 0, 0, 18, (60, 66, 78), mx, gy + (96 - 1.35 * 170) * z, z)


# ---- 1939
def let39(t, kind, push=0.0, T=0.0):
    s = 1.0 if not V else .76
    if kind == 'boat':                                            # a harbour of 1939; a small boat with one box comes in
        y0 = gyo(.66, .56); fr = grad(H, W, (150, 160, 166), (226, 214, 188)); r = np.random.default_rng(39); [cv2.rectangle(fr, (int(W * (.46 + .06 * i)), int(y0 - H * (.12 + .16 * r.random()) * (1 if not V else .6))), (int(W * (.46 + .06 * i) + W * .055), y0), mul((120, 114, 106), .8 + .3 * r.random()), -1) for i in range(9)]; [(li(fr, (0, 0), (0, -230), (88, 84, 80), 12, W * a, y0, s), li(fr, (-20, -220), (150, -300), (88, 84, 80), 9, W * a, y0, s)) for a in (.52, .74, .90)]; _sea(fr, y0, t, (112, 128, 136), (62, 78, 90)); u = ease((t - T) / 7); x = W * (-.05 + .50 * u); y = y0 + H * (.17 if not V else .09) + 5 * math.sin(t * 1.8); pg(fr, [(-230, -50), (240, -62), (190, 20), (-190, 20)], (72, 58, 50), x, y, 1.15 * s); pg(fr, [(-230, -50), (240, -62), (238, -46), (-228, -36)], (206, 196, 176), x, y, 1.15 * s); pg(fr, [(-180, -48), (-80, -50), (-84, -130), (-176, -130)], (214, 206, 188), x, y, 1.15 * s); li(fr, (-130, -130), (-130, -210), (60, 52, 48), 14, x, y, 1.15 * s); pg(fr, [(10, -56), (130, -58), (130, -150), (10, -150)], (150, 110, 66), x, y, 1.15 * s); [li(fr, (10, -56 - 31 * q), (130, -58 - 31 * q), (104, 74, 46), 5, x, y, 1.15 * s) for q in range(4)]; blit(fr, text_spr('1', 'osw', int(60 * s), (60, 40, 30), 700), x + 70 * 1.15 * s, y - 104 * 1.15 * s, 1, 'cm')
        [ci(fr, 0, 0, (12 + 26 * q / 7) * s, mul((150, 146, 140), 1.0), x - 150 * s - 34 * q * s - 10 * math.sin(t + q), y - (240 + 22 * q) * s) for q in range(7)]; return _push(fr, push, .55)
    if kind == 'house':
        gy = gyo(.72, .59); fr = grad(H, W, (138, 190, 222), (248, 232, 200)); y0 = int(gy - H * (.10 if not V else .05)); _sea(fr, y0, t, (112, 160, 190), (80, 128, 164)); x = (W * .80 + 14 * t) % (W * 1.2) - W * .05 if not V else W * .80 + 6 * math.sin(t * .4); pg(fr, [(-70, 0), (70, 0), (46, 24), (-50, 24)], (240, 238, 230), x, y0 + 26, s); pg(fr, [(-4, -8), (-4, -190), (-76, -8)], (252, 250, 244), x, y0 + 26, s); pg(fr, [(4, -8), (4, -170), (60, -8)], (236, 232, 222), x, y0 + 26, s); cv2.rectangle(fr, (0, gy), (W, H), (176, 176, 120), -1); X = W * (.30 if not V else .30); z = 1.35 * s; pg(fr, [(-230, 40), (210, 40), (210, -170), (-230, -170)], (236, 232, 220), X, gy, z); [li(fr, (-230, 40 - 26 * q), (210, 40 - 26 * q), (208, 204, 192), 3, X, gy, z) for q in range(8)]; pg(fr, [(-262, -164), (-10, -290), (242, -164)], (112, 122, 128), X, gy, z); [pg(fr, [(a, -60), (a + 70, -60), (a + 70, -130), (a, -130)], (110, 150, 176), X, gy, z) for a in (-190, 90)]; pg(fr, [(-40, 40), (40, 40), (40, -120), (-40, -120)], (110, 82, 60), X, gy, z)
        X, y = W * (.63 if not V else .72), gy + 170 * s; li(fr, (-110, -70), (170, -70), (134, 96, 66), 15, X, y, 1.2 * s); [li(fr, (a, -66), (a, 10), (120, 86, 60), 11, X, y, 1.2 * s) for a in (-90, 150)]; pg(fr, [(20, -78), (110, -78), (124, -92), (34, -92)], (250, 248, 240), X, y, 1.2 * s); q = -150; c = (120, 116, 128); li(fr, (q, -46), (q + 60, -46), (90, 86, 90), 26, X, y, 1.2 * s); li(fr, (q + 60, -46), (q + 62, 10), (90, 86, 90), 20, X, y, 1.2 * s); pg(fr, [(q - 30, -36), (q - 34, -140), (q - 12, -164), (q + 22, -164), (q + 34, -136), (q + 26, -36)], c, X, y, 1.2 * s); li(fr, (q + 8, -146), (q + 110, -88), mul(c, .82), 15, X, y, 1.2 * s); li(fr, (q + 110, -88), (q + 128 + 6 * math.sin(t * 7), -112), (40, 40, 50), 5, X, y, 1.2 * s); ci(fr, q + 6, -192, 26, SKIN, X, y, 1.2 * s); [ci(fr, q + 6 - 26 * math.cos(a), -198 - 24 * math.sin(a), 15, (236, 236, 240), X, y, 1.2 * s) for a in np.arange(-.7, 2.0, .35)]; return _push(fr, push, .55)
    fr = grad(H, W, (110, 80, 58), (66, 48, 38)); w, h = (900, 770) if not V else (960, 540); x0, y0 = (int(W * .47), 206) if not V else (60, 744); cv2.rectangle(fr, (x0 + 16, y0 + 18), (x0 + w + 16, y0 + h + 18), (36, 26, 22), -1); cv2.rectangle(fr, (x0, y0), (x0 + w, y0 + h), (238, 230, 208), -1); z = 1.0        # the letter, typed
    blit(fr, text_spr('Peconic, Long Island', 'mono', 28, (60, 56, 56), 500), x0 + w - 40, y0 + 36, 1, 'rt'); blit(fr, text_spr('August 2nd, 1939', 'mono', 28, (60, 56, 56), 500), x0 + w - 40, y0 + 76, 1, 'rt'); r = np.random.default_rng(3)
    if kind == 'page':
        blit(fr, text_spr('Sir:', 'mono', 32, (40, 38, 40), 500), x0 + 46, y0 + 150); nl = (h - 260) // 46; u = min(1, max(0, (t - T) / 6)) * nl
        for j in range(nl): k = min(1, max(0, u - j)); x = 0; [(cv2.rectangle(fr, (int(x0 + 46 + a), y0 + 216 + 46 * j), (int(x0 + 46 + a + b), y0 + 230 + 46 * j), (120, 112, 104), -1) if (a + b) < (w - 92) * k else None) for a, b in ((0, 120), (136, 60 + 90 * r.random()), (310, 170), (500, 60 + 60 * r.random()), (640, 200))]
    else:
        for j, (ln, tm) in enumerate(BOATL):
            k = min(1, max(0, (t - T - tm) / .8)); m = int(len(ln) * k); m and blit(fr, text_spr(ln[:m], 'mono', 40 if not V else 42, (150, 26, 24) if j in (1, 2) else (36, 34, 38), 500), x0 + 46, y0 + (230 + 92 * j if not V else 150 + 74 * j))
    return _push(fr, push, .5)


BOATL = [('"A single bomb of this type,', .3), ('carried by boat', 1.6), ('and exploded in a port,', 2.5), ('might very well destroy', 3.8), ('the whole port ..."', 4.9)]


# ---- Rotterdam
def _rott():
    im = grad(H, W, (128, 168, 204), (250, 228, 196)); y0 = gyo(.62, .53); r = np.random.default_rng(31); k = 1.0 if not V else .62
    for i in range(5 if not V else 4):
        x = W * (.08 + .22 * i) if not V else W * (.06 + .30 * i); c = ((52, 96, 160), (190, 60, 48))[i % 2]; [li(im, (q, 0), (q, -330), c, 15, x, y0, k) for q in (-50, 60)]; li(im, (-190, -330), (210, -330), c, 17, x, y0, k); li(im, (0, -330), (0, -430), c, 11, x, y0, k); li(im, (0, -430), (200, -334), c, 5, x, y0, k); li(im, (0, -430), (-180, -334), c, 5, x, y0, k); li(im, (120, -326), (120, -210), (70, 76, 88), 4, x, y0, k)
    for i in range(34): x = W * r.random(); [pg(im, [(0, 0), (74, 0), (74, -32), (0, -32)], ((176, 70, 54), (60, 110, 150), (206, 160, 70), (90, 130, 100), (150, 154, 160))[int(r.integers(5))], x, y0 - 32 * j * k * 1.0, k) for j in range(1 + int(r.integers(3)))]
    im[y0:] = grad(H - y0, W, (112, 116, 124), (74, 78, 88)); [cv2.line(im, (int(W * (.1 + .2 * i)), H), (int(W * (.3 + .1 * i)), y0), (150, 148, 130), 4, cv2.LINE_AA) for i in range(5)]; return im


def port18(t, kind, push=0.0, T=0.0):
    fr = art('rot', _rott).copy(); glow = np.zeros_like(fr); gy = gyo(.80, .625); s = 1.2 if not V else .92; X = W * (.50 if not V else .54); y = gy + 60 * s; HV = (242, 120, 34)
    if kind == 'office':
        ty = gyo(.80, .635); im = np.full_like(fr, 0); im[:] = grad(H, W, (66, 78, 96), (42, 50, 66)); a, b, c, d = (int(W * .08), int(H * .12), int(W * .95), int(H * .62)) if not V else (int(W * .04), int(H * .385), int(W * .96), int(H * .57)); src = cv2.resize(fr[:, :], (c - a, d - b)) if not V else fr[b:d, a:c]; im[b:d, a:c] = src; [cv2.line(im, (a + (c - a) * q // 4, b), (a + (c - a) * q // 4, d), (42, 50, 66), 16) for q in range(5)]; cv2.rectangle(im, (a, b), (c, d), (42, 50, 66), 16); al = T > 0 and t > T
        bust(im, 'femke', W * (.46 if not V else .42), ty + 8, H * (.74 if not V else .315)); hx, hy = (W * .46 + H * .74 * .75 * .50, ty - H * .74 * .19) if not V else (W * .42 + H * .315 * .75 * .50, ty - H * .315 * .19); pg(im, [(-24, 60), (24, 60), (24, -60), (-24, -60)], (24, 28, 38), hx, hy, 1.0 * s); cv2.rectangle(im, (0, ty), (W, H), (96, 100, 110), -1); cv2.rectangle(im, (0, ty), (W, ty + 12), (140, 146, 158), -1)
        for i, a in enumerate((.76, .91) if not V else (.76,)): pg(im, [(-150, 0), (150, 0), (150, -190), (-150, -190)], (24, 28, 36), W * a, ty + 30, .9 * s); pg(im, [(-138, -12), (138, -12), (138, -178), (-138, -178)], (40, 90, 120), W * a, ty + 30, .9 * s); [li(im, (-120, -34 - 26 * j), (-120 + 190 * abs(math.sin(j * 1.7 + i)), -34 - 26 * j), (150, 220, 240), 8, W * a, ty + 30, .9 * s) for j in range(5)]
        if al: k = .5 + .5 * math.sin(t * 6); im = (im.astype(np.float32) * (1 - .30 * k) + np.array([230, 30, 20], np.float32) * .30 * k).astype(np.uint8)
        return _push(im, push, .55)
    if kind in ('truck', 'open', 'scale'):
        if kind == 'scale':
            pg(fr, [(-330, 12), (330, 12), (356, 40), (-356, 40)], (60, 64, 74), X, y - 4 * s, s); pg(fr, [(-330, 12), (330, 12), (330, 20), (-330, 20)], (236, 190, 60), X, y - 4 * s, s)
        icetruck(fr, glow, X, y, 1.12 * s, 1, 0, sign=True, back=1.0 if kind == 'open' else 0)
        if kind == 'truck': n = fade_in(t, T, .4); stander(fr, X - 420 * s if not V else X - 330 * s, y + 24 * s, 1.0 * s, HV, 1, (226, 190, 110), (60, 66, 84), arm=(64, -200) if n > .5 else None, cap=(246, 246, 244)); [stander(fr, X + a * s, y + 30 * s, .96 * s, HV, -1, (70, 54, 44), (60, 66, 84), cap=(246, 246, 244)) for a in ((420, 520) if not V else (330,))]
        if kind == 'open':
            [cone(fr, X - (262 + 17 * q) * 1.12 * s, y - (120 + 46 * (q % 3)) * s, .7 * s, ((250, 240, 214), (110, 66, 46), (214, 50, 70))[q % 3]) for q in range(4)]
            for i in range(4 if not V else 3): x = X + ((-470, -620, 410, 560)[i] if not V else (-400, 330, 440)[i]) * s; d = 1 if x < X else -1; k = fade_in(t, T, .3) if i == 0 else 0; c = (24, 40, 78) if i != 1 else HV; stander(fr, x, y + (24 + 10 * (i % 2)) * s - 6 * s * abs(math.sin(t * 7 + i)) * (t > T), 1.04 * s, c, d, (226, 190, 110) if i == 1 else (60, 46, 40), (28, 36, 62), arm=(56, -206) if k > 0 else None, cap=(246, 246, 244) if i == 1 else (24, 40, 78)); i != 1 and li(fr, (-30, -160), (30, -160), (230, 236, 90), 12, x, y + 24 * s, 1.04 * s); k > 0 and cone(fr, x + 58 * s * d, y - 196 * s, s, (214, 50, 70))
        if kind == 'scale':
            u = ease((t - T) / 1.6); v = int(2410 * u) if t > T else 0; bx, by, bw, bh = (int(W * .70), int(H * .205), 480, 250) if not V else (int(W / 2 - 260), 730, 520, 230); by = by if not V else 715; cv2.rectangle(fr, (bx, by), (bx + bw, by + bh), (16, 18, 24), -1); cv2.rectangle(fr, (bx, by), (bx + bw, by + bh), (90, 98, 112), 8); ov = v > 2000; blit(fr, text_spr(f'{v:,}', 'mono', 124, (255, 70, 50) if ov else (120, 255, 150), 500), bx + bw - 30, by + 26, 1, 'rt'); blit(fr, text_spr('KG', 'mono', 32, (150, 156, 168), 500), bx + bw - 34, by + bh - 52, 1, 'rt'); blit(fr, text_spr('PAPERS: 2,000', 'mono', 32, (230, 234, 240), 500), bx + 26, by + bh - 52); li(fr, (0, 0), (0, 1), (90, 98, 112), 1, bx, by); not V and cv2.line(fr, (bx + bw // 2, by + bh), (bx + bw // 2, int(y)), (70, 76, 88), 16, cv2.LINE_AA); [stander(fr, X + a * s, y + 34 * s, .98 * s, c, d, (226, 190, 110) if a < 0 else (60, 46, 40), (50, 56, 74), cap=(246, 246, 244) if a < 0 else (24, 40, 78), arm=(60, -180) if a < 0 else None) for a, c, d in ((-440 if not V else -400, HV, 1), (430 if not V else 390, (24, 40, 78), -1))]
    if kind == 'siren':
        r = np.random.default_rng(12); k = .5 + .5 * math.sin(t * 6)
        for i in range(3): x = W * (.18 + .32 * i); a = t * 4 + i; yy = gy - H * (.24 if not V else .13); li(fr, (0, 0), (0, 150), (60, 66, 78), 10, x, yy, s); ci(fr, 0, -6, 24, (255, 60, 40), x, yy, s); cv2.ellipse(glow, (int(x), int(yy)), (int(340 * s), int(40 * s)), math.degrees(a), 0, 360, (70, 14, 10), -1, cv2.LINE_AA)
        for row, (yy, z) in enumerate(((.00, .62), (.05, .82), (.115, 1.05)) if not V else ((.00, .52), (.028, .66), (.06, .82))):
            n = 11 if not V else 9; w = W + 400
            for i in range(n): x = w - (i * w / n + 70 * r.random() + t * (300 + 80 * row) * s) % w - 150; c = HV if r.random() < .6 else PARK[int(r.integers(5))]; runner(fr, x, gy + H * yy, s * z, c, t * 11 + i * 1.9 + row, -1, pack=False)
        if not V: x = (W * 1.1 - (t - T) * 250); pg(fr, [(-150, 0), (150, 0), (150, -60), (90, -110), (-90, -110), (-150, -70)], (236, 180, 60), x, gy + H * .16, 1.2); [ci(fr, a, 0, 28, (24, 26, 30), x, gy + H * .16, 1.2) for a in (-90, 90)]
        fr = (fr.astype(np.float32) * (1 - .22 * k) + np.array([220, 30, 20], np.float32) * .22 * k).astype(np.uint8)
    return _push(fin(fr, glow, 9), push, .55)


def wall18(t, T, push=0.0):
    """inside the truck: the ice cream slides away, and there is a wall"""
    fr = grad(H, W, (196, 206, 216), (140, 152, 168)); glow = np.zeros_like(fr); x0, y0, x1, y1 = (int(W * .20), int(H * .10), int(W * .80), int(H * .86)) if not V else (int(W * .07), int(H * .385), int(W * .93), int(H * .675)); cv2.rectangle(fr, (0, 0), (W, H), (214, 220, 226), -1); cv2.rectangle(fr, (x0, y0), (x1, y1), (92, 104, 120), -1); a, b, c, d = x0 + 70, y0 + 50, x1 - 70, y1 - 60; [cv2.line(fr, p, q, (130, 142, 158), 4, cv2.LINE_AA) for p, q in (((x0, y0), (a, b)), ((x1, y0), (c, b)), ((x0, y1), (a, d)), ((x1, y1), (c, d)))]; cv2.rectangle(fr, (a, b), (c, d), (112, 118, 126), -1); [cv2.circle(fr, (int(a + 24 + (c - a - 48) * i / 9), y), 7, (70, 76, 84), -1, cv2.LINE_AA) for i in range(10) for y in (b + 22, d - 22)]; cx, cy = (a + c) // 2, (b + d) // 2; cv2.line(fr, (cx, b), (cx, d), (52, 56, 64), 7); k = .5 + .5 * math.sin(t * 5); v = fade_in(t, T + .8, .6)
    cv2.line(fr, (cx, b + 10), (cx, d - 10), mul((255, 70, 40), .3 + .7 * k * v), 5); cv2.line(glow, (cx, b + 10), (cx, d - 10), mul((255, 40, 20), k * v), 60)
    [cv2.ellipse(fr, (cx, cy), (int(60 + 60 * q + 60 * (t * .8 % 1)), int((60 + 60 * q + 60 * (t * .8 % 1)) * .9)), 0, 0, 360, mul((255, 130, 100), max(0, .8 - .2 * q) * v), 4, cv2.LINE_AA) for q in range(3)] if v > .1 else None
    u = ease((t - T) / 1.1); C = ((250, 240, 214), (110, 66, 46), (214, 50, 70))
    for j in range(4):
        for i in range(8 if not V else 6): side = -1 if i < (4 if not V else 3) else 1; w = (c - a) / (8 if not V else 6); h = (d - b) / 4; x = a + w * i + side * u * (c - a) * .56; y = b + h * j; q = max(x0 + 4, x + 5), min(x1 - 4, x + w - 5); q[1] > q[0] + 4 and (cv2.rectangle(fr, (int(q[0]), int(y + h * .24)), (int(q[1]), int(y + h - 8)), C[(i + j) % 3], -1), cv2.rectangle(fr, (int(q[0]), int(y + h * .12)), (int(q[1]), int(y + h * .28)), (246, 248, 250), -1))
    cv2.rectangle(fr, (0, 0), (x0, H), (222, 226, 230), -1); cv2.rectangle(fr, (x1, 0), (W, H), (222, 226, 230), -1); cv2.rectangle(fr, (x0, y0), (x1, y1), (70, 78, 90), 12); return _push(fin(fr, glow, 12), push, .5)


def whiteN(t, T, push=0.0):
    """the phone line in the kitchen: a white window, far away"""
    fr = np.zeros((H, W, 3), np.float32); k = max(0.0, t - T); w = min(1, k / .12) * math.exp(-max(0, k - .9) * 1.1); fr[:] = np.array([8, 9, 12], np.float32) * (1 - w) + np.array([255, 253, 246], np.float32) * w; return fr.astype(np.uint8)


# ------------------------------------------------------------------ geography: the whole world, not only Europe
for _f in json.load(open(os.path.join(A, 'ne_10m_admin_0_countries.geojson')))['features']:
    _k = _f['properties']['ADM0_A3']
    if _k in COUNTRIES and _k not in ('RUS', 'NOR', 'FRA', 'KAZ', 'IND', 'CHN', 'SAU', 'IRN', 'PAK'): continue
    _g = shape(_f['geometry']).intersection(box(-170, -45, 179.9, 83.5))
    if _g.is_empty: continue
    COUNTRIES[_k] = transform(lambda x, y, z=None: merc(x, y), _g.simplify(0.004, preserve_topology=False))
    if _k not in COUNTRIES_RAW: COUNTRIES_RAW.append(_k)
# Crimea: Natural Earth draws it with Russia; the internationally recognised border is the Ukrainian one
from shapely.ops import unary_union as _uu
_q = [merc(32.2, 46.35), merc(36.75, 44.2)]; _bx = box(min(float(p[0]) for p in _q), min(float(p[1]) for p in _q), max(float(p[0]) for p in _q), max(float(p[1]) for p in _q)); _ps = list(getattr(COUNTRIES['RUS'], 'geoms', [COUNTRIES['RUS']])); _cr = [p for p in _ps if _bx.contains(p.centroid) and _bx.buffer(2).contains(p)]
if _cr: print('Crimea parts', len(_cr)); COUNTRIES['RUS'] = _uu([p for p in _ps if p not in _cr]); COUNTRIES['UKR'] = _uu([COUNTRIES['UKR'].buffer(0.02)] + [p.buffer(0.02) for p in _cr])
polys.cache_clear()
ALL = list(COUNTRIES.keys())


def _ice_polys():
    if 'ice' not in _ART:
        o = []
        for f in json.load(open(os.path.join(A, 'glac_50m.geojson')))['features']:
            g = shape(f['geometry'])
            for p in getattr(g, 'geoms', [g]):
                if p.bounds[2] < -10 and p.bounds[3] > 59: q = np.asarray(p.exterior.coords); o.append(np.c_[merc(q[:, 0], q[:, 1])])
        _ART['ice'] = o
    return _ART['ice']


def pulse(fr, x, y, t, col, r=70, n=2):
    for k in range(n):
        q = ((t * 45 + k * r / n) % r)
        cv2.circle(fr, (int(x), int(y)), int(q) + 10, tuple(int(v * (1 - q / r)) for v in col), 2, cv2.LINE_AA)


def dot(fr, glow, x, y, r, col, g=1.0):
    cv2.circle(fr, (int(x), int(y)), int(r), col, -1, cv2.LINE_AA)
    if g > 0: cv2.circle(glow, (int(x), int(y)), int(r * 1.7), tuple(int(v * 0.6 * g) for v in col), -1, cv2.LINE_AA)


def shipicon(fr, x, y, s, col, d=1):
    I = lambda q: np.round(np.array([(a * d, b) for a, b in q]) * s + (x, y)).astype(np.int32)
    cv2.fillPoly(fr, [I([(-1.1, 0), (1.25, 0), (0.95, 0.42), (-0.95, 0.42)])], col, cv2.LINE_AA); cv2.fillPoly(fr, [I([(-0.45, -0.45), (0.3, -0.45), (0.42, 0), (-0.5, 0)])], col, cv2.LINE_AA)
    cv2.line(fr, tuple(I([(-0.05, -0.45)])[0]), tuple(I([(-0.05, -0.95)])[0]), col, max(1, int(s * 0.12)), cv2.LINE_AA)


def subicon(fr, x, y, s, col, d=1):
    cv2.ellipse(fr, (int(x), int(y)), (int(s * 1.35), int(s * 0.32)), 0, 0, 360, col, -1, cv2.LINE_AA); cv2.rectangle(fr, (int(x - s * 0.25), int(y - s * 0.62)), (int(x + s * 0.25), int(y)), col, -1)


def track(fr, glow, c, a, b, u, col, curv=0.14, wd=3, head=7, seg=9):
    """a dashed arc that grows from a to b (geographic points); returns the head"""
    pth = bez(scr(*a, c), scr(*b, c), curv, 90); m = int(89 * min(1, max(0, u)))
    if m < 2: return pth[0]
    dashed(fr, [tuple(q) for q in pth[:m:2]], col, wd, seg)
    if head: dot(fr, glow, *pth[m - 1], head, col, 0.8)
    return pth[m - 1]



def geoline(fr, glow, c, lines, col, w, gk=.5):
    for l in lines:
        p = np.array([scr(a, b, c) for a, b in l], np.float32); cv2.polylines(fr, [p.astype(np.int32)], False, col, w, cv2.LINE_AA); gk and cv2.polylines(glow, [p.astype(np.int32)], False, mul(col, gk), w + 3)


def bigarrow(fr, glow, p0, p1, u, col, w=16, curv=.12):
    if u <= .04: return p0
    q = bez(p0, p1, curv, 60)[:max(3, int(60 * u))]; cv2.polylines(fr, [q.astype(np.int32)], False, col, w, cv2.LINE_AA); cv2.polylines(glow, [q.astype(np.int32)], False, mul(col, .5), w); d = q[-1] - q[-3]; d = d / (np.hypot(*d) + 1e-6); n = np.array([-d[1], d[0]]); cv2.fillPoly(fr, [np.array([q[-1] + d * w * 2.6, q[-1] + n * w * 1.7, q[-1] - n * w * 1.7]).astype(np.int32)], col, cv2.LINE_AA); return q[-1]


def _planeR(fr, x, y, s, c=(240, 244, 250), ang=0.0):
    q = [(0, -34), (8, -8), (40, 14), (40, 22), (8, 12), (6, 28), (16, 36), (16, 42), (0, 38), (-16, 42), (-16, 36), (-6, 28), (-8, 12), (-40, 22), (-40, 14), (-8, -8)]; a, b = math.cos(ang), math.sin(ang); pg(fr, [(u * a - v * b, u * b + v * a) for u, v in q], c, x, y, s)


# ------------------------------------------------------------------ frame
FACTOR = {'moldova': 0.42, 'votes': 0.42, 'find': 0.42, 'fjl': 0.0, 'keys': 0.30, 'keys2': 0.30, 'phones': 0.42, 'route': 0.40, 'rott': 0.10, 'rott2': 0.05, 'nato': 0.42, 'poll': 0.42}
FEDS = ('moldova', 'votes', 'keys', 'keys2', 'phones', 'route', 'rott', 'rott2', 'nato', 'poll')
REALS = ('hut', 'eat', 'plane', 'empty', 'game', 'gmsg', 'gchain', 'report', 'house', 'page', 'quote', 'boat')
YESV = ['POL', 'LTU', 'LVA', 'EST', 'FIN', 'ROU', 'SWE', 'DEU', 'FRA', 'LUX']
NOV = ['ITA', 'ESP', 'PRT', 'GRC', 'BGR', 'SVN', 'HRV', 'CYP', 'BEL', 'HUN']
NATO36 = set('ALB BEL BGR HRV CZE DNK EST FIN FRA DEU GRC HUN ISL ITA LVA LTU LUX MNE NLD MKD NOR POL PRT ROU SVK SVN ESP SWE TUR GBR USA CAN'.split())


def vote_t(k): return T_VOTE + .16 * YESV.index(k) if k in YESV else T_NO + .16 * NOV.index(k)


def fills_for(t, sid):
    if sid == 'moldova': return [({'RUS'}, REDC, 0.22), (FED - {'MDA'}, BLUE, 0.22), ({'MDA'}, REDC, 0.30 + .14 * math.sin(t * 3))]
    if sid == 'votes': return [(FED, BLUE, .10)] + [({k}, (70, 200, 120) if k in YESV else (226, 80, 60), .52 * fade_in(t, vote_t(k), .25)) for k in YESV + NOV] + [({'MDA'}, GOLD, (.30 + .25 * math.sin(t * 5)) * fade_in(t, T_SIL, .3))]
    if sid == 'find': return [({'RUS'}, REDC, 0.24)]
    if sid == 'fjl': return [({'RUS', 'NOR'}, (206, 220, 240), 0.62)]
    if sid in ('keys', 'keys2'): return [({'LUX'}, BLUE, 0.35)]
    if sid == 'phones': return [(FED, BLUE, 0.34), ({'RUS'}, REDC, 0.20), ({'USA', 'CHN'}, (110, 130, 160), 0.32)]
    if sid == 'route': return [(FED, BLUE, 0.24)]
    if sid in ('rott', 'rott2'): return [({'NLD'}, (236, 130, 50), 0.16)]
    if sid in ('nato', 'poll'):
        u = fade_in(t, T_NATO, .8) if sid == 'nato' else 1; return [(FED, BLUE, 0.28), (NATO36 - FED, (120, 160, 225), .28 * u), ({'NLD'}, (236, 90, 50), .60), ({'USA'}, GOLD, .18 * u + (.12 * math.sin(t * 4) if sid == 'poll' else 0))]
    return []


def pushk(t, sid):
    o = next((s for s in SCENES if s['id'] == sid and s['t0'] <= t < s['t1']), None) or next(s for s in SCENES if s['id'] == sid); return ease(min(1, max(0, (t - o['t0']) / (o['t1'] - o['t0']))))


def drawn(t, sid):
    p = pushk(t, sid)
    if sid == 'open':
        if t < S('c0a') - .15: return desk18(t, 'mic', p)
        if t < S('c0b') - .1: return ice18(t, 'ride', p)
        if t < T_NOB: return old18(t, 'look', p)
        if t < T_MIC0: return ice18(t, 'wide', p)
        if t < S('c0d') - .1: return desk18(t, 'msg', p)
        return ice18(t, 'ride', p)
    if sid == 'minister': return minister18(t, p)
    if sid == 'basew': return ice18(t, 'wide', p)
    if sid == 'hut': return st44(t, 'hut', p)
    if sid == 'eat': return st44(t, 'hut' if t < T_BEARM + 1.9 else 'eat', p, T_VEG) if t > T_BEARM + 1.9 or t < T_BEARM else st44(t, 'gone', p)
    if sid == 'plane': return st44(t, 'plane', p, T_WHEEL)
    if sid in ('empty', 'story'): return st44(t, 'gone', p)
    if sid == 'jan': return desk18(t, 'janis', p)
    if sid == 'wait': return desk18(t, 'janisw', p, T_FAR)
    if sid == 'jan2': return desk18(t, 'janis', p)
    if sid == 'chess': return chess18(t, 1e9, p)
    if sid == 'chess2': return chess18(t, T_KNIGHT, p)
    if sid == 'cold': return desk18(t, 'cold', p, S('n12') + 1.2)
    if sid == 'msgr': return desk18(t, 'msg', p)
    if sid == 'office': return desk18(t, 'office', p, T_CMD + 1.2)
    if sid == 'office2': return desk18(t, 'office2', p, T_SEM)
    if sid == 'game': return game83(t, 'room', p)
    if sid == 'gmsg': return game83(t, 'msg', p, T_FIRE)
    if sid == 'gchain': return game83(t, 'msg', p, T_FIRE) if t < T_CHAIN else game83(t, 'chain', p, T_CHAIN)
    if sid == 'report': return game83(t, 'chain', p, T_CHAIN) if t < T_29 - .3 else game83(t, 'report', p, T_29)
    if sid == 'win': return desk18(t, 'win', p)
    if sid == 'mic': return desk18(t, 'mic', p)
    if sid == 'ride': return ice18(t, 'ride', p)
    if sid == 'sat': return sat18(t, S('n22') + .5, T_148 + .4, 1e9, p)
    if sid == 'sat2': return sat18(t, 0, 1, T_DOOR + 1.2, p)
    if sid == 'two': return ice18(t, 'two', p, T_DOOR - .1)
    if sid == 'look': return old18(t, 'look', p)
    if sid == 'talk': return old18(t, 'talk', p)
    if sid == 'bears': return old18(t, 'bears', p, T_BEAR + .4)
    if sid == 'backs': return old18(t, 'back', p)
    if sid == 'flash': return old18(t, 'flash', p, T_WHITE)
    if sid in ('column', 'column2'): return old18(t, 'column', p, T_WHITE + 1.0)
    if sid == 'brun': return old18(t, 'run', p, T_RUN)
    if sid in ('tvgen', 'tvgen2'): return tvset(t, 'news16', push=p)
    if sid == 'tvtalk': return tvset(t, 'news16', push=p)
    if sid == 'video': return quiet18(t, 'phone', p)
    if sid == 'paris': return quiet18(t, 'paris', p)
    if sid == 'bed': return quiet18(t, 'sleep', p)
    if sid == 'eatm': return kitchen18(t, 'eat', p)
    if sid == 'tvnelu': return tvset(t, 'nelu18', push=p)
    if sid == 'stopm': return kitchen18(t, 'stop', p)
    if sid == 'flashb': return crane17(t, 'truck', T_FLASHB - .5, p)
    if sid == 'house': return let39(t, 'house', p)
    if sid == 'page': return let39(t, 'page', p, T_PAGE)
    if sid == 'quote': return let39(t, 'quote', p, T_QUOTE)
    if sid == 'boat': return let39(t, 'boat', p, T_BOAT)
    if sid == 'pcall': return kitchen18(t, 'count', p)
    if sid == 'femke': return port18(t, 'office', p)
    if sid == 'truck': return port18(t, 'truck', p, T_FOUND + .5)
    if sid == 'openb': return port18(t, 'open', p, T_LAUGH2)
    if sid == 'femke2': return port18(t, 'office', p)
    if sid == 'mask': return kitchen18(t, 'count', p)
    if sid == 'scale': return port18(t, 'scale', p, T_SCALE)
    if sid == 'wall': return wall18(t, T_WALL, p)
    if sid in ('alarm', 'count'): return port18(t, 'office', p, .01)
    if sid == 'siren': return port18(t, 'siren', p, S('n48'))
    if sid == 'mcount': return kitchen18(t, 'count', p)
    if sid == 'bang': return whiteN(t, T_BANG, p)
    if sid == 'ringw': return redphone(t, 1.0 if (t - T_RING) % 2.4 < 1.5 else 0, 0, p)


def render(t):
    sc = next((s for s in SCENES if s['t0'] <= t < s['t1']), SCENES[-1])
    if sc.get('card'):
        return render_card(t, sc)
    sid = sc['id']; c = sc['a']
    if sid in ART:
        fr = drawn(t, sid)
        if sid in ('wall', 'win') or (sid == 'open' and T_NOB < t < S('c0d')):        # alarm: the edges breathe red
            k = 0.15 * (0.5 + 0.5 * math.sin(t * 4.2)); fr = (fr.astype(np.float32) * (1 - k * (1 - VIG * 0.9)) + np.array([200, 20, 16], np.float32) * k * (1 - VIG * 0.9) * 1.6).clip(0, 255).astype(np.uint8)
    else:
        c = shot_cam(sc, t)
        base, lights = scene_map(sc).render(c)
        fr = base.copy()
        for isos, col, a in fills_for(t, sid):
            if a <= 0: continue
            ps = scr_polys(isos, c)
            if not ps: continue
            ov = fr.copy(); cv2.fillPoly(ov, ps, col, cv2.LINE_AA)
            cv2.addWeighted(ov, a, fr, 1 - a, 0, fr)
        L = lights.astype(np.float32) * (FACTOR.get(sid, 0.6) / 120.0)
        fr = (np.clip(fr.astype(np.float32) / 255 + L, 0, 1) * 255).astype(np.uint8)
        cv2.polylines(fr, scr_polys(ALL, c), True, BORDER, 1, cv2.LINE_AA)
        glow = np.zeros_like(fr)
        if sid in FEDS:                                              # the border of the Federation
            ps = scr_polys(FED, c)
            cv2.polylines(fr, ps, True, (130, 175, 255), 2, cv2.LINE_AA); cv2.polylines(glow, ps, True, (48, 88, 184), 3, cv2.LINE_AA)
        scene_fx(fr, glow, sid, t, c)
        fr = cv2.add(fr, cv2.GaussianBlur(glow, (0, 0), 9 if V else 8))
        fr = rotate(fr, scene_angle(sc, t))
    dim = 0.0
    if dim > 0: fr = (fr.astype(np.float32) * (1 - dim)).astype(np.uint8)
    if sid in REALS:                                                 # real history: slightly desaturated
        g = fr.mean(2, keepdims=True); fr = (fr.astype(np.float32) * 0.70 + g * np.array([1.06, 1.0, 0.90], np.float32) * 0.30).clip(0, 255).astype(np.uint8)
    fr = (fr.astype(np.float32) * VIG).astype(np.uint8)
    overlays(fr, t, sid, c)
    return fr



def way(c, pts, u, n=140):
    q = np.array([scr(*p, c) for p in pts], float); d_ = np.r_[0, np.cumsum(np.hypot(*(q[1:] - q[:-1]).T))]; s_ = np.linspace(0, d_[-1] * min(1, max(0, u)), n); return np.c_[np.interp(s_, d_, q[:, 0]), np.interp(s_, d_, q[:, 1])]



def trucki(fr, x, y, s, d=1):
    pg(fr, [(-40, 0), (14, 0), (14, -40), (-40, -40)], (240, 242, 244), x, y, s, d); pg(fr, [(16, 0), (40, 0), (40, -16), (32, -32), (16, -32)], (214, 218, 224), x, y, s, d); [ci(fr, q, 2, 8, (20, 22, 26), x, y, s, d) for q in (-24, 24)]; ci(fr, -13, -24, 9, (244, 150, 176), x, y, s, d); pg(fr, [(-20, -20), (-6, -20), (-13, -6)], (226, 170, 96), x, y, s, d)



def scene_fx(fr, glow, sid, t, c):
    BL, RD = (60, 130, 245), RED_
    def pt(p, txt, side='r', col=BL, sz=P - 2, a=1.0):
        x, y = scr(*p, c)
        if a > 0 and on_screen(x, y): pin(fr, x, y, txt, sz, side, color=col, alpha=a)
        return x, y
    def lab(p, txt, sz, col, a=.9):
        X, Y = scr(*p, c); on_screen(X, Y) and blit(fr, text_spr(txt, 'osw', sz, col, 700, stroke=3), X, Y, a, 'cm')
    if sid == 'moldova':
        x, y = pt(FIELD, '03:12', 'b' if not V else 'l', RD, P + 8); pulse(fr, x, y, t, RD, 170, 3); q = pt(MOSCOW, 'THE GENERAL', 't' if not V else 'b', RD, P + 4); u = fade_in(t, W_('n1', 'ten', .55) - .3, .3); pth = bez(np.array(q), np.array((x, y)), .14, 60); dashed(fr, [tuple(v) for v in pth[::2]], RD, 5, 9)
        for i in range(10): a = fade_in(t, W_('n1', 'ten', .55) - .3 + .08 * i, .15); X, Y = q[0] + (-190 + 42 * i) * (1 if not V else .92), q[1] + (128 if not V else 160); a > .3 and (pg(fr, [(-9, 0), (9, 0), (9, -44), (0, -66), (-9, -44)], (240, 90, 70), X, Y, 1.0), pg(fr, [(-9, 0), (-18, 10), (18, 10), (9, 0)], (240, 90, 70), X, Y, 1.0))
        lab((28.3, 47.5) if not V else (28.6, 48.5), 'MOLDOVA', 46, (255, 240, 200))
    if sid == 'votes':
        for k in YESV + NOV:
            a = fade_in(t, vote_t(k), .2); x, y = scr(*CAP[k], c); col = (150, 240, 175) if k in YESV else (255, 130, 110)
            if a > 0 and on_screen(x, y): dot(fr, glow, x, y, 9, col, 1.4); q = t - vote_t(k); q < .7 and cv2.circle(fr, (int(x), int(y)), int(12 + 60 * q), mul(col, 1 - q / .7), 3, cv2.LINE_AA)
        if t > T_SIL: x, y = pt(CAP['MDA'], 'MOLDOVA: ?', 'r' if not V else 'l', AMBER, P + 6, fade_in(t, T_SIL, .3)); pulse(fr, x, y, t, GOLD, 170, 3)
    if sid == 'find':
        for i, p in enumerate(BASES):
            x, y = scr(*p, c); a = fade_in(t, T_FIND + .12 * i, .15); k = fade_in(t, T_FIND + 1.3 + .1 * i, .15)
            if a > 0 and on_screen(x, y): dot(fr, glow, x, y, 10, mul((255, 120, 90), a), .8); k > .5 and x_mark(fr, x, y, 20, (210, 216, 226), 4)
        a = fade_in(t, T_FIND + 2.2, .3); x, y = scr(*FJL, c)
        if a > 0: pt(FJL, '?', 'r', AMBER, P + 14, a); pulse(fr, x, y, t, AMBER, 190, 3)
        t < T_FIND and pt(MOSCOW, 'MOSCOW', 'b', RD, P + 2)
    if sid == 'fjl': x, y = pt(FJL, 'THE BASE', 't' if not V else 'b', RD, P + 8); pulse(fr, x, y, t, RD, 170, 3); lab((57, 79.6) if not V else (50.5, 79.55), 'FRANZ JOSEF LAND', 46 if not V else 44, (255, 255, 255)); X = int(x - (420 if not V else 330)); li(fr, (0, 40), (0, -330), WHT, 6, X, y, 1.0); pg(fr, [(-16, -326), (16, -326), (0, -366)], WHT, X, y, 1.0); blit(fr, text_spr('NORTH POLE', 'osw', 36, (255, 255, 255), 700, stroke=3), X + 26, y - 350, 1); blit(fr, text_spr('1,000 KM', 'osw', 52, (255, 205, 90), 700, stroke=3), X + 26, y - 300, 1)
    if sid == 'phones':
        q0 = scr(*BRUX, c); ends = ((WASH, 'WASHINGTON', T_WA, 'us1', 'us', 150, .18), (BEIJ, 'BEIJING', T_BE, 'cn1', 'cn', 930, -.18)); pt(BRUX, 'BRUSSELS', 't', BL, P + 2)
        for p, n, tm, lid, fl_, vx, cv in ends:
            a = fade_in(t, tm, .3)
            if a <= .1: continue
            q1 = scr(*p, c) if not V else (vx, 1000); talk = S(lid) - .2 < t < E(lid) + .3; col = RD if t > T_STOPW else GOLD; pth = bez(np.array(q0), np.array(q1), cv, 80); m = max(2, int(79 * ease((t - tm) / 1.0))); dashed(fr, [tuple(v) for v in pth[:m:2]], col, 6 if talk else 4, 8); k = 1 - (t * .6) % 1; m > 70 and dot(fr, glow, *pth[int(78 * k)], 7, col, 1.2)
            if V: cv2.circle(fr, (vx, 1000), 70, mul((24, 34, 56), a), -1, cv2.LINE_AA); cv2.circle(fr, (vx, 1000), 70, mul(GOLD if talk else (120, 170, 255), a), 5, cv2.LINE_AA); fl = art('flg' + n, lambda: np.dstack([cv2.resize(np.asarray(Image.open(os.path.join(A, 'flags', fl_ + '.png')).convert('RGB')), (92, 58)), np.full((58, 92), 255, np.uint8)])); blit(fr, fl, vx, 1000, a, 'cm'); blit(fr, text_spr(n, 'osw', 36, (255, 255, 255), 700, stroke=3), vx, 876, a, 'ct')
            else: pt(p, n, 'b', BL, P + 4, a)
            (talk or t < S('cn1')) and pulse(fr, *q1, t, GOLD, 130, 3)
        if S('fr1') - .2 < t: pulse(fr, *q0, t, BL, 170, 3)
    if sid in ('keys', 'keys2') and not V: pt(LUXB, 'LUXEMBOURG', 'b', BL, P)
    if sid == 'route':
        u = ease((t - S('n38') - .3) / max(2.5, T_SIX - S('n38'))); pth = way(c, ROUTE, u, 220); cv2.polylines(fr, [pth.astype(np.int32)], False, AMBER, 6, cv2.LINE_AA); cv2.polylines(glow, [pth.astype(np.int32)], False, (120, 70, 20), 9); h = pth[-1]; pt(CONS, 'CONSTANȚA', 't' if not V else 'l', BL, P + 4); shipicon(fr, h[0], h[1], 26, (250, 250, 252), -1); pulse(fr, h[0], h[1], t, RD, 150, 3); [(lambda q: pill(fr, f'DAY {d_}', q[0], q[1] + 44, P - 2, (20, 10, 0), (240, 170, 70), 1, 'cm'))(way(c, ROUTE, f, 40)[-1]) for d_, f in ((2, .24), (5, .55), (7, .78)) if u > f]
    if sid in ('rott', 'rott2'):
        x, y = pt(ROTT, 'ROTTERDAM', 'b' if sid == 'rott' else 'r', BL, P + 8)
        if sid == 'rott': X, Y = pt(MAAS, 'THE PORT', 'l' if not V else 't', AMBER, P + 4); pulse(fr, X, Y, t, AMBER, 170, 3); shipicon(fr, X - 60 - 60 * (1 - pushk(t, sid)), Y + (-60 if not V else 56), 30, (250, 250, 252), 1)
        else:
            X, Y = scr(*MAAS, c); k = t - T_BANG; r = 190 if not V else 165; rr = int(r * min(1, .3 + k * .25)); ov = fr.copy(); cv2.circle(ov, (int(X), int(Y)), rr, (255, 120, 50), -1, cv2.LINE_AA); cv2.circle(ov, (int(X), int(Y)), int(rr * .55), (255, 210, 130), -1, cv2.LINE_AA); cv2.addWeighted(ov, .42, fr, .58, 0, fr); cv2.circle(fr, (int(X), int(Y)), rr, (255, 150, 90), 5, cv2.LINE_AA); cv2.circle(glow, (int(X), int(Y)), rr, (110, 44, 16), -1); pulse(fr, X, Y, t, RD, 260, 3); pt(MAAS, 'THE PORT', 't', RD, P + 6); a = fade_in(t, T_KM, .3)
            if a > 0: p0, p1 = np.array((X, Y)), np.array((x, y)); u = ease((t - T_KM) / 1.0); e = p0 + (p1 - p0) * u; cv2.line(fr, tuple(p0.astype(int)), tuple(e.astype(int)), WHT, 6, cv2.LINE_AA); m = (p0 + p1) / 2; pill(fr, 'ALMOST 40 KM', m[0], m[1] + 50, P + 8, (20, 10, 0), (240, 170, 70), a, 'cm')
    if sid in ('nato', 'poll'):
        x, y = pt(ROTT, 'ROTTERDAM', 'r' if not V else 'b', RD, P + 4); pulse(fr, x, y, t, RD, 150, 3); a = fade_in(t, T_NATO + .2, .4) if sid == 'nato' else 1
        if a > 0: q1 = scr(*WASH, c) if not V else (150, 1010); pth = bez(np.array((x, y)), np.array(q1), .20, 80); m = max(2, int(79 * ease((t - T_NATO - .2) / 1.4))) if sid == 'nato' else 79; dashed(fr, [tuple(v) for v in pth[:m:2]], GOLD, 5, 8); m > 70 and (pulse(fr, *q1, t, GOLD, 150, 3), pt(WASH, 'WASHINGTON', 'b', AMBER, P + 4) if not V else pill(fr, 'WASHINGTON', 190, 1110, P, (20, 10, 0), (240, 170, 70), 1, 'cm'))


def _fed_sprite(w=480, h=300):
    im = np.zeros((h, w, 4), np.uint8); im[:] = (24, 52, 140, 255)
    cx, cy, R = w / 2, h / 2, h * 0.34
    for k in range(20):
        a = math.tau * k / 20 - math.pi / 2; x, y = cx + R * math.cos(a), cy + R * math.sin(a); q = []
        for j in range(10): r = (h * 0.045) * (1 if j % 2 == 0 else 0.42); b = -math.pi / 2 + j * math.pi / 5; q.append((x + r * math.cos(b), y + r * math.sin(b)))
        cv2.fillPoly(im, [np.round(q).astype(np.int32)], (255, 214, 70, 255), cv2.LINE_AA)
    return im

def _win(t, t0, t1, d=0.35):
    """fade window; in a TikTok part it waits for the hook card and leaves room for the 'next part' card"""
    if PART:
        p0, p1 = PARTS[PART][0], PARTS[PART][1]
        if t0 < p0 + 2.4: t0 = p0 + 2.4
        if PART < 6: t1 = min(t1, p1 - 2.3)
    return fade_in(t, t0, d) * (1 - fade_in(t, t1 - d, d)) if t1 > t0 else 0

def panel(fr, w, h, a, col, title=None, note=None, y=None):
    x, y = ((W - w) // 2 if V else W - w - 40), (y or (500 if V else 206))
    rect(fr, x, y, x + w, y + h, (6, 9, 15), 0.90 * a); rect(fr, x, y, x + w, y + 5, col, a)
    if title: blit(fr, text_spr(title, 'osw', 36, (255, 255, 255), 600, track=1), x + 24, y + 16, a)
    if note: blit(fr, text_spr(note, 'mono', 18, (150, 158, 172), 500), x + w - 22, y + 30, a, 'rt')
    return x, y

def keyglyph(fr, x, y, s, ang, col, a=1.0):
    ov = fr.copy(); ca, sa = math.cos(ang), math.sin(ang); R = lambda q: np.round([(x + s * (u * ca - v * sa), y + s * (u * sa + v * ca)) for u, v in q]).astype(np.int32)
    b = R([(0, -0.78)])[0]; cv2.circle(ov, tuple(int(v) for v in b), int(s * 0.34), col, max(3, int(s * 0.15)), cv2.LINE_AA)
    cv2.fillPoly(ov, [R([(-0.10, -0.44), (0.10, -0.44), (0.10, 0.80), (-0.10, 0.80)])], col, cv2.LINE_AA)
    for v in (0.38, 0.62): cv2.fillPoly(ov, [R([(0.08, v), (0.36, v), (0.36, v + 0.14), (0.08, v + 0.14)])], col, cv2.LINE_AA)
    cv2.addWeighted(ov, a, fr, 1 - a, 0, fr)

def keyroom(fr, t, a, turn, shown=(0, 0, 0), timer=None, focus=False, locks=False):
    """three locks; a key turns by 90 degrees and its lamp becomes green"""
    if a <= 0: return
    w, h = (1000, 590) if V else (840, 545); x, y = panel(fr, w, h, a, RED_ if timer is not None else VBLUE, 'THREE KEYS' if timer is None else 'KEY ROOM', 'ALL 3 MUST TURN' if timer is None else None)
    if timer is not None:
        s = int(math.ceil(timer)); blit(fr, text_spr(f'{s // 60}:{s % 60:02d}', 'osw', 84, RED_ if s <= 60 else (255, 255, 255), 700), x + w - 26, y + 4, a, 'rt'); blit(fr, text_spr('IMPACT IN', 'mono', 20, (190, 196, 206), 500), x + w - (225 if s < 600 else 260), y + 46, a, 'rt')
    r = 92 if V else 82
    for i, (n, who, wt) in enumerate(KEYS3):
        kn = fade_in(t, shown[i], 0.35) * a; k = a if locks else kn; cx_, cy_ = int(x + w * (i + 0.5) / 3), y + (290 if V else 268)
        if k <= 0: continue
        u = ease((t - turn[i]) / 0.55); on = u > 0.9; third = timer is not None and not on; bl = 0.55 + 0.45 * math.sin(t * 7)
        lamp = (90, 225, 130) if on else (tuple(int(v * bl) for v in (255, 70, 56)) if third else (92, 100, 116))
        ov = fr.copy(); cv2.circle(ov, (cx_, cy_), r + 26, (20, 26, 40), -1, cv2.LINE_AA); cv2.circle(ov, (cx_, cy_), r + 26, lamp, 5, cv2.LINE_AA)
        for q in range(8): an = math.tau * q / 8; cv2.circle(ov, (int(cx_ + (r + 10) * math.cos(an)), int(cy_ + (r + 10) * math.sin(an))), 4, (70, 80, 100), -1, cv2.LINE_AA)
        cv2.addWeighted(ov, k, fr, 1 - k, 0, fr)
        sh = 2.5 * math.sin(t * 31) if (third and focus and i == 2) else 0
        keyglyph(fr, cx_ + sh, cy_, r * 0.88, math.pi / 2 * u, (255, 214, 110) if not on else (150, 240, 175), k)
        blit(fr, text_spr(n, 'mono', 22, lamp if on or third else (170, 178, 192), 500), cx_, y + (128 if V else 116), k, 'ct')
        blit(fr, text_spr(who, 'osw', 44 if V else 40, (255, 255, 255), 700), cx_, y + h - 150, kn, 'ct'); blit(fr, text_spr(wt, 'mono', 22, (180, 188, 200), 500), cx_, y + h - 84, kn, 'ct')
        if locks and kn < a: blit(fr, text_spr('?', 'osw', 60, (150, 158, 172), 700), cx_, y + h - 160, a - kn, 'ct')

KEYS3 = [('KEY 1', 'LENA', 'A SOLDIER'), ('KEY 2', 'THE JUDGE', 'NAPLES'), ('KEY 3', 'RŪTA', 'A CIVILIAN')]
if not os.path.exists(os.path.join(HERE, 'assets/flags/fed.png')): Image.fromarray(_fed_sprite()[:, :, :3]).save(os.path.join(HERE, 'assets/flags/fed.png'))


# ------------------------------------------------------------------ overlays of episode 18
def numbox(fr, t, a, title, note, val, foot, col, y=None):
    if a <= 0: return
    w, h = (900, 280) if V else (700, 270); x, y = panel(fr, w, h, a, col, title, note, y); blit(fr, text_spr(val, 'osw', 132, (255, 255, 255), 700), x + 26, y + 58, a); blit(fr, text_spr(foot, 'mono', 22, (205, 210, 220), 500), x + 28, y + h - 42, a)


def mid_title(fr, l1, l2, a):
    if a <= 0: return
    if V: return big_title(fr, l1, l2, a, 485)
    blit(fr, text_spr(l1, 'osw', 104, (255, 255, 255), 700, stroke=4), W // 2, 170, a, 'ct'); blit(fr, text_spr(l2, 'osw', 80, (235, 64, 52), 700, stroke=4), W // 2, 298, a, 'ct')


POLL = [('1', 'FIGHT', 'An attack on one is an attack on all', (235, 110, 90)), ('2', 'TALK', 'First ask who it was', (120, 170, 255)), ('3', 'DO NOT PICK UP THE PHONE', 'It is not our war', (230, 190, 110))]


def votebox(fr, t, a, y=None):
    if a <= 0: return
    ny, nn = sum(t >= vote_t(k) for k in YESV), sum(t >= vote_t(k) for k in NOV); w, h = (900, 270) if V else (800, 290); x, y = panel(fr, w, h, a, AMBER, 'A BOMB?', '21 COUNTRIES', y); blit(fr, text_spr(f'{ny} YES', 'osw', 124, GREEN, 700), x + 30, y + 62, a); blit(fr, text_spr(f'{nn} NO', 'osw', 124, (255, 120, 100), 700), x + w - 30, y + 62, a, 'rt')


def cbox(fr, t, a, n, tot, title, note, y=None, col=None):
    if a <= 0: return
    w, h = (900, 260) if V else (640, 270); x, y = panel(fr, w, h, a, col or GREEN, title, note, y); s_ = text_spr(str(n), 'osw', 132, (255, 255, 255), 700); blit(fr, s_, x + 30, y + 58, a); blit(fr, text_spr(f'OF {tot}' if tot else '', 'osw', 70, (170, 180, 196), 700), x + 60 + s_.shape[1], y + 118, a)


def people_out(t):
    """how many people have left the port; Femke counts, Mihai counts with her"""
    return int(np.interp(t, [S('n48'), T_COUNT, T_MIH, S('n49') + .5, E('n49') - .2, T_BLACK], [0, 640, 1720, 2004, 2006, 2008]))


def overlays(fr, t, sid, c):
    global RADIO_TAG
    wall = any(S(ids[0]) - 0.35 <= t <= E(ids[-1]) + 0.35 for ids in GRIDS.values()); yb = 540 if V else 330; yt = 485 if V else 150; ym = 500 if V else 330; y1 = 485 if V else 100
    bt = lambda l1, l2, t0, t1, y=None: big_title(fr, l1, l2, _win(t, t0, t1), y or yb)
    if sid == 'open':
        bt('148 SOLDIERS', '3 LITTLE BEARS', W_('c0a', 'hundred', .45) - .2, S('c0b') - .15, y1); bt('THERE ARE', 'NO BEARS', W_('c0b', 'no', .22) - .2, T_NOB - .05, y1); bt('40 MINUTES', 'TO A NUCLEAR BOMB', T_NOB + .2, T_MIC0 - .05, y1); bt('ONLY HE', 'KNOWS IT', T_MIC0 + .3, S('c0d') - .15, yt if V else 100)
    if sid == 'moldova': bt('"I HAVE', 'TEN MORE"', W_('n1', 'ten', .55) - .2, W_('n1', 'leave', .8) - .1, ym); bt('UNTIL 09:12', 'LEAVE MOLDOVA', W_('n1', 'leave', .8), S('n2') - .05, ym)
    if sid == 'votes': votebox(fr, t, _win(t, S('n2') + .5, S('n3') - .05), 485 if V else 206)
    if sid == 'minister': bt('ASH', 'ON HIS JACKET', T_ASH, W_('n3', 'eight', .5) - .1, yt); bt('871', 'PEOPLE', W_('n3', 'eight', .5), W_('n3', 'Everybody', .72) - .1, yt); bt('ONE BOMB', 'ZERO DEAD', S('md1') + .4, S('n4') - .05, yt)
    if sid == 'find': bt('A BOMB THAT', 'KILLS NOBODY?', S('n4') + .3, T_LAUGH + .6, ym); bt('THE LONELIEST', 'BASE IN RUSSIA', W_('n4', 'loneliest', .86) - .2, S('n5') - .05, ym)
    if sid == 'basew': bt('A BASE', 'FOR 150 SOLDIERS', T_BASE + .3, W_('n5', 'bombers', .65) - .1, y1); bt('NOT ONE', 'TREE', T_TREE - 1.0, S('ch2') - .05, y1)
    if sid == 'hut': bt('THE SAME ISLAND', '1943', W_('n6', 'same', .2) - .1, W_('n6', 'secret', .55), y1); bt('CODE NAME', 'TREASURE HUNTER', W_('n6', 'Treasure', .88) - .6, S('n7') - .05, y1)
    if sid == 'eat':
        t > T_BEARM + 1.9 and bt('RAW', 'BEAR MEAT', W_('n7', 'raw', .55) - .3, T_VEG, yt if V else 100); bt('THE VEGETARIAN', 'SAYS NO', T_VEG + .2, S('n8') - .05, yt if V else 100); bt('WORMS', 'IN THE MEAT', S('n8') + .3, T_JULY - .05, yt if V else 100)
    if sid == 'plane': bt('JULY 1944', 'A PLANE COMES', T_JULY + .3, T_WHEEL - .05, y1); bt('BROKEN', 'WHEELS', T_WHEEL + .2, S('n9') - .05, y1)
    if sid == 'empty': bt('AN EMPTY BASE', 'BECAUSE OF 1 BEAR', W_('n9', 'empty', .55) - .2, S('ch3') - .05, y1)
    if sid == 'keys':
        bt('KEY 3', '"CALL THEM FIRST"', T_CALL, W_('n10', 'officers', .5), ym) if False else None; a = _win(t, S('n10') + .4, S('n11') - .05); a > 0 and _kr(fr, t, a, 485 if V else 206)
    if sid == 'jan': bt('JĀNIS, 22', 'LISTENS TO EVERYTHING', W_('n11', 'does', .3), T_CHESS - .05, yt if V else 100)
    if sid == 'chess': bt('CHESS', 'BY RADIO', T_CHESS + .2, W_('n11', 'One', .88), yt); bt('ONE MOVE', 'A DAY', W_('n11', 'One', .88), S('n12') - .05, yt)
    if sid == 'cold': bt('SEMYON, 58', 'WEATHERMAN', W_('n12', 'Semyon', .3) - .1, T_COLDW, yt if V else 100)
    if sid == 'jan2': bt('"TWO HOURS.', 'TAKE EVERYBODY"', T_MSG + .1, S('se1') - .35, yt if V else 100)
    if sid == 'msgr': bt('HE BELIEVES', 'HIM', S('n14') + .2, T_CMD - .05, yt if V else 100)
    if sid == 'office': bt('MOSCOW', 'SAYS NO', T_MNO, S('km1') - .3, yt if V else 100)
    if sid == 'phones': bt('THE SAME WORD', '"STOP"', T_STOPW - .3, S('cn1') - .3, 500 if V else 690)
    if sid == 'game': bt('A SECRET', 'WAR GAME', W_('n16', 'secret', .75) - .2, W_('n16', 'Proud', .9) - .3, yt if V else 100); bt('PROUD', 'PROPHET', W_('n16', 'Proud', .9) - .2, S('n17') - .05, yt if V else 100)
    if sid == 'gmsg': bt('"ONLY', 'A MESSAGE"', W_('n17', 'message', .58) - .4, S('n18') - .05, yt if V else 100)
    if sid == 'gchain': bt('A MESSAGE?', 'AN ATTACK', W_('n18', 'attack', .35) - .4, W_('n18', 'bigger', .62) - .3, yt if V else 100); bt('NOBODY', 'CAN STOP', W_('n18', 'Nobody', .8) - .2, S('n19') - .05, yt if V else 100)
    if sid == 'report': bt('500,000,000', 'DEAD, ON PAPER', T_HALF, T_29 - .35, yt if V else 100); bt('SECRET FOR', '29 YEARS', T_29 + .1, T_TWICE - 1.0, yt); bt('RŪTA READ IT', 'TWICE', T_TWICE - .9, S('ch6') - .05, yt)
    if sid == 'win': bt('NOBODY', 'MAY LEAVE', W_('n20', 'nobody', .36) - .1, W_('n20', 'White', .6), yt if V else 100)
    if sid == 'story': bt('1944', 'THE BEAR', T_STORY + .3, T_MIC - .05, y1)
    if sid == 'mic' and t < S('se2'): bt('HE HAS NEVER', 'TOLD A LIE', W_('n21', 'never', .6) - .2, S('se2') - .3, yt if V else 100)
    if sid == 'ride': bt('4 MINUTES', 'THE BASE IS EMPTY', T_RIDE + .3, W_('n22', 'camera', .66), y1); bt('A CAMERA', 'AND A SAUSAGE', W_('n22', 'camera', .66) + .1, S('n23') - .05, y1)
    if sid == 'sat': cbox(fr, t, _win(t, S('n23') + .8, S('n24') - .05), int(148 * ease((t - S('n23') - .8) / max(1, T_148 + .8 - S('n23')))), 150 if t > T_150 else 0, 'PEOPLE OUTSIDE', 'LENA IS COUNTING', 485 if V else 206, RED_ if t > T_150 else GREEN)
    if sid == 'office2': bt('HE HAS', 'AN ORDER', W_('n24', 'order', .16) - .3, T_SEM - .05, yt if V else 100); bt('"ALONE,', 'WITH A BEAR"', W_('n24', 'alone', .76) - .2, S('n25') - .05, yt if V else 100)
    if sid == 'sat2': cbox(fr, t, _win(t, T_DOOR + 1.2, S('n26') - .05), 150 if t > T_DOOR + 1.8 else 148, 150, 'PEOPLE OUTSIDE', 'LENA IS COUNTING', 485 if V else 206)
    if sid == 'keys2':
        a = _win(t, S('n26') + .1, S('ch7') - .05); a > 0 and _kr(fr, t, a, 485 if V else 206, (T_KEY1, T_KEY2, T_KEY3))
    if sid == 'look': bt('150 PEOPLE', '0 BEARS', S('n27') + .4, S('km2') - .3, y1)
    if sid == 'talk': bt('ONE SOLDIER', 'WHISPERS: THERE', T_WHISP - .3, S('n29') - .05, yt if V else 100)
    if sid == 'bears': bt('ONE, TWO,', 'THREE', W_('n29', 'one', .5) - .1, S('n30') - .03, y1)
    if sid == 'backs': bt('ALL OF THEM', 'TURN AROUND', T_TURN, S('n31') - .1, y1)
    if sid == 'flash':
        a = fade_in(t, S('n31') - .02, .12) * (1 - fade_in(t, T_WHITE - .1, .15)); a > 0 and blit(fr, text_spr('09:12', 'osw', 260 if not V else 300, (255, 255, 255), 700, stroke=6), W // 2, H * (.26 if not V else .33), a, 'cm')
    if sid == 'column': bt('150 PEOPLE', '0 DEAD', T_COL + .5, T_RUN - .05, y1)
    if sid == 'column2': bt('WHO CALLED THEM?', 'NOT MOSCOW', T_COL2 + .4, S('n33') - .05, y1)
    if sid == 'wait': bt('ONE HOUR', 'TWO HOURS', W_('n33', 'One', .3) - .1, T_FAR - .1, yt if V else 100); bt('AND THEN', 'A MOVE', T_FAR + .3, S('se3') - .4, yt if V else 100)
    if sid == 'chess2': bt('KNIGHT TO F6', 'HE IS ALIVE', T_KNIGHT + .3, S('ch8') - .1, yt)
    if sid == 'video': bt('150 SOLDIERS', '1 VIDEO', T_VID + .4, S('n35') - .05, yt)
    if sid == 'tvtalk': bt('DAY 4', '"LET US TALK"', S('n35') + .3, T_PARIS - .05, 485) if V else None
    if sid == 'paris': bt('A DIFFERENT', 'ENDING?', W_('n35', 'different', .62) - .3, T_BED - .05, yt if V else 100)
    if sid == 'bed': bt('RŪTA', 'NEXT TO THE PHONE', T_BED + .2, S('n36') - .05, yt if V else 100)
    if sid == 'eatm': bt('DAY 9', 'BREAKFAST', S('n36') + .2, T_NTV - .05, yt if V else 100)
    if sid == 'tvnelu' and V: bt('A SECOND', 'TRUCK?', T_SECOND, S('ne1') - .3, 485)
    if sid == 'flashb': bt('9 DAYS AGO', 'THE LAST SHIP', T_FLASHB + .3, W_('n37', 'thought', .8) - .2, yt); bt("NOT NELU'S", 'TRUCK', W_('n37', 'thought', .8), S('n38') - .05, yt)
    if sid == 'route': bt('06:00', 'IN A PORT', T_SIX, S('ch9') - .05, 500 if V else 300)
    if sid == 'house': bt('2 AUGUST 1939', 'LONG ISLAND', W_('n39', 'August', .28), W_('n39', 'American', .72) - .2, y1); bt('ALBERT', 'EINSTEIN', W_('n39', 'Albert', .92) - .3, S('n40') - .05, y1)
    if sid == 'page': bt('TOO HEAVY', 'FOR A PLANE', W_('n40', 'heavy', .62) - .2, S('n41') - .05, yt)
    if sid == 'quote': bt('A REAL', 'LETTER', S('n41') + .2, S('n42') - .05, yt)
    if sid == 'boat': bt('THE FIRST IDEA', 'A BOAT, AND A PORT', W_('n42', 'first', .15), S('ch10') - .05, y1)
    if sid == 'rott': bt('THE BIGGEST', 'PORT IN EUROPE', W_('n43', 'biggest', .12) - .1, W_('n43', 'Netherlands', .28), ym if V else 206); bt('NOT IN THE FEDERATION' if not V else 'NOT A MEMBER', 'NOT IN THE WAR', W_('n43', 'not', .36), T_CALLS - .05, ym if V else 206)
    if sid == 'pcall': bt('A CALL', 'ABOUT ICE CREAM', T_CALLS + .3, S('n44') - .05, yt if V else 100)
    if sid == 'femke': bt('FEMKE, 51', 'MORNING SHIFT', W_('n44', 'fifty', .3) - .1, T_FOUND - .05, yt if V else 100)
    if sid == 'truck': bt('6 MINUTES', 'SHE FINDS IT', T_FOUND + .3, T_OPEN - .05, y1)
    if sid == 'openb': bt('VANILLA, CHOCOLATE', 'AND CHERRY', W_('n44', 'Vanilla', .88) - .2, T_LAUGH2 + .2, y1); bt('EVERYBODY', 'LAUGHS', T_LAUGH2 + .3, T_BACK - .05, y1)
    if sid == 'femke2': bt('"ONLY', 'ICE CREAM"', T_BACK + .3, T_ONEQ - .05, yt if V else 100)
    if sid == 'mask' and t < S('ro1') - .2: bt('40 YEARS', '1 QUESTION', T_ONEQ - .1, S('ro1') - .3, yt if V else 100)
    if sid == 'scale': bt('410 KILOS', 'TOO HEAVY', T_SCALE + 1.7, S('n47') - .05, y1)
    if sid == 'wall': bt('BEHIND THE', 'ICE CREAM', S('n47') + .3, T_HUM - .1, y1); bt('SOMETHING', 'IS HUMMING', T_HUM, S('nl1') - .3, y1)
    if sid in ('siren', 'count', 'mcount'): cbox(fr, t, _win(t, S('n48') + .4, T_BLACK), fmt(people_out(t)), 0, 'OUT OF THE PORT', 'ON THE PHONE', 485 if V else 206, RED_)
    if sid == 'rott2' and not wall: bt('THE PORT', 'IS GONE', W_('n50', 'gone', .68) - .5, T_FOURK - .05, 485 if V else 690); bt('4,000', 'PEOPLE', T_FOURK, S('n51') - .05, 485 if V else 690)
    if sid == 'tvgen2' and V: bt('"IT WAS', 'NOT US"', S('n51') + .3, T_NBODY - .1, 485); bt('NOBODY', 'SAYS A WORD', T_NBODY + .1, S('n52') - .05, 485)
    if sid == 'nato': bt('NO TO THE FEDERATION' if not V else 'BUT STILL', 'BUT NOT TO NATO' if not V else 'IN NATO', W_('n52', 'never', .36) - .2, W_('n52', 'attack', .62) - .2, 500 if V else 300); bt('ATTACK ON ONE =', 'ATTACK ON ALL', W_('n52', 'attack', .62) - .1, T_RING - .05, 500 if V else 300)
    if sid == 'ringw': bt('WASHINGTON', 'A PHONE IS RINGING', T_RING + .2, S('n53') - .05, yt if V else 100)
    if sid == 'poll':
        act = max([i for i, w in enumerate(['One:', 'Two:', 'Three:']) if t >= W_('n53', w, 0.40 + 0.2 * i)], default=-1); board(fr, t, 'WHAT SHOULD AMERICA DO?', POLL, S('n53') + 0.4, S('end') + (1.4 if PART else 0.1), act=act, accent=AMBER)
    for lid in ('open', 'md1', 'se1', 'km1', 'cn1', 'us1', 'fr1', 'se2', 'km2', 'se3', 'ne1', 'ro1', 'nl1'): statement(fr, t, lid)
    if not wall: legend(fr, t, sid)
    tv_wall(fr, t)
    draw_hud(fr, t)
    if t >= S('end') + 0.3 and not PART: end_card(fr, t)
    draw_subs(fr, t)
    part_overlay(fr, t)


def _kr(fr, t, a, y_, turn=(1e9,) * 3):
    """the three keys at a chosen height"""
    g = globals(); old = g['panel']; g['panel'] = lambda f, w, h, a_, col, title=None, note=None, y=None: old(f, w, h, a_, col, title, note, y_)
    try: keyroom(fr, t, a, turn, (0, 0, 0), None)
    finally: g['panel'] = old


def legend(fr, t, sid):
    items = []
    if sid in ART: items = [('DRAWN SCENE · SIMULATION' if sid not in REALS else 'DRAWN SCENE · REAL HISTORY', AMBER)]
    if sid == 'moldova': items = [('FEDERATION', BLUE), ('SCHEMATIC, NOT REAL POSITIONS', AMBER)]
    if sid == 'votes': items = [('YES', GREEN), ('NO', (235, 90, 70)), ('MEMBERS OF THE FEDERATION', BLUE)]
    if sid == 'find': items = [('MILITARY BASES, SCHEMATIC', (255, 120, 90))]
    if sid == 'fjl': items = [('REAL PLACE', GREEN)]
    if sid == 'basew': items = [('REAL BASE · DRAWN, SIMPLIFIED', GREEN)]
    if sid == 'route': items = [('ROUTE OF THE SHIP, SCHEMATIC', AMBER)]
    if sid == 'nato': items = [('FEDERATION', BLUE), ('OTHER NATO COUNTRIES', (120, 160, 225))]
    if sid == 'poll': items = [('FEDERATION', BLUE), ('OTHER NATO COUNTRIES', (120, 160, 225))]
    if not items: return
    x, y = (44, 1470) if V else (30, 200 if sid not in ART else 1036)
    if V: rect(fr, 24, y - 10, 24 + sum(58 + text_spr(n_, 'mono', 20, (215, 220, 228), 500).shape[1] for n_, _ in items) + 14, y + 40, (6, 9, 15), 0.8)
    for name, col in items:
        rect(fr, x, y + 4, x + 22, y + 26, col, 0.9)
        s_ = text_spr(name, 'mono', 20 if V else 18, (215, 220, 228), 500)
        blit(fr, s_, x + 32, y, 1)
        if V: x += 32 + s_.shape[1] + 26
        else: y += 30


def end_card(fr, t):
    a = fade_in(t, S('end') + 0.3, 0.5)
    rect(fr, 0, int(H * 0.28), W, int(H * 0.28) + (560 if V else 440), (3, 5, 10), 0.86 * a)
    y = int(H * 0.28) + 40
    blit(fr, text_spr('NEXT · EPISODE 19', 'mono', 30, (240, 170, 70), 500), W // 2, y, a, 'ct')
    blit(fr, text_spr('THE LADDER', 'osw', 84 if V else 120, (235, 64, 52), 700), W // 2, y + 40, a, 'ct')
    blit(fr, text_spr('WHAT SHOULD AMERICA DO?', 'osw', 54 if V else 50, (255, 255, 255), 600), W // 2, y + (250 if V else 220), a, 'ct')
    blit(fr, text_spr("SUBSCRIBE SO YOU DON'T MISS IT", 'mono', 30, (240, 170, 70), 500), W // 2, y + (350 if V else 310), a, 'ct')




def board(fr, t, title, opts, t0, t1, act=-1, struck=(), struck_t=1e9, accent=(235, 64, 52)):
    if t < t0 or t > t1 + 0.3: return
    a = fade_in(t, t0, 0.5) * (1 - fade_in(t, t1, 0.3))
    w = 1000 if V else 760
    x = 40 if V else W - w - 40
    y = 560 if V else 250
    rect(fr, x, y, x + w, y + 70 + len(opts) * 100, (6, 9, 15), 0.88 * a)
    rect(fr, x, y, x + w, y + 5, accent, a)
    blit(fr, text_spr(title, 'osw', 34, (255, 255, 255), 600, track=2), x + 24, y + 16, a)
    for i, (n, tt, sub, col) in enumerate(opts):
        yy = y + 76 + i * 100
        on = i == act
        dim = 1 if (on or act < 0) else 0.55
        if on: rect(fr, x + 10, yy - 6, x + w - 10, yy + 88, col, 0.18 * a)
        rect(fr, x + 24, yy, x + 84, yy + 60, col, a * dim)
        blit(fr, text_spr(n, 'osw', 40, (10, 10, 10), 700), x + 54, yy + 30, a, 'cm')
        blit(fr, text_spr(tt, 'osw', 32, (255, 255, 255), 600), x + 104, yy - 2, a * dim)
        blit(fr, text_spr(sub, 'mont', 22, (200, 205, 214), 600), x + 104, yy + 42, a * dim)
        if i in struck and t >= struck_t:
            k = ease((t - struck_t) / 0.5)
            cv2.line(fr, (x + 16, yy + 30), (int(x + 16 + (w - 32) * k), yy + 30), (235, 64, 52), 7, cv2.LINE_AA)



def render_card(t, sc):
    fr = np.zeros((H, W, 3), np.uint8)
    u = (t - sc['t0']) / (sc['t1'] - sc['t0'])
    a = min(1, u / 0.15, (1 - u) / 0.12 + 0.15)
    z = 1.0 + 0.06 * u                                      # cards breathe too: slow push
    if sc['id'] == 'title':
        blit(fr, text_spr('EPISODE 18 · SEASON 4', 'mono', 34, (240, 170, 70), 500, track=4), W // 2, H // 2 - 190, a, 'ct')
        blit(fr, text_spr('EUROPA 2031', 'osw', int((170 if V else 190) * z), (255, 255, 255), 700, track=6), W // 2, H // 2 - 130, a, 'ct')
        for i, ln in enumerate(wrap('THE EUROPEAN ANSWER', 'osw', 64, W - 120)):
            blit(fr, text_spr(ln, 'osw', 64, (235, 64, 52), 600, track=4), W // 2, H // 2 + 110 + i * 74, a, 'ct')
        blit(fr, text_spr('A SIMULATION · NOT REAL EVENTS', 'mono', 22, (150, 158, 172), 500), W // 2, H // 2 + 280, a, 'ct')
    else:
        m = LN[sc['id']]['meta']
        blit(fr, text_spr(f"CHAPTER {m['num']}", 'mono', 30, (150, 158, 172), 500, track=4), W // 2, H // 2 - 130, a, 'ct')
        sz = int((110 if V else 130) * z)
        for i, ln in enumerate(wrap(m['title'], 'osw', sz, W - 100)[:2]):
            blit(fr, text_spr(ln, 'osw', sz, (255, 255, 255), 700, track=4), W // 2, H // 2 - 80 + i * (sz + 10), a, 'ct')
        blit(fr, text_spr(m['when'], 'mono', 30 if V else 34, (235, 64, 52), 500), W // 2, H // 2 + 110 + (60 if V and len(m['title']) > 12 else 0), a, 'ct')
        rect(fr, W // 2 - 60, H // 2 + 170, W // 2 + 60, H // 2 + 174, (235, 64, 52), a)
    glitch(fr, t, sc['t0'], 0.3)
    draw_hud(fr, t) if V else None
    part_overlay(fr, t)      # a part may end on a chapter card
    return fr




# ------------------------------------------------------------------ TikTok parts (numbered 103–108)
PART_OFS = 102
PARTS = {
    1: (0.0, S('n4') - 0.25, '148 SOLDIERS WANT TO SEE THREE LITTLE BEARS'),
    2: (S('n10') - 0.2, S('ch4') - 0.3, 'HE MUST TELL THE ENEMY: YOU HAVE TWO HOURS'),
    3: (S('n20') - 0.2, S('ch7') - 0.3, 'HOW DO YOU EMPTY A BASE WITH A LIE?'),
    4: (S('n27') - 0.2, S('ch8') + 2.0, '150 PEOPLE IN THE SNOW. 4 MINUTES LEFT'),
    5: (S('n43') - 0.2, S('n48') - 0.25, 'WHAT IS IN THE ICE CREAM TRUCK?'),
    6: (S('n48') - 0.2, TOTAL, 'EVERYBODY OUT OF THE PORT. NOW'),
}


def part_overlay(fr, t):
    if not PART: return
    t0, t1, hook = PARTS[PART]
    y = 64 if V else 140
    if V:
        pill(fr, f'EUROPA 2031 · PART {PART + PART_OFS}', W // 2, y, 30, (255, 255, 255), (150, 20, 20), 1, 'cm')
    if t < t0 + 2.4:
        a = 1 - fade_in(t, t0 + 1.9, 0.5)
        rect(fr, 0, int(H * 0.36), W, int(H * 0.36) + (330 if V else 250), (3, 5, 10), 0.72 * a)
        for i, ln in enumerate(wrap(hook, 'osw', 84 if V else 76, W - 120)[:3]):
            blit(fr, text_spr(ln, 'osw', 84 if V else 76, (255, 255, 255), 700, stroke=3), W // 2,
                 int(H * 0.36) + 30 + i * 98, a, 'ct')
    if PART < 6 and t > t1 - 2.4:
        a = fade_in(t, t1 - 2.4, 0.3)
        rect(fr, 0, int(H * 0.40), W, int(H * 0.40) + 260, (3, 5, 10), 0.82 * a)
        blit(fr, text_spr(f'PART {PART + PART_OFS + 1}', 'osw', 130, (235, 64, 52), 700), W // 2, int(H * 0.40) + 20, a, 'ct')
        blit(fr, text_spr('IS ON MY PROFILE', 'osw', 60, (255, 255, 255), 600), W // 2, int(H * 0.40) + 170, a, 'ct')


# ------------------------------------------------------------------ TikTok subtitles: 1–2 words, bold white, black outline
_draw_subs_base = draw_subs


def _pairs():
    out = []
    by = {}
    for w in WORDS:
        by.setdefault(w['line'], []).append(w)
    for lid, ws in by.items():
        i = 0
        while i < len(ws):
            n = 1 if (len(ws[i]['w']) > 8 or i + 1 >= len(ws) or ws[i]['w'][-1:] in '.,?:!') else 2
            grp = ws[i:i + n]
            e = ws[i + n]['s'] if i + n < len(ws) else grp[-1]['e'] + 0.15
            out.append((grp[0]['s'], e, ' '.join(g['w'] for g in grp).upper().strip(' ,')))
            i += n
    return sorted(out)


PAIRS = _pairs() if V else []


def draw_subs(fr, t):
    if os.environ.get('NOSUBS'):
        return
    if not V:
        return _draw_subs_base(fr, t)
    ln = next((x for x in LN_LIST if x['start'] - 0.05 <= t < x['start'] + x['dur'] + 0.1), None)
    if ln is not None and ln.get('orig'):
        return _draw_subs_base(fr, t)
    for a, b, txt in PAIRS:
        if a - 0.04 <= t < b:
            u = ease(min(1, (t - a + 0.04) / 0.08))
            sz = 96
            s_ = text_spr(txt, 'mont', int(sz * (0.9 + 0.1 * u)), (255, 255, 255), 900, stroke=9)
            while s_.shape[1] > W - 60 and sz > 48:
                sz -= 8
                s_ = text_spr(txt, 'mont', int(sz * (0.9 + 0.1 * u)), (255, 255, 255), 900, stroke=9)
            blit(fr, s_, W // 2, int(H * 0.705), 1.0, 'cm')
            return


# ------------------------------------------------------------------ main
def main():
    global T_FROM, T_TO
    if '--frame' in sys.argv:
        t = float(sys.argv[sys.argv.index('--frame') + 1])
        cv2.imwrite(OUT, cv2.cvtColor(render(t), cv2.COLOR_RGB2BGR)); return
    if SHEET:
        ts = [float(x) for x in sys.argv[sys.argv.index('--sheet') + 1].split(',')]
        ims = []
        for t in ts:
            im = cv2.resize(render(t), (W // 3, H // 3), interpolation=cv2.INTER_AREA)
            cv2.putText(im, f'{t:.1f}', (6, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
            ims.append(im)
        cols = 6 if V else 3
        while len(ims) % cols: ims.append(np.zeros_like(ims[0]))
        sheet = np.concatenate([np.concatenate(ims[i:i + cols], 1) for i in range(0, len(ims), cols)], 0)
        cv2.imwrite(OUT, cv2.cvtColor(sheet, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 85]); return
    if PART:
        T_FROM, T_TO = PARTS[PART][0], PARTS[PART][1]
        json.dump(dict(t0=T_FROM, t1=T_TO), open(os.path.join(HERE, f'part{PART}.json'), 'w'))
    t1 = T_TO if T_TO else TOTAL
    n = int((t1 - T_FROM) * FPS)
    import subprocess
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                          '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
                          '-pix_fmt', 'yuv420p', OUT], stdin=subprocess.PIPE)
    t0 = time.time()
    for i in range(n):
        p.stdin.write(render(T_FROM + i / FPS).tobytes())
        if i % 300 == 0:
            print(f'{i}/{n} {time.time() - t0:.0f}s', flush=True)
    p.stdin.close(); p.wait()
    print('done', round(time.time() - t0))


if __name__ == '__main__':
    main()

