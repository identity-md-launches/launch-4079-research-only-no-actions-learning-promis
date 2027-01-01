"""Renders artifacts/report.md from artifacts/report.json so the two files match."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = json.load(open(os.path.join(ROOT, 'artifacts/report.json')))
ORDER = ['401936038', '401893042', '401893043', '401893044', '401893045', '401893046', '401879664', '401910235', '401910236', '401910237', '401910238', '401910239', '401910240', '401879182']
num = lambda r: ORDER.index(r['event']['id'].split(':')[-1]) + 1
R = sorted(B['reports'], key=num)
def find(r, oid):
    for m in r['markets']:
        for o in m['outcomes']:
            if o['id'] == oid: return m, o
pc = lambda x: f'{100 * x:.1f}%'
sg = lambda x: f'{100 * x:+.1f}%'
L = []
w = L.append
w('# IMD PICKS | Adversarial review of 14 events')
w('')
w(f"**Research only. No wager was placed or advised.** Evidence frozen {R[0]['timing']['evidenceFrozenAt']}; report created {R[0]['createdAt']}; first start 2027-01-01T15:00Z (Bristol City v West Ham). Language: English. Machine-readable twin: `report.json` (schema `{B['schema']}`, brief `{B['briefVersion']}`).")
w('')
w('## Result')
w('')
nb = sum(1 for r in R if r['primary']['tier'] != 'forecast-only')
w(f"**{nb} of 14 events pass the BET gate. All 14 are forecast-only.** Every priced outcome has a negative expected value once its probability is stressed to the lower bound of its scenario interval, and four NBA games plus the UFC bout also fail on weak evidence and high risk.")
w('')
w('The table ranks events by the probability of the primary outcome (ties by event ID). "BEST PICK #1" means the most probable outcome among the analysed markets, not a recommendation to bet.')
w('')
w('| Rank | # | Event | BEST PICK #1 (most probable) | p | Scenario interval | Tier | Risk |')
w('|---:|---:|---|---|---:|---|---|---|')
for i, r in enumerate(B['reports'], 1):
    m, o = find(r, r['primary']['outcomeId'])
    w(f"| {i} | {num(r)} | {r['event']['name']} | {o['label']} ({m['label']}) | {pc(o['p'])} | {pc(o['interval'][0])} to {pc(o['interval'][1])} | {r['primary']['tier']} | {r['overallRisk']} |")
w('')
w('## What the review challenged')
w('')
w('Facts re-observed by the reviewer (03:49Z to 03:51Z):')
w('')
w('- **Event identity.** ESPN returned all 14 events as `STATUS_SCHEDULED` with the start times and participants in the brief. The UFC bout is on the card "UFC Fight Night: Rodriguez vs. Garcia" (card start 2027-01-16T22:00Z), scheduled for three rounds.')
w('- **Market report is out of date on coverage.** It said only three NBA games had an observable price and that the Bovada NHL and England feeds returned 403. At 03:49:25Z the Bovada NHL feed returned all five games, and at about 03:51:05Z the Bovada soccer feed returned both football matches. Ten events now have a directly observed Bovada price (2 to 7 and 11 to 14).')
w('- **One quoted price moved.** Dallas at Houston: Bovada moneyline 6.75 / 1.111 at 03:45:56Z became 7.00 / 1.105 at 03:49:25Z, and the +15 / -15 spread went from 1.87 / 1.952 to 1.909 / 1.909. Both moves are toward Houston, against the stats model\'s Dallas lean. The prices for games 11 and 13 were unchanged.')
w('- **Still unpriced.** Spurs at Wizards has no price at Bovada or in ESPN\'s DraftKings relay. Magic at Pistons and Clippers at Raptors have only DraftKings prices relayed by ESPN, which are not treated as verified. The UFC bout is not in the Bovada UFC feed.')
w('- **Goalies.** Daily Faceoff lists Silovs (unconfirmed) for Pittsburgh, while the stats model gave Murashov 85%. It lists Knight for Chicago where the model had 50/50. Brossoit (Anaheim) and Wallstedt (Minnesota) remain the only confirmed starters.')
w('- **NBA injury report.** The 10:45 PM ET edition is still the latest reachable one; the 11:00 PM to 12:00 AM editions returned 403. Its content was not re-parsed, so the four missing team filings (Spurs, Magic, Clippers, Bucks) stand as the stats report described them.')
w('')
w('Reviewer judgements (inference, not fact):')
w('')
w('- **The large positive EVs in the market report do not survive.** Bucks at 6.25 (+31.9%) and Mavericks at 6.75 (+31.6%) come from a 5 to 6 point model-versus-market gap on long shots with unresolved availability, and neither reaches the 40% probability floor. Celtics -7.5 (+15.9%) rests on a modelled margin of 11.8 against a 7.5 line held by two books while Tatum is questionable for rest.')
w('- **The model has no demonstrated edge over the market.** The stats report validates its baseline but not the goalie, squad or MMA adjustments. The reviewer therefore sets each priced probability to the equal-weight mean of the model and the proportional no-vig price.')
w('- **The hockey puck-line numbers are the weakest.** The regulation Poisson model has no empty-net goals, so it understates two-goal wins and overstates the +1.5 side. Four NHL primaries are +1.5 sides only because that outcome has the highest probability; confidence is low.')
w('- **NBA totals use an assumed spread.** The stats model publishes a mean total only. The reviewer assumed a standard deviation of 19 points. Treat those probabilities as rough.')
w('')
w('## How to read the numbers')
w('')
w('- **p** is the probability of a full win. Each market sums to 1 including any push; the double-chance market is three overlapping outcomes and sums to 2.')
w('- **Scenario interval** spans the stats model\'s 80% interval (or a reviewer-assumed band of 5 to 10 points for derived markets) and the market no-vig probability.')
w('- **Break-even** is 1/decimal. Where a push refunds the stake, the table shows the full-win probability at which EV is zero with the push mass held fixed: (1 - push)/decimal.')
w('- **EV** = p x (decimal - 1) - P(loss), per unit staked. **Min EV** is the same at the lower bound of the interval.')
w('- **BET gate**: directly observed price and reviewed rules, evidence not weak, risk below high, Min EV above 0; then p >= 65% with EV >= 1% (high-probability) or p >= 40% with EV >= 3% (best-value). Otherwise forecast-only.')
w('- Because the interval always reaches the market no-vig probability, and that sits below break-even by the book margin, no price can pass this gate without evidence that the model beats the market. That is intended, and it is the main limit of this review.')
w('')
w('## Parlay')
w('')
w('None. No joint evidence links any two events, and no single leg passes the gate.')
w('')
for r in R:
    n = num(r); ev = r['event']
    w(f"## {n}. {ev['name']}")
    w('')
    w(f"{ev['sport']} | start {ev['start']} | ID `{ev['id']}` | verdict **{r['eventVerdict']}** | overall risk **{r['overallRisk']}**")
    w('')
    m, o = find(r, r['primary']['outcomeId'])
    w(f"**BEST PICK #1:** {o['label']} ({m['label']}), p {pc(o['p'])}, tier {r['primary']['tier']}. {r['primary']['why']}")
    w('')
    if r['alternatives']:
        a = r['alternatives'][0]; am, ao = find(r, a['outcomeId'])
        w(f"**Alternative:** {ao['label']} ({am['label']}), p {pc(ao['p'])}, tier {a['tier']}. {a['why']}")
    else:
        gap = [c['reason'] for c in r['coverage'] if c['reason'].startswith('Gap')]
        w(f"**Alternative:** none. {gap[0] if gap else 'Gap: no market with a distinct driver was available.'}")
    w('')
    w('| Market | Outcome | p | Interval | Price (book, decimal, observed UTC) | Break-even | No-vig | EV | Min EV | Market verdict |')
    w('|---|---|---:|---|---|---:|---:|---:|---:|---|')
    for m in r['markets']:
        for o in m['outcomes']:
            p = o.get('price')
            price = f"{'Bovada' if p['book'] == 'Bovada' else 'DraftKings via ESPN (unverified)'} {p['decimal']:g} at {p['observedAt'][11:19]}" if p else 'none'
            be = (pc(o['evZeroFullWin']) + ' (push-adjusted)' if 'evZeroFullWin' in o else pc(o['breakEven'])) if p else ''
            w(f"| {m['label']} | {o['label']} | {pc(o['p'])} | {pc(o['interval'][0])} to {pc(o['interval'][1])} | {price} | {be} | {pc(o['noVig']) if 'noVig' in o else ''} | {sg(o['ev']) if p else ''} | {sg(o['minScenarioEv']) if p else ''} | {m['verdict']} |")
    w('')
    w('Settlement:')
    w('')
    for m in r['markets']:
        w(f"- **{m['label']}** ({m['period']}): {m['settlement']} Confidence {m['confidence']}; evidence {m['evidenceQuality']}.")
    w('')
    m0 = r['markets'][0]
    w('Supporting: ' + ' '.join(m0['supporting']))
    w('')
    w('Opposing: ' + ' '.join(m0['opposing']))
    w('')
    risks = []
    for m in r['markets']:
        for x in m['risks']:
            if x not in risks: risks.append(x)
    w('Risks: ' + ' '.join(risks))
    w('')
    w('Coverage and gaps:')
    w('')
    for c in r['coverage']:
        w(f"- {c['market']}: {c['status']}. {c['reason']}")
    w('')
    w('Sources: ' + ', '.join(f"[{s['kind']}]({s['url']}) ({s['fetchedAt'][11:16]}Z)" for s in r['sources']))
    w('')
w('## Facts, inferences, uncertainty, open questions')
w('')
w('- **Facts (observed and attributable):** event schedule and status from ESPN; prices, market status and handicaps from the Bovada feeds at the stated times; DraftKings numbers as relayed by ESPN; Daily Faceoff goalie listings; the Bovada rule phrases on overtime, the 43 and 55 minute thresholds and the shootout goal.')
w('- **Inherited, not re-checked:** every model probability, interval and news item from `specialist-stats.md` (cutoff 03:41Z), the Bovada MMA rules, and the NHL, football and UFC news links. Sources marked `prior-not-rechecked` were not re-fetched.')
w('- **Inferences:** the 50/50 model-market blend, the evidence and risk grades, the scenario intervals for derived markets, the NBA total spread of 19 points, and the reading of price gaps as availability risk.')
w('- **Uncertainty:** NHL starters in four games, four NBA team filings, both football line-ups, Wembanyama, Tatum, the doubtful Dallas players, and whether the UFC bout takes place as listed.')
w('- **Unanswered:** whether any of these prices is available to a given account or region; whether the model beats closing prices (no backtest against prices exists); why Bovada and DraftKings list no line for Spurs at Wizards; who starts in goal for Pittsburgh.')
w('')
w('## Limits')
w('')
w('- The Bovada soccer observation time is accurate to about 15 seconds; the NBA feed was served from cache with an HTTP age of 147 seconds.')
w('- DraftKings prices were not seen at the book and its rules were not reviewed.')
w('- Forecasts were frozen 11 hours before the first start. Line-ups, goalie confirmations and injury reports published after the freeze are not reflected.')
w('')
w(R[0]['disclaimer'])
open(os.path.join(ROOT, 'artifacts/report.md'), 'w').write('\n'.join(L) + '\n')
print(len(L), 'lines')
