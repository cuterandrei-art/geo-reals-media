# ------------------------------------------------------------------ overlays of episode 15
def numbox(fr, t, a, title, note, val, foot, col, y=None):
    if a <= 0: return
    w, h = (900, 280) if V else (700, 270); x, y = panel(fr, w, h, a, col, title, note, y); blit(fr, text_spr(val, 'osw', 132, (255, 255, 255), 700), x + 26, y + 58, a); blit(fr, text_spr(foot, 'mono', 22, (205, 210, 220), 500), x + 28, y + h - 42, a)


def mid_title(fr, l1, l2, a):
    if a <= 0: return
    if V: return big_title(fr, l1, l2, a, 485)
    blit(fr, text_spr(l1, 'osw', 104, (255, 255, 255), 700, stroke=4), W // 2, 170, a, 'ct'); blit(fr, text_spr(l2, 'osw', 80, (235, 64, 52), 700, stroke=4), W // 2, 298, a, 'ct')


POLL = [('1', 'THE GENERAL', 'He has the tanks', (150, 170, 110)), ('2', 'THE PRIME MINISTER', 'He has the law', EUC), ('3', 'NOBODY', 'Lock the door', (235, 110, 90))]
NOTE_VI = [(T_POST + 2.2, 'SONYA_19', '10:41', 'My grandfather\'s book', 'The president died on Thursday. Look at the time.', AMBER), (T_POST + 3.4, 'UNKNOWN NUMBER', '10:52', 'Delete this', 'You have ten minutes.', RED_), (T_POST + 4.6, 'WORLD NOW', '11:15', 'Dead for three days?', 'A page from the Kremlin clock tower.', (110, 220, 140))]
CALLS = [('ca1', '22:00', 'CHIEF OF THE GUARDS', (150, 170, 220)), ('ca2', '22:10', 'THE GENERAL', (150, 170, 110)), ('ca3', '22:30', 'MAN WITH THE MONEY', (230, 190, 110))]


def calls(fr, t, a, y=None):
    """who says that he is Russia"""
    if a <= 0: return
    w, h = (940, 330) if V else (740, 330); x, y = panel(fr, w, h, a, RED_, 'RED PHONE', 'BRUSSELS TO MOSCOW', y)
    for i, (k, hm, who, col) in enumerate(CALLS):
        b = fade_in(t, S(k) - .1, .3) * a; yy = y + 84 + 78 * i; rect(fr, x + 20, yy, x + w - 20, yy + 66, (24, 30, 44), .9 * a)
        if b <= 0: continue
        rect(fr, x + 20, yy, x + 28, yy + 66, col, b); blit(fr, text_spr(hm, 'mono', 28, (200, 206, 216), 500), x + 46, yy + 16, b); blit(fr, text_spr(who, 'osw', 34, (255, 255, 255), 700), x + 160, yy + 9, b); blit(fr, text_spr('"RUSSIA"', 'osw', 34, col, 700), x + w - 40, yy + 9, b, 'rt')


def overlays(fr, t, sid, c):
    global RADIO_TAG
    wall = any(S(ids[0]) - 0.35 <= t <= E(ids[-1]) + 0.35 for ids in GRIDS.values()); yb = 540 if V else 330; ya = 485 if V else 190; yt = 860 if V else 190; yc = 485 if V else 690; ym = 485 if V else 108
    bt = lambda l1, l2, t0, t1, y=None: big_title(fr, l1, l2, _win(t, t0, t1), y or yb)
    ns = lambda items, t1: notif_stack(fr, t, items if not PART else [(max(i[0], PARTS[PART][0] + 2.4),) + i[1:] for i in items], t1)
    if sid == 'open':
        a = W_('c0b', 'opens', .45) - .25
        if not V: bt('EVERY', 'CHANNEL', W_('c0a', 'channel', .4) - .2, W_('c0a', 'That', .62)); bt('HE IS', 'DEAD', W_('c0a', 'dead', .95) - .3, S('c0b') - .15); bt('9:01', 'IN THE EVENING', S('c0b') + .1, a - .05); bt('SIGNED', 'YESTERDAY', W_('c0c', 'signed', .5), S('c0d') - .1)
        else: bt('DEAD', 'FOR 3 DAYS', W_('c0b', 'dead', .8) - .3, S('c0c') - .15, 980)
    if sid == 'call': bt('40 YEARS', 'WITH THIS CLOCK', W_('n1', 'forty', .8) - .2, S('n2') - .05, yc); bt('"TURN OFF', 'THE BELLS"', S('n2') + .1, W_('n2', 'president', .35) - .1, yc); bt('"UNTIL WE', 'CALL YOU"', W_('n2', 'Until', .82), S('n3') - .05, yc)
    if sid == 'page1' and V: bt('3:31', 'ONLY THE BELLS STOP', T_WR + 1.4, S('n4') - .05, 980)
    if sid == 'ambul': bt('NO SIREN', 'NO HURRY', W_('n4', 'siren', .4) - .2, S('n5') - .05, yt)
    if sid == 'morning': bt('NO BELLS', 'NO QUESTIONS', W_('n5', 'walk', .5) - .2, S('ch2') - .05, yt)
    if sid == 'door53': bt('1 MARCH 1953', 'NOBODY KNOCKS', W_('n6', 'Stalin', .3), W_('n6', 'guards', .62) - .1, ya); bt('22:30', 'ON THE FLOOR', T_KNOCK + .8, W_('n7', 'doctors', .75) - .1, ya); bt('NEXT DAY', 'THE DOCTORS COME', W_('n7', 'doctors', .75), S('n8') - .05, ya); bt('BERIA', 'SECRET POLICE', W_('n8', 'Beria', .7), S('n9') - .05, ya)
    if sid == 'table': bt('ONE BUTTON', 'ONE DOOR', T_BTN, W_('n9', 'Beria', .85) - .1, ya); bt('KEYS ARE GOOD', 'TANKS ARE BETTER', W_('n10', 'keys', .6) - .2, S('ch3') - .05, ya)
    if sid == 'men': bt('THREE MEN', 'NO TRUST', W_('n11', 'Three', .4), S('n12') - .05, ym); bt('THE GUARDS', 'BRIEFCASE NO. 1', S('n12') + .4, S('n13') - .05, ym); bt('THE ARMY', 'BRIEFCASE NO. 2', S('n13') + .4, S('n14') - .05, ym); bt('THE MONEY', '20,000 SOLDIERS', S('n14') + .8, S('n15') - .05, ym)
    if sid == 'dacha': bt('THE LAW SAYS:', 'PRIME MINISTER', W_('n15', 'law', .2), W_('n15', 'house', .7) - .3, ya); bt('NO PHONE', 'NO POWER', T_PHONE - .2, S('n16') - .05, ya)
    if sid == 'deal': bt('THE DEAL', 'TELL NOBODY', W_('n16', 'deal', .2), S('ru1') - .3, ym); bt('ONE NIGHT', 'OR 3 DAYS', S('n17') + .2, S('ch4') - .05, ym)
    if sid == 'cases': bt('3 BRIEFCASES', 'ALL OF THEM REAL', S('n18') + .5, T_OPENC - .4, ya); bt('NO RED BUTTON', 'ONLY PERMISSION', T_OPENC, S('n19') - .05, ya)
    if sid == 'rocket95':
        bt('25 JAN 1995', 'A ROCKET FROM NORWAY', W_('n19', 'rocket', .3) - .2, W_('n19', 'nobody', .75) - .1, 360); bt('NOBODY TOLD', 'THE RADAR', W_('n19', 'nobody', .75), S('n20') - .05, 360)
        a = _win(t, S('n20') + .3, W_('n20', 'falls', .42)); k = 600 - 480 * min(1, max(0, (t - W_('n20', 'ten', .2)) / max(1, W_('n20', 'falls', .42) - W_('n20', 'ten', .2)))); numbox(fr, t, a, 'TIME TO DECIDE', 'REAL · COUNTDOWN SCHEMATIC', f'{int(k) // 60}:{int(k) % 60:02d}', 'THE BRIEFCASE IS OPEN', RED_); bt('FALSE ALARM', 'IT FALLS INTO THE SEA', W_('n20', 'falls', .5), S('n21') - .05, 360)
    if sid == 'foros': bt('AUGUST 1991', 'A COUP', W_('n21', 'August', .1), W_('n21', 'phones', .6) - .1); bt('NO PHONE', 'NO BRIEFCASE', W_('n21', 'phones', .6), S('n22') - .05); h = int(73 * ease((t - S('n22') - .6) / 2.2)); numbox(fr, t, _win(t, S('n22') + .3, S('ch5') - .05), 'WITHOUT THE CODES', 'REAL · NOVAYA GAZETA', f'{h} H', '18 TO 21 AUGUST 1991', RED_)
    if sid == 'phone': calls(fr, t, _win(t, S('n23') + 1.0, S('n25b') - .05), 490 if V else 290)
    if sid == 'world' and not wall: bt('3 NUMBERS', 'NO PRESIDENT', S('n25b') + 1.0, S('tv1a') - .4)
    if sid == 'keys': k_ = _win(t, S('n26') + .1, S('ch6') - .05); keyroom(fr, t, k_, (1e9,) * 3, (0, 0, 0), None); (not V) and bt('4,000 WARHEADS', 'WHOSE?', W_('n26', 'four', .5), S('n26b') - .05); (not V) and bt('21 COUNTRIES', 'ONE NUMBER', S('n26b') + .6, S('ch6') - .05)
    if sid == 'march': bt('24 JUNE 2023', 'WAGNER', W_('n27', 'June', .55), S('n28') - .05); bt('ONE DAY', 'AND IT IS OVER', W_('n28', 'one', .75) - .1, S('n29') - .05, 300 if not V else None); bt('THE TRAIL', 'GOES COLD', W_('n29', 'trail', .55), S('n30') - .05, 300 if not V else None)
    if sid == 'vault': bt('CLOSED DOORS', 'THE LAST LOCK?', W_('n30', 'closed', .85, 2), S('n30b') - .05, ya); bt('HE HAS STUDIED', 'EVERY MISTAKE', S('n30b') + .6, S('ch7') - .05, ya)
    if sid == 'news' and not V: bt('20:40', 'IN HIS SLEEP', W_('n31', 'eight', .7) - .2, S('n32') - .05)
    if sid == 'order' and not V: bt('SATURDAY', 'WHO SIGNED?', T_SAT, S('n34') - .05)
    if sid == 'soup': bt('DEAD MEN', 'DO NOT SIGN', S('n34') + .3, W_('n34', 'only', .4), yc); bt('19 YEARS OLD', 'SOUP AND A PHONE', W_('n34', 'nineteen', .75) - .2, S('so1') - .3, yc)
    if sid == 'viral':
        n = 90e6 * ease((t - S('n35') - .6) / 4.0) ** 1.6; numbox(fr, t, _win(t, S('n35') + .4, W_('n35', 'understands', .6) - .1), 'VIEWS', 'SIMULATED', f'{n / 1e6:.0f} MILLION' if n >= 1e6 else fmt(n), 'ONE PAGE, IN BLUE INK', AMBER); bt('3 DAYS', 'A DEAD MAN HAD THE BOMB' if not V else 'A DEAD MAN\'S BOMB', W_('n35', 'three', .7) - .1, S('n35b') - .05)
    if sid == 'split3': bt('NOT ME', 'THE OTHER TWO', W_('n35b', 'Each', .4), S('n36') - .05, ym); (not V) and bt('WHAT', 'WAS IN IT?', S('n36') + .5, S('ch8') - .05)
    if sid == 'c1917': bt('NOVEMBER 1917', 'A SHELL HITS THE CLOCK', T_SHELL - .1, S('n38') - .05, yt)
    if sid == 'repair': bt('ALMOST A YEAR', 'THE WRONG TIME', S('n38') + .3, W_('n38', 'watchmaker', .42), yc); bt('32 KILOS', 'COVERED WITH GOLD', W_('n38', 'Thirty-two', .8), S('n38b') - .05, yc); bt('TSARS, LENIN, STALIN', 'THE SAME CLOCK', S('n38b') + .5, S('n39') - .05, yc)
    if sid == 'song': bt('THE WINNER', 'CHOOSES THE MUSIC', W_('n39', 'winner', .7) - .2, S('ch9') - .05, 690 if not V else 980)
    if sid == 'road': bt('02:40', '20,000 SOLDIERS', S('n40') + 1.2, W_('n40', 'nobody', .8) - .1, 330 if not V else 900); bt('NOBODY', 'TURNS AROUND', W_('n40', 'nobody', .8), S('n41') - .05, 330 if not V else 900)
    if sid == 'square': bt('3 ARMIES', '1 FLAG', W_('n41', 'Three', .45), W_('n41', 'prime', .72), yt)
    if sid == 'near': bt('"THE ENEMY"', 'IS 19 YEARS OLD', W_('n42', 'enemy', .92) - .4, S('n42b') + 1.2, yt if not V else 980)
    if sid == 'quiet': bt('ONE MINUTE', 'NO WAR', W_('n44', 'one', .5), S('n45') - .05, yt); bt('3:31', 'THE CLOCK STOPS', W_('n45', 'stand', .75) - .1, S('so2') - .3, yt)
    if sid == 'dust': bt('"WHAT TIME', 'IS IT?"', W_('n46', 'What', .72), S('ch10') - .05, ya)
    if sid == 'dawn': bt('140 DEAD', 'ONE WINNER', W_('n47', 'hundred', .2) - .1, W_('n47', 'general', .85) - .1, ya); bt('THE GENERAL', 'IN THE KREMLIN', W_('n47', 'general', .85), S('ru2') - .3, ya); bt('STILL 3:31', 'NOBODY REPAIRS IT', S('n47b') + .3, S('n48') - .05, ya)
    if sid == 'bases': bt('"HERE"', '"HERE. HERE."', W_('n48', 'Here', .85) - .2, S('n49') - .05, None if not V else 500); bt('ONE DOES', 'NOT ANSWER', T_NOANS, S('n50') - .05, None if not V else 500)
    if sid == 'forest': bt('EVERY NIGHT', 'THE SAME SOUND', W_('n50', 'same', .75) - .2, S('lv1') - .3, 330 if not V else 640); bt('THE ORDER', 'CAME HERE', S('n51') + .3, S('n52') - .05, 330 if not V else 640)
    if sid == 'poll':
        act = max([i for i, w in enumerate(['One:', 'Two:', 'Three:']) if t >= W_('n52', w, 0.40 + 0.22 * i)], default=-1); board(fr, t, 'WHO SHOULD EUROPE CALL?', POLL, S('n52') + 0.4, S('end') + (1.4 if PART else 0.1), act=act, accent=AMBER)
    for lid in ('open', 'ru1', 'ca1', 'ca2', 'ca3', 'so1', 'pv2', 'so2', 'ru2', 'lv1'): statement(fr, t, lid)
    if not wall: legend(fr, t, sid)
    tv_wall(fr, t)
    draw_hud(fr, t)
    if t >= S('end') + 0.3 and not PART: end_card(fr, t)
    draw_subs(fr, t)
    part_overlay(fr, t)


def legend(fr, t, sid):
    items = []
    if sid in ART: items = [('DRAWN SCENE · SIMULATION' if sid not in REALS else 'DRAWN SCENE · REAL HISTORY', AMBER)]
    if sid == 'rocket95': items = [('ROCKET, ROUTE SCHEMATIC', WHT), ('RADAR', RED_)]
    if sid == 'foros': items = [('THE BRIEFCASE, ROUTE SCHEMATIC', GOLD)]
    if sid == 'march': items = [('MAIN COLUMN', AMBER), ('SECOND GROUP', RED_)]
    if sid == 'viral': items = [('PHONES', (255, 236, 190))]
    if sid == 'road': items = [('PRIVATE ARMY', GOLD)]
    if sid == 'bases': items = [('NUCLEAR BASES · PLACES SCHEMATIC', GREEN)]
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
    blit(fr, text_spr('NEXT · EPISODE 16', 'mono', 30, (240, 170, 70), 500), W // 2, y, a, 'ct')
    blit(fr, text_spr('LOOSE NUKES', 'osw', 108 if V else 140, (235, 64, 52), 700), W // 2, y + 40, a, 'ct')
    blit(fr, text_spr('WHERE IS THE TRAIN?', 'osw', 54 if V else 50, (255, 255, 255), 600), W // 2, y + (250 if V else 220), a, 'ct')
    blit(fr, text_spr("SUBSCRIBE SO YOU DON'T MISS IT", 'mono', 30, (240, 170, 70), 500), W // 2, y + (350 if V else 310), a, 'ct')


