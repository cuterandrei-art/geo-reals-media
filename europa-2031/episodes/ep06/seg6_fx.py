

# ------------------------------------------------------------------ frame
def vote_fill(t, sid):
    """country -> (colour, alpha) for the vote map scenes"""
    out = {}
    grey = (110, 118, 132)
    if sid in ('vote', 'frugals', 'paris', 'withoutfr'):
        for iso in EU27: out[iso] = (grey, 0.22)
        if t >= T_EAST or sid != 'vote':
            for iso in YES_E: out[iso] = ((110, 220, 140), 0.32)
        if t >= T_SOUTH or sid != 'vote':
            for iso in YES_S: out[iso] = ((110, 220, 140), 0.30)
        if t >= T_DE or sid != 'vote':
            for iso in YES_O + ['DEU']: out[iso] = ((110, 220, 140), 0.28)
    if sid == 'frugals':
        k = fade_in(t, T_FRUG, 0.6)
        for iso in FRUG: out[iso] = (ORANGE, 0.36 * k + 0.1)
        if t >= T_HUSK:
            for iso in HUSK: out[iso] = (REDC, 0.34)
    if sid in ('paris',):
        for iso in FRUG: out[iso] = (ORANGE, 0.3)
        for iso in HUSK: out[iso] = (REDC, 0.3)
        out['FRA'] = (BLUE, 0.35) if t < T_VETO else (REDC, 0.45)
    if sid == 'withoutfr':
        for iso in EU27: out[iso] = (grey, 0.18)
        for i, iso in enumerate(FED):
            tk = T_POLAND + (0 if iso == 'POL' else 1.2 + 0.35 * i) if iso != 'DEU' else S('n43') + 0.5
            if t >= tk: out[iso] = (BLUE, 0.40)
        out['FRA'] = ((90, 96, 108), 0.45)
    return out


def render(t):
    sc = next((s for s in SCENES if s['t0'] <= t < s['t1']), SCENES[-1])
    if sc.get('card'):
        return render_card(t, sc)
    sid = sc['id']
    c = shot_cam(sc, t)
    base, lights = scene_map(sc).render(c)
    fr = base.copy()
    draw_rivers(fr, c)
    fills = []
    for iso, (col, a) in vote_fill(t, sid).items():
        fills.append(({iso}, col, a))
    if sid == 'bill':
        fills += [(RED, REDC, 0.18)]
    if sid == 'history':
        fills += [({'USA'}, BLUE, 0.12)]
    if sid == 'steps':
        fills += [({'DEU'}, (240, 170, 70), 0.30 * fade_in(t, T_DEBTBRAKE, 0.6) * (1 - fade_in(t, S('n14'), 0.6))),
                  (set(EU27), BLUE, 0.22 * fade_in(t, T_SAFE, 0.6) * (1 - fade_in(t, S('n15'), 0.6))),
                  (NATO, (80, 220, 230), 0.20 * fade_in(t, T_HAGUE, 0.6) * (1 - fade_in(t, S('n16'), 0.6)))]
    if sid == 'proposal':
        fills += [(set(EU27), BLUE, 0.20 * fade_in(t, T_BOND, 0.8))]
    if sid == 'markets':
        fills += [({'ITA'}, REDC, 0.28 * fade_in(t, T_SELL, 0.6)), ({'ROU', 'LTU'}, ORANGE, 0.24 * fade_in(t, S('n37'), 0.6))]
    for isos, col, a in fills:
        if a <= 0: continue
        ps = scr_polys(isos, c)
        if not ps: continue
        ov = fr.copy(); cv2.fillPoly(ov, ps, col, cv2.LINE_AA)
        cv2.addWeighted(ov, a, fr, 1 - a, 0, fr)
    L = lights.astype(np.float32) * (1 / 120.0)
    if sid in ('open', 'night'):
        L *= 0.28
    f = fr.astype(np.float32) / 255 + L
    fr = (np.clip(f, 0, 1) * 255).astype(np.uint8)
    cv2.polylines(fr, scr_polys(ALL, c), True, BORDER, 1, cv2.LINE_AA)
    glow = np.zeros_like(fr)
    scene_fx(fr, glow, sid, t, c)
    fr = cv2.add(fr, cv2.GaussianBlur(glow, (0, 0), 9 if V else 8))
    fr = rotate(fr, scene_angle(sc, t))
    dim = 0.0
    if sid == 'proposal': dim = 0.45 * fade_in(t, S('n18'), 0.6) * (1 - fade_in(t, S('pl1') - 0.3, 0.6))
    if sid == 'history': dim = 0.4 * fade_in(t, T_NGEU - 0.4, 0.6)
    if dim > 0: fr = (fr.astype(np.float32) * (1 - dim)).astype(np.uint8)
    fr = (fr.astype(np.float32) * VIG).astype(np.uint8)
    overlays(fr, t, sid, c)
    return fr


DAMAGE = [((28.65, 44.17), 'CONSTANȚA PORT'), ((25.28, 54.69), 'LITHUANIAN GRID'), ((21.55, 51.95), 'POLISH RAILWAYS'),
          ((19.33, 51.27), 'POWER STATIONS'), ((30.73, 46.48), 'ODESA')]


def scene_fx(fr, glow, sid, t, c):
    if sid == 'open':
        x, y = scr(*BXL, c); pin(fr, x, y, 'EUROPEAN COUNCIL · BRUSSELS', P, 'r', color=(60, 130, 245))
        if t >= T_FED:
            pill(fr, 'FEDERATION', W // 2, int(H * (0.62 if V else 0.72)), P + 6, (255, 255, 255), (30, 70, 170), fade_in(t, T_FED, 0.3), 'cm')
    if sid == 'bill':
        for k, (p, nm) in enumerate(DAMAGE):
            tk = S('n2') + 0.6 + 0.5 * k
            if t < tk: continue
            x, y = scr(*p, c)
            if on_screen(x, y):
                cv2.circle(fr, (int(x), int(y)), 9, (240, 170, 70), -1, cv2.LINE_AA)
                cv2.circle(glow, (int(x), int(y)), 14, (240, 150, 50), -1, cv2.LINE_AA)
                pin(fr, x, y, nm, P - 6, 'r', color=(240, 170, 70), alpha=fade_in(t, tk, 0.3))
    if sid == 'history':
        for nm, p, side in (('NEW YORK · CAPITAL 1790', NY, 'r'), ('MASSACHUSETTS', BOSTON, 'r'), ('VIRGINIA', RICHMOND, 'l')):
            x, y = scr(*p, c)
            if on_screen(x, y): pin(fr, x, y, nm, P - 2, side, color=(240, 170, 70))
        if t >= T_POTOMAC:
            x, y = scr(*POTOMAC, c)
            pin(fr, x, y, 'NEW CAPITAL · THE POTOMAC', P - 2, 'l', color=(110, 220, 140), alpha=fade_in(t, T_POTOMAC, 0.3))
        if S('n8') <= t < S('n9'):
            k = ease((t - T_HAMILTON) / 1.6)
            x0, y0 = scr(*NY, c)
            for p in (BOSTON, RICHMOND, (-75.16, 39.95), (-76.6, 39.3), (-79.0, 35.8), (-81.1, 32.1)):
                x, y = scr(*p, c)
                cv2.line(fr, (int(x), int(y)), (int(x + (x0 - x) * k), int(y + (y0 - y) * k)), (240, 170, 70), 2, cv2.LINE_AA)
    if sid == 'steps':
        x, y = scr(*BERLIN, c)
        if on_screen(x, y) and S('n13') <= t < S('n14'): pin(fr, x, y, 'BERLIN · DEBT BRAKE REFORM', P - 4, 'r', color=(240, 170, 70))
        if S('n15') <= t < S('n16'):
            x, y = scr(*HAGUE, c)
            if on_screen(x, y): pin(fr, x, y, 'THE HAGUE · NATO SUMMIT', P - 4, 'l', color=(80, 220, 230))
    if sid == 'proposal':
        x, y = scr(*BXL, c)
        if on_screen(x, y): pin(fr, x, y, 'EUROPEAN COMMISSION', P - 2, 'r', color=(60, 130, 245))
    if sid == 'vote':
        x, y = (W // 2, 1180) if V else (W - 300, 880)
        n = yes_count(t)
        rect(fr, x - 220, y - 20, x + 220, y + 130, (6, 9, 15), 0.85)
        blit(fr, text_spr(f'{n} / 27', 'osw', 96, (110, 220, 140) if n else (200, 205, 214), 700), x, y, 1, 'ct')
    if sid == 'frugals':
        for nm, p in (('THE HAGUE', HAGUE), ('VIENNA', VIENNA)):
            x, y = scr(*p, c)
            if on_screen(x, y): pin(fr, x, y, nm, P - 2, 'r', color=(240, 150, 60))
        if t >= T_HUSK:
            for nm, p in (('BUDAPEST', (19.04, 47.50)), ('BRATISLAVA', (17.11, 48.15))):
                x, y = scr(*p, c)
                if on_screen(x, y): pin(fr, x, y, nm, P - 4, 'r', color=(235, 64, 52))
    if sid == 'paris':
        x, y = scr(*PARIS, c); pin(fr, x, y, 'PARIS · ÉLYSÉE', P, 'r', color=(60, 130, 245) if t < T_VETO else (235, 64, 52))
        if S('n31') <= t < S('n32'):
            pill(fr, 'ONLY NUCLEAR POWER IN THE EU · UN SECURITY COUNCIL', x, y + P * 2.2, P - 6, (255, 255, 255), (30, 70, 170), fade_in(t, S('n31') + 0.3, 0.3), 'cm')
        if t >= T_VETO:
            k = fade_in(t, T_VETO, 0.25)
            sx, sy = (W // 2, int(H * 0.40))
            cv2.rectangle(fr, (int(sx - 170), int(sy - 50)), (int(sx + 170), int(sy + 50)), (215, 38, 32), 8, cv2.LINE_AA)
            blit(fr, text_spr('VETO', 'osw', 84, (215, 38, 32), 700), sx, sy, k, 'cm')
    if sid == 'markets':
        for nm, p in (('FRANKFURT · ECB', FRANKFURT), ('ROME', ROME), ('CONSTANȚA · MIHAI', CONST), ('VILNIUS · RŪTA', VILNIUS)):
            x, y = scr(*p, c)
            if on_screen(x, y): pin(fr, x, y, nm, P - 4, 'r', color=(60, 130, 245) if nm.startswith('FRANK') else (240, 170, 70))
    if sid == 'night':
        x, y = scr(*BXL, c); pin(fr, x, y, 'EUROPEAN COUNCIL', P, 'r', color=(60, 130, 245))
        if t >= S('n40b'):
            for k in range(8):
                lo, la = BXL[0] - 0.08 + 0.02 * k, BXL[1] - 0.05 + 0.012 * (k % 3)
                x, y = scr(lo, la, c)
                cv2.rectangle(fr, (int(x - 7), int(y - 5)), (int(x + 7), int(y + 5)), (110, 220, 140), -1)
            x, y = scr(BXL[0] - 0.02, BXL[1] - 0.09, c)
            if on_screen(x, y): pill(fr, 'TRACTOR PROTEST', x, y, P - 6, (10, 20, 10), (110, 220, 140), fade_in(t, S('n40b'), 0.3), 'cm')
    if sid == 'withoutfr':
        x, y = scr(*PARIS, c)
        if on_screen(x, y) and t >= S('n45'): pin(fr, x, y, 'PARIS · LEAVES THE ROOM', P - 4, 'r', color=(150, 158, 172), alpha=fade_in(t, S('n45'), 0.3))
        x, y = scr(*WARSAW, c)
        if on_screen(x, y) and t >= T_POLAND: pin(fr, x, y, 'WARSAW · YES', P - 4, 'r', color=(110, 220, 140), alpha=fade_in(t, T_POLAND, 0.3))


NOTE_NGEU = [(T_NGEU, 'HISTORY · REAL', 'JUL 2020', 'NextGenerationEU: €750 billion',
              'The EU borrows together on the markets at this scale for the first time.', (110, 220, 140))]
NOTE_2011 = [(T_2011, 'HISTORY · REAL', 'DEC 2011 → 2012', 'UK blocks a treaty; the others sign it anyway',
              'The Fiscal Compact is signed outside EU law by 25 member states.', (110, 220, 140))]
TICK6 = ['EUR/USD −4.0%', 'ITALY 10Y +1.4 PTS', 'EU DEFENCE STOCKS −12%', 'GOLD +6.1%', 'ROMANIA 10Y +2.2 PTS', 'GERMANY 10Y −0.2 PTS']
POLL = [('1', 'YES', 'Federate now, without France', (90, 160, 255)),
        ('2', 'NO', 'Wait for Paris', (150, 158, 172)),
        ('3', 'NEVER', 'No federation at all', (235, 64, 52))]
BOND = ['PERMANENT · BORROW TOGETHER EVERY YEAR', 'OWN TAXES · CARBON AT THE BORDER · BIG TECH · FINANCE',
        'ONE BUDGET · ONE COMMAND · EUROPEAN WEAPONS', 'YEAR ONE · €100 BILLION']


def bond_doc(fr, t):
    t0 = S('n18') - 0.2
    if t < t0 or t > S('pl1') + 0.2: return
    a = fade_in(t, t0, 0.5) * (1 - fade_in(t, S('pl1') - 0.2, 0.4))
    w, h = (960, 760) if V else (1060, 560)
    x, y = (W - w) // 2, (540 if V else 200)
    rect(fr, x + 14, y + 14, x + w + 14, y + h + 14, (0, 0, 0), 0.5 * a)
    rect(fr, x, y, x + w, y + h, (236, 232, 222), a)
    ink, grey = (30, 30, 34), (90, 90, 96)
    blit(fr, text_spr('EUROPEAN DEFENCE BOND · PROPOSAL', 'osw', 46, ink, 700), x + 50, y + 36, a)
    blit(fr, text_spr('EUROPEAN COMMISSION · SEPTEMBER 2031 · SIMULATION', 'mono', 20, grey, 500), x + 52, y + 100, a)
    marks = [S('n18') + 0.6, S('n19') + 0.3, S('n20') + 0.3, S('n20b') + 0.2]
    for i, it in enumerate(BOND):
        k = fade_in(t, marks[i], 0.3)
        for j, ln in enumerate(wrap(it, 'mont', 30, w - 110)[:2]):
            blit(fr, text_spr(ln, 'mont', 30, ink, 800), x + 56, y + 160 + i * (140 if V else 95) + j * 38, a * k)


def overlays(fr, t, sid, c):
    wall = any(S(ids[0]) - 0.35 <= t <= E(ids[-1]) + 0.35 for ids in GRIDS.values())
    if sid == 'open':
        big_title(fr, 'WHO PAYS?', "EUROPE'S HAMILTON MOMENT", fade_in(t, S('c0d') - 0.6, 0.5) * (1 - fade_in(t, S('title') - 0.3, 0.3)))
    if sid == 'bill':
        army_panel(fr, t, 'THE BILL', [('eu', 'THE WAR', 0, 400, S('n2') + 0.2, S('n2') + 1.8, (235, 64, 52), ' BN €'),
                                       ('eu', 'REBUILDING', 0, 180, S('n2') + 2.0, S('n2') + 3.4, (240, 170, 70), ' BN €'),
                                       ('eu', 'DEFENCE · 10 YEARS', 0, 1200, T_TRILLION, T_TRILLION + 1.6, (90, 160, 255), ' BN €')],
                   S('n2'), S('ch2') - 0.3, note='SIMULATED')
    if sid == 'history':
        notif_stack(fr, t, NOTE_NGEU, S('ch3') - 0.3)
        if S('n9') <= t < S('n10'):
            big_title(fr, 'ONE DEBT', 'ONE COUNTRY', fade_in(t, S('n9'), 0.4) * (1 - fade_in(t, S('n10') - 0.3, 0.3)), 1100 if V else 640)
    if sid == 'steps':
        army_panel(fr, t, 'WHAT EUROPE ALREADY DID · REAL', [('de', 'GERMANY · DEFENCE ABOVE', 0, 1, T_DEBTBRAKE, T_DEBTBRAKE + 0.6, (240, 170, 70), '% GDP OFF THE DEBT LIMIT'),
                                                             ('eu', 'SAFE · DEFENCE LOANS', 0, 150, T_SAFE, T_SAFE + 1.2, (90, 160, 255), ' BN €'),
                                                             ('nato', 'NATO TARGET BY 2035', 0, 5, T_HAGUE, T_HAGUE + 1.0, (80, 220, 230), '% GDP'),
                                                             ('eu', 'EU BUDGET · SHARE OF GNI', 0, 1, S('n16') + 1.5, S('n16') + 2.5, (150, 158, 172), '%')],
                   T_DEBTBRAKE - 0.3, S('ch4') - 0.3, note='MARCH–JUNE 2025 · REAL', side='l')
    if sid == 'proposal':
        bond_doc(fr, t)
    if sid == 'paris' and t >= S('fr1') - 0.3 and t < S('n34'):
        pass
    if sid == 'markets':
        ticker(fr, t, S('n36') - 0.3, S('ch9') - 0.2, TICK6)
    if sid == 'night':
        notif_stack(fr, t, NOTE_2011, S('de1') - 0.2)
        if S('n40') <= t < S('n41'):
            pill(fr, 'SUMMIT · HOUR 20', W // 2, int(H * (0.62 if V else 0.70)), P + 2, (20, 10, 0), (240, 170, 70), fade_in(t, S('n40') + 0.3, 0.3), 'cm')
    if sid == 'withoutfr':
        if S('n43') <= t < S('n44'):
            big_title(fr, 'FEDERATION', 'FOR THOSE WHO WANT IT', fade_in(t, S('n43') + 0.3, 0.4) * (1 - fade_in(t, S('n44') - 0.3, 0.3)), 1100 if V else 640)
        board(fr, t, 'FEDERATION WITHOUT FRANCE? 1, 2 OR 3', POLL, S('n46') + 0.2, S('end') + 1.4,
              act=max([i for i, (w, nth) in enumerate([('One', 1), ('Two', 1), ('Three', 1)]) if t >= W_('n46', w, 0.1, nth)], default=-1),
              accent=(240, 170, 70))
    lower_third(fr, t, 'open', 'EUROPEAN COUNCIL · BRUSSELS', 'EN')
    for lid in ('pl1', 'ro1', 'nl1', 'fr1', 'de1'):
        statement(fr, t, lid)
    if not wall:
        legend(fr, t, sid)
    tv_wall(fr, t)
    draw_hud(fr, t)
    if t >= S('end') + 0.3 and not PART:
        end_card(fr, t)
    draw_subs(fr, t)
    part_overlay(fr, t)


def legend(fr, t, sid):
    items = []
    if sid in ('vote', 'frugals', 'paris'):
        items += [('YES', (110, 220, 140)), ('UNDECIDED', (110, 118, 132))]
        if sid != 'vote': items += [('FRUGAL · NO', ORANGE), ('NO', REDC)]
    if sid == 'withoutfr':
        items += [('FEDERATION · FIRST YES', BLUE), ('FRANCE · OUT', (90, 96, 108))]
    if sid == 'bill':
        items += [('WAR DAMAGE', (240, 170, 70))]
    if not items: return
    x, y = (44, 1470) if V else (30, 200)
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
    blit(fr, text_spr('NEXT · EPISODE 7', 'mono', 30, (240, 170, 70), 500), W // 2, y, a, 'ct')
    blit(fr, text_spr('THE BUTTON', 'osw', 140 if V else 130, (235, 64, 52), 700), W // 2, y + 50, a, 'ct')
    blit(fr, text_spr("WHO HOLDS EUROPE'S BOMB?", 'osw', 54 if V else 50, (255, 255, 255), 600), W // 2, y + (250 if V else 220), a, 'ct')
    blit(fr, text_spr("SUBSCRIBE SO YOU DON'T MISS IT", 'mono', 30, (240, 170, 70), 500), W // 2, y + (350 if V else 310), a, 'ct')
