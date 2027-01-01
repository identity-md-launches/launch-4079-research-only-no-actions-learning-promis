"""MMA: shrunk finish hazards + decision split. STRUCTURAL, NOT VALIDATED. Inputs are the public bout times/results listed in the report."""
import json, math
PRIOR_H, PRIOR_MIN = .023, 60      # assumption: each side's UFC finish hazard/min (~50% of 3-round bouts finished), weight in minutes
# (regional finishes, regional minutes, DWCS+UFC finishes, DWCS+UFC minutes); unknown first-round times set to 2.5 min
F = {'Zaynukov': (5, 1.67 + 2.5 + 2.5 + 4.15 + 9.47 + 30, 0, 30),
     'Guaylupo': (10, 15.98 + 9.78 + 14.83 + 2.35 + 9.58 + 2.02 + 6.83 + 4.08 + 4.25 + 2.5 + 15, 0, 15)}
def run(wr, zdec):
    att, dur = {}, {}
    for n, (rf, rm, uf, um) in F.items():
        ex = PRIOR_MIN + wr * rm + um
        att[n] = (PRIOR_H * PRIOR_MIN + wr * rf + uf) / ex
        dur[n] = (PRIOR_H * PRIOR_MIN) / ex / PRIOR_H          # neither man has been finished
    hz = att['Zaynukov'] * math.sqrt(dur['Guaylupo']); hg = att['Guaylupo'] * math.sqrt(dur['Zaynukov'])
    fin = 1 - math.exp(-15 * (hz + hg)); zf = fin * hz / (hz + hg); gf = fin - zf; d = 1 - fin
    return {k: round(v, 3) for k, v in dict(p_zaynukov=zf + d * zdec, p_guaylupo=gf + d * (1 - zdec), z_finish=zf, g_finish=gf, decision=d, z_decision=d * zdec, g_decision=d * (1 - zdec)).items()}
out = {'central': run(.25, .70), 'sensitivity': {f'regional_weight={w},z_decision_share={z}': run(w, z)['p_zaynukov'] for w in (.1, .25, .5) for z in (.6, .7, .8)}}
json.dump(out, open('out_mma.json', 'w'), indent=1); print(json.dumps(out, indent=1))
