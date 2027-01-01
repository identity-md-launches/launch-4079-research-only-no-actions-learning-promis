"""NHL: xG/goals blended opponent-adjusted ridge, goalie shrinkage, rest, regulation Poisson with tie inflation, separate OT/SO."""
import csv, json, collections
from common import *
M = collections.defaultdict(dict)
for r in csv.DictReader(open(f'{DATA}/mp_recent.csv'), fieldnames=next(csv.reader(open(f'{DATA}/mp_all_teams.csv')))):
    if r['gameId'] == 'gameId': continue
    M[(r['gameId'], r['team'])][r['situation']] = r
E = [e for e in events('nhl') if e['season']['type'] in (2, 3)]
fix = {'NJD': 'NJ', 'SJS': 'SJ', 'TBL': 'TB', 'LAK': 'LA'}
res = {}; sched = collections.defaultdict(set)
for e in E:
    c = e['competitions'][0]; H = [x for x in c['competitors'] if x['homeAway'] == 'home'][0]; A = [x for x in c['competitors'] if x['homeAway'] == 'away'][0]
    loc = (D.datetime.fromisoformat(e['date'].replace('Z', '+00:00')) - D.timedelta(hours=5)).date().toordinal(); h, a = H['team'].get('abbreviation'), A['team'].get('abbreviation')
    for t in (h, a): sched[t].add(loc)
    if e['status']['type']['completed']: res[(loc, h)] = (e, a, float(H['score']), float(A['score']), e['status'].get('period', 3))
o = lambda *a: D.date(*a).toordinal()
games = []; miss = 0
for (gid, t), s in M.items():
    al = s['all']
    if al['home_or_away'] != 'HOME': continue
    d = D.datetime.strptime(al['gameDate'], '%Y%m%d').date().toordinal(); h = fix.get(t, t); a = fix.get(al['opposingTeam'], al['opposingTeam'])
    q = res.get((d, h)) or res.get((d-1, h)) or res.get((d+1, h))
    if not q or q[1] != a: miss += 1; continue
    ot = q[4] > 3; gh, ga = q[2], q[3]
    rh, ra = (min(gh, ga),) * 2 if ot else (gh, ga)
    f = 3600 / max(3600, float(al['iceTime']))
    games.append(dict(d=d, s=int(al['season']) + 1, h=h, a=a, xh=float(al['scoreVenueAdjustedxGoalsFor']) * f, xa=float(al['scoreVenueAdjustedxGoalsAgainst']) * f, gh=rh, ga=ra, fh=gh, fa=ga, per=q[4], po=int(al['playoffGame'])))
print('games', len(games), 'unmatched', miss, collections.Counter(g['s'] for g in games))
reg = [g for g in games if not g['po']]
def rows(w, which=reg): return [(g['d'], g['s'], g['h'], g['a'], w*g['xh']+(1-w)*g['gh'], w*g['xa']+(1-w)*g['ga'], False, g) for g in which]
tie25 = np.mean([g['per'] > 3 for g in reg if g['s'] == 2026]); tie26 = np.mean([g['per'] > 3 for g in reg if g['s'] == 2027]); so = np.mean([g['per'] > 4 for g in reg if g['per'] > 3])
print('OT share 25-26', tie25, '26-27', tie26, 'SO|OT', so)
def reg3(lh, la, T):   # returns P(home reg), P(tie), P(away reg) with tie mass moved to empirical level
    p, q = pois(max(.8, lh)), pois(max(.8, la)); H = sum(p[i]*q[j] for i in range(16) for j in range(i)); X = sum(p[i]*q[i] for i in range(16)); A = 1-H-X
    X2 = X * T; r = (1-X2)/(H+A); return H*r, X2, A*r
def full(lh, la, T):
    H, X, A = reg3(lh, la, T); s = max(.8, lh) / (max(.8, lh) + max(.8, la)); ot = so*.5 + (1-so)*(.5 + .6*(s-.5)); return H + X*ot, X, H, A, ot
def sc(W, T, lc):  # lc: calibrates mean total
    L = [ll(full(a*lc, b*lc, T)[0] if r[7]['fh'] > r[7]['fa'] else 1 - full(a*lc, b*lc, T)[0]) for r, a, b in W]; return float(np.mean(L))
best = None
for w in (1., .7, .4, 0.):
    for half in (60, 150):
        for k in (10, 25, 60):
            W = walk(rows(w), half, k, 1, o(2025, 11, 20), o(2026, 4, 18), 2026, 7); g = np.mean([r[7]['gh']+r[7]['ga'] for r, _, _ in W]) / np.mean([a+b for _, a, b in W])
            X = np.mean([reg3(a*g, b*g, 1)[1] for _, a, b in W]); T = tie25 / X; s = sc(W, T, g)
            if best is None or s < best[0]: best = (s, w, half, k, T, g)
print('tuned 25-26', best); s0, w, half, k, T, g = best
W0 = walk(rows(w), half, k, 1, o(2025, 11, 20), o(2026, 4, 18), 2026, 7); hr = np.mean([r[7]['fh'] > r[7]['fa'] for r, _, _ in W0])
V = {}
for carry in (.1, .3, .6):
    V[carry] = walk(rows(w), half, k, carry, o(2026, 11, 10), o(2027, 1, 1), 2027, 3); print('26-27 carry', carry, sc(V[carry], T, g), len(V[carry]))
carry = .3; W = V[carry]; h1 = np.mean([r[7]['fh'] > r[7]['fa'] for r, _, _ in W]); print('home', hr, h1, 'baseline LL', ll(hr)*h1 + ll(1-hr)*(1-h1), '25-26 base', ll(hr)*hr+ll(1-hr)*(1-hr))
def b2b(W):
    z = np.array([float((r[0]-1) in sched[r[3]]) - float((r[0]-1) in sched[r[2]]) for r, _, _ in W]); y = np.array([r[7]['gh']-r[7]['ga']-(a-b)*g for r, a, b in W]); return float(z@y/(z@z)), float(y.std()/math.sqrt(z@z)), float(z@z)
B1, B2 = b2b(W0), b2b(W); print('b2b goal diff', B1, B2); bz = max(0, B1[0]*B1[2]/(B1[2]+100))
# goalies
def gl(f): return {r['name']: (float(r['xGoals']), float(r['goals']), float(r['icetime'])/3600, r['team']) for r in csv.DictReader(open(f'{DATA}/{f}')) if r['situation'] == 'all'}
g26, g25 = gl('mp_goalies.csv'), gl('mp_goalies25.csv')
both = [(n, g25[n], g26[n]) for n in g26 if n in g25 and g25[n][2] > 15 and g26[n][2] > 8]
x = np.array([(a[0]-a[1])/a[0] for _, a, b in both]); y = np.array([(b[0]-b[1])/b[0] for _, a, b in both]); print('goalie yoy corr', np.corrcoef(x, y)[0, 1], len(both))
cal = {y: sum(v[1] for v in G.values())/sum(v[0] for v in G.values()) for y, G in ((26, g26), (25, g25))}; print('goals/xG', cal)
K = 200.  # expected-goals of shrinkage (fixed; ~ 75 league-average games)
def goalie(n):
    X_ = S_ = 0
    for G, wt, y in ((g26, 1, 26), (g25, .5, 25)):
        if n in G: X_ += wt*G[n][0]*cal[y]; S_ += wt*(G[n][0]*cal[y]-G[n][1])
    return S_/(X_+K), X_   # fraction of xG saved above average
teams = sorted({r[2] for r in rows(w)} | {r[3] for r in rows(w)}); idx = {t: i for i, t in enumerate(teams)}; t0 = o(2027, 1, 1)
mu, hca, A, B = ridge(rows(w), t0, half, k, idx, carry, 2027)
S = json.load(open(f'{DATA}/nhl_goalies.json')); out = []
sit = collections.defaultdict(lambda: collections.defaultdict(float))
for (gid, t), s in M.items():
    if s['all']['season'] != '2026' or s['all']['playoffGame'] == '1': continue
    t = fix.get(t, t); q = sit[t]; q['gp'] += 1
    for n, kx in (('5on5', '5v5'), ('5on4', 'PP'), ('4on5', 'PK')):
        q[kx+'t'] += float(s[n]['iceTime'])/3600; q[kx+'xf'] += float(s[n]['scoreVenueAdjustedxGoalsFor'] if n == '5on5' else s[n]['xGoalsFor']); q[kx+'xa'] += float(s[n]['scoreVenueAdjustedxGoalsAgainst'] if n == '5on5' else s[n]['xGoalsAgainst']); q[kx+'gf'] += float(s[n]['goalsFor']); q[kx+'ga'] += float(s[n]['goalsAgainst'])
def prof(t):
    q = sit[t]; r = lambda a, b: round(q[a]/q[b], 2); return {'gp': int(q['gp']), '5v5_xGF60': r('5v5xf', '5v5t'), '5v5_xGA60': r('5v5xa', '5v5t'), '5v5_GF60': r('5v5gf', '5v5t'), '5v5_GA60': r('5v5ga', '5v5t'), 'PP_xGF60': r('PPxf', 'PPt'), 'PP_GF60': r('PPgf', 'PPt'), 'PK_xGA60': r('PKxa', 'PKt'), 'PK_GA60': r('PKga', 'PKt')}
def teamavg(t):
    L = [(v[2], goalie(n)[0]) for n, v in g26.items() if fix.get(v[3], v[3]) == t]; return sum(a*b for a, b in L)/max(1e-9, sum(a for a, _ in L))
for gid, (h, a, gh, ga) in S.items():
    lh = g*(mu + hca/2 + A[idx[h]] + B[idx[a]]); la = g*(mu - hca/2 + A[idx[a]] + B[idx[h]]); base = full(lh, la, T)
    mix = lambda L: sum(p*goalie(n)[0] for n, p in L)
    eh = mix(gh) - (1-w)*teamavg(h); ea = mix(ga) - (1-w)*teamavg(a)
    rest = bz * (((t0-1) in sched[a]) - ((t0-1) in sched[h]))
    Lh = lh*(1-ea) + rest/2; La = la*(1-eh) - rest/2; F = full(Lh, La, T); tot = pois(Lh + La, 20)
    out.append({'id': gid, 'home': h, 'away': a, 'xg_home_base': round(float(lh), 2), 'xg_away_base': round(float(la), 2), 'p_home_base': round(float(base[0]), 3), 'lam_home': round(float(Lh), 2), 'lam_away': round(float(La), 2), 'p_home': round(float(F[0]), 3), 'p_reg_home': round(float(F[2]), 3), 'p_ot': round(float(F[1]), 3), 'p_reg_away': round(float(F[3]), 3), 'p_home_given_ot': round(float(F[4]), 3), 'rest_adj_goals': round(rest, 2),
        'goalies': {n: {'start_prob': p, 'gsax_frac_shrunk': round(goalie(n)[0], 3), 'eff_xg_faced': round(goalie(n)[1]), 'this_season(xG,G,GP60)': [round(z, 1) for z in g26.get(n, (0, 0, 0))[:3]]} for n, p in gh+ga}, 'profile': {h: prof(h), a: prof(a)}, 'adj': {t: [round(float(A[idx[t]]), 2), round(float(B[idx[t]]), 2)] for t in (h, a)}, 'games7': {t: sum((t0-q) in sched[t] for q in range(1, 8)) for t in (h, a)}})
json.dump({'tuned': {'xg_weight': w, 'half': half, 'k': k, 'tie_mult': T, 'cal': float(g), 'carry': carry}, 'games': out}, open('out_nhl.json', 'w'), indent=1)
for q in out: print(json.dumps(q))
