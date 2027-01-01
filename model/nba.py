"""NBA: opponent-adjusted points ridge + pace/efficiency + availability cue + back-to-back cue."""
import sys, json, collections
from common import *
E = [e for e in events('nba') if e['season']['type'] in (2, 3, 5)]
rows = []; byid = {}; sched = collections.defaultdict(set)
for e in E:
    c = e['competitions'][0]; H = [x for x in c['competitors'] if x['homeAway'] == 'home'][0]; A = [x for x in c['competitors'] if x['homeAway'] == 'away'][0]
    loc = (D.datetime.fromisoformat(e['date'].replace('Z', '+00:00')) - D.timedelta(hours=5)).date().toordinal()
    for x in (H, A): sched[x['team']['id']].add(loc)
    if not e['status']['type']['completed']: continue
    per = e['status'].get('period', 4); f = 48 / (48 + 5 * max(0, per - 4))   # OT scaled to 48 min
    r = (loc, e['season']['year'], H['team']['id'], A['team']['id'], float(H['score']) * f, float(A['score']) * f, bool(c.get('neutralSite')), e['id'], float(H['score']) - float(A['score']))
    rows.append(r); byid[e['id']] = r
if len(set(r[2] for r in rows)) > 30:   # drop all-star teams
    cnt = collections.Counter(r[2] for r in rows); ok = {t for t, n in cnt.items() if n > 20}; rows = [r for r in rows if r[2] in ok and r[3] in ok]
o = lambda *a: D.date(*a).toordinal()
def score(W, sm):
    L = sum(ll(phi(((a - b)) / sm) if r[8] > 0 else 1 - phi((a - b) / sm)) for r, a, b in W) / len(W)
    mae = np.mean([abs(r[4] - r[5] - (a - b)) for r, a, b in W]); sd = np.std([r[4] - r[5] - (a - b) for r, a, b in W]); st = np.std([r[4] + r[5] - a - b for r, a, b in W])
    return L, mae, sd, st
# tune on 2025-26 only
best = None
for half in (40, 80, 200):
    for k in (2, 5, 10):
        W = walk(rows, half, k, 1, o(2025, 12, 1), o(2026, 4, 12), 2026, 7); s = score(W, 13.5)
        if best is None or s[0] < best[0]: best = (s[0], half, k, s)
print('tuned 25-26', best); _, half, k, s0 = best
res = {}
for carry in (0., .1, .3):
    W = walk(rows, half, k, carry or 1e-4, o(2026, 11, 15), o(2027, 1, 1), 2027, 3); res[carry] = (score(W, s0[2]), W); print('26-27 carry', carry, [round(float(x), 3) for x in res[carry][0]], len(W))
carry = .1   # fixed a priori: weak prior from last season (roster turnover)
W = res[carry][1]; hr = np.mean([r[8] > 0 for r, _, _ in W]); print('home rate', hr, 'baseline LL', -(hr*math.log(hr)+(1-hr)*math.log(1-hr)), 'acc', np.mean([(a > b) == (r[8] > 0) for r, a, b in W]))
# box score: possessions, player values
box = {**json.load(open(f'{DATA}/box_nba25.json')), **json.load(open(f'{DATA}/box_nba.json'))}; num = lambda s: float(s) if s not in ('', '-', '--', None) else 0.
eff = collections.defaultdict(list); G = collections.defaultdict(list)
for i in sorted(box, key=lambda i: byid[i][0] if i in byid else 0):
    if i not in byid: continue
    b = box[i]['box']; P = {}
    for t in b['teams']:
        s = {q['name']: q['displayValue'] for q in t['statistics']}
        fga = num(s['fieldGoalsMade-fieldGoalsAttempted'].split('-')[1]); fta = num(s['freeThrowsMade-freeThrowsAttempted'].split('-')[1])
        P[t['team']['id']] = fga + .44 * fta - num(s['offensiveRebounds']) + num(s['totalTurnovers'])
    r = byid[i]; poss = sum(P.values()) / 2; mins = 0
    for t in b['players']:
        tid = t['team']['id']; q = t['statistics'][0]; K = q['keys']; d = {}
        for a in q['athletes']:
            if not a['stats'] or a.get('didNotPlay'): continue
            s = dict(zip(K, a['stats'])); m = num(s['minutes'])
            if m <= 0: continue
            fg, fa = map(num, s['fieldGoalsMade-fieldGoalsAttempted'].split('-')); ft, fta = map(num, s['freeThrowsMade-freeThrowsAttempted'].split('-'))
            gs = num(s['points']) + .4*fg - .7*fa - .4*(fta-ft) + .7*num(s['offensiveRebounds']) + .3*num(s['defensiveRebounds']) + num(s['steals']) + .7*num(s['assists']) + .7*num(s['blocks']) - .4*num(s['fouls']) - num(s['turnovers'])
            us = fa + .44*fta + num(s['turnovers'])
            d[a['athlete']['id']] = (a['athlete']['displayName'], m, gs, num(s['points']), us, num(s['rebounds']), num(s['assists']))
        G[tid].append((r[0], i, d)); mins = max(mins, sum(v[1] for v in d.values()) / 5)
    f = 48 / max(48, round(mins)); r0 = r
    if r[1] != 2027: continue
    eff[r[2]].append((r[0], poss * f, r[4], r[5])); eff[r[3]].append((r[0], poss * f, r[5], r[4]))
REP = .25   # replacement game score per minute
def val(tid, t0):   # shrunk value above replacement per game and avg presence, pre t0
    V = {}; s0_ = o(2026, 9, 1) if t0 > o(2026, 9, 1) else 0; g = [x for x in G[tid] if s0_ < x[0] < t0]
    for n, (dd, i, d) in enumerate(g):
        for p, v in d.items():
            V.setdefault(p, [v[0], 0, 0., 0., n]); V[p][1] += 1; V[p][2] += v[1]; V[p][3] += v[2]
    o_ = {}
    for p, (nm, c, m, gs, first) in V.items():
        rate = (gs + REP * 150) / (m + 150); mpg = m / c
        o_[p] = (nm, c, mpg, (rate - REP) * mpg, c / len(g))
    return o_, len(g)
def missing(tid, t0, playing):   # quality missing now minus average already embedded in the rating
    V, n = val(tid, t0)
    return sum(v[3] * (v[4] - (1 if p in playing else 0)) for p, v in V.items() if v[1] >= 3)
W26 = walk(rows, half, k, 1, o(2025, 12, 1), o(2026, 4, 12), 2026, 7)
def cue(WW):
    X = []; Z = []; Y = []
    for r, a, b in WW:
        g = [next((x[2] for x in G[t] if x[1] == r[7]), None) for t in (r[2], r[3])]
        if None in g: continue
        X.append(missing(r[3], r[0], g[1]) - missing(r[2], r[0], g[0])); Z.append(float((r[0]-1) in sched[r[3]]) - float((r[0]-1) in sched[r[2]])); Y.append((r[4]-r[5]-a+b, a-b, r[8] > 0))
    return np.array(X), np.array(Z), np.array([y[0] for y in Y]), np.array([y[1] for y in Y]), np.array([y[2] for y in Y])
X0, Z0, Y0, _, _ = cue(W26); X, Z, Y, M_, O_ = cue(W)
def fit(X, Z, Y):
    Q = np.c_[X, Z]; P = Q.T @ Q; b = np.linalg.solve(P, Q.T @ Y); return b, np.sqrt(np.diag(np.linalg.inv(P))) * (Y - Q @ b).std()
f0, f1 = fit(X0, Z0, Y0), fit(X, Z, Y); print('[avail, b2b] 25-26', f0, len(X0), '26-27', f1, len(X))
bb, bz = map(float, f0[0]); z, y = Z0, Y0
for nm, adj in (('base', 0*X), ('avail', bb*X), ('b2b', bz*Z), ('both', bb*X + bz*Z)):
    m = M_ + adj; e = Y - adj; print('26-27 validation', nm, 'MAE', round(float(abs(e).mean()), 3), 'RMSE', round(float((e**2).mean()**.5), 3), 'LL', round(float(np.mean([ll(phi(q/14)) if w_ else ll(1-phi(q/14)) for q, w_ in zip(m, O_)])), 4))
bz = max(0, bz * (z@z) / (z@z + 60))
sd = float((Y - bb*X - bz*Z).std()); 
b_ = np.array([(a - b) for r, a, b in W]); 
def prob(m, s): return phi(m / s)
print('sd resid', sd)
# target games
teams = sorted({r[2] for r in rows} | {r[3] for r in rows}); idx = {t: i for i, t in enumerate(teams)}
t0 = o(2027, 1, 1); mu, hca, A, B = ridge(rows, t0, half, k, idx, carry, 2027)
pace = {t: np.average([x[1] for x in v], weights=[.5**((t0-x[0])/half) for x in v]) for t, v in eff.items()}; lp = np.mean(list(pace.values()))
info = json.load(open(f'{DATA}/nba_status.json')); out = []
abb = {}
for e in E:
    for x in e['competitions'][0]['competitors']: abb[x['team']['id']] = x['team'].get('abbreviation')
for e in E:
    if e['id'] not in ('401910235','401910236','401910237','401910238','401910239','401910240'): continue
    c = e['competitions'][0]; ids = [[x for x in c['competitors'] if x['homeAway'] == q][0]['team']['id'] for q in ('home', 'away')]
    hi, ai = idx[ids[0]], idx[ids[1]]; ph = mu + hca/2 + A[hi] + B[ai]; pa = mu - hca/2 + A[ai] + B[hi]; det = {}; dl = []; var = 0
    for t in ids:
        V, n = val(t, t0); last = {p for x in G[t][-8:] for p in x[2]}; S = info.get(abb[t], {}); tot = 0; L = []
        for p, v in V.items():
            if v[1] < 3: continue
            q = S.get(v[0]);
            if p not in last and q is None: q = 0.    # not in the last 8 games: treated as unavailable
            if q is None: q = None
            pl = v[4] if q is None and v[4] < .5 else (.97 if q is None else q)
            dv = v[3] * (v[4] - pl); tot += dv
            if q is not None: var += (bb * v[3])**2 * q * (1 - q)
            if q is not None or v[2] > 24: L.append((v[0], v[1], round(v[2], 1), round(v[3], 1), round(v[4], 2), q))
        dl.append(tot); det[abb[t]] = {'players[name,gp,mpg,value,share_played,p_play]': sorted(L, key=lambda z: -z[3])[:14], 'missing_vs_embedded': round(tot, 2), 'adj_off': round(float(A[idx[t]]), 2), 'adj_def_conceded': round(float(B[idx[t]]), 2), 'pace': round(float(pace[t]), 1), 'ortg': round(100*sum(x[2] for x in eff[t])/sum(x[1] for x in eff[t]), 1), 'drtg': round(100*sum(x[3] for x in eff[t])/sum(x[1] for x in eff[t]), 1), 'b2b': (o(2026,12,31) in sched[t]), 'games7': sum(1 for q in range(t0-7, t0) if q in sched[t])}
    b2 = [(o(2026,12,31)) in sched[t] for t in ids]; base = ph - pa; adj = bb * (dl[1] - dl[0]); rest = bz * (b2[1] - b2[0]); m = base + adj + rest; s = math.sqrt(sd**2 + var)
    tot = ph + pa - .5 * bb * (dl[0] + dl[1]) * .5
    out.append({'id': e['id'], 'game': e['shortName'], 'p_home_base': round(phi(base/sd), 3), 'p_home': round(phi(m / s), 3), 'margin_home_base': round(base, 1), 'avail_adj': round(adj, 1), 'rest_adj': round(rest, 1), 'margin_home': round(m, 1), 'total': round(ph+pa, 1), 'home_pts': round((ph+pa+m)/2, 1), 'away_pts': round((ph+pa-m)/2, 1), 'sd_margin': round(s, 1), 'teams': det})
tsd = score(W, 13)[3]
json.dump({'tuned': [half, k, carry], 'total_sd': round(float(tsd),1), 'beta': bb, 'b2b': bz, 'sd': sd, 'hca': float(hca), 'mu': float(mu), 'league_pace': float(lp), 'games': out}, open('out_nba.json', 'w'), indent=1)
for g in out: print({a: b for a, b in g.items() if a != 'teams'}); [print('   ', t, v) for t, v in g['teams'].items()]
