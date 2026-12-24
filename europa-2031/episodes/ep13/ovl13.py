# ------------------------------------------------------------------ overlays of episode 13
def gasdays(fr, t, a, n, y=None):
    """eleven boxes: the days of gas that are left"""
    if a <= 0: return
    w, h = (1000, 250) if V else (820, 236); x, y = panel(fr, w, h, a, TWC if n > 5 else AMBER if n > 1 else RED_, 'DAYS OF GAS LEFT', '11 = REAL FIGURE', y); st = (w - 48) / 11
    for i in range(11): on = i < n; rect(fr, x + 24 + i * st, y + 88, x + 24 + (i + 1) * st - 10, y + h - 84, (TWC if n > 5 else AMBER) if on else (44, 50, 64), a)
    blit(fr, text_spr(str(n), 'osw', 64, (255, 255, 255), 700), x + 24, y + h - 82, a); blit(fr, text_spr('OF 11', 'mono', 24, (170, 178, 192), 500), x + 34 + text_spr(str(n), 'osw', 64, (255, 255, 255), 700).shape[1], y + h - 44, a)


TESTS = [('us', 'UNITED STATES', 1030, 'One'), ('ru', 'SOVIET UNION', 715, 'Soviet'), ('fr', 'FRANCE', 210, 'China,'), ('cn', 'CHINA', 45, 'China,'), ('gb', 'UNITED KINGDOM', 45, 'China,'), (None, 'INDIA + PAKISTAN', 5, 'China,'), (None, 'NORTH KOREA · SINCE 2006', 6, 'North')]


def tally(fr, t, a):
    if a <= 0: return
    rh = 76 if V else 72; w, h = (1000, 96 + rh * 7 + 34) if V else (940, 96 + rh * 7 + 34); x, y = panel(fr, w, h, a, GOLD, 'NUCLEAR TESTS SINCE 1945', '2,056 IN TOTAL · REAL')
    T = [W_('n22', 'America', 0.45), W_('n22', 'Soviet', 0.62)] + [W_('n22', 'China', 0.86) + 0.15 * i for i in range(4)] + [W_('n23', 'North', 0.85)]
    for i, (fl, nm, v, _) in enumerate(TESTS):
        k = fade_in(t, T[i] - 0.2, 0.3) * a; yy = y + 84 + i * rh; col = GOLD if i < 6 else RED_
        if k <= 0: continue
        if fl: blit(fr, flag(fl, 30), x + 20, yy + 6, k)
        blit(fr, text_spr(nm, 'mono', 22, (215, 220, 228), 500), x + 90, yy + 4, k); u = ease((t - T[i]) / 1.2); bw = (w - 250) * v / 1030 * u; rect(fr, x + 90, yy + 38, x + 90 + max(4, bw), yy + 56, col, k); blit(fr, text_spr(fmt(v * u), 'osw', 42, (255, 255, 255), 700), x + w - 24, yy + 6, k, 'rt')
    blit(fr, text_spr('SOURCE: ARMS CONTROL ASSOCIATION', 'mono', 16, (150, 158, 172), 500), x + 24, y + h - 30, a)


def chip(fr, t, a, u):
    """a wafer of 100 chips: 90 are made in Taiwan"""
    if a <= 0: return
    w, h = (690, 730) if V else (720, 760); x, y = panel(fr, w, h, a, TWC, "WORLD'S MOST ADVANCED CHIPS", None); s = (w - 60) / 10; n = 90 * u
    for i in range(100):
        r, q = divmod(i, 10); X, Y = x + 30 + q * s, y + 84 + r * s * 0.86; on = i < n; col = (60, 190, 140) if on else (52, 58, 74); rect(fr, X, Y, X + s - 8, Y + s * 0.86 - 8, col, a * (0.9 if on else 0.8)); on and rect(fr, X + s * .28, Y + s * .22, X + s * .60, Y + s * .52, (190, 250, 225), a * (0.5 + 0.4 * math.sin(t * 3 + i)))
    blit(fr, text_spr(f'~{int(n)}%', 'osw', 72, (255, 255, 255), 700), x + 30, y + h - 104, a, 'lt'); blit(fr, text_spr('MADE IN TAIWAN · REAL', 'mono', 24, (190, 240, 215), 500), x + 230, y + h - 62, a)


def seismo(fr, t, a, T0, title, note, amp=1.0, y=None):
    if a <= 0: return
    w, h = (1000, 270) if V else (760, 250); x, y = panel(fr, w, h, a, RED_, title, note, y); mid = y + h // 2 + 26; n = 220; pts = []
    for i in range(n): tt = t - (n - i) * 0.022; q = tt - T0; e = 0.03 if q < 0 else (0.2 + 0.8 * math.exp(-q * 0.9)) * min(1, q / 0.08); pts.append((x + 20 + i * (w - 40) / n, mid + 78 * amp * e * math.sin(tt * 61) * math.sin(tt * 23 + 1)))
    ov = fr.copy(); cv2.polylines(ov, [np.array(pts, np.int32)], False, (255, 120, 90), 3, cv2.LINE_AA); cv2.addWeighted(ov, a, fr, 1 - a, 0, fr)


def waterfall(fr, t, a, n):
    """sonar picture: every bright line is an engine"""
    if a <= 0: return
    w, h = (1000, 420) if V else (640, 470); x, y = panel(fr, w, h, a, (90, 210, 230), 'SONAR · CALYPSO', 'SIMULATED'); gh, gw = (h - 100) // 4, (w - 40) // 4; r = np.random.default_rng(int(t * 12)); base = art('wf%d' % gw, lambda: np.random.default_rng(1).random((400, gw)).astype(np.float32)); o = int(t * 14) % 300; im = np.roll(base, o, 0)[:gh] * 0.34; xs = np.arange(gw)
    for i in range(min(11, int(math.ceil(n)))): k = min(1, n - i); c0 = gw * ((0.10 + 0.083 * i * 1.0) % 1.0); yy = np.arange(gh); cen = c0 + 5 * np.sin((yy + t * 14) * 0.03 + i); im += k * 0.9 * np.exp(-((xs[None] - cen[:, None]) / 1.3) ** 2)
    im = im.clip(0, 1)[..., None] * np.array([90, 235, 190], np.float32); im = cv2.resize(im.astype(np.uint8), (w - 40, h - 100), interpolation=cv2.INTER_LINEAR); blit(fr, np.dstack([im, np.full(im.shape[:2], 255, np.uint8)]), x + 20, y + 70, a); blit(fr, text_spr(f'ENGINES: {min(11, int(math.ceil(n)))}', 'mono', 24, (255, 255, 255), 500), x + 24, y + h - 66 + 34 - 6, a)


def letter(fr, t, a, words, T0, dt, n_=60, y=None, foot='CANNOT BE ANSWERED'):
    if a <= 0: return
    w, h = (900, 320) if V else (440, 440); x, y = (W - w) // 2 if V else W - w - 26, y or (492 if V else 215); fz = 46 if V else 36; rect(fr, x + 12, y + 12, x + w + 12, y + h + 12, (0, 0, 0), 0.5 * a); rect(fr, x, y, x + w, y + h, (240, 236, 226), a); k = int(np.clip((t - T0) / dt, 0, 1) * len(words.split()) + 0.001); s = ' '.join(words.split()[:k])
    blit(fr, text_spr('FAMILY MESSAGE · MAX 60 WORDS', 'mono', 22 if V else 19, (110, 110, 116), 500), x + 34, y + 24, a)
    for i, l_ in enumerate(wrap(s, 'mont', fz, w - 80)[:5]): blit(fr, text_spr(l_, 'mont', fz, (30, 32, 44), 700), x + 34, y + 76 + i * int(fz * 1.3), a)
    blit(fr, text_spr(f'{k} / {n_}', 'osw', 40, (200, 40, 36), 700), x + w - 34, y + h - 66, a, 'rt'); blit(fr, text_spr(foot, 'mono', 20, (110, 110, 116), 500), x + 34, y + h - 48, a)


def vote2(fr, t, a, yes, no, ty):
    if a <= 0: return
    w, h = (1000, 330) if V else (760, 300); x, y = panel(fr, w, h, a, VBLUE, 'ONE BOMB FOR ONE SUBMARINE?', '21 VOTES'); y_, n_ = (int(sum(t >= ty + d + 0.07 * i for i in range(m))) for d, m in ((0, yes), (0.5, no)))
    for j, (v, l_, c_) in enumerate(((y_, 'YES', (110, 225, 145)), (n_, 'NO', (255, 96, 76)))): X = x + w * (0.27 + 0.46 * j); blit(fr, text_spr(str(v), 'osw', 150, c_, 700), X, y + 62, a, 'ct'); blit(fr, text_spr(l_, 'osw', 38, (255, 255, 255), 600), X, y + h - 62, a, 'ct')


CREW = 'MATTEO 41,JULIE 33,PIOTR 29,ANNA 36,LUKAS 27,SOFIA 31,ANDREI 38,HANNA 26,TOMAS 45,ELENA 30,MIKKO 28,CLARA 34,DAVID 25,IRINA 39,JONAS 32,MARTA 28,PAUL 47,LAURA 29,NIKOS 35,EMMA 27'.split(',')


def names(fr, t, a, T0):
    if a <= 0: return
    w, h = (1000, 420) if V else (560, 470); x, y = panel(fr, w, h, a, (150, 158, 172), 'SUBMARINE CALYPSO · 61', 'FICTIONAL'); k = (t - T0) * 5.2
    for i in range(int(max(0, k - 8)), int(k) + 1):
        yy = y + 76 + (i - (k - (6 if not V else 5))) * 54; nm = CREW[i % 20]
        if y + 66 < yy < y + h - 56: blit(fr, text_spr(nm, 'osw', 38, (225, 230, 238), 600), x + 34, yy, a * min(1, (yy - y - 60) / 40))


POLL = [('1', 'YES, THE SAME BOMB', 'Fear is the only language left', RED_), ('2', 'YES, BUT WITHOUT IT', 'Answer, and stop at seven', EUC), ('3', 'NO', 'Somebody has to be the last one', (110, 220, 140))]
NOTE_58 = [(W_('n9', 'secret', 0.45) + 0.3, 'HISTORY · REAL', 'MAY 2021', 'National Security Archive', 'The 1966 study: the US came "fairly close" to using tactical nuclear weapons.', AMBER)]
NOTE_MT = [(S('n12') + 0.4, 'REAL', 'FEB – MAR 2023', 'Matsu: the backup is slow', 'People stand outside the phone company at night to catch the signal.', TWC)]
NOTE_SI = [(W_('n13', 'Routine', 0.93), 'REAL', '29 OCT 2026', 'Defence ministry, Beijing', '"An annual routine", not aimed at any country.', RED_), (S('n14') + 0.6, 'REAL', '10 NOV 2026', 'Defence minister, Taipei', 'China did practise "area denial" in the western Pacific.', TWC)]
NOTE_LN = [(W_('n21', 'last', 0.45), 'REAL', 'FEB 2026', 'Washington accuses', 'The US says China did a tiny secret test in 2020. China denies it.', AMBER)]
NOTE_62 = [(W_('n40', 'His', 0.35) + 0.6, 'HISTORY · REAL', '27 OCT 1962', 'Submarine B-59', 'Witnesses do not agree on every detail. The nuclear torpedo was real.', GREEN)]


def overlays(fr, t, sid, c):
    global RADIO_TAG
    wall = any(S(ids[0]) - 0.35 <= t <= E(ids[-1]) + 0.35 for ids in GRIDS.values()); yb = 540 if V else 330; ya = 560 if V else 190; NEVER, DONE = 1e9, -1e9
    bt = lambda l1, l2, t0, t1, y=None: big_title(fr, l1, l2, _win(t, t0, t1), y or yb)
    ns = lambda items, t1: notif_stack(fr, t, items if not PART else [(max(i[0], PARTS[PART][0] + 2.4),) + i[1:] for i in items], t1)
    if sid == 'open': bt('200 METRES DOWN', 'BARENTS SEA', S('c0a') + 1.2, W_('c0a', 'Ilinca', 0.4), ya); bt('RUSSIAN', 'TORPEDO', W_('c0b', 'torpedo', 0.25), W_('c0b', 'American', 0.45), ya); bt('THE AMERICANS', 'ARE GONE', W_('c0b', 'American', 0.45) + 0.1, S('c0d'), ya)
    if sid == 'strait': bt('ALL THE SHIPS', 'STOP', W_('n1', 'today,', 0.85), S('n2') + 0.8); bt('NOBODY FIRES', 'A SHOT', W_('n2', 'Nobody', 0.85), S('cn1') - 0.3); bt('ONE CHECK', 'THREE WEEKS', W_('n3', 'three', 0.85), S('n4') - 0.05)
    if sid == 'tanks': bt('ALMOST HALF', 'OF THE POWER IS GAS', W_('n4', 'half', 0.3), W_('n4', 'tanks', 0.65), 560 if V else 150); gasdays(fr, t, _win(t, W_('n4', 'tanks', 0.65), S('ch2') - 0.05), int(11 * ease((t - W_('n4', 'tanks', 0.65)) / 1.6)), 560 if V else None)
    if sid == 'kinmen': bt('KINMEN', 'IN FRONT OF CHINA', W_('n6', 'Kinmen', 0.3), S('n7') - 0.05, None if not V else 520); bt('44 DAYS', '~500,000 SHELLS', W_('n7', 'forty-four', 0.45), S('n8') - 0.05, None if not V else 520)
    if sid == 'plan58':
        bt('THE PLAN', 'NUCLEAR WEAPONS' if V else 'NUCLEAR WEAPONS FIRST', W_('n8', 'nuclear', 0.3), S('n9') - 0.05, None if not V else 520); bt('AMERICA CAME', '"FAIRLY CLOSE"', W_('n9', 'fairly', 0.75) - 0.4, S('n10') - 0.05, None if not V else 520); (not V) and ns(NOTE_58, S('n10') - 0.2)
    if sid == 'knives': bt('400,000', 'KITCHEN KNIVES', W_('n10', 'four', 0.6), S('ch3') - 0.05, ya)
    if sid == 'matsu': bt('FEBRUARY 2023', 'TWO CABLES ARE CUT', W_('n11', 'cables', 0.25), W_('n11', 'Taiwan', 0.65)); bt('50 DAYS', '20 MINUTES PER TEXT', S('n12') + 0.2, S('n13') - 0.05); (not V) and ns(NOTE_MT, S('n13') - 0.2)
    if sid == 'silent':
        bt('100+ SHIPS', 'NO NAME', W_('n13', 'hundred', 0.35), S('n14') - 0.05, None if V else 640); bt('A REHEARSAL?', 'CLOSE THE ISLAND', W_('n14', 'rehearsal', 0.35), S('n15') - 0.05, None if V else 640); (not V) and ns(NOTE_SI, S('n15') - 0.2)
    if sid == 'chips': chip(fr, t, _win(t, W_('n15', 'Because', 0.15), S('ch4') - 0.05), ease((t - W_('n15', 'ninety', 0.3) + 0.3) / 1.8)); (not V) and bt('YOUR PHONE', 'AND THIS VOICE', W_('n15', 'phone', 0.75), S('ch4') - 0.05)
    if sid == 'night7': gasdays(fr, t, _win(t, W_('n16', 'number', 0.55), S('n17') - 0.05), 11 - int(7 * ease((t - W_('n16', 'number', 0.55)) / 1.6)), None if V else 150); bt('2 HOURS OF POWER', 'A DAY', W_('n17', 'two', 0.5), W_('n17', 'Germany', 0.75) - 0.1, ya); bt('GERMANY', '3 CAR FACTORIES STOP' if not V else 'FACTORIES STOP', W_('n17', 'Germany', 0.75), S('tv1a') - 0.4, ya)
    if sid == 'fleetin' and not wall: bt('THE FLEET', 'IS COMING', S('n18') + 0.2, W_('n18', 'gas', 0.72) - 0.1, None if V else 640); bt('ONE GAS SHIP', 'TWO WARSHIPS', W_('n18', 'gas', 0.72), S('n19') - 0.05, None if V else 640)
    if sid == 'nineteen': bt('ONE CARD', 'NOT PLAYED SINCE 1996', W_('n19', 'card', 0.5), S('ch5') - 0.05)
    if sid == 'lopnur':
        seismo(fr, t, _win(t, S('n20') + 0.2, S('n21') - 0.05), T_TEST, 'SEISMIC STATION', 'SIMULATED'); bt('NUCLEAR TEST', 'CHINA', W_('n21', 'nuclear', 0.25), W_('n21', 'last', 0.45) + 0.2); bt('THE LAST ONE', '29 JULY 1996', W_('n21', 'last', 0.45) + 0.3, S('n22') - 0.05); (not V) and ns(NOTE_LN, S('n22') - 0.2)
    if sid == 'tally': tally(fr, t, _win(t, S('n22') + 0.3, S('n24') - 0.05)); (not V) and bt('2,000+ BOMBS', 'TESTED', W_('n22', 'two', 0.25), S('n23') - 0.1); (not V) and bt('THIS CENTURY', 'ONLY ONE COUNTRY', W_('n23', 'century', 0.4), S('n24') - 0.05)
    if sid == 'sentence': bt('NOT A WEAPON', 'A SENTENCE', W_('n24', 'sentence', 0.6), S('cn2') - 0.3); bt('THE FLEET', 'STOPS', T_HALT - 0.3, S('ch6') - 0.05)
    if sid == 'dark': bt('DAY 11', '0 DAYS LEFT', S('n26') + 0.3, T_DARK - 0.1); bt('23 MILLION', 'IN THE DARK', W_('n26', 'million', 0.65), S('n27') - 0.05)
    if sid == 'boats': bt('40 BOATS', 'NO LIGHTS', W_('n27', 'Forty', 0.4), S('n28') - 0.05, ya); bt('GRANDMOTHERS', 'AND SOUP', W_('n28', 'grandmothers', 0.2), W_('n28', 'other', 0.4), ya); bt('6 MINUTES', 'NO ANSWER FROM BEIJING' if not V else 'NO ANSWER', W_('n29', 'six', 0.6), W_('n29', 'aside', 0.95) - 0.3, ya); bt('HE MOVES', 'ASIDE', W_('n29', 'aside', 0.95) - 0.2, S('n30') - 0.02, ya)
    if sid == 'deal': bt('ONE SHIP', 'A DAY', W_('n30', 'one', 0.3), W_('n30', 'American', 0.62) - 0.1); bt('THE FLEET', 'HAS TO STAY', W_('n30', 'American', 0.62), S('n31') - 0.05)
    if sid == 'valve': bt('04:00', 'STREET AFTER STREET', T_VALVE, W_('n31', 'other', 0.6), ya); bt('AN OCEAN', 'IS EMPTY', W_('n31', 'ocean', 0.82), S('ch7') - 0.05, ya)
    if sid == 'pier':
        bt('MIHAI', 'CONSTANȚA', W_('n32', 'Mihai', 0.22), W_('n32', 'daughter', 0.65), 520 if V else 760); letter(fr, t, _win(t, S('n33') + 1.0, S('n35') - 0.05), 'The crane is fixed. The cat is fat. Come home.', W_('n33', 'sixty', 0.45), max(3.0, S('ro1') - W_('n33', 'sixty', 0.45)), y=None)
    if sid == 'barents': bt('61 PEOPLE', 'ALONE', S('n35') + 0.5, W_('n35', 'Americans', 0.7)); (not V) and waterfall(fr, t, _win(t, S('n36') + 0.4, S('n37') - 0.05), 0.02 + min(1, max(0, t - W_('n36', 'engines', 0.2)) * 2) + 10 * ease((t - W_('n36', 'Eleven', 0.45)) / 1.6)); bt('11 SUBMARINES', 'ONE NIGHT', W_('n36', 'Eleven', 0.45) + 0.2, S('n37') - 0.05)
    if sid == 'antenna': bt('TO SEND', 'IS TO BE HEARD', W_('n37', 'anybody', 0.62), W_('n37', 'captain', 0.85) - 0.1, 1230 - 250 if V else 780); bt('THEY GO UP', '03:58', W_('n37', 'They', 0.93), S('ch8') - 0.05, 980 if V else 780)
    if sid == 'cuba62': bt('27 OCTOBER 1962', 'CUBAN MISSILE CRISIS' if not V else 'CUBA', S('n38') + 0.8, W_('n38', 'Inside', 0.8)); bt('SO HOT', 'THAT MEN FAINT', W_('n38', 'Inside', 0.8) + 0.1, S('n39') - 0.05)
    if sid == 'b59':
        bt('ON BOARD', '1 NUCLEAR TORPEDO', W_('n39', 'nuclear', 0.3), S('n40') - 0.05, ya); bt('VASILI ARKHIPOV', 'SAID NO', W_('n40', 'name', 0.38), W_('n40', 'world', 0.7), ya); (not V) and ns(NOTE_62, S('n41') - 0.2)
    if sid == 'coral57': bt('NEVER USED', 'IN A WAR', S('n41') + 0.4, W_('n41', '1957', 0.35)); bt('1957', 'BUT THEY WORK', W_('n41', '1957', 0.35) + 0.1, S('n42') - 0.05)
    if sid == 'nobody': bt('HE SAYS NO', 'NOBODY LISTENS', W_('n42', 'He', 0.6), S('ch9') - 0.05, ya)
    if sid == 'hunt':
        bt('11 POSITIONS', 'SENT', W_('n43', 'Eleven', 0.3), W_('n43', 'going', 0.6), ya); bt('ONE TORPEDO', 'NOT TWO', S('n44') + 0.3, W_('n44', 'You', 0.6), ya); bt('ONE', 'IS ENOUGH', W_('n44', 'enough', 0.93) - 0.5, S('n45') + 0.6, ya)
        letter(fr, t, _win(t, W_('n45', 'paper', 0.62), T_FLASH + 0.1), 'The crane is fixed. The cat is fat. Come home.', -5, 1, y=540 if V else 600)
    if sid == 'surface': bt('61 PEOPLE', '04:19', W_('n46', 'Sixty-one', 0.88), S('ru1') - 0.3, ya)
    if sid == 'trace': bt('WATER HAS', 'A MEMORY', S('n47') + 0.2, W_('n47', 'Swedish', 0.3)); bt('NOT AN ACCIDENT', 'A NUCLEAR BOMB', W_('n47', 'small', 0.7), S('ch10') - 0.05)
    if sid == 'room':
        vote2(fr, t, _win(t, W_('n49', 'Twenty-one', 0.75) - 0.2, S('n50') - 0.05), 14, 7, W_('n49', 'Fourteen', 0.88)); (not V) and bt('NO COUNTDOWN', 'A WHOLE DAY', S('n48') + 0.4, S('n49') - 0.05); bt('THE SAME SEA', 'THE SAME SIZE', W_('n49', 'same', 0.25), W_('n49', 'Twenty-one', 0.75) - 0.25)
        if t > S('n50') - 0.1:
            nm = _win(t, W_('n50', 'reads', 0.18), T_KEY2 - 0.2); keyroom(fr, t, _win(t, S('n50') - 0.05, S('n52') - 0.05) * (1 - (nm if V else 0)), (T_KEY1, T_KEY2, T_KEY3), (DONE,) * 3, None, locks=True, focus=True); names(fr, t, nm, W_('n50', 'reads', 0.18)) if V else names13(fr, t, nm, W_('n50', 'reads', 0.18))
    if sid == 'answer': bt('25 JANUARY', '14:00', S('n52') + 0.3, T_ANSW + 0.2, ya); bt('73 PEOPLE', 'ONE HOUR FROM HOME', W_('n52', 'seventy-three', 0.6), W_('n52', 'Somebody', 0.75), ya); bt('SOMEBODY WROTE', 'TO THEM, TOO', W_('n52', 'Somebody', 0.75) + 0.1, S('n53') - 0.05, ya)
    if sid == 'novaya': seismo(fr, t, _win(t, S('n53') + 0.1, W_('n53', '1990', 0.55)), T_NZ, 'SEISMIC STATION', 'SIMULATED', 1.25); bt('100 TIMES', 'BIGGER', W_('n53', 'hundred', 0.6), W_('n53', 'America', 0.85) - 0.1); bt('AMERICA', 'WILL TEST AGAIN', W_('n53', 'America', 0.85), S('n54') - 0.05)
    if sid == 'seven': bt('3', 'THREE WEEKS AGO', S('n54') + 0.3, W_('n54', 'Now,', 0.45) - 0.05, None if not V else 860); bt('7', 'NOW', W_('n54', 'seven', 0.55), S('n55') - 0.05, None if not V else 860)
    if sid == 'pier2': letter(fr, t, _win(t, W_('n55', 'writes', 0.88), S('n56') - 0.02), 'Ilinca, it is Dad. Can anybody hear me?', S('ro2'), max(1.5, LN['ro2']['dur']), foot='NOT DELIVERED')
    if sid == 'poll':
        act = max([i for i, w in enumerate(['One:', 'Two:', 'Three:']) if t >= W_('n56', w, 0.50 + 0.15 * i)], default=-1)
        board(fr, t, 'SHOULD EUROPE HAVE ANSWERED?', POLL, S('n56') + 0.5, S('end') + (1.4 if PART else 0.1), act=act, accent=AMBER)
    for lid in ('open', 'il2', 'cp1', 'il3', 'ro2'):
        if in_line(t, lid): RADIO_TAG = 'PORT RADIO' if lid == 'ro2' else 'ON BOARD THE CALYPSO'; lower_third(fr, t, lid, {'cp1': 'THE CAPTAIN', 'ro2': 'MIHAI · CONSTANȚA'}.get(lid, 'ILINCA · SONAR'), 'RO' if lid == 'ro2' else 'EN'); break
    for lid in ('cn1', 'cn2', 'ro1', 'ru1', 'lt1', 'le1'): statement(fr, t, lid)
    if not wall: legend(fr, t, sid)
    tv_wall(fr, t)
    draw_hud(fr, t)
    if t >= S('end') + 0.3 and not PART: end_card(fr, t)
    draw_subs(fr, t)
    part_overlay(fr, t)


def names13(fr, t, a, T0):
    """16:9: the list of names on the left, the keys stay on the right"""
    if a <= 0: return
    x, y, w, h = 80, 300, 520, 430; rect(fr, x, y, x + w, y + h, (6, 9, 15), 0.88 * a); rect(fr, x, y, x + w, y + 5, (150, 158, 172), a); blit(fr, text_spr('SUBMARINE CALYPSO · 61', 'osw', 34, (255, 255, 255), 600, track=1), x + 24, y + 16, a); k = (t - T0) * 5.2
    for i in range(int(max(0, k - 8)), int(k) + 1):
        yy = y + 80 + (i - (k - 5)) * 54
        if y + 68 < yy < y + h - 56: blit(fr, text_spr(CREW[i % 20], 'osw', 38, (225, 230, 238), 600), x + 34, yy, a * min(1, (yy - y - 60) / 40))


def legend(fr, t, sid):
    items = []
    if sid in ART: items = [('DRAWN SCENE · SIMULATION' if sid not in ('knives', 'b59') else 'DRAWN SCENE · REAL HISTORY', AMBER)]
    if sid == 'strait': items = [('CHINESE COAST GUARD', WHT), ('NAVY', (126, 136, 152)), ('CARGO SHIPS', GOLD)] if V else [('CHINESE COAST GUARD', WHT), ('CHINESE NAVY', (126, 136, 152)), ('SHIPS THAT HAVE TO WAIT', GOLD)]
    if sid == 'plan58': items = [('AIR BASES (SCHEMATIC)', RED_)]
    if sid == 'matsu': items = [('INTERNET CABLES (SCHEMATIC)', (110, 220, 255))]
    if sid == 'silent': items = [('NAVY', (255, 130, 110)), ('COAST GUARD (POSITIONS SCHEMATIC)', WHT)] if not V else [('SHIPS · POSITIONS SCHEMATIC', (255, 130, 110))]
    if sid in ('fleetin', 'sentence', 'deal'): items = [('AMERICAN SHIPS', USC)]
    if sid == 'barents': items = [('RUSSIAN SUBMARINES', RED_), ('CALYPSO', EUC)]
    if sid == 'trace': items = [('RADIOACTIVE TRACES', (210, 240, 120))]
    if sid == 'seven': items = [('BEFORE', GOLD), ('SINCE 11 JANUARY', (255, 110, 80))]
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
    blit(fr, text_spr('NEXT · EPISODE 14', 'mono', 30, (240, 170, 70), 500), W // 2, y, a, 'ct')
    blit(fr, text_spr('THE FIRST EXIT', 'osw', 108 if V else 140, (235, 64, 52), 700), W // 2, y + 40, a, 'ct')
    blit(fr, text_spr('ONE COUNTRY HAS SEEN ENOUGH', 'osw', 54 if V else 50, (255, 255, 255), 600), W // 2, y + (250 if V else 220), a, 'ct')
    blit(fr, text_spr("SUBSCRIBE SO YOU DON'T MISS IT", 'mono', 30, (240, 170, 70), 500), W // 2, y + (350 if V else 310), a, 'ct')
