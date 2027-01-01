"""Download public inputs into ./data (about 300 MB). Run: python3 model/fetch.py; then see README. Standard library only."""
import csv, glob, json, os, shutil, urllib.request, concurrent.futures as F
U = {'User-Agent': 'Mozilla/5.0'}; B = 'https://site.api.espn.com/apis/site/v2/sports'; MP = 'https://moneypuck.com/moneypuck/playerData'
S = {'nba': 'basketball/nba', 'nhl': 'hockey/nhl', 'epl': 'soccer/eng.1', 'champ': 'soccer/eng.2'}
def get(u):
    for k in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=U), timeout=120).read()
        except Exception as e: err = e
    print('FAIL', u, err)
def save(kv):
    b = get(kv[1]); b and open(f'data/{kv[0]}', 'wb').write(b)
def box(i):
    b = get(f'{B}/basketball/nba/summary?event={i}')
    return i, ({'box': json.loads(b).get('boxscore')} if b else None)
if __name__ == '__main__':
    os.makedirs('data', exist_ok=True); J = {}
    for t, m0 in (('nba', 10), ('nhl', 10), ('epl', 8), ('champ', 8)):
        y, m = 2025, m0
        while (y, m) <= (2027, 1):
            if m != 7: J[f'sb_{t}_{y}{m:02d}.json'] = f'{B}/{S[t]}/scoreboard?dates={y}{m:02d}&limit=500'
            y, m = (y, m+1) if m < 12 else (y+1, 1)
    J['mp_all_teams.csv'] = f'{MP}/careers/gameByGame/all_teams.csv'
    J['mp_goalies.csv'] = f'{MP}/seasonSummary/2026/regular/goalies.csv'; J['mp_goalies25.csv'] = f'{MP}/seasonSummary/2025/regular/goalies.csv'
    with F.ThreadPoolExecutor(10) as x: list(x.map(save, J.items()))
    with open('data/mp_all_teams.csv', newline='') as f, open('data/mp_recent.csv', 'w', newline='') as g:
        r = csv.reader(f); w = csv.writer(g); next(r)
        for q in r:
            if q[1] in ('2025', '2026'): w.writerow(q)
    for yr, name in ((2026, 'box_nba25'), (2027, 'box_nba')):
        ids = {e['id'] for p in glob.glob('data/sb_nba_*.json') for e in json.load(open(p))['events'] if e['status']['type']['completed'] and e['season']['year'] == yr and e['season']['type'] == 2}
        with F.ThreadPoolExecutor(16) as x: json.dump({i: d for i, d in x.map(box, sorted(ids)) if d}, open(f'data/{name}.json', 'w'))
    for p in glob.glob('model/inputs/*.json'): shutil.copy(p, 'data/')
