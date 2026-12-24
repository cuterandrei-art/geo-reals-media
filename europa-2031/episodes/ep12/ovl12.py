# ------------------------------------------------------------------ overlays of episode 12
def polldots(fr, t, a):
    """100 people: 85 no, 6 yes, 9 unsure (Verian, January 2025)"""
    if a <= 0: return
    w, h = (1000, 640) if V else (820, 600); x, y = panel(fr, w, h, a, GREEN, 'JOIN THE UNITED STATES?', 'REAL · JAN 2025'); n = 100 * ease((t - W_('n21', 'eighty-five', 0.55) + 0.8) / 1.8); st = (w - 60) / 20
    for i in range(100):
        col = (90, 205, 130) if i < 85 else ((150, 158, 172) if i < 94 else USC); col = col if i < n else (44, 50, 64)
        X, Y = int(x + 30 + (i % 20 + .5) * st), int(y + 120 + (i // 20) * st * 1.25); cv2.circle(fr, (X, Y), int(st * .20), tuple(int(v * a) for v in col), -1, cv2.LINE_AA); cv2.ellipse(fr, (X, int(Y + st * .55)), (int(st * .30), int(st * .34)), 0, 180, 360, tuple(int(v * a) for v in col), -1, cv2.LINE_AA)
    yy = y + h - (170 if V else 158)
    for i, (n_, l_, c_) in enumerate((('85%', 'NO', (120, 230, 155)), ('9%', 'NOT SURE', (190, 196, 206)), ('6%', 'YES', USC))): X = x + 30 + i * (w - 60) / 3; blit(fr, text_spr(n_, 'osw', 88 if i == 0 else 66, c_, 700), X, yy + (0 if i == 0 else 20), a); blit(fr, text_spr(l_, 'mono', 24, (215, 220, 228), 500), X, yy + 116, a)


def stadium(fr, t, a, u):
    if a <= 0: return
    cx, cy = (W // 2, 880) if V else (int(W * 0.66), 560); rx, ry = (470, 330) if V else (520, 300); ov = fr.copy(); cv2.ellipse(ov, (cx, cy), (rx + 26, ry + 26), 0, 0, 360, (26, 32, 44), -1, cv2.LINE_AA); cv2.ellipse(ov, (cx, cy), (int(rx * .52), int(ry * .46)), 0, 0, 360, (30, 40, 40), -1, cv2.LINE_AA)
    pw, ph = int(rx * .40), int(ry * .30); cv2.rectangle(ov, (cx - pw, cy - ph), (cx + pw, cy + ph), (42, 120, 66), -1); cv2.rectangle(ov, (cx - pw, cy - ph), (cx + pw, cy + ph), (215, 230, 215), 2, cv2.LINE_AA); cv2.line(ov, (cx, cy - ph), (cx, cy + ph), (215, 230, 215), 2); cv2.circle(ov, (cx, cy), int(ph * .4), (215, 230, 215), 2, cv2.LINE_AA)
    rng = np.random.default_rng(57); N_ = 2850; k = 0
    for ring_ in range(17):
        f = 0.56 + 0.44 * ring_ / 16; m = int(N_ * f / 13.3)
        for i in range(m):
            if (k * 0.618) % 1 < u: an = math.tau * i / m; q = 0.6 + 0.4 * math.sin(t * 4 - an * 3); col = [(225, 70, 62), (240, 240, 244), (225, 70, 62), (120, 170, 235)][k % 4]; cv2.circle(ov, (int(cx + rx * f * math.cos(an)), int(cy + ry * f * math.sin(an) - 3 * q)), 3, tuple(int(v * (.6 + .4 * q)) for v in col), -1, cv2.LINE_AA)
            k += 1
    cv2.addWeighted(ov, a, fr, 1 - a, 0, fr)
    blit(fr, text_spr(f'{int(57000 * min(1, u)):,}', 'osw', 130, (255, 255, 255), 700, stroke=4), cx, cy - ry - (190 if V else 200), a, 'ct')


def tally21(fr, t, a):
    if a <= 0: return
    w, h = (1000, 330) if V else (760, 300); x, y = panel(fr, w, h, a, VBLUE, 'SEND THE SHIPS?', '21 MEMBERS · SIMULATED'); y_, n_ = (int(sum(t >= T0 + 0.07 * i for i in range(m))) for T0, m in ((T_YES, 11), (T_NO, 10)))
    for j, (v, l_, c_) in enumerate(((y_, 'YES', (110, 225, 145)), (n_, 'NO', (255, 96, 76)))): X = x + w * (0.27 + 0.46 * j); blit(fr, text_spr(str(v), 'osw', 150, c_, 700), X, y + 62, a, 'ct'); blit(fr, text_spr(l_, 'osw', 38, (255, 255, 255), 600), X, y + h - 62, a, 'ct')


def enemybox(fr, t, a):
    if a <= 0: return
    w, h = (1000, 430) if V else (820, 400); x, y = panel(fr, w, h, a, RED_, 'KEY ROOM COMPUTER', 'SIMULATED', None if not V else 660)
    blit(fr, text_spr('CONFIRM TARGET COUNTRY', 'mono', 32, (215, 222, 234), 500), x + 30, y + 92, a); rect(fr, x + 30, y + 146, x + w - 30, y + 226, (24, 32, 48), a); cv2.rectangle(fr, (int(x + 30), int(y + 146)), (int(x + w - 30), int(y + 226)), (120, 140, 175), 2, cv2.LINE_AA)
    if int(t * 2.2) % 2 == 0: rect(fr, x + 48, y + 160, x + 54, y + 212, (255, 255, 255), a)
    k = fade_in(t, W_('n46', 'list', 0.4), 0.3); blit(fr, text_spr('LIST:  1. RUSSIA', 'mono', 32, (255, 214, 120), 500), x + 30, y + 252, a * k); k = fade_in(t, W_('n46', 'America', 0.55), 0.3); blit(fr, text_spr('AMERICA: NOT ON THE LIST', 'mono', 32, (255, 110, 90), 500), x + 30, y + 308, a * k)


def msgcard(fr, t, a):
    if a <= 0: return
    w, h = (1000, 470) if V else (860, 400); x, y = panel(fr, w, h, a, AMBER, 'URGENT MESSAGE', 'SIMULATED', None if not V else 500); T0 = S('n58') + 1.6
    rows = [(T0, 'TO: ALL SHIPS, ATLANTIC', (190, 196, 206)), (T0 + 1.0, 'LEAVE YOUR POSITION TONIGHT', (255, 255, 255)), (T0 + 2.0, 'FULL SPEED. NO EXCEPTIONS.', (255, 255, 255)), (W_('n59', 'other', 0.5), 'NEW AREA: ' + '\u2588' * 6, (255, 110, 90))]
    for i, (ta, tx, col) in enumerate(rows): n = int(len(tx) * min(1, max(0, (t - ta) / 0.6))); blit(fr, text_spr(tx[:n] or ' ', 'mono', 38 if V else 33, col, 500), x + 30, y + 104 + i * (80 if V else 68), a)


N26 = 'REAL'
NOTE_41 = [(S('n7') + 0.8, 'HISTORY · REAL', '12 APR 1941', 'Copenhagen: the deal is void', 'The envoy is called home. He says his government acts under German pressure.', RED_)]
NOTE_SL = [(S('n8') + 1.6, 'HISTORY · REAL', '1941 – 1945', 'The sledge patrol', 'First 15 men: 10 Danes, 4 Greenlanders and 1 Norwegian.', GREEN), (S('n9') + 0.5, 'HISTORY · REAL', 'MARCH 1943', 'A gunfight in the dark', 'One man of the patrol, Eli Knudsen, is killed.', RED_)]
NOTE_68 = [(S('n14') + 5.0, 'HISTORY · REAL', '21 JAN 1968', 'B-52 crash near Thule', 'Six of seven crew survived. Denmark had banned nuclear weapons on its soil.', RED_)]
NOTE_26 = [(S('n16') + 3.6, 'REAL', 'JAN 2026', 'White House', 'All options are being discussed, including the military.', USC), (S('n17') + 4.4, 'REAL', 'JAN 2026', 'Operation Arctic Endurance', 'Small teams from about ten European countries join the Danes.', EUC)]
NOTE_DR = [(S('n18') + 1.0, 'REAL', '20 MAR 2026', 'Danish broadcaster DR', 'Soldiers brought explosives for the runways, and blood supplies.', RED_)]
NOTE_DEAL = [(W_('n20', 'September', 0.4), 'REAL', '22 SEP 2026', 'Signed in New York', 'Two new US defence areas. Denmark\'s parliament votes 109 to 0.', AMBER)]
POLL = [('1', 'AMERICA', 'One million dollars each', USC), ('2', 'EUROPE', 'Three ships and one vote', EUC), ('3', 'NOBODY BUT GREENLAND', 'Fifty-seven thousand people', (110, 220, 140))]


def overlays(fr, t, sid, c):
    global RADIO_TAG
    wall = any(S(ids[0]) - 0.35 <= t <= E(ids[-1]) + 0.35 for ids in GRIDS.values()); yb = 540 if V else 330; ya = 560 if V else 190; NEVER, DONE = 1e9, -1e9
    bt = lambda l1, l2, t0, t1, y=None: big_title(fr, l1, l2, _win(t, t0, t1), y or yb)
    ns = lambda items, t1: notif_stack(fr, t, items if not PART else [(max(i[0], PARTS[PART][0] + 2.4),) + i[1:] for i in items], t1)
    if sid == 'open':
        dist_tag(fr, t, _win(t, W_('c0a', 'warships', 0.55), S('title') - 0.05), dist(t), None, 'AND CLOSING')
    if sid == 'ring':
        T0 = S('n2') + 0.2; n = int(np.clip((t - T0) / max(1, W_('n3', 'nineteen', 0.12) + 0.4 - T0) * 19, 0, 19)); calllog(fr, t, T0, S('n4') - 0.05, [(T0, '23:40', 'GREENLAND', f'RINGING · {n} TIMES' if t < W_('n3', 'officer', 0.45) else 'MISSED CALL', AMBER)])
        if not V: bt('19 RINGS', 'NOBODY ANSWERS', W_('n3', 'nineteen', 0.12), S('n4') - 0.05)
    if sid == 'wash': bt('1 RING', 'WASHINGTON ANSWERS', W_('n4', 'answers', 0.8), S('us1') + 0.6); bt('ONE', 'MISSED CALL', S('n5') + 0.1, W_('n5', 'But', 0.5) - 0.1); bt('A VERY', 'OLD WISH', W_('n5', 'wanted', 0.62), S('ch2') - 0.05)
    if sid == 'occ41':
        bt('APRIL 1941', 'A DEAL WITHOUT PERMISSION' if not V else 'WITHOUT PERMISSION', W_('n6', 'envoy', 0.42), S('n7') - 0.05); ns(NOTE_41, S('n8') - 0.2)
    if sid == 'sledge':
        if not V: bt('15 MEN', '700 MILES OF COAST', W_('n8', 'fifteen', 0.3), S('n9') - 0.05); bt('ONE KILLED', 'ONE PRISONER', S('n9') + 0.3, S('n10') - 0.05)
        else: bt('15 MEN', '700 MILES OF COAST', W_('n8', 'fifteen', 0.3), W_('n8', 'secret', 0.85)); bt('ONE KILLED', 'ONE PRISONER', S('n9') + 0.3, S('n10') - 0.05)
        if not V: ns(NOTE_SL, S('n10') - 0.2)
    if sid == 'gold': bt('1946', 'WASHINGTON WANTS TO BUY' if not V else 'AN OFFER TO BUY', S('n10') + 0.5, W_('n10', 'hundred', 0.5) - 0.1); bt('$100,000,000', 'IN GOLD', W_('n10', 'hundred', 0.5), W_('n10', 'no.', 0.75) if V else S('ch3') - 0.05)
    if sid == 'century': bt('CAMP CENTURY', 'A TOWN UNDER THE ICE' if not V else 'UNDER THE ICE', W_('n11', 'Century', 0.5) - 0.3, W_('n11', 'reactor', 0.8)); bt('A REACTOR', '"FOR SCIENCE"', W_('n11', 'reactor', 0.8) + 0.1, S('n12') - 0.05)
    if sid == 'iceworm':
        y_ = 470 if V else 130
        bt('600 MISSILES', 'PROJECT ICEWORM', W_('n12', 'Iceworm', 0.35), S('n13') - 0.05, y_); bt('ICE MOVES', '1962: THE PLAN IS DROPPED' if not V else 'PLAN DROPPED, 1962', W_('n13', 'moves', 0.3), W_('n13', 'papers', 0.55), y_); bt('NOBODY', 'TOLD DENMARK', W_('n13', 'nobody', 0.85), S('n14') - 0.05, y_)
    if sid == 'bomber':
        bt('21 JANUARY 1968', '4 HYDROGEN BOMBS', W_('n14', 'four', 0.5) - 0.3, W_('n14', 'open', 0.78) - 0.2); bt('ONE PIECE', 'NEVER FOUND', W_('n14', 'one', 0.88), S('n15') - 0.05)
        if not V: ns(NOTE_68, S('n15') - 0.2)
    if sid == 'white': bt('REMEMBER', 'THE ICE', S('n15') + 0.15, S('ch4') - 0.05)
    if sid == 'jan26': bt('JANUARY 2026', 'THIS IS REAL', S('n16') + 0.4, S('n17') - 0.05); ns(NOTE_26 if not V else NOTE_26[1:], S('n18') - 0.2)
    if sid == 'runways': bt('EXPLOSIVES', 'AND BLOOD', W_('n18', 'Explosives', 0.45), S('n19') - 0.05, 880 if V else None); bt('ALLY', 'AGAINST ALLY', S('n19') + 0.5, S('n20') - 0.05, 880 if V else None); (not V) and ns(NOTE_DR, S('n20') - 0.2)
    if sid == 'deal26':
        bt('21 JANUARY', 'NO FORCE', S('n20') + 0.4, W_('n20', 'September', 0.4) - 0.05); bt('A DEAL', 'NO END DATE', W_('n20', 'September', 0.4) + 0.1, S('n21') - 0.05); (not V) and ns(NOTE_DEAL, S('n21') - 0.2)
    if sid == 'poll26': polldots(fr, t, _win(t, S('n21') + 0.8, S('n22') - 0.02)); bt('THIS CHAPTER', 'IS NOT INVENTED', S('n22') + 0.4, S('ch5') - 0.05)
    if sid == 'stadium': stadium(fr, t, _win(t, W_('n23', 'Fifty-seven', 0.5) - 0.3, S('n24') - 0.02), ease((t - W_('n23', 'Fifty-seven', 0.5) + 0.3) / 3.0)); bt('1 DECEMBER 2035', 'GREENLAND VOTES', S('n23') + 0.8, W_('n23', 'Fifty-seven', 0.5) - 0.4)
    if sid == 'vote':
        bt('1982', '53% VOTE TO LEAVE' if not V else '53%: LEAVE', W_('n24', 'nineteen' if False else '1982', 0.35), S('n25') - 0.05); bt('2 DAYS LATE', 'STORM. POLAR BEAR.', W_('n25', 'late', 0.6), S('n26') - 0.05)
        counter(fr, t, _win(t, S('n26') - 0.05, S('tv1a') - 0.4), 'INDEPENDENCE · YES', int(61 * ease((t - S('n26') + 0.2) / 1.8)), 100, 'PERCENT OF THE VOTE', (225, 70, 62))
    if sid == 'party':
        k = _win(t, S('n28') - 0.05, S('ch6') - 0.05); bt('ONE NIGHT', 'OF AGREEMENT', S('n28') + 0.1, S('ch6') - 0.05, None if not V else 600)
    if sid == 'offer':
        bt('$1,000,000', 'FOR EVERY PERSON', W_('n29', 'One', 0.4), S('n31') - 0.2)
        paper(fr, t, 'THE OFFER', 'LAST PAGE · SIMULATED', ['The defence of the island', 'The harbours', 'Everything under the ice'], [W_('n31', 'defence', 0.45), W_('n31', 'harbours', 0.55), W_('n31', 'everything', 0.65)], max(S('n31') + 0.1, (PARTS[PART][0] + 2.4) if PART else 0), S('n32') - 0.35, '99 YEARS', W_('n31', 'ninety-nine', 0.85))
    if sid == 'south': bt('AN AMERICAN', 'WARSHIP', W_('n33', 'destroyer', 0.35), W_('n33', 'Nobody', 0.75) - 0.1); bt('NOBODY', 'ASKED FOR IT', W_('n33', 'Nobody', 0.75), S('ch7') - 0.05)
    if sid == 'call3': calllog(fr, t, S('n34') + 0.2, S('n35') - 0.05, [(S('n34') + 0.2, '09:12', 'GREENLAND', 'RINGING' if t < W_('n34', 'picks', 0.55) else 'ANSWERED · HALF A RING', AMBER if t < W_('n34', 'picks', 0.55) else GREEN)])
    if sid == 'council': tally21(fr, t, _win(t, W_('n35', 'Twenty-one', 0.8), S('n37') - 0.05)); bt('57,000 PEOPLE', 'OR THE STRONGEST ALLY' if not V else 'OR ONE OLD ALLY', W_('n35', 'smallest', 0.3), W_('n35', 'Twenty-one', 0.8) - 0.1)
    if sid == 'three': bt('3 SHIPS', 'THAT IS ALL', W_('n37', 'three', 0.6), S('n38') - 0.05); bt('DENMARK HELPS', 'FROM OUTSIDE', S('n38') + 0.4, S('n39') - 0.05)
    if sid == 'flowers': bt('MOSCOW', 'SENDS FLOWERS', W_('n39', 'flowers', 0.9) - 0.5, S('ru1') - 0.3); bt('3 KNOCKS', 'A TRICK', W_('n40', 'three', 0.35), W_('n40', 'Look', 0.6) + (99 if not V else 0) if W_('n40', 'Look', 0.6) + 99 < S('ch8') else S('ch8') - 0.05)
    if sid == 'dusk': bt('4 HOURS OF SUN', 'THEN NIGHT', W_('n41', 'four', 0.4), S('n42') - 0.05)
    if sid == 'closing':
        dist_tag(fr, t, _win(t, S('n43') - 0.05, S('n45') - 0.05), dist(t), 560 if V else 180); 
        if t < S('n44'): bt('DO NOT SHOOT FIRST' if not V else 'DO NOT SHOOT', 'DO NOT TURN FIRST', W_('n43', 'shoot', 0.6) - 0.3, S('n44') - 0.05, 880 if V else 380)
        else: bt('RADAR LOCK' if t < W_('n44', 'Three', 0.55) else 'BOTH SHIPS', 'ON THE EUROPEANS' if t < W_('n44', 'Three', 0.55) else 'LOCKED ON', W_('n44', 'locks', 0.3), S('n45') - 0.05, 880 if V else 380)
    if sid == 'west': keyroom(fr, t, _win(t, S('n45') + 0.6, S('n46') - 0.02), (NEVER,) * 3, (DONE,) * 3, None, locks=True); enemybox(fr, t, _win(t, S('n46') + 0.1, S('n47') - 0.35)); (not V) and bt('THE ROOM', 'LOOKS WEST', W_('n45', 'first', 0.7), S('n46') - 0.05)
    if sid == 'count4': dist_tag(fr, t, _win(t, S('n47') - 0.1, S('ch9') - 0.05), dist(t))
    if sid == 'voice': dist_tag(fr, t, _win(t, S('n48') + 0.1, S('n49') + 1.0), dist(t)); bt('ONE LANGUAGE', 'TWO WARSHIPS', W_('n49', 'Greenlandic', 0.35), S('av2') - 0.3)
    if sid == 'lie':
        dist_tag(fr, t, _win(t, S('n50') - 0.1, T_ICE - 0.05) + _win(t, S('n53') - 0.1, S('n54') - 0.05), dist(t)); bt('"BIG ICE"', '"STOP THE ENGINES"', T_ICE, S('n52') - 0.05, None if V else 170); bt('RADAR: NOTHING', 'BUT WHO TAKES THE RISK?' if not V else 'WHO TAKES THE RISK?', S('n52') + 0.3, S('n53') - 0.1, None if V else 170)
    if sid == 'berg': bt('ONE LIE', 'STOPPED A WAR', W_('n54', 'stopped', 0.7), S('ch10') - 0.05)
    if sid == 'xmas': bt('CHRISTMAS EVE', 'STILL FACE TO FACE', W_('n55', 'Christmas', 0.35), S('n56') - 0.05, ya); bt('FISH FOR BOTH', 'NOTHING IS SIGNED', W_('n56', 'fish', 0.2), S('n57') - 0.05, ya)
    if sid == 'moscow2': bt('400 METRES', 'FROM THE END', W_('n57', 'Four', 0.4), S('n58') - 0.05, None if V else 560)
    if sid == 'order': msgcard(fr, t, _win(t, S('n58') + 1.2, S('n60') - 0.05))
    if sid == 'last': bt('NOBODY', 'HAS WON', W_('n61', 'Nobody', 0.35), W_('n61', 'Taiwan', 0.96) - 0.6); bt('TAIWAN', 'EVERY SHIP', W_('n61', 'Taiwan', 0.96) - 0.1, S('n62') - 0.02)
    if sid == 'poll':
        act = max([i for i, w in enumerate(['One', 'Two', 'Three']) if t >= W_('n62', w, 0.50 + 0.15 * i, 2 if w == 'One' else 1)], default=-1)
        board(fr, t, 'WHO SHOULD PROTECT GREENLAND?', POLL, S('n62') + 0.5, S('end') + (1.4 if PART else 0.1), act=act, accent=AMBER)
    for lid in ('open', 'us2', 'it1', 'av2', 'ma2', 'av3', 'ma3', 'av4'):
        if in_line(t, lid): RADIO_TAG = {'open': 'CHANNEL 16', 'us2': 'CHANNEL 16', 'it1': 'CHANNEL 16'}.get(lid, 'TRANSLATED FROM GREENLANDIC'); lower_third(fr, t, lid, {'us2': 'AMERICAN CAPTAIN', 'it1': 'FRIGATE VENTOTENE', 'ma2': 'MALIK · AMERICAN SHIP', 'ma3': 'MALIK · AMERICAN SHIP', 'open': 'AVIAJA · NUUK FJORD'}.get(lid, 'AVIAJA · VENTOTENE'), 'IT' if lid == 'it1' else 'EN'); break
    for lid in ('us1', 'ma1', 'av1', 'cl1', 'ru1', 'lt1'): statement(fr, t, lid)
    if not wall: legend(fr, t, sid)
    tv_wall(fr, t)
    draw_hud(fr, t)
    if t >= S('end') + 0.3 and not PART: end_card(fr, t)
    draw_subs(fr, t)
    part_overlay(fr, t)


def legend(fr, t, sid):
    items = []
    if sid in ('open', 'closing', 'count4', 'voice', 'lie', 'xmas'): items = [('DRAWN SCENE · SIMULATION', AMBER)]
    if sid == 'iceworm': items = [('SCHEMATIC · NOT TO SCALE', AMBER)]
    if sid == 'occ41': items = [('OCCUPIED BY GERMANY', (190, 60, 56)), ('US BASES (LATER)', GOLD)]
    if sid == 'jan26': items = [('SENT SOLDIERS (SELECTION)', EUC)]
    if sid == 'deal26': items = [('US DEFENCE AREAS', USC)]
    if sid == 'council': items = [('YES', (90, 215, 130)), ('NO', RED_)]
    if sid in ('three', 'block'): items = [('FEDERATION', EUC), ('AMERICA', USC)] if sid == 'block' else [('FEDERATION SHIPS', EUC)]
    if sid == 'last': items = [('AMERICAN SHIPS', USC)]
    if not items: return
    x, y = (44, 1470) if V else (30, 200 if sid not in ('open', 'closing', 'count4', 'voice', 'lie', 'xmas', 'iceworm') else 1036)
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
    blit(fr, text_spr('NEXT · EPISODE 13', 'mono', 30, (240, 170, 70), 500), W // 2, y, a, 'ct')
    blit(fr, text_spr('THE TAIWAN STRAIT', 'osw', 108 if V else 140, (235, 64, 52), 700), W // 2, y + 40, a, 'ct')
    blit(fr, text_spr('THE FLEET IS GONE', 'osw', 54 if V else 50, (255, 255, 255), 600), W // 2, y + (250 if V else 220), a, 'ct')
    blit(fr, text_spr("SUBSCRIBE SO YOU DON'T MISS IT", 'mono', 30, (240, 170, 70), 500), W // 2, y + (350 if V else 310), a, 'ct')
