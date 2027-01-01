"""Rating-uncertainty bootstrap: resample games, refit, recompute each win probability. 80% interval; excludes line-up and model-form error."""
import sys, json, numpy as np
which = sys.argv[1]; rng = np.random.default_rng(20270101); N = 100; out = {}
def q(v): return [round(float(x), 3) for x in np.percentile(v, [10, 90])]
if which == 'nba':
    import nba as m
    R = [r for r in m.rows]; P = {g['id']: [] for g in m.out}; C = {e['id']: e['competitions'][0]['competitors'] for e in m.E}
    for _ in range(N):
        S = [R[i] for i in rng.integers(0, len(R), len(R))]; mu, h, A, B = m.ridge(S, m.t0, m.half, m.k, m.idx, m.carry, 2027)
        for g in m.out:
            t = {x['homeAway']: m.idx[x['team']['id']] for x in C[g['id']]}
            b = h + A[t['home']] + B[t['away']] - A[t['away']] - B[t['home']]; P[g['id']].append(m.phi((b + float(g['avail_adj']) + float(g['rest_adj'])) / g['sd_margin']))
    out = {k: q(v) for k, v in P.items()}
elif which == 'nhl':
    import nhl as m
    R = m.rows(m.w); P = {g['id']: [] for g in m.out}
    for _ in range(N):
        S = [R[i] for i in rng.integers(0, len(R), len(R))]; mu, h, A, B = m.ridge(S, m.t0, m.half, m.k, m.idx, m.carry, 2027)
        for g in m.out:
            i, j = m.idx[g['home']], m.idx[g['away']]; lh = m.g*(mu + h/2 + A[i] + B[j]) + g['lam_home'] - g['xg_home_base']; la = m.g*(mu - h/2 + A[j] + B[i]) + g['lam_away'] - g['xg_away_base']
            P[g['id']].append(m.full(lh, la, m.T)[0])
    out = {k: q(v) for k, v in P.items()}
else:
    import soccer as m
    for tag, gid in (('epl', '401879182'), ('champ', '401879664')):
        g = m.out[gid]; u = g['tuned']; R = m.load(tag, 2025); T = sorted({r[2] for r in R}); H = []
        for _ in range(N):
            S = [R[i] for i in rng.integers(0, len(R), len(R))]
            H.append(m.hda(m.grid(*m.lam(m.fit(S, m.o(2027, 1, 1), u['half'], u['k'], u['shot_weight'], np.array(u['conv']), u['carry'], 2026, T), g['home'], g['away']))))
        H = np.array(H); out[gid] = {n: q(H[:, i]) for i, n in enumerate(('home', 'draw', 'away'))}
json.dump(out, open(f'out_boot_{which}.json', 'w')); print('BOOT', which, out)
