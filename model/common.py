"""Shared routines: walk-forward opponent-adjusted ratings. Inputs are cached JSON/CSV in DATA."""
import json, glob, math, os, datetime as D
import numpy as np
DATA = os.environ.get('DATA', 'data')

def events(tag):
    n = {}
    for p in glob.glob(f'{DATA}/sb_{tag}_*.json'):
        for e in json.load(open(p)).get('events', []): n[e['id']] = e
    return sorted(n.values(), key=lambda e: e['date'])

def day(s): return D.date.fromisoformat(s[:10]).toordinal()

def ridge(rows, t0, half, k, idx, carry=1.0, season=None):
    """Additive attack/defence ridge. rows=(day,season,home,away,yh,ya,neutral). Returns mu,hca,att,dfn."""
    R = [r for r in rows if r[0] < t0]
    n = len(idx); m = len(R)
    w = np.array([0.5 ** ((t0 - r[0]) / half) * (1 if r[1] == season else carry) for r in R])
    X = np.zeros((2 * m, 2 * n + 2)); y = np.zeros(2 * m)
    for q, r in enumerate(R):
        h, a = idx[r[2]], idx[r[3]]
        X[2*q, h] = 1; X[2*q, n + a] = 1; X[2*q, 2*n] = 1; X[2*q, 2*n+1] = 0 if r[6] else .5; y[2*q] = r[4]
        X[2*q+1, a] = 1; X[2*q+1, n + h] = 1; X[2*q+1, 2*n] = 1; X[2*q+1, 2*n+1] = 0 if r[6] else -.5; y[2*q+1] = r[5]
    W = np.repeat(w, 2)
    P = np.diag([k] * (2 * n) + [1e-6, 1e-6])
    b = np.linalg.solve(X.T @ (X * W[:, None]) + P, X.T @ (W * y))
    return b[2*n], b[2*n+1], b[:n], b[n:2*n]   # dfn: + means concedes more

def walk(rows, half, k, carry, start, end, season, step=4):
    """Predict every game in [start,end) from games strictly before its block. Returns [(row,lh,la)]."""
    teams = sorted({r[2] for r in rows} | {r[3] for r in rows}); idx = {t: i for i, t in enumerate(teams)}
    out = []; t = start
    while t < end:
        blk = [r for r in rows if t <= r[0] < min(t + step, end) and r[1] == season]
        if blk:
            mu, h, A, B = ridge(rows, t, half, k, idx, carry, season)
            for r in blk:
                g = 0 if r[6] else h / 2
                out.append((r, mu + g + A[idx[r[2]]] + B[idx[r[3]]], mu - g + A[idx[r[3]]] + B[idx[r[2]]]))
        t += step
    return out

def phi(z): return .5 * (1 + math.erf(z / math.sqrt(2)))
def pois(l, n=16): 
    p = [math.exp(-l)]
    for i in range(1, n): p.append(p[-1] * l / i)
    return p
def ll(p): return -math.log(max(p, 1e-9))
