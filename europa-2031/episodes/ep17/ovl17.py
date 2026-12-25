# ------------------------------------------------------------------ overlays of episode 16
def numbox(fr, t, a, title, note, val, foot, col, y=None):
    if a <= 0: return
    w, h = (900, 280) if V else (700, 270); x, y = panel(fr, w, h, a, col, title, note, y); blit(fr, text_spr(val, 'osw', 132, (255, 255, 255), 700), x + 26, y + 58, a); blit(fr, text_spr(foot, 'mono', 22, (205, 210, 220), 500), x + 28, y + h - 42, a)


def mid_title(fr, l1, l2, a):
    if a <= 0: return
    if V: return big_title(fr, l1, l2, a, 485)
    blit(fr, text_spr(l1, 'osw', 104, (255, 255, 255), 700, stroke=4), W // 2, 170, a, 'ct'); blit(fr, text_spr(l2, 'osw', 80, (235, 64, 52), 700, stroke=4), W // 2, 298, a, 'ct')


POLL = [('1', 'ONE BOMB, ONE BASE', 'The same answer, on land', (235, 110, 90)), ('2', 'EVERYTHING, BUT NOT THE BOMB', 'All drones, all ships', (120, 170, 255)), ('3', 'LEAVE MOLDOVA', 'And save the rest', (230, 190, 110))]


def votebox(fr, t, a, y=None):
    """47 minutes, 21 votes"""
    if a <= 0: return
    n = sum(t >= vote_t(i) for i in range(21)); w, h = (900, 270) if V else (640, 290); x, y = panel(fr, w, h, a, GREEN, 'THE DECISION', 'NOBODY ELSE IN THE ROOM', y); m = int(np.interp(t, [S('n14') + .5, vote_t(20) + .2], [0, 47])); blit(fr, text_spr(f'{m}', 'osw', 124, (255, 255, 255), 700), x + 30, y + 62, a); blit(fr, text_spr('MINUTES', 'mono', 24, (190, 196, 206), 500), x + 34, y + h - 48, a); blit(fr, text_spr(f'{n} YES', 'osw', 124, GREEN, 700), x + w - 30, y + 62, a, 'rt')


def sixh(fr, t, a, y=None):
    if a <= 0: return
    q = max(0, 6 * 3600 - 3480 - int((t - T_KEYS) * 60)); w, h = (1000, 200) if V else (840, 200); x, y = panel(fr, w, h, a, RED_, 'TIME TO ANSWER', 'SIMULATION', y); blit(fr, text_spr(f'{q // 3600}:{q // 60 % 60:02d}:{q % 60:02d}', 'osw', 104, (255, 255, 255), 700), x + w / 2, y + 62, a, 'ct')


def overlays(fr, t, sid, c):
    global RADIO_TAG
    wall = any(S(ids[0]) - 0.35 <= t <= E(ids[-1]) + 0.35 for ids in GRIDS.values()); yb = 540 if V else 330; ya = 485 if V else 190; yt = 485 if V else 150; ym = 500 if V else 330
    bt = lambda l1, l2, t0, t1, y=None: big_title(fr, l1, l2, _win(t, t0, t1), y or yb)
    if sid == 'open':
        bt('4,000 SOLDIERS', '1 ICE CREAM TRUCK', W_('c0a', 'behind', .68) - .2, S('c0b') - .15, yt); bt('YESTERDAY', 'THEY WON', S('c0b') + .1, W_('c0b', 'Now', .28) - .2, yt); bt('40 MINUTES', 'TO A NUCLEAR BOMB', W_('c0b', 'forty', .66) - .1, S('c0d') - .15, yt)
    if sid == 'south': bt('ONE BOMB', 'IS MISSING', S('n1') + .8, W_('n1', 'white', .45) - .1, ym); bt('THE WHOLE ARMY', 'GOES SOUTH', W_('n1', 'whole', .70) - .1, S('n2') - .05, ym)
    if sid == 'tvpic' and V: bt('A NEW PICTURE', '"IN MOLDOVA"', T_PIC + .5, S('ru1') - .3, 485) if False else None
    if sid == 'sell': bt('THE WRONG', 'TRUCK', W_('n3', 'wrong', .28) - .1, W_('n3', 'sells', .62) - .1, yt); bt('NELU, 63', 'SELLS ICE CREAM', W_('n3', 'sells', .62), S('n4') - .05, yt)
    if sid == 'cops': bt('VANILLA, CHOCOLATE', 'AND CHERRY', W_('n4', 'vanilla', .4) - .1, S('n5') - .05, yt)
    if sid == 'reason': bt('NOT THE BOMB', 'A REASON', T_WANT - .9, S('ch2') - .05, ym)
    if sid == 'bess': bt('26 JUNE 1940', '22:00, MOSCOW', S('n6') + 1.4, W_('n6', 'Bessarabia', .62) - .4, ym); bt('ROMANIA HAS', '24 HOURS', W_('n6', 'twenty', .88) - .4, S('n7') - .05, ym)
    if sid == 'pencil': bt('A THICK', 'RED PENCIL', T_PEN + .2, T_THICK + .4, ym); bt('MORE THAN', '10 KM WIDE', T_THICK + .7, S('n8') - .05, ym)
    if sid == 'herta': bt('HERȚA', 'NOT ON THE PAPER', W_('n8', 'paper', .42) - .2, T_TANKS + .3, ym)
    if sid == 'bess2': bt('28 JUNE 1940', 'THE RED ARMY COMES', S('n9') + .9, W_('n9', 'never', .45), ym); bt('LOST BECAUSE', 'OF A PENCIL?', W_('n9', 'historians', .78) - .1, S('ch3') - .05, ym)
    if sid == 'cal' and not V: bt('96 YEARS', 'TO THE DAY', T_FLIP + .5, S('n11') - .05, 330)
    if sid == 'attack': bt('03:50', 'MISSILES', T_HIT + .2, T_PLANES - .1, ym); bt('04:00', 'PLANES LAND', T_PLANES + .3, W_('n11', 'Russian', .6), ym); bt('9,000', 'SOLDIERS', T_NINE, S('n12') - .05, ym)
    if sid == 'plat': bt('THE SAME SEA', '5 YEARS LATER', W_('n12', 'same', .5) - .1, S('n13') - .05, yt)
    if sid == 'call': bt('2031', 'WAITING FOR AMERICA', S('n13') + .8, T_WASHI, 500 if V else 690); bt('"WE ARE', 'VERY SORRY"', W_('n13', 'very', .68) - .2, S('n14') - .05, 500 if V else 690)
    if sid == 'vote21': votebox(fr, t, _win(t, S('n14') + .5, S('ch4') - .05), 485 if V else 200)
    if sid == 'dn92': bt('1992', 'A SMALL WAR', S('n15') + 1.5, W_('n15', 'breaks', .6) - .3, ym); bt('THE EAST', 'BREAKS AWAY', W_('n15', 'breaks', .6), S('n16') - .05, ym)
    if sid == 'party' and t < T_NIGHT + .35: bt('BY DAY', 'THEY SHOOT', W_('n16', 'day', .42) - .1, T_NIGHT + .3, yt)
    elif sid == 'party': bt('AT NIGHT', 'THEY DRINK TOGETHER', T_NIGHT + .5, W_('n16', 'deal', .8) - .2, yt); bt('"TOMORROW, I WILL', 'NOT SHOOT AT YOU"', W_('n16', 'Tomorrow', .86) - .1, S('n17') - .05, yt)
    if sid == 'depot': bt('THEY NEVER', 'LEAVE', W_('n17', 'never', .28) - .1, W_('n17', 'counts', .55) - .1, yt); bt('14,000 TONS', 'OF OLD AMMUNITION', W_('n17', 'Fourteen', .68) - .1, S('ch5') - .05, yt)
    if sid == 'river': bt('CHIȘINĂU', '"BY LUNCH"', W_('n18', 'lunch', .35) - .6, W_('n18', 'Between', .42), ym); bt('ONE BRIGADE', '11 COUNTRIES', W_('n18', 'one', .55), S('n19') - .05, ym)
    if sid == 'radar1': bt('11 LANGUAGES', 'TOO SLOW', W_('n19', 'eleven', .60) - .1, W_('n19', 'Remember', .9) - .1, yt); bt('REMEMBER', 'THAT', W_('n19', 'Remember', .9), S('n20') - .02, yt)
    if sid == 'swarm': bt('6,000 DRONES', 'FROM BARNS', T_SWARM + .3, T_BRID - .1, yt)
    if sid == 'bridges': bt('EVERY BRIDGE', 'IS GONE', T_BRID + 1.6, S('n21') - .05, ym)
    if sid == 'strip': bt('9,000', 'ARE ALONE', S('n21') + .4, T_OLD - .05, ym)
    if sid == 'dud': bt('CLICK.', 'AND NOTHING', T_CLK + .1, S('n22') - .05, yt)
    if sid == 'dance': bt('22 HOURS', 'EUROPE WINS ALONE', W_('n22', 'twenty', .25) - .1, T_DANCE + .2, yt)
    if sid == 'hanna': bt('HE HAS LOST', 'EVERYBODY SAW IT', W_('n23', 'lost', .7) - .2, S('pl1') - .3, yt)
    if sid == 'guard': bt('KOSTYA, 19', 'AND A WHITE BOX', W_('n24', 'Kostya', .4) - .1, W_('n24', 'eleven', .7), yt); bt('WITH', 'A DOG', W_('n24', 'dog', .95) - .7, S('n25') - .03, yt)
    if sid == 'lid': bt('NUMBER 4', 'HE KNOWS IT', S('n25') + .3, W_('n25', 'dog', .38) + .3, yt)
    if sid == 'empty': bt('THE BOX', 'IS EMPTY', T_EMPTY, S('n27') - .05, yt)
    if sid == 'tracks': bt('THE TRACKS GO', 'TO A MISSILE', W_('n27', 'missile', .92) - .6, S('n28') - .03, yt)
    if sid == 'radio': bt('ONE RADIO', 'ONE MINUTE', S('n28') + .5, W_('n28', 'only', .5), yt); bt('ONE MAN', 'LISTENS', W_('n28', 'listens', .88) - .6, S('ko1') - .3, yt)
    if sid == 'cup': bt('EMPTY BOX:', 'GOOD NEWS?', W_('n29', 'good', .5) - .3, T_ONLY - .1, yt)
    if sid == 'tracks2': bt('ONLY ONE', 'REASON', T_ONLY + .3, S('ch7') - .05, yt)
    if sid == 'steppe': bt('45,000 SOLDIERS', '1 REAL BOMB', W_('n30', 'forty', .88) - .2, S('n31') - .05, yt); bt('ALMOST 3 TIMES', 'HIROSHIMA', W_('n31', 'three', .72, 2) - .1, S('n32') - .05, yt); bt('AND THEN:', '"FORWARD"', T_FWD, S('n33') - .05, yt)
    if sid == 'melon': bt('A SHOWER', 'AND WATERMELON', W_('n33', 'watermelon', .48) - .4, T_SIGN, 100 if not V else 485); bt('NOT ONE WORD', 'FOR 25 YEARS', W_('n33', 'Not', .82) - .2, S('n34') - .05, 100 if not V else 485)
    if sid == 'rule': bt('THE ONLY RULE:', 'DO NOT BE THERE', W_('n34', 'Do', .72) - .2, S('ch8') - .05, yt)
    if sid == 'sleep': bt('4 HOURS', 'TO BELIEVE HIM', S('n35') + .6, T_SAT - .1, yt)
    if sid == 'rise': bt('CRIMEA', 'IT STANDS UP', T_SAT + .6, T_HAN - .35, yt)
    if sid == 'range': bt('4,000 PEOPLE', 'ARE ASLEEP', T_HAN + .5, S('n36') - .05, 500 if V else 690)
    if sid == 'idea': bt('NOT ONE', 'BUNKER', S('n36') + .3, T_IDEA, yt); bt('"I KNOW', 'A HOLE"', T_IDEA + .1, W_('n36', 'brings', .8), yt)
    if sid == 'cellar': bt('MILEȘTII MICI', 'A REAL PLACE', W_('n37', 'Mile', .12), W_('n37', 'biggest', .3), 100 if not V else 485); bt('200 KM', 'OF TUNNELS', W_('n37', 'Two', .45) - .1, W_('n37', 'People', .72), 100 if not V else 485); bt('STREETS', 'WITH WINE NAMES', W_('n37', 'streets', .85) - .3, S('n38') - .05, 100 if not V else 485)
    if sid == 'how' and t < T_MUS: bt('4 KM', 'IN THE DARK', S('n38') + .3, W_('n38', 'eleven', .42) - .1, yt); bt('11 LANGUAGES', 'NO LIGHT', W_('n38', 'eleven', .42), W_('n38', 'only', .72) - .2, yt)
    if sid == 'gate': bt('EVERYBODY', 'KNOWS THE SONG', W_('n39', 'Everybody', .7) - .2, S('ch9') - .05, yt)
    if sid == 'inside': bt('3,000', 'ARE INSIDE', W_('n40', 'Three', .12, 2) - .1, T_LASTC - .1, 100 if not V else 485)
    if sid == 'radar2': bt('SOMEBODY', 'HAS TO STAY', W_('n40', 'Somebody', .70) - .1, S('n41') - .05, yt)
    if sid == 'back' and t < T_TURN: bt('ROOM', 'FOR 11', W_('n41', 'room', .5) - .1, T_TURN - .05, yt)
    if sid == 'back' and t > T_TURN: bt('HE TURNS', 'AROUND', T_TURN + .1, S('n42') - .05, yt)
    if sid == 'white':
        a = fade_in(t, S('n44') - .02, .12) * (1 - fade_in(t, T_WHITE - .1, .15)); a > 0 and blit(fr, text_spr('03:12', 'osw', 260 if not V else 300, (255, 255, 255), 700), W // 2, H * (.42 if not V else .45), a, 'cm')
    if sid == 'crane' and not wall: bt('MIHAI', 'HAS SEEN THIS BEFORE', W_('n45', 'ask', .8) - .4, S('tv1a') - .4, yt if V else 700)
    if sid == 'grey': bt('OUT OF THE DUST', 'A SONG', T_SONG2 + .3, S('n48') - .05, yt)
    if sid == 'ditch': bt('12 PEOPLE', 'ALIVE', W_('n48', 'alive', .5) - .3, T_NOTH - .05, yt)
    if sid == 'twelve': bt('HANNA GAVE', 'HER PLACE AWAY', T_NOTH + .6, S('n49') - .05, yt)
    if sid == 'dots':
        b = fade_in(t, T_871, .3); mid_title(fr, '3,129 ALIVE' if True else '', '871 ARE NOT' if b > .5 else 'BECAUSE OF A SONG', _win(t, S('n49') + .4, S('n50') - .05)) if V else (blit(fr, text_spr('3,129 ALIVE', 'osw', 104, (255, 214, 130), 700, stroke=4), 80, 150, _win(t, S('n49') + .4, S('n50') - .05)), blit(fr, text_spr('871 ARE NOT', 'osw', 104, (150, 156, 172), 700, stroke=4), W - 80, 200, b * _win(t, T_871, S('n50') - .05), 'rt'))
    if sid == 'sea2': bt('2031', 'AMERICA DECIDES', S('n50') + .4, T_KEYS - .3, 500 if V else 700)
    if sid == 'keys':
        a = _win(t, T_KEYS + .1, S('n52') - .05); sixh(fr, t, a, 485 if V else 206); y_ = globals().get('panel')
        if a > 0: _kr(fr, t, a)
    if sid == 'lift': bt('THE LAST TRUCK', 'NOBODY CHECKS IT', W_('n52', 'papers', .35) - .2, T_LIFT + .2, yt); bt('ICE CREAM', 'ON THE SIDE', W_('n52', 'ice', .9) - .3, S('n53') - .05, yt)
    if sid == 'gone': bt('ICE CREAM?', 'IN A WAR?', S('n53') + .2, S('n54') - .05, yt)
    if sid == 'poll':
        act = max([i for i, w in enumerate(['One:', 'Two:', 'Three:']) if t >= W_('n54', w, 0.40 + 0.2 * i)], default=-1); board(fr, t, 'WHAT SHOULD EUROPE DO?', POLL, S('n54') + 0.4, S('end') + (1.4 if PART else 0.1), act=act, accent=AMBER)
    for lid in ('open', 'ru1', 'fr1', 'pl1', 'ko1', 'ne1', 'ru2'): statement(fr, t, lid)
    if not wall: legend(fr, t, sid)
    tv_wall(fr, t)
    draw_hud(fr, t)
    if t >= S('end') + 0.3 and not PART: end_card(fr, t)
    draw_subs(fr, t)
    part_overlay(fr, t)


def _kr(fr, t, a):
    """the three keys, a little lower, under the clock"""
    g = globals(); old = g['panel']; g['panel'] = lambda f, w, h, a_, col, title=None, note=None, y=None: old(f, w, h, a_, col, title, note, 700 if V else 420)
    try: keyroom(fr, t, a, (1e9,) * 3, (0, 0, 0), None)
    finally: g['panel'] = old


def legend(fr, t, sid):
    items = []
    if sid in ART: items = [('DRAWN SCENE · SIMULATION' if sid not in REALS else 'DRAWN SCENE · REAL HISTORY', AMBER)]
    if sid == 'south': items = [('RUSSIAN ARMY', RED_), ('THE TRUCK, ROUTE SCHEMATIC', AMBER)]
    if sid in ('bess', 'bess2', 'dn92'): items = [('BORDERS OF TODAY', GOLD)]
    if sid in ('pencil', 'herta'): items = [('PENCIL LINE, SCHEMATIC', (214, 40, 34)), ('BORDERS OF TODAY', GOLD)]
    if sid in ('attack', 'river', 'bridges', 'strip', 'range'): items = [('SCHEMATIC, NOT REAL POSITIONS', AMBER)]
    if sid == 'vote21': items = [('21 MEMBERS OF THE FEDERATION', GREEN)]
    if sid == 'poll': items = [('FEDERATION', BLUE), ('RUSSIA', REDC)]
    if not items: return
    if V and sid == 'cellar': items = [('REAL PLACE · DRAWN SCENE', GREEN)]
    elif sid == 'cellar': items = [('REAL PLACE · DRAWN SCENE', GREEN)]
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
    blit(fr, text_spr('NEXT · EPISODE 18', 'mono', 30, (240, 170, 70), 500), W // 2, y, a, 'ct')
    blit(fr, text_spr('THE EUROPEAN ANSWER', 'osw', 84 if V else 120, (235, 64, 52), 700), W // 2, y + 40, a, 'ct')
    blit(fr, text_spr('WHAT SHOULD EUROPE DO?', 'osw', 54 if V else 50, (255, 255, 255), 600), W // 2, y + (250 if V else 220), a, 'ct')
    blit(fr, text_spr("SUBSCRIBE SO YOU DON'T MISS IT", 'mono', 30, (240, 170, 70), 500), W // 2, y + (350 if V else 310), a, 'ct')


