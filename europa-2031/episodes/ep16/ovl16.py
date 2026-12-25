# ------------------------------------------------------------------ overlays of episode 16
def numbox(fr, t, a, title, note, val, foot, col, y=None):
    if a <= 0: return
    w, h = (900, 280) if V else (700, 270); x, y = panel(fr, w, h, a, col, title, note, y); blit(fr, text_spr(val, 'osw', 132, (255, 255, 255), 700), x + 26, y + 58, a); blit(fr, text_spr(foot, 'mono', 22, (205, 210, 220), 500), x + 28, y + h - 42, a)


def mid_title(fr, l1, l2, a):
    if a <= 0: return
    if V: return big_title(fr, l1, l2, a, 485)
    blit(fr, text_spr(l1, 'osw', 104, (255, 255, 255), 700, stroke=4), W // 2, 170, a, 'ct'); blit(fr, text_spr(l2, 'osw', 80, (235, 64, 52), 700, stroke=4), W // 2, 298, a, 'ct')


POLL = [('1', 'THE MAN WITH THE MONEY', 'He has flown away', (230, 190, 110)), ('2', 'THE GENERAL', 'He is looking for it', (150, 170, 110)), ('3', 'SOMEBODY ELSE', 'We have not met them yet', (235, 110, 90))]
LINE_ = [('n9', '09:00', 'BRUSSELS CALLS', 'ONE DOOR', EUC), ('n10', '09:20', 'WASHINGTON', 'HELICOPTERS', (240, 170, 70)), ('n11', '09:30', 'BEIJING', '"NO"', (235, 110, 90)), ('n12', '10:00', 'THE GENERAL', '"NOTHING"', (150, 170, 110)), ('n13b', '10:01', 'ALL THREE', 'TOGETHER', (110, 220, 140))]


def hours(fr, t, a, y=None):
    """the crisis line, hour by hour"""
    if a <= 0: return
    w, h = (940, 398) if V else (740, 440); x, y = panel(fr, w, h, a, VBLUE, 'CRISIS LINE', '24 JUNE 2036', y); dy = 62 if V else 70
    for i, (k, hm, who, what, col) in enumerate(LINE_):
        b = fade_in(t, S(k) + (.2 if k != 'n13b' else 1.6), .3) * a; yy = y + 76 + dy * i; rect(fr, x + 20, yy, x + w - 20, yy + dy - 10, (24, 30, 44), .9 * a)
        if b <= 0: continue
        rect(fr, x + 20, yy, x + 28, yy + dy - 10, col, b); blit(fr, text_spr(hm, 'mono', 26, (200, 206, 216), 500), x + 44, yy + 11, b); blit(fr, text_spr(who, 'osw', 32, (255, 255, 255), 700), x + 150, yy + 5, b); blit(fr, text_spr(what, 'osw', 32, col, 700), x + w - 40, yy + 5, b, 'rt')


def overlays(fr, t, sid, c):
    global RADIO_TAG
    wall = any(S(ids[0]) - 0.35 <= t <= E(ids[-1]) + 0.35 for ids in GRIDS.values()); yb = 540 if V else 330; ya = 485 if V else 190; yt = 485 if V else 150; yc = 485 if V else 150; ym = 485 if V else 108
    bt = lambda l1, l2, t0, t1, y=None: big_title(fr, l1, l2, _win(t, t0, t1), y or yb)
    if sid == 'open':
        if not V: bt('AN OPEN TRAIN', 'NOBODY AT THE DOOR', W_('c0a', 'open', .5) - .2, W_('c0a', 'Inside', .70) - .3, 120)
        bt('11 BOXES', 'THE LIST SAYS 12', W_('c0b', 'twelve', .9) - .6, S('c0c') - .15, 485 if V else 120); bt('TONIGHT', 'SOMEBODY HAS A BOMB', S('c0c') + .8, S('c0d') - .15, 485 if V else 120)
    if sid == 'morse': bt('THE GENERAL', 'HAS MOSCOW', S('n1') + .8, W_('n1', 'every', .55) - .1, None if not V else 500); bt('ONE TRAIN', 'IS SILENT', W_('n1', 'Only', .78), S('n2') - .05, None if not V else 500)
    if sid == 'leave': bt('40 SOLDIERS', 'GO HOME', T_LEAVE + .3, W_('n2', 'president', .55), yt); bt('NO PRESIDENT', 'NO MONEY', W_('n2', 'president', .55) + .1, S('n3') - .05, yt)
    if sid == 'phone16': bt('3 YEARS', 'OF LISTENING', W_('n3', 'three', .62) - .2, S('lv1') - .3, yt)
    if sid == 'border': bt('WHO GETS THERE', 'FIRST?', W_('n4', 'whoever', .5) - .1, S('ch2') - .05, None if not V else 500)
    if sid == 'yard': bt('MURMANSK 1993', 'A HOLE IN THE FENCE', W_('n5', 'shipyard', .45) - .2, T_SAW - .05, yt)
    if sid == 'yard2' and t < S('n7'): bt('4.5 KILOS', 'OF URANIUM', T_OUT + .2, T_GAR - .05, yt)
    if sid == 'yard2' and t > S('n7') - .2: bt('ONE MISTAKE', 'THE OPEN DOOR', W_('n7', 'close', .25) - .2, W_('n7', 'Without', .5), yt); bt('OR 10 YEARS', 'OF SILENCE', W_('n7', 'ten', .9) - 1.4, S('n8') - .15, yt)
    if sid == 'garage' and t > S('n8') - .2: bt('"POTATOES WERE', 'GUARDED BETTER"', W_('n8', 'potatoes', .2) - .1, W_('n8', 'six', .5) - .1, yt); bt('6 MONTHS', 'IN A GARAGE', W_('n8', 'six', .5), S('n8b') - .05, yt)
    if sid == 'rule' and not V: bt('THE END OF THE WORLD', 'NEEDS ONE BAD PADLOCK', W_('n8b', 'needs', .7) - .2, S('ch3') - .05, 100)
    if sid == 'line':
        hours(fr, t, _win(t, S('n9') + 1.2, S('ch4') - .05), 470 if V else 262)
        a = _win(t, S('n12') + 1.6, S('ru1') - .3)
        if a > 0 and not V: q = min(9, max(0, (t - W_('n12', 'answers', .7) + .3) / max(.5, S('ru1') - .3 - W_('n12', 'answers', .7)) * 9)); blit(fr, text_spr(f'{q:.0f} SECONDS', 'osw', 74, (235, 64, 52), 700, stroke=4), 60, 760, a)
        a = _win(t, S('n13') + .2, S('n13b') - .1); (not V) and a > 0 and (blit(fr, text_spr('NOBODY HAD ASKED', 'osw', 84, (255, 255, 255), 700, stroke=4), 60, 700, a), blit(fr, text_spr('IF SOMETHING WAS MISSING', 'osw', 62, (235, 64, 52), 700, stroke=4), 60, 806, a))
    if sid == 'why': bt('NOT AN ARMY', 'ONE PERSON', W_('n14', 'army', .6) - .2, S('n15') - .05, None if not V else 500)
    if sid == 'pm' and t < S('n16'): bt('THE LAW SAYS:', 'PRIME MINISTER', W_('n15', 'law', .2), W_('n15', 'phone', .7) - .1, ya); bt('NO PHONE', 'NO POWER', W_('n15', 'phone', .7), S('n16') - .05, ya)
    if sid == 'pm' and t > S('n18') - .3: bt('ONE MINUTE', 'ONE SENTENCE', W_('n18', 'one', .55) - .1, S('pm1') - .3, 100 if not V else 485); bt('HIS FIRST ORDER', 'NOBODY HEARS IT', S('n19') + .3, S('ch5') - .05, 100 if not V else 485)
    if sid == 'gate': bt('SONYA', 'AND THE SOUP', W_('n16', 'Sonya', .3), S('n17') - .05, 100 if not V else 485)
    if sid == 'pot': bt('UNDER THE SOUP', 'A PHONE', W_('n17', 'under', .75), S('n18') - .05, 90 if not V else 485)
    if sid == 'old': bt('KAZAKHSTAN 1994', '600 KILOS OF URANIUM', W_('n20', 'factory', .45), W_('n20', 'Enough', .7) - .1, 100 if not V else 485); bt('ENOUGH FOR', 'ABOUT 20 BOMBS', W_('n20', 'Enough', .7), W_('n20', 'door', .88) - .4, 100 if not V else 485); bt('AND AN OLD', 'PADLOCK', W_('n20', 'door', .88), S('n21') - .05, 100 if not V else 485)
    if sid == 'kaz': bt('MAY WE?', '"NO OBJECTIONS"', W_('n21', 'president', .55), S('n22') - .05)
    if sid == 'barrels': bt('31 PEOPLE', '4 WEEKS, IN SECRET', S('n22') + .4, W_('n22', 'pack', .5), 100 if not V else 485); bt('12 HOURS', 'EVERY DAY', W_('n22', 'pack', .5) + .1, W_('n22', 'three', .72) - .5, 100 if not V else 485)
    if sid == 'planes': bt('3 PLANES', 'NOT ONE SHOT', W_('n22', 'three', .72), W_('n23', 'Because', .75) - .1, 700 if not V else 485); bt('SOMEBODY', 'ASKED FIRST', W_('n23', 'Because', .75), S('ch6') - .05, 700 if not V else 485)
    if sid == 'reach': bt('"CLOSE IT.', 'TAKE NOTHING."', W_('n24', 'close', .5) - .2, W_('n24', 'one', .7), None if not V else 500); bt('ONE MAN', 'KNOWS THIS TRAIN', W_('n24', 'one', .7) + .1, S('n25') - .05, None if not V else 500)
    if sid == 'give' and t < E('n25') - 2.3: bt('NO WEAPON', 'NO UNIFORM, NO FLAG', S('n25') + .3, W_('n25', 'soldier', .5), yt); bt('A LAMP', 'AND A PADLOCK', W_('n25', 'lamp', .68), E('n25') - 2.3, yt)
    if sid == 'ride': bt('UP AND DOWN', '30 KILOMETRES', W_('n26', 'push', .55), S('n27') - .05, 90 if not V else 485); bt('3 YEARS', 'HE ONLY HEARD IT', S('n27') + .4, S('n28') - .05, 90 if not V else 485)
    if sid == 'arrive': bt('03:00', 'THERE IS LIGHT', W_('n28', 'light', .8) - .2, S('ch7') - .05, yt)
    if sid == 'inside': bt('HE COUNTS', '11 BOXES', T_COUNT[-1] + .1, W_('n29', 'list', .82) - .1, 90 if not V else 485); bt('THE LIST', 'SAYS 12', W_('n29', 'list', .82), S('n30') - .05, 90 if not V else 485)
    if sid == 'kostya': bt('KOSTYA, 19', 'AND THE DOG', W_('n31', 'Kostya', .2), S('n32') - .05, 90 if not V else 485)
    if sid == 'truck': bt('4 MEN', '1 WHITE TRUCK', W_('n32', 'white', .2), W_('n32', 'order', .5), yt); bt('"GIVE ONE BOX', 'TO THESE MEN"', W_('n32', 'give', .65) - .1, S('n33') - .05, yt); bt('AN ORDER', 'IS AN ORDER', W_('n33', 'order', .6) - .1, S('n34') - .15, yt)
    if sid == 'dead2': (not V) and bt('DEAD', 'FOR 2 DAYS', W_('n34', 'dead', .6) - .1, S('n34b') - .15); bt('HIS NAME', 'FOR A NUCLEAR BOMB', W_('n34b', 'Somebody', .4), S('ch8') - .05, 90 if not V else 485)
    if sid == 'minot': bt('NORTH DAKOTA 2007', 'THE WRONG MISSILES', W_('n35', 'air', .5), S('n36') - .05, 90 if not V else 485); bt('6 WARHEADS', 'NO SPECIAL GUARDS', T_SIX + 1.6, W_('n36', 'morning', .55) - .6, 90 if not V else 485)
    if sid == 'usa': bt('ACROSS AMERICA', 'AND NOBODY KNOWS', W_('n36', 'America', .85) - .6, S('n37') - .05)
    if sid == 'look': bt('9 MORE HOURS', 'ONE FLASHLIGHT', W_('n37', 'nine', .3) - .1, S('n38') - .05, 90 if not V else 485)
    if sid == 'gone': bt('36 HOURS', 'NOBODY MISSED THEM', W_('n38', 'six', .1), S('ch9') - .05, 90 if not V else 485)
    if sid == 'lock' and t < W_('n39', 'padlock', .55) - .3: bt('ONE PHOTO', 'OF THE ORDER', W_('n39', 'photo', .25) - .2, T_CLOSE + 1.2, yt)
    if sid == 'lock' and t > T_CLICK: bt('€11', 'FOR 11 BOMBS', T_CLICK + .3, S('n40') - .05, 90 if not V else 485)
    if sid == 'run': bt('HE STAYS', 'WITH THE DOG', W_('n40', 'himself', .8) - .2, S('ko2') - .3, 700 if not V else 485)
    if sid == 'chase': bt('THEY SEARCH', 'THE FOREST', W_('n41', 'lights', .35) - .2, W_('n41', 'seven', .48) - .2, 700 if not V else 485); bt('07:00', 'HE IS BACK', W_('n41', 'seven', .48), W_('n41', 'open', .8) - .1, 700 if not V else 485); bt('FINGER', 'BY FINGER', W_('n41', 'open', .8), S('n42') - .05, 700 if not V else 485)
    if sid == 'search': bt('3 CITIES', '1 WHITE TRUCK', W_('n44', 'line', .4), S('n45') - .05, None if not V else 485); numbox(fr, t, _win(t, S('n45') + .4, S('n46') - .05), 'MISSING BOMBS?', 'REAL · 1997', '100 +', 'MOSCOW: NONSENSE. NEVER PROVED.', AMBER, 485 if V else None)
    if sid == 'petrol' and not V: bt('SUNDAY MORNING', 'ICE CREAM', W_('n46', 'ice', .65) - .2, S('n47') - .15, 60)
    if sid == 'south': bt('SOUTH', 'TO THE SEA', S('n47') + .5, S('n48') - .05)
    if sid == 'keys': k_ = _win(t, S('n48') + .1, S('n49') - .05); keyroom(fr, t, k_, (1e9,) * 3, (0, 0, 0), None); (not V) and bt('4 MINUTES', 'FOR A MISSILE', W_('n48', 'four', .25), W_('n48', 'not', .5)); (not V) and bt('NO FLAG', 'NO SENDER', W_('n48', 'flag', .65) - .2, S('n49') - .05)
    if sid == 'army': bt('THE WHOLE ARMY', 'GOES SOUTH', W_('n49', 'whole', .4), W_('n49', 'say', .85) - .3); bt('WHERE WILL', 'IT STOP?', W_('n49', 'say', .85) - .2, S('n50') - .1)
    if sid == 'poll':
        act = max([i for i, w in enumerate(['One:', 'Two:', 'Three:']) if t >= W_('n50', w, 0.40 + 0.2 * i)], default=-1); board(fr, t, 'WHO HAS THE BOMB?', POLL, S('n50') + 0.4, S('end') + (1.4 if PART else 0.1), act=act, accent=AMBER)
    for lid in ('open', 'lv1', 'us1', 'cn1', 'ru1', 'pm1', 'le1', 'ko1', 'ko2', 'ru2'): statement(fr, t, lid)
    if not wall: legend(fr, t, sid)
    tv_wall(fr, t)
    draw_hud(fr, t)
    if t >= S('end') + 0.3 and not PART: end_card(fr, t)
    draw_subs(fr, t)
    part_overlay(fr, t)


def legend(fr, t, sid):
    items = []
    if sid in ART: items = [('DRAWN SCENE · SIMULATION' if sid not in REALS else 'DRAWN SCENE · REAL HISTORY', AMBER)]
    if sid == 'line': items = [('CRISIS LINE', GOLD), ('FEDERATION', BLUE)]
    if sid == 'kaz': items = [('ROUTE SCHEMATIC', GOLD)]
    if sid == 'usa': items = [('6 WARHEADS, ROUTE SCHEMATIC', RED_)]
    if sid == 'morse': items = [('NUCLEAR BASES · PLACES SCHEMATIC', GREEN)]
    if sid == 'search': items = [('CAMERAS, SCHEMATIC', GOLD)]
    if sid == 'south': items = [('THE TRUCK, ROUTE SCHEMATIC', AMBER)]
    if sid == 'army': items = [('RUSSIAN ARMY', RED_), ('THE TRUCK', AMBER)]
    if sid == 'poll': items = [('FEDERATION', BLUE), ('RUSSIA', REDC)]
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
    blit(fr, text_spr('NEXT · EPISODE 17', 'mono', 30, (240, 170, 70), 500), W // 2, y, a, 'ct')
    blit(fr, text_spr('RETURN TO THE BLACK SEA', 'osw', 84 if V else 120, (235, 64, 52), 700), W // 2, y + 40, a, 'ct')
    blit(fr, text_spr('WHO HAS THE BOMB?', 'osw', 54 if V else 50, (255, 255, 255), 600), W // 2, y + (250 if V else 220), a, 'ct')
    blit(fr, text_spr("SUBSCRIBE SO YOU DON'T MISS IT", 'mono', 30, (240, 170, 70), 500), W // 2, y + (350 if V else 310), a, 'ct')


