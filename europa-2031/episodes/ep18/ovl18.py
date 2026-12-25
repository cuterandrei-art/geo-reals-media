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


