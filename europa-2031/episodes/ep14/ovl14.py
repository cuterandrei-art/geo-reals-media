# ------------------------------------------------------------------ overlays of episode 14
def split(fr, t, a, title, note, l1, v1, c1, l2, c2, foot=None, y=None, dec=2):
    """two sides of one vote, with the 50% line"""
    if a <= 0: return
    w, h = (1000, 330) if V else (780, 300); x, y = panel(fr, w, h, a, c1 if v1 >= 50 else c2, title, note, y); v2 = 100 - v1; X = x + 24 + (w - 48) * v1 / 100; yy = y + h - 104
    blit(fr, text_spr(f'{v1:.{dec}f}%', 'osw', 92 if V else 84, c1, 700), x + 24, y + 62, a); blit(fr, text_spr(f'{v2:.{dec}f}%', 'osw', 92 if V else 84, c2, 700), x + w - 24, y + 62, a, 'rt')
    rect(fr, x + 24, yy, X - 2, yy + 44, c1, a); rect(fr, X + 2, yy, x + w - 24, yy + 44, c2, a); rect(fr, x + w / 2 - 2, yy - 14, x + w / 2 + 2, yy + 58, (255, 255, 255), a)
    blit(fr, text_spr(l1, 'osw', 28, (12, 14, 20), 700), x + 38, yy + 22, a, 'lm'); blit(fr, text_spr(l2, 'osw', 28, (12, 14, 20), 700), x + w - 38, yy + 22, a, 'rm')
    if foot: blit(fr, text_spr(foot, 'mono', 22 if V else 20, (190, 196, 206), 500), x + w / 2, y + h - 38, a, 'ct')


def paper(fr, t, title, sub, items, marks, a, stamp=None, stamp_t=1e9):
    if a <= 0: return
    n = len(items); step = 108 if V else 92; w, h = (900, 190 + step * n) if V else (760, 190 + step * n); x, y = ((W - w) // 2 if V else W - w - 50), (510 if V else 215)
    rect(fr, x + 14, y + 14, x + w + 14, y + h + 14, (0, 0, 0), 0.5 * a); rect(fr, x, y, x + w, y + h, (236, 232, 222), a); ink, grey = (30, 30, 34), (90, 90, 96); blit(fr, text_spr(title, 'osw', 48, ink, 700), x + 50, y + 34, a); blit(fr, text_spr(sub, 'mono', 20, grey, 500), x + 52, y + 104, a)
    for i, it in enumerate(items):
        k = fade_in(t, marks[i], 0.3)
        for j, l_ in enumerate(wrap(it, 'mont', 32, w - 110)[:2]): blit(fr, text_spr(l_, 'mont', 32, ink, 800), x + 56, y + 158 + i * step + j * 40, a * k)
    if t >= stamp_t and stamp:
        s_ = Image.new('RGBA', (620, 190), (0, 0, 0, 0)); d = ImageDraw.Draw(s_); d.rectangle([12, 12, 608, 178], outline=(200, 25, 25, 255), width=10); d.text((310, 92), stamp, font=font('osw', 92, 700), fill=(200, 25, 25, 255), anchor='mm'); blit(fr, np.array(s_.rotate(9, expand=True, resample=Image.BICUBIC)), x + w // 2, y + h // 2 + 50, a * fade_in(t, stamp_t, 0.2), 'cm')


def numbox(fr, t, a, title, note, val, foot, col, y=None):
    if a <= 0: return
    w, h = (900, 280) if V else (700, 270); x, y = panel(fr, w, h, a, col, title, note, y); blit(fr, text_spr(val, 'osw', 132, (255, 255, 255), 700), x + 26, y + 58, a); blit(fr, text_spr(foot, 'mono', 22, (205, 210, 220), 500), x + 28, y + h - 42, a)


def mid_title(fr, l1, l2, a):
    if a <= 0: return
    if V: return big_title(fr, l1, l2, a, 485)
    blit(fr, text_spr(l1, 'osw', 104, (255, 255, 255), 700, stroke=4), W // 2, 170, a, 'ct'); blit(fr, text_spr(l2, 'osw', 80, (235, 64, 52), 700, stroke=4), W // 2, 298, a, 'ct')


def _qc(t): return float(np.interp(t, [W_('n36', 'yes', 0.05), W_('n36', 'no', 0.18), W_('n36', 'yes', 0.28, 2), W_('n36', 'end', 0.40), W_('n36', 'together', 0.5)], [53.4, 48.9, 50.6, 49.6, 49.42]))
def _md(t): return float(np.interp(t, [S('n24'), W_('n24', 'hours', 0.2), W_('n24', 'abroad', 0.42), W_('n24', 'wins', 0.55)], [44.0, 45.5, 47.5, 50.35]))


POLL = [('1', 'YES, IT IS OUT', 'A vote is a vote', LEAV), ('2', 'NO, IT STAYS', 'You cannot buy a door', EUC), ('3', 'VOTE AGAIN', 'And count every hand', (110, 220, 140))]
NOTE_MD = [(W_('n22', 'police', 0.05) + 0.6, 'REAL', '25 OCT 2024', 'Moldovan police', 'About 138,000 people got the money. Paid by bank app, or by couriers.', AMBER)]
NOTE_FN = [(S('n25') + 0.5, 'REAL', '31 MAR 2026', 'Drochia court', '10,000 lei, sent by app to a 69-year-old voter. The fine: 37,500 lei.', AMBER)]
NOTE_CV = [(T_MSG, 'UNKNOWN SENDER', '01:51', 'They are stealing our bombs', 'Twelve trucks. This is the road. Send it to everybody.', RED_)]
NOTE_CV2 = NOTE_CV + [(T_MSG + 1.1, 'FAMILY GROUP', '01:52', 'Mum', 'Are you awake?? Look at this map', AMBER), (T_MSG + 2.0, 'NEIGHBOURS', '01:53', 'We are going to the bridge', 'Bring candles.', (110, 220, 140))]
NOTE_SW = [(W_('n55', '1982', 0.45), 'HISTORY · REAL', 'NOV 1982', 'Soviet television', 'Music and ballet instead of the usual programme.', GREEN), (W_('n55', '1984', 0.55), 'HISTORY · REAL', 'FEB 1984', 'Soviet television', 'Again.', GREEN), (W_('n55', '1985', 0.65), 'HISTORY · REAL', 'MAR 1985', 'Soviet television', 'And again.', GREEN)]


def overlays(fr, t, sid, c):
    global RADIO_TAG
    wall = any(S(ids[0]) - 0.35 <= t <= E(ids[-1]) + 0.35 for ids in GRIDS.values()); yb = 540 if V else 330; ya = 485 if V else 190; cn = lambda l1, l2, t0, t1: mid_title(fr, l1, l2, _win(t, t0, t1))
    bt = lambda l1, l2, t0, t1, y=None: big_title(fr, l1, l2, _win(t, t0, t1), y or yb)
    ns = lambda items, t1: notif_stack(fr, t, items if not PART else [(max(i[0], PARTS[PART][0] + 2.4),) + i[1:] for i in items], t1)
    if sid == 'open':
        bt('HUNGARY', 'LEAVES EUROPE', W_('c0a', 'Hungary', 0.45), W_('c0a', 'three', 0.65), ya); bt('3,412', 'VOTES', W_('c0a', 'three', 0.65) + 0.1, S('c0b') + 0.2, ya); bt('SINCE APRIL', 'THOUSANDS' if V else 'THOUSANDS OF ENVELOPES', W_('c0b', 'thousands', 0.60), S('c0d') - 0.1, ya)
    if sid == 'seven': bt('21 VOTED', '7 SAID NO', W_('n1', 'Seven', 0.72), S('n2') - 0.05, 500 if V else None)
    if sid == 'ride': bt('400 BOXES', 'IODINE PILLS', W_('n2', 'four', 0.18), W_('n2', 'may', 0.38), ya); bt('ESZTER', 'THE LAST VOTE OF 2033' if not V else 'THE LAST VOTE', W_('n2', 'Three', 0.48), S('n3') - 0.05, ya)
    if sid == 'pill': bt('ONE PILL', 'ON THE TABLE', T_PILL + 0.4, S('hu1') - 0.3, ya)
    if sid == 'article': paper(fr, t, 'ARTICLE 40', 'CONSTITUTION OF THE FEDERATION · 2033 · SIMULATED', ['1. One more vote.', '2. Two years of waiting.', '3. The country is out.'], [W_('n4', 'more', 0.50), W_('n4', 'years', 0.62), W_('n4', 'out', 0.75)], _win(t, W_('n4', 'Article', 0.28), S('ch2') - 0.05), 'NEVER USED', S('n5') + 0.8)
    if sid == 'waus': split(fr, t, _win(t, W_('n6', 'Two', 0.72), S('n7') - 0.05), 'LEAVE AUSTRALIA?', 'REAL · 8 APRIL 1933', 'YES', 50 + 16.23 * ease((t - W_('n6', 'Two', 0.72)) / 1.2), LEAV, 'NO', (150, 160, 178)); bt('1933', 'WESTERN AUSTRALIA', S('n6') + 1.2, W_('n6', 'Two', 0.72) - 0.1)
    if sid == 'voyage': bt('A LETTER', 'TO THE KING', W_('n7', 'king', 0.5), S('n8') - 0.05, None if V else 640); bt('WE COULD', 'BUT WE WILL NOT', T_LET, S('n9') - 0.05, None if V else 640); bt('WINNING', 'IS THE EASY PART', W_('n9', 'Winning', 0.55), S('ch3') - 0.05, None if V else 640)
    if sid == 'base': bt('4 BOMBS', '1 HOUR FROM BUDAPEST', W_('n10', 'Four', 0.42), S('n11') - 0.05, 640 if not V else None); bt('WHOSE', 'ARE THEY?', S('n11') + 0.4, S('n12') - 0.05, 640 if not V else None)
    if sid == 'ukr94': bt('~1,900', 'NUCLEAR WARHEADS', W_('n12', 'nineteen', 0.50), S('n13') - 0.05); bt('5 DEC 1994', 'UKRAINE GIVES THEM UP', W_('n13', 'gave', 0.18), W_('n13', 'last', 0.68) - 0.1); bt('JUNE 1996', 'THE LAST TRAIN', W_('n13', 'last', 0.68), S('n14') - 0.05)
    if sid == 'bud94': paper(fr, t, 'BUDAPEST MEMORANDUM', 'REAL · 5 DECEMBER 1994 · SUMMARY', ['Ukraine gives up its warheads.', 'America, Britain and Russia respect its borders.'], [S('n14'), S('n14') + 0.7], _win(t, S('n14') + 0.2, S('n15') - 0.05), 'BROKEN 2014', W_('n14', 'happened', 0.35)); bt('HE HAS', 'COUNTED THEM', W_('n15', 'counted', 0.9) - 0.3, S('ch4') - 0.05)
    if sid == 'night': bt('A NEW CUSTOMER', 'NO FACE' if V else 'NO NAME, NO FACE', W_('n16', 'customer', 0.4), S('n17') - 0.05, ya); bt('40 ENVELOPES', 'EVERY EVENING', W_('n17', 'forty', 0.18), W_('n17', 'Concert', 0.6), ya); bt('"CONCERT', 'TICKETS"', W_('n17', 'Concert', 0.6) + 0.1, S('n18') - 0.05, ya)
    if sid == 'doors': bt('"WHICH', 'BAND?"', W_('n18', 'Which', 0.88), S('n19') - 0.05, 980 if V else 640)
    if sid == 'kitchen': bt('87', 'NOT FOR SALE', W_('n19', 'sale', 0.38), W_('n19', 'seven,', 0.58), 490 if V else ya); bt('1956', 'SOVIET TANKS', W_('n19', '1956', 0.82) - 0.5, S('gm1') - 0.3, 490 if V else ya); bt('LEAVE', 'AND STAY', S('n20') + 0.6, S('ch5') - 0.05, 490 if V else ya)
    if sid == 'moldova': bt('HOW DO YOU', 'BUY A VOTE?', S('n21') + 0.2, W_('n21', 'October', 0.45)); bt('$39 MILLION', '138,000 PEOPLE', W_('n22', 'thirty-nine', 0.22), S('n23') - 0.05); (not V) and ns(NOTE_MD, S('n23') - 0.2)
    if sid == 'mbox': bt('WHERE DO I GET', 'MY MONEY?', W_('n23', 'asking', 0.70), S('n24') - 0.05, ya)
    if sid == 'mcount': split(fr, t, _win(t, S('n24') + 0.2, S('n25') - 0.05), 'MOLDOVA · 20 OCTOBER 2024', 'REAL · COUNT SCHEMATIC', 'YES', _md(t), STAY, 'NO', LEAV, '~11,000 VOTES' if t > W_('n24', 'eleven', 0.88) else None); bt('ALMOST €2,000', 'FOR ONE VOTE', W_('n25', 'fine', 0.62), S('n26') - 0.05); (not V) and ns(NOTE_FN, S('n26') - 0.2)
    if sid == 'next': bt('THE SAME NIGHT', 'THE OTHER WAY', W_('n26', 'goes', 0.80), S('ch6') - 0.05)
    if sid == 'convoy':
        bt('12 TRUCKS', '01:40', W_('n27', 'twelve', 0.60), S('n28') - 0.05, None if not V else 500); bt('DO NOT', 'STOP', W_('n28', 'Do', 0.75), S('n29') - 0.05, None if not V else 500); ns(NOTE_CV2, S('n30') - 0.2) if not V else (t > T_MSG and notif_stack(fr, t, [(i[0],) + i[1:] for i in NOTE_CV], S('n30') - 0.2))
    if sid == 'bridge':
        bt('9,000 PEOPLE', 'IN PYJAMAS', W_('n30', 'nine', 0.35), S('n31') - 0.05, ya); bt('SHE WANTS', 'THE BOMBS TO GO', W_('n31', 'wants', 0.45), S('es1') - 0.3, ya); bt('40 MINUTES', 'NOBODY MOVES', W_('n32', 'Forty', 0.25), S('n33') - 0.1, ya); bt('SHE OPENS', 'THE TRUCK', T_OPENT - 0.5, S('le1') - 0.3, ya); bt('THEY LIED', '+4 POINTS FOR LEAVE' if not V else '+4 FOR LEAVE', W_('n34', 'lied', 0.45), S('ch7') - 0.05, ya)
    if sid == 'quebec':
        a = _win(t, S('n36') + 0.1, S('n37') - 0.05); split(fr, t, a, 'LEAVE CANADA?', 'REAL · COUNT SCHEMATIC', 'YES', _qc(t), LEAV, 'NO', EUC, '54,288 VOTES' if t > W_('n36', 'fifty-four', 0.68) else None); bt('30 OCT 1995', '93.5% COME TO VOTE', W_('n35', 'ninety-three', 0.68) - 0.2, S('n36') - 0.05); numbox(fr, t, _win(t, W_('n37', 'eighty-six', 0.06), S('n38') - 0.05), 'REJECTED BALLOTS', 'REAL', '86,501', '54,288 WAS THE DIFFERENCE', AMBER)
    if sid == 'clear': bt('A CLEAR QUESTION', 'A CLEAR MAJORITY', W_('n38', 'clear', 0.45), W_('n38', 'How', 0.70) - 0.05); bt('HOW MUCH', 'IS CLEAR?', W_('n38', 'How', 0.70), S('n39') - 0.05)
    if sid == 'alberta': split(fr, t, _win(t, W_('n39', 'Start', 0.38), S('ch8') - 0.05), 'STAY IN CANADA?', 'REAL · 19 OCTOBER 2026', 'STAY', 50 + 25 * ease((t - W_('n39', 'Seventy-five', 0.65) + 0.2) / 1.0), EUC, 'START TO LEAVE', LEAV, dec=0)
    if sid == 'day': bt('15 JUNE 2036', '34 DEGREES', W_('n40', 'June', 0.35), S('n41') - 0.05, ya if V else None); bt('ONE LEAVES', 'ONE STAYS', W_('n41', 'One', 0.38) + 0.2, S('n42') - 0.05, ya if V else 640)
    if sid == 'count' and not wall:
        v = leave_pct(t); split(fr, t, _win(t, S('n42') + 0.2, S('tv1a') - 0.4), 'SHOULD HUNGARY LEAVE?', 'SIMULATED', 'LEAVE', v, LEAV, 'STAY', STAY, 'DIFFERENCE: 3,412 VOTES' if t > W_('n43', 'Three', 0.62) else None, 500 if V else 660)
    if sid == 'river' and not wall: cn('THEY DANCE', 'IN PEST', S('n44') + 0.2, W_('n44', 'other', 0.45) - 0.05); cn('THEY SIT DOWN', 'IN BUDA', W_('n44', 'other', 0.45), S('ch9') - 0.05)
    if sid == 'stairs':
        bt('23:58', 'THE LAST ENVELOPE', S('n45') + 0.4, W_('n45', 'first', 0.75), ya if V else None); money(fr, t, _win(t, S('n46') + 0.3, S('n47') - 0.05), (t - W_('n46', 'one', 0.25)) / 1.3 if t < T_CARD else 1.6 + (t - T_CARD), 700 if V else None)
        n = int(2800 * ease((t - W_('n47', 'Forty', 0.12)) / max(1.5, W_('n47', 'hundred', 0.62) - W_('n47', 'Forty', 0.12)))); numbox(fr, t, _win(t, W_('n47', 'Forty', 0.12), S('n48') - 0.05), 'ENVELOPES · ESZTER', '40 × 70 NIGHTS', fmt(n), 'THE DIFFERENCE WAS 3,412', LEAV, 500 if V else 330); bt('IF SHE TALKS', 'LEAVE HAS LOST', S('n48') + 0.3, W_('n48', 'silent', 0.45) - 0.2, ya if V else None); bt('IF SHE IS SILENT', 'A STOLEN VOTE', W_('n48', 'silent', 0.45) - 0.1, S('n49') - 0.05, ya if V else None)
    if sid == 'photos': bt('00:00', 'EVERY NEWSPAPER', T_MID + 0.2, W_('n49', 'Thousands', 0.75), 700 if V else 400); bt('HE WANTED', 'TO BE FOUND', W_('n50', 'found', 0.25) - 0.4, W_('n50', 'did', 0.55), 700 if V else 400); bt('NOT THE RESULT', 'THE DOUBT', W_('n50', 'doubt', 0.75) - 0.2, S('ru1') - 0.3, 700 if V else 400)
    if sid == 'boat': bt('STOP', 'SAYS THE COURT', W_('n51', 'stops', 0.38), T_BOAT - 0.6, ya if V else None); bt('WE VOTED', 'WE ARE OUT', W_('n51', 'voted', 0.86) - 0.2, S('n52') - 0.05, 700 if V else None)
    if sid == 'river2': cn('200,000', 'ON EACH SIDE', W_('n52', 'hundred', 0.80), S('n53') - 0.05); cn('A THIEF', 'OR A WITNESS', W_('n53', 'thief', 0.35), T_GM - 0.1)
    if sid == 'swans': bt('MOSCOW', 'IS SILENT', W_('n54', 'stops', 0.2), T_BALLET - 0.5, 980 if V else 800); bt('EVERY CHANNEL', 'WHITE SWANS', W_('n54', 'White', 0.92), S('n55') - 0.05, 980 if V else 800); (not V) and ns(NOTE_SW, S('n56') - 0.3); bt('EACH TIME', 'HE WAS DEAD', W_('n55', 'Each', 0.78), S('n56') - 0.05, 980 if V else 800)
    if sid == 'poll':
        act = max([i for i, w in enumerate(['One:', 'Two:', 'Three:']) if t >= W_('n56', w, 0.42 + 0.2 * i)], default=-1); board(fr, t, 'IS HUNGARY OUT?', POLL, S('n56') + 0.4, S('end') + (1.4 if PART else 0.1), act=act, accent=AMBER)
    if in_line(t, 'open'): RADIO_TAG = 'ON AIR'; lower_third(fr, t, 'open', 'BUDAPEST MA', 'HU')
    for lid in ('hu1', 'gm1', 'es1', 'le1', 'ru1', 'gm2'): statement(fr, t, lid)
    if not wall: legend(fr, t, sid)
    tv_wall(fr, t)
    draw_hud(fr, t)
    if t >= S('end') + 0.3 and not PART: end_card(fr, t)
    draw_subs(fr, t)
    part_overlay(fr, t)


def legend(fr, t, sid):
    items = []
    if sid in ART: items = [('DRAWN SCENE · SIMULATION' if sid != 'mbox' else 'DRAWN SCENE · REAL EVENTS', AMBER)]
    if sid == 'seven': items = [('SAID NO (INVENTED)', LEAV), ('SAID YES', BLUE)]
    if sid == 'voyage': items = [('ROUTE SCHEMATIC', GOLD)]
    if sid == 'ukr94': items = [('WARHEADS · PLACES SCHEMATIC', GOLD)]
    if sid == 'moldova': items = [('MONEY (SCHEMATIC)', GOLD)]
    if sid == 'convoy': items = [('THE CONVOY', GOLD), ('PHONES', (255, 236, 190))]
    if sid == 'count': items = [('LEAVE', LEAV), ('STAY', STAY)]
    if sid == 'poll': items = [('FEDERATION', BLUE), ('HUNGARY: IN OR OUT?', LEAV)]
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
    blit(fr, text_spr('NEXT · EPISODE 15', 'mono', 30, (240, 170, 70), 500), W // 2, y, a, 'ct')
    blit(fr, text_spr('THE KREMLIN CLOCK', 'osw', 108 if V else 140, (235, 64, 52), 700), W // 2, y + 40, a, 'ct')
    blit(fr, text_spr('WHO HAS THE CODES NOW?', 'osw', 54 if V else 50, (255, 255, 255), 600), W // 2, y + (250 if V else 220), a, 'ct')
    blit(fr, text_spr("SUBSCRIBE SO YOU DON'T MISS IT", 'mono', 30, (240, 170, 70), 500), W // 2, y + (350 if V else 310), a, 'ct')
