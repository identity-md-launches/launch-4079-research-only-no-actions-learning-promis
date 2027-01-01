"""Football: penalised Poisson attack/defence on a goals + shot-proxy blend, time-decayed; Dixon-Coles low-score correction."""
import json, sys
from common import *
def load(tag, y0):
    R = []
    for e in events(tag):
        if not e['status']['type']['completed'] or e['season']['year'] not in (y0, y0+1): continue
        if (e['season'].get('type') not in MAIN[tag]): continue
        c = e['competitions'][0]; q = {x['homeAway']: x for x in c['competitors']}; st = {}
        for k in q: st[k] = {s['name']: float(s['displayValue']) for s in q[k].get('statistics', []) if s['name'] in ('shotsOnTarget', 'totalShots')}
        if any('shotsOnTarget' not in st[k] for k in st): continue
        R.append((day(e['date']), e['season']['year'], q['home']['team']['displayName'], q['away']['team']['displayName'], float(q['home']['score']), float(q['away']['score']), st))
    return R
MAIN = {'epl': (13481, 14308), 'champ': (13531, 14327)}
def fit(R, t0, half, k, w, conv, carry, season, teams):
    idx = {t: i for i, t in enumerate(teams)}; n = len(teams); S = [r for r in R if r[0] < t0]
    H = np.array([idx[r[2]] for r in S]); A = np.array([idx[r[3]] for r in S]); wt = np.array([.5**((t0-r[0])/half) * (1 if r[1] == season else carry) for r in S])
    px = lambda s: conv[0]*s['shotsOnTarget'] + conv[1]*(s['totalShots']-s['shotsOnTarget'])
    yh = np.array([w*px(r[6]['home'])+(1-w)*r[4] for r in S]); ya = np.array([w*px(r[6]['away'])+(1-w)*r[5] for r in S])
    th = np.zeros(2*n+2); th[2*n] = .2
    I = np.r_[H, A]; J = n + np.r_[A, H]; s = np.r_[np.full(len(S), .5), np.full(len(S), -.5)]; y = np.r_[yh, ya]; W = np.r_[wt, wt]
    X = np.zeros((len(y), 2*n+2)); q = np.arange(len(y)); X[q, I] = 1; X[q, J] = 1; X[:, 2*n] = 1; X[:, 2*n+1] = s; P = np.diag([k]*(2*n)+[1e-6]*2)
    for _ in range(7):
        m = np.exp(X @ th); g = X.T @ (W*(y-m)) - P @ th; th = th + np.linalg.solve(X.T @ (X*(W*m)[:, None]) + P, g)
    return th, idx, n
def lam(f, h, a):
    th, idx, n = f; return math.exp(th[2*n] + th[2*n+1]/2 + th[idx[h]] + th[n+idx[a]]), math.exp(th[2*n] - th[2*n+1]/2 + th[idx[a]] + th[n+idx[h]])
RHO = -.05   # literature-scale low-score dependence, fixed
def grid(lh, la):
    p, q = pois(lh, 12), pois(la, 12); M = np.outer(p, q); M[0,0] *= 1-lh*la*RHO; M[0,1] *= 1+lh*RHO; M[1,0] *= 1+la*RHO; M[1,1] *= 1-RHO; return M/M.sum()
def hda(M): return float(np.tril(M, -1).sum()), float(np.trace(M)), float(np.triu(M, 1).sum())
def walkf(R, a, b, season, teams, *p):
    out = []; f = None; last = -99
    for r in R:
        if not (a <= r[0] < b): continue
        if r[0] > last + 6: last = r[0]; f = fit(R, r[0], *p, season, teams)
        x = hda(grid(*lam(f, r[2], r[3]))); out.append((x, 0 if r[4] > r[5] else 1 if r[4] == r[5] else 2, r))
    return out
LL = lambda W: float(np.mean([ll(x[o]) for x, o, _ in W]))
o = lambda *a: D.date(*a).toordinal(); out = {}
for tag, gid, h, a in (('epl', '401879182', 'Leeds United', 'Everton'), ('champ', '401879664', 'Bristol City', 'West Ham United')):
    R = load(tag, 2025); teams = sorted({r[2] for r in R}); R1 = [r for r in R if r[1] == 2025]
    X = np.array([[r[6][s]['shotsOnTarget'], r[6][s]['totalShots']-r[6][s]['shotsOnTarget']] for r in R1 for s in ('home', 'away')]); y = np.array([r[4+i] for r in R1 for i in (0, 1)]); conv = np.linalg.lstsq(X, y, rcond=None)[0]; conv = np.maximum(conv, 0) 
    conv = conv if conv[1] > 0 else np.array([y.sum()/X[:, 0].sum(), 0])
    best = min(((LL(walkf(R, o(2025, 11, 1), o(2026, 6, 1), 2025, teams, half, k, w, conv, 1)), half, k, w) for half in (120, 300) for k in (3, 8, 15) for w in (0, .5, .8)), key=lambda z: z[0])
    _, half, k, w = best; print(tag, len(R), 'conv', conv, 'tuned', best)
    V = {c: walkf(R, o(2026, 9, 15), o(2027, 1, 1), 2026, teams, half, k, w, conv, c) for c in (.3, .6)}
    fr = np.bincount([q for _, q, _ in V[.6]], minlength=3)/len(V[.6]); f0 = np.bincount([0 if r[4] > r[5] else 1 if r[4] == r[5] else 2 for r in R1], minlength=3)/len(R1)
    print(' valid n', len(V[.6]), {c: LL(V[c]) for c in V}, 'baseline(prev-season freq)', float(-sum(fr*np.log(f0))), 'outcome freq', fr)
    carry = .6; f = fit(R, o(2027, 1, 1), half, k, w, conv, carry, 2026, teams); lh, la = lam(f, h, a); M = grid(lh, la); th, idx, n = f
    def form(t):
        S = [r for r in R if r[1] == 2026 and t in r[2:4]]; g = lambda r, s: (r[4+(0 if (r[2] == t) == s else 1)]); px = lambda r, s: (lambda q: conv @ [q['shotsOnTarget'], q['totalShots']-q['shotsOnTarget']])(r[6]['home' if (r[2] == t) == s else 'away'])
        z = lambda S: {'n': len(S), 'GF': round(sum(g(r, True) for r in S)/len(S), 2), 'GA': round(sum(g(r, False) for r in S)/len(S), 2), 'proxyF': round(float(sum(px(r, True) for r in S)/len(S)), 2), 'proxyA': round(float(sum(px(r, False) for r in S)/len(S)), 2)}
        return {'season': z(S), 'last8': z(S[-8:]), 'att': round(float(th[idx[t]]), 2), 'def_conceded': round(float(th[n+idx[t]]), 2)}
    def summ(lh, la):
        M = grid(lh, la); i = np.add.outer(np.arange(12), np.arange(12)); q = np.dstack(np.unravel_index(np.argsort(-M.ravel())[:4], M.shape))[0]
        return {'lam': [round(lh, 2), round(la, 2)], 'HDA': [round(x, 3) for x in hda(M)], 'over2.5': round(float(M[i > 2].sum()), 3), 'btts': round(float(M[1:, 1:].sum()), 3), 'top': [(f'{x}-{y}', round(float(M[x, y]), 3)) for x, y in q]}
    out[gid] = {'home': h, 'away': a, 'tuned': {'half': half, 'k': k, 'shot_weight': w, 'conv': conv.round(3).tolist(), 'carry': carry}, **summ(lh, la), 'profile': {h: form(h), a: form(a)}}
    print(json.dumps(out[gid]))
json.dump(out, open('out_soccer.json', 'w'), indent=1)
