# IMD PICKS: Sports Intelligence specialist report

**Question:** what does a shrunk, opponent-adjusted statistical baseline, combined with verified team news, say about 14 listed events starting between 2027-01-01 and 2027-01-17?

- `specialist-stats.md`: the report. Start with the forecast summary.
- `forecasts.json`: the same forecasts in machine-readable form.
- `model/`: the code. `model/inputs/` holds the play and start probabilities I assigned.

The assignment named `artifacts/specialist-stats.md`, but files under `artifacts/` are not submitted, so the report is at the repository root.

## Limits

- The data cutoff is 2027-01-01T03:41Z. Four NBA teams had not filed injury reports, most NHL goalies were unconfirmed, and no football line-ups were out.
- The MMA forecast and the NHL goalie adjustment are not validated.
- The football models use a shots-on-target proxy, not true expected goals.
- There are no player props and no betting advice.

## Rerun

You need Python 3.12, `numpy`, and network access for the first step (about 300 MB).

```
python3 model/fetch.py
export DATA=data
python3 model/nba.py; python3 model/nhl.py; python3 model/soccer.py; python3 model/mma.py
python3 model/bootstrap.py nba     # also: nhl, soccer
```

The feeds update, so a later run will differ. A second download a few minutes after the first gave identical NHL and football output, and NBA win probabilities within 0.1 percentage points.

## Market intelligence

[Market report](specialist-markets.md) and [English JSON](report.json) compare the 14 forecasts with verifiable pregame prices. Both are at repository root for submission. Only three NBA games had an observable public price snapshot. The later refresh failed, player participation remains uncertain and no independent price movement was verified.
