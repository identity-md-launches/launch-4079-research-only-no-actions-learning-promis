"""Adversarial review: merges the stats baseline (report.json at repo root) with the
re-observed price snapshot (model/inputs/review_snapshot.json) and writes
artifacts/report.json. Research only; no wagering action."""
import json, math, os, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
base = {e['n']: e for e in json.load(open(os.path.join(ROOT, 'report.json')))['events']}
snap = json.load(open(os.path.join(ROOT, 'model/inputs/review_snapshot.json')))
NOW = os.environ.get('REVIEW_NOW') or datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
FROZEN = '2027-01-01T03:51:05Z'; STATS_CUT = '2027-01-01T03:41:00Z'
SPORT = {1: 'UFC', 7: 'EFL Championship', 14: 'Premier League'}
for n in range(2, 7): SPORT[n] = 'NHL'
for n in range(8, 14): SPORT[n] = 'NBA'
NAME = {1: 'Magomed Zaynukov vs Piero Guaylupo', 2: 'Florida Panthers at Nashville Predators', 3: 'Boston Bruins at Chicago Blackhawks', 4: 'New Jersey Devils at Anaheim Ducks', 5: 'Philadelphia Flyers at San Jose Sharks', 6: 'Minnesota Wild at Pittsburgh Penguins', 7: 'West Ham United at Bristol City', 8: 'San Antonio Spurs at Washington Wizards', 9: 'Orlando Magic at Detroit Pistons', 10: 'LA Clippers at Toronto Raptors', 11: 'Philadelphia 76ers at Milwaukee Bucks', 12: 'Dallas Mavericks at Houston Rockets', 13: 'Boston Celtics at Utah Jazz', 14: 'Everton at Leeds United'}
START = {1: '2027-01-17T01:00:00.000Z', 2: '2027-01-01T19:00:00.000Z', 3: '2027-01-01T20:00:00.000Z', 4: '2027-01-01T21:00:00.000Z', 5: '2027-01-01T21:00:00.000Z', 6: '2027-01-01T23:00:00.000Z', 7: '2027-01-01T15:00:00.000Z', 8: '2027-01-01T22:00:00.000Z', 9: '2027-01-02T00:30:00.000Z', 10: '2027-01-02T00:30:00.000Z', 11: '2027-01-02T01:00:00.000Z', 12: '2027-01-02T01:30:00.000Z', 13: '2027-01-02T02:30:00.000Z', 14: '2027-01-01T20:00:00.000Z'}
# evidence grade, risk, recheck note, failure mode. Grades are the reviewer's judgement (inference).
EVD = {
 1: ('weak', 'high', 'MMA model is unvalidated; Zaynukov returns from injury; bout is 16 days out and not yet listed in the Bovada UFC feed.', 'Fails if Zaynukov is compromised after the layoff or the bout is changed or cancelled.'),
 2: ('moderate', 'medium', 'Daily Faceoff at 03:49Z lists Markstrom and Saros, both unconfirmed.', 'Fails if Saros does not start or Florida scores an empty-net goal the Poisson model does not represent.'),
 3: ('moderate', 'medium', 'Daily Faceoff at 03:49Z lists DiPietro and Knight, both unconfirmed; the stats model had Chicago at Commesso/Knight 50/50. Bedard and Byram out per the stats report.', 'Fails if Chicago keeps it a one-goal game behind Knight, or Kane returns.'),
 4: ('moderate', 'medium', 'Brossoit confirmed for Anaheim (Daily Faceoff, 2026-12-31T19:55Z); New Jersey starter unconfirmed.', 'Fails if the New Jersey starter differs from the 85% assumption.'),
 5: ('moderate', 'medium', 'Daily Faceoff lists Woll and Nedeljkovic, both unconfirmed. Market prices this game as a coin flip; model leans Philadelphia.', 'Fails if Vladar starts for Philadelphia or the model lean over a pick-em market is noise.'),
 6: ('moderate', 'medium', 'Wallstedt confirmed for Minnesota. Daily Faceoff at 03:49Z lists Silovs (unconfirmed) for Pittsburgh, whereas the stats model assumed Murashov at 85%: an unresolved contradiction.', 'Fails if Pittsburgh goaltending is better than assumed or the back-to-back penalty is overstated.'),
 7: ('moderate', 'medium', 'No line-ups at the freeze (kick-off 15:00Z). Bowen reported out; Bristol City changed head coach. Shots-on-target proxy, not xG.', 'Fails if West Ham rotates heavily (a predicted-line-up article reports many changes) or a new-coach effect lifts Bristol City.'),
 8: ('weak', 'high', 'Spurs had not filed an injury report at the stats cutoff; Wembanyama carried at 75% to play. No price was listed by Bovada or DraftKings-via-ESPN, which is consistent with unresolved availability.', 'Fails if Wembanyama sits; the model margin then loses several points.'),
 9: ('weak', 'high', 'Orlando had not filed at the stats cutoff. Cunningham out for Detroit. DraftKings via ESPN has Detroit -7.5, above the model margin of +4.9.', 'Fails if Orlando is close to full strength.'),
 10: ('weak', 'high', 'Clippers had not filed at the stats cutoff. Poeltl and Quickley questionable for Toronto.', 'Fails if both Toronto questionables sit while the Clippers are healthy.'),
 11: ('weak', 'high', 'Milwaukee had not filed at the stats cutoff; Edgecombe and Caldwell-Pope questionable. Market (84.7% no-vig) is well above the model (78.9%).', 'Fails if Milwaukee returns rotation players the model set to out.'),
 12: ('moderate', 'medium', 'Flagg, Gafford and Martin doubtful; 8.3 points of the modelled margin is availability. Bovada moved Dallas from 6.75 to 7.00 and Houston from 1.111 to 1.105 between 03:45:56Z and 03:49:25Z, toward Houston and against the model lean.', 'Fails if a doubtful Dallas starter plays.'),
 13: ('moderate', 'medium', 'Tatum and Robinson questionable (rest). Bovada and DraftKings both hold Boston -7.5 against a model margin of 11.8, a 4.3-point gap that most plausibly reflects the rest risk.', 'Fails if Tatum rests: the margin moves toward the market line.'),
 14: ('moderate', 'medium', 'No line-ups at the freeze. Grealish available, Norgaard expected out. Market has Leeds at 52.2% no-vig against the model at 44.7%, a 7.5-point gap.', 'Fails if the market is right about Leeds and the match opens up.'),
}
NEWS = {1: ['https://www.ufc.com/athlete/magomed-zaynukov', 'https://sports.yahoo.com/articles/john-pork-magomed-zaynukov-returns-130000511.html'],
 7: ['https://dave.sport/news/west-ham-injury-update-bowen/', 'https://www.bcfc.co.uk/city-men-news/ramsey-appointed-head-coach/', 'https://www.thewesthamway.com/2026/12/31/lots-of-changes-predicted-west-ham-lineup-vs-bristol-city/'],
 8: ['https://sports.yahoo.com/nba/articles/spurs-announce-victor-wembanyama-injury-033721486.html'],
 14: ['https://www.premierleague.com/en/news/4814880/everton-team-news-for-2027-opener-at-leeds']}
NHLPRE = {2: 'florida-panthers-nashville-predators', 3: 'boston-bruins-chicago-blackhawks', 4: 'new-jersey-devils-anaheim-ducks', 5: 'philadelphia-flyers-san-jose-sharks', 6: 'minnesota-wild-pittsburgh-penguins'}
RULES = {'NBA': 'https://www.bovada.lv/help/common-faq/basketball-betting-rules', 'NHL': 'https://www.bovada.lv/help/common-faq/hockey-betting-rules', 'EFL Championship': 'https://www.bovada.lv/help/common-faq/soccer-betting-rules', 'Premier League': 'https://www.bovada.lv/help/common-faq/soccer-betting-rules', 'UFC': 'https://www.bovada.lv/help/common-faq/boxing-mma-betting-rules'}
FEED = {'bov_basketball_nba.json': 'https://www.bovada.lv/services/sports/event/v2/events/A/description/basketball/nba', 'bov_hockey_nhl.json': 'https://www.bovada.lv/services/sports/event/v2/events/A/description/hockey/nhl', 'bov_soc.json': 'https://www.bovada.lv/services/sports/event/v2/events/A/description/soccer?marketFilterId=def&preMatchOnly=true&lang=en'}
DISC = 'Research only. Probabilities are estimates with stated uncertainty, not advice, instructions or a promise of any result. No wager was placed or recommended to be placed. Prices are public displays at the stated time and may have changed or be unavailable.'
DKBOOK = 'DraftKings (relayed by ESPN pickcenter, not observed at the book)'
r4 = lambda x: round(x + 0.0, 4)
clip = lambda x: max(0.001, min(0.999, x))
def am2dec(a):
    a = float(a); return 1 + a / 100 if a > 0 else 1 + 100 / -a
def Phi(z): return 0.5 * (1 + math.erf(z / math.sqrt(2)))
def pois(l, k): return math.exp(-l) * l ** k / math.factorial(k)
def fixsum(ps, target=1.0):
    ps = [r4(p) for p in ps]; i = max(range(len(ps)), key=lambda j: ps[j]); ps[i] = r4(ps[i] + target - sum(ps)); return ps

def outcome(mid, key, label, p, lo, hi, why, push=0.0, price=None, nv=None):
    p = r4(p); lo = r4(min(lo, p)); hi = r4(max(hi, p))
    o = {'id': f'{mid}:{key}', 'label': label, 'p': p, 'interval': [lo, hi], 'why': why}
    if key != 'push':
        o['settle'] = {'win': p, 'push': r4(push), 'halfWin': 0.0, 'halfLoss': 0.0, 'loss': r4(1 - p - push)}
    if price:
        d = price['decimal']; o['price'] = price; o['breakEven'] = r4(1 / d)
        o['ev'] = r4(p * (d - 1) - (1 - p - push)); o['minScenarioEv'] = r4(lo * (d - 1) - (1 - lo - push))
        if nv is not None: o['noVig'] = r4(nv)
        if push > 0:
            o['evZeroFullWin'] = r4((1 - push) / d)
            o['why'] += f' Refund term: with push mass fixed at {push:.3f}, EV is zero at full-win p = {(1 - push) / d:.3f} (binary 1/d would be {1 / d:.3f}).'
    return o

def two_way(mid, kind, label, period, unit, settlement, a, b, push, price_a, price_b, line=None, spread_model=0.07, ia=None, driver='side', note=''):
    """a,b = (key,label,model full-win p). Equal-weight blend with proportional no-vig (conditional on action) when priced."""
    pa, pb = a[2], b[2]; ca = pa / (pa + pb)
    nva = nvb = None; priced = bool(price_a and price_b)
    if priced:
        qa, qb = 1 / price_a['decimal'], 1 / price_b['decimal']; nva = qa / (qa + qb); nvb = 1 - nva
        c = 0.5 * ca + 0.5 * nva
    else: c = ca
    fa, fb = c * (1 - push), (1 - c) * (1 - push)
    mlo, mhi = ia if ia else (clip(pa - spread_model), clip(pa + spread_model))
    extra = [nva * (1 - push)] if priced else []
    alo, ahi = min([mlo, fa] + extra), max([mhi, fa] + extra); blo, bhi = clip(1 - push - ahi), clip(1 - push - alo)
    def src(m, nv):
        return f'Model {m:.3f}' + (f', market no-vig {nv * (1 - push):.3f}; the reviewer estimate is their equal-weight mean.' if priced else '; unpriced, so the model value stands.')
    ps = fixsum([fa, fb] + ([push] if push > 0 else []))
    outs = [outcome(mid, a[0], a[1], ps[0], alo, ahi, src(pa, nva), push, price_a, nva),
            outcome(mid, b[0], b[1], ps[1], blo, bhi, src(pb, nvb), push, price_b, nvb)]
    if push > 0: outs.append(outcome(mid, 'push', 'Push (stake refunded)', ps[2], clip(push - 0.02), clip(push + 0.02), 'Model mass on the exact line; refunded under the book rule.'))
    m = {'id': mid, 'kind': kind, 'label': label, 'period': period, 'unit': unit, 'settlement': settlement, 'outcomes': outs, 'driver': driver, 'note': note}
    if line is not None: m['line'] = line
    return m

def finish(m, ev_q, conf):
    real = [o for o in m['outcomes'] if not o['id'].endswith(':push')]
    m['mostLikely'] = max(real, key=lambda o: o['p'])['id']
    pr = [o for o in real if 'ev' in o and o['ev'] > 0]
    m['bestValue'] = max(pr, key=lambda o: o['ev'])['id'] if pr else None
    m['confidence'] = conf; m['evidenceQuality'] = ev_q
    priced = any('price' in o for o in real)
    lean = [o for o in pr if o['p'] >= 0.40 and ev_q != 'weak']  # positive EV at the point estimate is not enough on a long shot or weak evidence
    m['verdict'] = 'probability-only' if not priced else ('lean' if lean else 'no-pick')
    return m

def bprice(bm, desc, obs, url):
    for o in bm['outcomes']:
        if (desc == o['desc'] or desc in o['desc']) and o['status'] == 'O' and bm['status'] == 'O':
            return {'book': 'Bovada', 'decimal': float(o['decimal']), 'observedAt': obs, 'url': url}
    return None
def bmarket(b, name):
    for m in (b or {}).get('markets', []):
        if m['desc'] == name: return m
    return None
def dkprice(a, s):
    return {'book': DKBOOK, 'decimal': r4(am2dec(a)), 'observedAt': snap['espnFetchedAt'], 'url': s['espnUrl']}
def normal_line(t, mu, sd):
    """P(X > t) and push mass for an integer-valued X approximated by a normal."""
    if abs(t - round(t)) < 1e-9:
        return 1 - Phi((t + .5 - mu) / sd), Phi((t + .5 - mu) / sd) - Phi((t - .5 - mu) / sd)
    return 1 - Phi((t - mu) / sd), 0.0

reports = {}
for n in range(1, 15):
    s = snap['events'][str(n)]; e = base[n]; sport = SPORT[n]; prefix = s['path'].split('/')[0]
    eid = f"{prefix}:espn:{s['espnId']}"; evq, risk, recheck, fail = EVD[n]
    conf = 'low' if evq == 'weak' else 'medium'
    b = s.get('bovada'); dk = s.get('dk'); burl = 'https://www.bovada.lv/sports' + b['link'] if b else None; obs = b['observedAt'] if b else None
    markets = []; coverage = []; supp = []; opp = []
    mk = lambda k: f'{eid}:{k}'
    if sport == 'UFC':
        d = e['detail']; lo, hi = e['assumption_range_zaynukov']
        m = two_way(mk('winner'), 'fight-winner', 'Fight winner (two-way)', 'full fight', 'fighter', 'Official result. Under the Bovada MMA rules reviewed by the market specialist a two-way draw is no action and a no contest voids; those masses are not modelled and are treated as zero.', ('zaynukov', 'Magomed Zaynukov', d['p_zaynukov']), ('guaylupo', 'Piero Guaylupo', d['p_guaylupo']), 0, None, None, ia=(lo, hi))
        markets.append(finish(m, evq, conf))
        m = two_way(mk('distance'), 'goes-distance', 'Fight goes the distance', 'full fight (3 rounds scheduled per ESPN)', 'yes/no', 'Yes if the bout reaches the scorecards after the scheduled rounds; the model decision bucket is a proxy and a technical decision can differ.', ('no', 'No (finish inside the distance)', 1 - d['decision']), ('yes', 'Yes (decision)', d['decision']), 0, None, None, spread_model=0.10, driver='duration')
        markets.append(finish(m, evq, 'low'))
        coverage += [{'market': 'Fight winner', 'status': 'analysed', 'reason': 'Model probability only; no price found.', 'url': s['espnUrl']}, {'market': 'Goes the distance', 'status': 'analysed', 'reason': 'Model probability only; no price found.', 'url': s['espnUrl']},
                     {'market': 'Any priced market', 'status': 'unavailable', 'reason': snap['notes']['bovadaUfc'], 'url': 'https://www.bovada.lv/services/sports/event/v2/events/A/description/ufc-mma'},
                     {'market': 'Method and round', 'status': 'excluded', 'reason': 'Finish buckets cannot separate KO, submission or DQ.', 'url': s['espnUrl']}]
        supp = ['Stats model: Zaynukov 53.8%, with more decision paths (32.7%) than Guaylupo (14.0%).']; opp = ['Guaylupo has the higher finish probability (32.2% vs 21.2%).', 'Assumption range for Zaynukov spans 46.7% to 63.3%, crossing 50%.']
    else:
        comp = {c['homeAway']: c for c in s['competitors']}; H, A = comp['home']['name'], comp['away']['name']
        vals = list(e['outcomes'].values())
    if sport in ('NHL', 'NBA'):
        pH, pA = vals[0], vals[1]; ilo, ihi = e['rating_interval80_home']
        ph_d = pa_d = None
        bm = bmarket(b, 'Moneyline')
        if bm: ph_d, pa_d = bprice(bm, H, obs, burl), bprice(bm, A, obs, burl)
        elif dk: ph_d, pa_d = dkprice(dk['mlHome'], s), dkprice(dk['mlAway'], s)
        inc = 'Includes overtime' + (' and shootout (one goal to the shootout winner); official after 55 minutes.' if sport == 'NHL' else '; official after 43 minutes; a postponed regular-season game is no action.') + ' Bovada rule page reviewed.'
        m = two_way(mk('ml'), 'moneyline', 'Moneyline', 'full game incl. OT', 'team', inc, ('home', H, pH), ('away', A, pA), 0, ph_d, pa_d, ia=(ilo, ihi))
        markets.append(finish(m, evq, conf))
        coverage.append({'market': 'Moneyline', 'status': 'analysed', 'reason': 'Priced at Bovada (direct feed).' if bm else ('Price relayed by ESPN from DraftKings only; rules not reviewed, so not a verified price.' if dk else 'No price listed by Bovada or DraftKings-via-ESPN at the freeze; probability only.'), 'url': burl or s['espnUrl']})
        supp_dk = f"DraftKings via ESPN moneyline {H} {dk['mlHome']:+.0f} / {A} {dk['mlAway']:+.0f} (cross-check only)." if (dk and bm) else None
    if sport == 'NHL':
        d = e['detail']; lh, la = d['lam_home'], d['lam_away']; K = range(16)
        M = [[pois(lh, i) * pois(la, j) for j in K] for i in K]
        sh = sum(M[i][j] for i in K for j in K if i > j); st_ = sum(M[i][i] for i in K); sa = sum(M[i][j] for i in K for j in K if i < j)
        for i in K:
            for j in K: M[i][j] *= (d['p_reg_home'] / sh if i > j else d['p_ot'] / st_ if i == j else d['p_reg_away'] / sa)
        tot = sum(sum(r) for r in M); M = [[x / tot for x in r] for r in M]
        h2 = sum(M[i][j] for i in K for j in K if i - j >= 2); a2 = sum(M[i][j] for i in K for j in K if j - i >= 2)
        bm = bmarket(b, 'Puck Line'); fav_home = float([o for o in bm['outcomes'] if H in o['desc']][0]['handicap']) < 0
        hm = h2 if fav_home else 1 - a2
        hl = f"{H} {'-1.5' if fav_home else '+1.5'}"; al = f"{A} {'+1.5' if fav_home else '-1.5'}"
        m = two_way(mk('pl'), 'puck-line', 'Puck line 1.5', 'full game incl. OT', 'goals', 'Handicap applied to the final score including overtime; a shootout adds one goal. No push on a half line. Bovada rule page reviewed.', ('home', hl, hm), ('away', al, 1 - hm), 0, bprice(bm, H, obs, burl), bprice(bm, A, obs, burl), line=1.5, note='The independent-Poisson regulation model has no empty-net term and therefore understates two-goal margins; the +1.5 side is overstated by the model.')
        markets.append(finish(m, evq, 'low'))
        bm = bmarket(b, 'Total'); L = float(bm['outcomes'][0]['handicap']); ov = pu = 0.0
        for i in K:
            for j in K:
                t = i + j + (1 if i == j else 0)
                if t > L: ov += M[i][j]
                elif t == L: pu += M[i][j]
        m = two_way(mk('total'), 'total', f'Total goals {L:g}', 'full game incl. OT', 'goals', 'Final score including overtime; a shootout adds one goal. An exact line refunds the stake (general rules).', ('over', f'Over {L:g}', ov), ('under', f'Under {L:g}', 1 - ov - pu), pu, bprice(bm, 'Over', obs, burl), bprice(bm, 'Under', obs, burl), line=L, driver='scoring')
        markets.append(finish(m, evq, 'low'))
        ps = fixsum([d['p_reg_home'], d['p_ot'], d['p_reg_away']]); mid = mk('reg3')
        m = {'id': mid, 'kind': 'regulation-3way', 'label': '60-minute result (3-way)', 'period': 'regulation', 'unit': 'result', 'settlement': 'Result after 60 minutes; a tie is a distinct winning outcome.', 'driver': 'side', 'note': '',
             'outcomes': [outcome(mid, k, lab, p, clip(p - 0.05), clip(p + 0.05), 'Stats model regulation probability; unpriced.') for k, lab, p in (('home', H, ps[0]), ('tie', 'Tie after 60 minutes', ps[1]), ('away', A, ps[2]))]}
        markets.append(finish(m, evq, conf))
        coverage += [{'market': 'Puck line', 'status': 'analysed', 'reason': 'Priced at Bovada; model weak on two-goal margins.', 'url': burl}, {'market': 'Total', 'status': 'analysed', 'reason': 'Priced at Bovada.', 'url': burl}, {'market': '60-minute 3-way', 'status': 'analysed', 'reason': 'Probability only; no main-line price captured.', 'url': burl},
                     {'market': 'Period lines', 'status': 'excluded', 'reason': 'Listed by Bovada but no period model exists.', 'url': burl}, {'market': 'Player and goalie props', 'status': 'excluded', 'reason': 'Starters unconfirmed; no participation terms verified.', 'url': burl}]
        supp = [f"Stats model: {H} {pH:.1%} / {A} {pA:.1%} including OT.", supp_dk]; opp = [recheck]
    if sport == 'NBA':
        d = e['detail']; mu, sd = d['margin_home'], d['sd_margin']
        bm = bmarket(b, 'Point Spread'); hline = None; ph_s = pa_s = None
        if bm:
            hline = float([o for o in bm['outcomes'] if H in o['desc']][0]['handicap']); ph_s, pa_s = bprice(bm, H, obs, burl), bprice(bm, A, obs, burl)
        elif dk:
            hline = float(dk['spread']); ph_s, pa_s = dkprice(dk['spHome'], s), dkprice(dk['spAway'], s)
        if hline is not None:
            hc, pu = normal_line(-hline, mu, sd)
            m = two_way(mk('spread'), 'spread', f'Point spread {H} {hline:+g}', 'full game incl. OT', 'points', 'Handicap on the final score including overtime; an exact line refunds the stake.', ('home', f'{H} {hline:+g}', hc), ('away', f'{A} {-hline:+g}', 1 - hc - pu), pu, ph_s, pa_s, line=abs(hline), spread_model=0.08)
            markets.append(finish(m, evq, conf)); coverage.append({'market': 'Point spread', 'status': 'analysed', 'reason': 'Priced at Bovada.' if bm else 'DraftKings line relayed by ESPN only; not a verified price.', 'url': burl or s['espnUrl']})
        else: coverage.append({'market': 'Point spread', 'status': 'unavailable', 'reason': 'No line listed by either source at the freeze.', 'url': s['espnUrl']})
        bm = bmarket(b, 'Total'); L = None; po = pu_ = None
        if bm: L = float(bm['outcomes'][0]['handicap']); po, pu_ = bprice(bm, 'Over', obs, burl), bprice(bm, 'Under', obs, burl)
        elif dk: L = float(dk['ou']); po, pu_ = dkprice(dk['over'], s), dkprice(dk['under'], s)
        if L is not None:
            ov, pu = normal_line(L, d['total'], 19.0)
            m = two_way(mk('total'), 'total', f'Total points {L:g}', 'full game incl. OT', 'points', 'Combined final score including overtime; an exact line refunds the stake.', ('over', f'Over {L:g}', ov), ('under', f'Under {L:g}', 1 - ov - pu), pu, po, pu_, line=L, spread_model=0.10, driver='scoring', note='The stats model publishes a total mean only. The reviewer assumed a normal spread with SD 19 points; this is an assumption, not a fitted value.')
            markets.append(finish(m, 'weak', 'low')); coverage.append({'market': 'Total', 'status': 'analysed', 'reason': 'Model mean with reviewer-assumed SD 19; low confidence.', 'url': burl or s['espnUrl']})
        else: coverage.append({'market': 'Total', 'status': 'unavailable', 'reason': 'Gap: no line listed by either source at the freeze and the model has no fitted total distribution, so no reference line is invented and no distinct-driver alternative exists.', 'url': s['espnUrl']})
        coverage.append({'market': 'Player props', 'status': 'excluded', 'reason': 'No matched line with confirmed participation and DNP terms.', 'url': s['espnUrl']})
        supp = [f"Stats model: {H} {pH:.1%} / {A} {pA:.1%}; home margin {mu:+.1f} (base {d['margin_home_base']:+.1f}, availability {d['avail_adj']:+.1f}, rest {d['rest_adj']:+.1f}).", supp_dk]; opp = [recheck]
    if sport in ('EFL Championship', 'Premier League'):
        pm = vals; iv = e['rating_interval80']; d = e['detail']
        bm = bmarket(b, '3-Way Moneyline'); pr = [bprice(bm, H, obs, burl), bprice(bm, 'Draw', obs, burl), bprice(bm, A, obs, burl)]
        q = [1 / p['decimal'] for p in pr]; nv = [x / sum(q) for x in q]; ps = fixsum([0.5 * a + 0.5 * c for a, c in zip(pm, nv)]); mid = mk('1x2')
        ivs = [iv['home'], iv['draw'], iv['away']]
        o3 = [outcome(mid, k, lab, ps[i], min(ivs[i][0], nv[i]), max(ivs[i][1], nv[i]), f'Model {pm[i]:.3f}, market no-vig {nv[i]:.3f}; the reviewer estimate is their equal-weight mean.', 0, pr[i], nv[i]) for i, (k, lab) in enumerate((('home', H), ('draw', 'Draw'), ('away', A)))]
        stl = '90 minutes plus stoppage time; extra time excluded. Abandonment before 90 minutes is generally no action. Bovada rule page reviewed.'
        markets.append(finish({'id': mid, 'kind': '1x2', 'label': 'Match result (3-way)', 'period': '90 minutes + stoppage', 'unit': 'result', 'settlement': stl + ' The draw is a winning outcome.', 'driver': 'side', 'note': '', 'outcomes': o3}, evq, conf))
        mid = mk('dc'); dc = [('1x', f'{H} or draw', 0, 1), ('x2', f'Draw or {A}', 1, 2), ('12', f'{H} or {A}', 0, 2)]; dps = fixsum([ps[i] + ps[j] for _, _, i, j in dc], 2.0)
        od = [outcome(mid, k, lab, dps[x], clip(1 - o3[3 - i - j]['interval'][1]), clip(1 - o3[3 - i - j]['interval'][0]), 'Sum of the two covered 1X2 estimates; unpriced, probability only.') for x, (k, lab, i, j) in enumerate(dc)]
        markets.append(finish({'id': mid, 'kind': 'double-chance', 'label': 'Double chance', 'period': '90 minutes + stoppage', 'unit': 'result', 'settlement': stl + ' Three overlapping outcomes, each covering two results; probabilities sum to 2.', 'driver': 'side', 'note': 'Complete 1X/X2/12 set: probabilities sum to 2 by construction.', 'outcomes': od}, evq, conf))
        bm = bmarket(b, 'Total'); L = float(bm['outcomes'][0]['handicap']); ov = d['over2.5']
        m = two_way(mk('ou25'), 'total', f'Total goals {L:g}', '90 minutes + stoppage', 'goals', stl, ('over', f'Over {L:g}', ov), ('under', f'Under {L:g}', 1 - ov), 0, bprice(bm, 'Over', obs, burl), bprice(bm, 'Under', obs, burl), line=L, spread_model=0.08, driver='scoring')
        markets.append(finish(m, evq, conf))
        m = two_way(mk('btts'), 'both-teams-score', 'Both teams to score', '90 minutes + stoppage', 'yes/no', stl, ('yes', 'Yes', d['btts']), ('no', 'No', 1 - d['btts']), 0, None, None, spread_model=0.08, driver='scoring')
        markets.append(finish(m, evq, 'low'))
        coverage += [{'market': 'Match result 3-way', 'status': 'analysed', 'reason': 'Priced at Bovada (direct feed).', 'url': burl}, {'market': 'Double chance', 'status': 'analysed', 'reason': 'Derived; no price captured.', 'url': burl}, {'market': 'Total 2.5', 'status': 'analysed', 'reason': 'Priced at Bovada.', 'url': burl}, {'market': 'Both teams to score', 'status': 'analysed', 'reason': 'Probability only.', 'url': burl},
                     {'market': 'Goal spread 0.5', 'status': 'excluded', 'reason': 'Duplicates the 3-way result with the draw folded in.', 'url': burl}, {'market': 'Scorers and cards', 'status': 'excluded', 'reason': 'Starting elevens unknown at the freeze.', 'url': burl}]
        supp = [f"Stats model: {H} {pm[0]:.1%} / draw {pm[1]:.1%} / {A} {pm[2]:.1%}; goal rates {d['lam'][0]} and {d['lam'][1]}.", f"DraftKings via ESPN 3-way {H} {dk['mlHome']:+.0f} / draw {dk['mlDraw']:+.0f} / {A} {dk['mlAway']:+.0f} (cross-check only)."]; opp = [recheck]
    supp = [x for x in supp if x]
    for m in markets:
        m['supporting'] = supp; m['opposing'] = opp
        m['risks'] = [fail] + ([m['note']] if m.get('note') else [])

    def gate(m, o):
        pr = o.get('price'); why = []
        if not pr: return 'forecast-only', ['there is no price, so no EV']
        if pr['book'] != 'Bovada': why.append('the price is relayed, not verified at the book, and its rules were not reviewed')
        if m['evidenceQuality'] == 'weak': why.append('evidence is weak')
        if risk == 'high': why.append('risk is high')
        if o['minScenarioEv'] <= 0: why.append(f"minimum-scenario EV is {o['minScenarioEv']:+.3f} at the lower-bound p {o['interval'][0]:.3f}")
        if not why:
            if o['p'] >= .65 and o['ev'] >= .01: return 'high-probability', []
            if o['p'] >= .40 and o['ev'] >= .03: return 'best-value', []
            why.append(f"p {o['p']:.3f} and EV {o['ev']:+.3f} miss both thresholds")
        return 'forecast-only', why
    def whytxt(m, o, tier, gw):
        t = f"{o['label']} in {m['label']}: p {o['p']:.3f}, scenario interval {o['interval'][0]:.3f} to {o['interval'][1]:.3f}. "
        if 'ev' in o: t += f"EV {o['ev']:+.3f} at {o['price']['decimal']:g}; stressed at the lower bound {o['minScenarioEv']:+.3f}. "
        t += f"Tier {tier}" + (f" because {'; '.join(gw)}. " if gw else '. ') + f"Failure: {fail} "
        others = [x for x in m['outcomes'] if x['id'] != o['id'] and not x['id'].endswith(':push')]
        if m['kind'] != 'double-chance':
            rival = max(others, key=lambda x: x['p'])
            t += f"Flip: {rival['label']} becomes the most likely outcome of this market if this p falls by more than {(o['p'] - rival['p']) / 2:.3f}"
        else: t += f"Flip: the uncovered result has p {2 - 1 - o['p'] + 0:.3f}; the pick loses only on that result"
        if 'price' in o: t += f"; positive EV needs p above {o.get('evZeroFullWin', o['breakEven']):.3f}"
        return t + '.'
    cand = [(m, o) for m in markets for o in m['outcomes'] if not o['id'].endswith(':push')]
    pm_, po_ = max(cand, key=lambda t: t[1]['p'])
    tier, gw = gate(pm_, po_)
    primary = {'marketId': pm_['id'], 'outcomeId': po_['id'], 'tier': tier, 'why': whytxt(pm_, po_, tier, gw)}
    alt = [(m, o) for m, o in cand if m['driver'] != pm_['driver']]
    alternatives = []
    if alt:
        am_, ao_ = max(alt, key=lambda t: t[1]['p']); at, ag = gate(am_, ao_)
        alternatives = [{'rank': 1, 'marketId': am_['id'], 'outcomeId': ao_['id'], 'tier': at, 'why': f"Distinct driver ({am_['driver']} rather than {pm_['driver']}). " + whytxt(am_, ao_, at, ag)}]
    for m in markets: m.pop('driver'); m.pop('note')
    src = [{'url': s['espnUrl'], 'fetchedAt': snap['espnFetchedAt'], 'kind': 'schedule'}, {'url': 'specialist-stats.md', 'fetchedAt': STATS_CUT, 'kind': 'model:prior-contributor'}, {'url': 'specialist-markets.md', 'fetchedAt': '2027-01-01T03:47:12Z', 'kind': 'market-notes:prior-contributor'}]
    if b: src += [{'url': FEED[b['feed']], 'fetchedAt': obs, 'kind': 'price'}, {'url': burl, 'fetchedAt': obs, 'kind': 'price-page'}, {'url': RULES[sport], 'fetchedAt': '2027-01-01T03:50:30Z', 'kind': 'rules'}]
    if sport == 'UFC': src += [{'url': 'https://www.bovada.lv/services/sports/event/v2/events/A/description/ufc-mma', 'fetchedAt': snap['espnFetchedAt'], 'kind': 'price:event-absent'}, {'url': RULES[sport], 'fetchedAt': '2027-01-01T03:47:12Z', 'kind': 'rules:prior-not-rechecked'}]
    if sport == 'NHL': src += [{'url': 'https://www.dailyfaceoff.com/starting-goalies/2027-01-01', 'fetchedAt': snap['notes']['dfo']['fetchedAt'], 'kind': 'lineup'}, {'url': f'https://www.nhl.com/news/{NHLPRE[n]}-game-preview-january-1-2027', 'fetchedAt': STATS_CUT, 'kind': 'news:prior-not-rechecked'}]
    if sport == 'NBA': src += [{'url': 'https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-31_10_45PM.pdf', 'fetchedAt': snap['espnFetchedAt'], 'kind': 'injury:reachable-content-not-reparsed'}]
    src += [{'url': u, 'fetchedAt': STATS_CUT, 'kind': 'news:prior-not-rechecked'} for u in NEWS.get(n, [])]
    st = datetime.datetime.strptime(START[n], '%Y-%m-%dT%H:%M:%S.000Z'); fz = datetime.datetime.strptime(FROZEN, '%Y-%m-%dT%H:%M:%SZ')
    verdict = 'forecast-only' if tier == 'forecast-only' else 'bet-eligible:' + tier
    reports[n] = {'schema': 'imd-picks.report/5', 'reportId': f'{eid}:adversarial-review:{NOW}', 'modelVersion': 'adversarial-review/1 over stats-baseline@2027-01-01T03:41Z', 'createdAt': NOW,
        'event': {'id': eid, 'sport': sport, 'name': NAME[n], 'start': START[n], 'participants': [{'id': f"{prefix}:espn:{c['id']}", 'name': c['name']} for c in s['competitors']]},
        'markets': markets, 'primary': primary, 'alternatives': alternatives, 'coverage': coverage, 'eventVerdict': verdict, 'overallRisk': risk, 'sources': src,
        'agents': [{'role': 'sports-intelligence specialist (statistics)', 'model': 'not recorded (earlier contributor)', 'participated': True, 'summary': 'Supplied the shrunk opponent-adjusted baseline, intervals and team news at 03:41Z.'},
                   {'role': 'market-intelligence specialist', 'model': 'not recorded (earlier contributor)', 'participated': True, 'summary': 'Supplied Bovada NBA prices for three games at 03:45:56Z, no-vig maths and settlement rules.'},
                   {'role': 'adversarial reviewer', 'model': 'claude-fable-5-2', 'participated': True, 'summary': 'Re-fetched ESPN, Bovada and Daily Faceoff; challenged both inputs; blended model with market; stressed lower bounds. ' + recheck}],
        'timing': {'evidenceFrozenAt': FROZEN, 'statsCutoff': STATS_CUT, 'eventStart': START[n], 'deliverBefore': s.get('cardDate', '2027-01-01T15:00Z') if n == 1 else '2027-01-01T15:00Z', 'hoursFromFreezeToStart': round((st - fz).total_seconds() / 3600, 2), 'espnStatusAtFreeze': s['status']},
        'deliveredAt': NOW, 'disclaimer': DISC}

def pp(n):
    r = reports[n]
    return [o['p'] for m in r['markets'] for o in m['outcomes'] if o['id'] == r['primary']['outcomeId']][0]
ranked = sorted(range(1, 15), key=lambda n: (-pp(n), reports[n]['event']['id']))
bundle = {'schema': 'imd-picks.report/5', 'briefVersion': 'imd-picks-brief/8.4.0', 'summary': {'rankedEventIds': [reports[n]['event']['id'] for n in ranked]}, 'reports': [reports[n] for n in ranked]}
os.makedirs(os.path.join(ROOT, 'artifacts'), exist_ok=True)
json.dump(bundle, open(os.path.join(ROOT, 'artifacts/report.json'), 'w'), indent=1, ensure_ascii=False)
for n in ranked:
    r = reports[n]; O = {o['id']: (m, o) for m in r['markets'] for o in m['outcomes']}
    m, o = O[r['primary']['outcomeId']]
    a = r['alternatives'][0] if r['alternatives'] else None
    print(n, r['event']['name'], '|', o['label'], o['p'], o['interval'], o.get('ev'), o.get('minScenarioEv'), r['primary']['tier'], '| ALT', (O[a['outcomeId']][1]['label'], O[a['outcomeId']][1]['p'], O[a['outcomeId']][1].get('ev')) if a else None)
    for m in r['markets']:
        tgt = 2 if m['kind'] == 'double-chance' else 1
        assert abs(sum(x['p'] for x in m['outcomes']) - tgt) < 1e-6, (m['id'], sum(x['p'] for x in m['outcomes']))
        for x in m['outcomes']: assert 0 <= x['interval'][0] <= x['p'] <= x['interval'][1] <= 1, x
