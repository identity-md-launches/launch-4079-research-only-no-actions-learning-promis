# IMD PICKS: specialist stats, 14 events

**Data cutoff:** 2027-01-01T03:41Z, about 11 hours before the first start (event 7, 15:00Z). All sources were seen between 03:28Z and 03:41Z.

**Scope:** research and forecasts only, with no picks, stakes or promises. Each section separates facts, inference, uncertainty and unanswered questions.

## Forecast summary

| # | Event | Start (UTC) | Win probability | Confidence |
|---|---|---|---|---|
| 1 | Magomed Zaynukov vs Piero Guaylupo | 2027-01-17T01:00Z | Zaynukov 53.8%, Guaylupo 46.2% | Low |
| 2 | Florida Panthers at Nashville Predators | 2027-01-01T19:00Z | Predators 51.9%, Panthers 48.1% | Low to moderate |
| 3 | Boston Bruins at Chicago Blackhawks | 2027-01-01T20:00Z | Blackhawks 44.7%, Bruins 55.3% | Low to moderate |
| 4 | New Jersey Devils at Anaheim Ducks | 2027-01-01T21:00Z | Ducks 41.7%, Devils 58.3% | Low to moderate |
| 5 | Philadelphia Flyers at San Jose Sharks | 2027-01-01T21:00Z | Sharks 45.7%, Flyers 54.3% | Low to moderate |
| 6 | Minnesota Wild at Pittsburgh Penguins | 2027-01-01T23:00Z | Penguins 37.5%, Wild 62.5% | Low to moderate |
| 7 | West Ham United at Bristol City | 2027-01-01T15:00Z | Bristol City 17.6%, Draw 22.8%, West Ham United 59.5% | Low |
| 8 | San Antonio Spurs at Washington Wizards | 2027-01-01T22:00Z | Wizards 14.8%, Spurs 85.2% | Moderate |
| 9 | Orlando Magic at Detroit Pistons | 2027-01-02T00:30Z | Pistons 63.6%, Magic 36.4% | Moderate |
| 10 | LA Clippers at Toronto Raptors | 2027-01-02T00:30Z | Raptors 66.8%, Clippers 33.2% | Moderate |
| 11 | Philadelphia 76ers at Milwaukee Bucks | 2027-01-02T01:00Z | Bucks 21.1%, 76ers 78.9% | Moderate |
| 12 | Dallas Mavericks at Houston Rockets | 2027-01-02T01:30Z | Rockets 80.5%, Mavericks 19.5% | Moderate |
| 13 | Boston Celtics at Utah Jazz | 2027-01-02T02:30Z | Jazz 20.0%, Celtics 80.0% | Moderate |
| 14 | Everton at Leeds United | 2027-01-01T20:00Z | Leeds United 44.7%, Draw 28.0%, Everton 27.3% | Moderate |

What matters most:
- **Four NBA teams on back-to-backs had not filed injury reports** in the 10:30 PM ET edition: San Antonio, Orlando, the Clippers and Milwaukee. Recheck events 8–11 before use.
- **Event 12 turns on Cooper Flagg** (doubtful), and **event 13 on Jayson Tatum** (questionable, rest).
- **Event 1 is not validated.** Treat it as close to even.
- The intervals in each section cover rating error only. Line-up surprises and model error make the true uncertainty wider.

## Targets and rules

**Targets:** match winner for every event, a regulation and overtime split for NHL, and home/draw/away for football. Expected scores and margins are supporting output. I abstain on all props.

- **Odds:** ESPN's event files contain bookmaker lines, and I saw them during the event check, before running the models. No line is a model input, and none is quoted or compared here.
- **Settlement basis:** NBA and NHL winners include overtime, and the NHL shootout. Football is 90 minutes plus stoppage time. These are single league matches, so no aggregate score applies. The MMA bout is three rounds.
- **Weather:** both football forecasts are dry. Bristol is about 4°C with gusts near 30 km/h; Leeds is about 2°C with gusts near 20 km/h [S22]. I make no adjustment. The other events are indoors.
- **Stakes:** I have no tested effect, so table position changes no number.
- **IDs:** I read the brief's rule as `path-prefix:espn:key` for events (such as `hockey:espn:401893042`) and `path-suffix:research:key` for the models below.

## Method and validation

Settings were tuned on 2025-26, then tested on 2026-27 games, each predicted only from earlier games. Lower log loss is better.

| Research ID | Model | Test games | Comparison log loss | Model log loss | Verdict |
|---|---|---|---|---|---|
| `nba:research:ridge-v1` | Opponent-adjusted points, shrunk; 80-day half-life; last season weighted 10% | 315 | 0.693 | 0.641 | Use |
| `nba:research:availability-v1` | 0.43 points per game-score point of missing player value (SE 0.05), from 917 games in 2025-26 | 315 | 0.641 | 0.636 | Use |
| `nba:research:b2b-v1` | 0.9 points per back-to-back after shrinkage; raw 1.1 (SE 1.0) | 315 | 0.636 | 0.635 | Use; small |
| `nhl:research:xg-v1` | Opponent-adjusted xG, shrunk; 150-day half-life | 356 | 0.694 | 0.673 | Use |
| `nhl:research:goalie-v1` | Saving effect, heavily shrunk; year-to-year correlation only 0.11 across 53 goalies | none | – | – | Not validated; kept small |
| `nhl:research:b2b-v1` | 0.09 goals after shrinkage; raw 0.13 (SE 0.17) | 59 | – | – | Same direction this season; weak |
| `eng.1:research:poisson-v1` | 80% shot proxy, 20% goals; 300-day half-life | 140 | 1.079 | 1.037 | Use |
| `eng.2:research:poisson-v1` | 50% shot proxy, 50% goals; 120-day half-life | 207 | 1.083 | 1.074 | Weak |
| `ufc:research:hazard-v1` | Shrunk finish hazards plus a judged decision split | none | – | – | Not validated |

- **Comparisons:** the NBA ridge is compared with this season's own home-win rate. Each NBA cue is compared with the model before it was added. The rest use last season's outcome frequencies.
- **Cues left out:** form streaks, new manager, travel distance, stakes, weather, pressing, set plays, camp and weight cut. I had no tested effect for them. Recent results enter once, through the ratings.
- **Availability test caveat:** it used who actually played. The live forecast uses listed statuses, so it will be less accurate.
- **Small tests:** each covers part of one season. The cue gains are modest and could partly be chance.
- **NHL overtime:** tie chances are scaled to last season's 24.8% overtime rate. The stronger side keeps a reduced edge in overtime. About 36% of overtime games reach a shootout, treated as 50/50.

## 1. Magomed Zaynukov vs Piero Guaylupo

Event ID `mma:espn:401936038` (path `mma/ufc`). Starts 2027-01-17T01:00Z. The card's first bouts are listed for 2027-01-16T22:00Z, so the freeze point is 22:00Z.

**Agent / model / work:** specialist-stats (Sports Intelligence) / claude-opus-5-6 with `model/mma.py` / event check, record and strike audit, shrunk finish-hazard calculation, decision split

**Forecast:** Zaynukov 53.8%, Guaylupo 46.2%. Low confidence: **this model has no validation**, and its plausible-assumption range for Zaynukov is 46.7% to 63.3%.

| Route | Zaynukov | Guaylupo |
|---|---|---|
| Inside the distance | 21.2% | 32.2% |
| Decision | 32.7% | 14.0% |

Chance of a decision: 46.6%. Draws and no-contests are not modelled.

**Facts**
- ESPN lists a three-round bout at American Airlines Center, Dallas [S1]. UFC.com lists the same opponent for Jan. 16, the local date [S2].
- Zaynukov is 9-0 and 31 years old, with five KO/TKO wins and four decisions. His last four wins all went three rounds [S2][S3].
- Guaylupo is 12-0 and 22 years old [S23]. ESPN's bout log shows ten KO/TKO or retirement wins and two decisions [S4].
- I found detailed statistics for only three of their bouts [S4]:

| Bout | Sig. strikes for–against | Takedowns for / against | Control for–against | Knockdowns |
|---|---|---|---|---|
| Zaynukov v Rzepecki, 2026-07-25 | 74–16 | 2 of 6 / 1 of 7 | 54 s–302 s | none |
| Zaynukov v Caldas, 2025-10-08 (UTC) | 235–72 | 2 of 2 / none tried | 52 s–14 s | **Caldas 1** |
| Guaylupo v Connor, 2026-09-22 | 209–**265** | none tried / 0 of 3 | 32 s–13 s | Guaylupo 1 |

- Connor landed more strikes than Guaylupo, yet Guaylupo won 30-27 on all three cards [S5].
- Zaynukov had surgery in 2026 and was ruled out of a November card. On Nov. 12 he was reported to be back in training [S6][S7].

**Inference**
- *Finish hazards:* each rate is shrunk toward an assumed UFC rate of 0.023 finishes per minute, with a 60-minute weight. Regional minutes count 25%; Contender Series and UFC minutes count in full. I then scale by the opponent's record of never being finished. Guaylupo remains the likelier finisher.
- *Judges:* I give Zaynukov 70% of decisions. This is a judgement, based on his +221 strike margin over two bouts against Guaylupo's −56 in one.
- *Styles:* Guaylupo absorbed 17.7 significant strikes a minute against Connor, a poor profile against a volume striker.
- *Grappling and get-ups:* Rzepecki controlled Zaynukov for 302 seconds, his most visible weakness. Guaylupo tried no takedowns in his one measured bout, so he may not exploit it.
- *Layoff, camp, weight cut, durability:* no number, because I have no tested effect for any of them.

**Uncertainty:** I could not grade most of Guaylupo's regional opponents. The forecast rests on two assumptions: the regional weight and the decision share.

**Source conflicts:** UFC.com's page showed 0% takedown accuracy for Zaynukov, while ESPN's bout rows show 4 of 8; I use the bout rows. Gidstats' win-method breakdown adds up to 13 Guaylupo wins against its own 12-0 header [S23]; I use 12.

**Unanswered:** the exact surgery and medical clearance, weigh-in results, camp changes, referee and judges. Recheck in fight week.

**Props:** abstain.

## 2. Florida Panthers at Nashville Predators

Event ID `hockey:espn:401893042` (path `hockey/nhl`). Starts 2027-01-01T19:00Z.

**Agent / model / work:** specialist-stats (Sports Intelligence) / claude-opus-5-6 with `model/nhl.py` / schedule check, 5v5/PP/PK profile, opponent-adjusted xG, goalie mix, rest, overtime split

**Forecast:** Predators 51.9%, Panthers 48.1% (including overtime and shootout). 80% rating interval for the Predators: 48–55%. Baseline before cues: 51.9%.

| Predators in regulation | Overtime needed | Panthers in regulation | Predators if overtime |
|---|---|---|---|
| 39.4% | 24.7% | 35.9% | 50.4% |

Expected regulation goals: Predators 3.17, Panthers 3.05.

**Facts**
- ESPN and the NHL schedule agree on teams, venue and start [S8][S10].
- Line-up facts below come from [NHL.com projected line-ups](https://www.nhl.com/news/florida-panthers-nashville-predators-game-preview-january-1-2027), published and last revised 2026-12-31 20:33Z, unless marked.
- Mavrik Bourque (upper body) is out for Nashville. Ross Colton is day to day but practised. Jonah Gadjovich (neck) is out for Florida.
- Florida beat Nashville 3-2 in overtime on Dec. 28 and Buffalo 4-3 in a shootout on Dec. 30 (local dates). Nashville won 5-4 in a shootout at Tampa Bay on Dec. 29 [S8].
- Saros and Markstrom are listed first in goal; neither was confirmed.
- MoneyPuck rates per 60 minutes, games through Dec. 30 [S11]:

| Team | 5v5 xG for / against | 5v5 goals for / against | Power-play xG for | Penalty-kill xG against |
|---|---|---|---|---|
| Predators | 2.56 / 2.69 | 2.36 / 2.66 | 7.63 | 5.78 |
| Panthers | 2.49 / 2.37 | 2.53 / 2.24 | 9.78 | 6.98 |

**Inference**
- Florida has the better 5v5 defence and power-play chance rate. Nashville's penalty kill has conceded fewer goals than its chances suggest, and the xG-only model gives no credit for that. Home ice leaves the game near even.
- Assumed goalie start chances, with each goalie's shrunk saving effect against expected goals (positive is better): Juuse Saros 85% (+0.6%); Justus Annunen 15% (+0.5%); Jacob Markstrom 80% (+0.6%); Akira Schmid 20% (+0.4%).

**Uncertainty:** the NHL model's tested edge over the baseline is small. The goalie cue is not validated. Skater injuries get no separate adjustment; longer absences are partly in the ratings.

**Unanswered:** whether Colton plays, and both starting goalies.

**Props, puck line, player minutes:** abstain. Empty-net goals sit inside the xG totals and are not modelled separately, which matters most for a puck line.

## 3. Boston Bruins at Chicago Blackhawks

Event ID `hockey:espn:401893043` (path `hockey/nhl`). Starts 2027-01-01T20:00Z.

**Agent / model / work:** specialist-stats (Sports Intelligence) / claude-opus-5-6 with `model/nhl.py` / schedule check, 5v5/PP/PK profile, opponent-adjusted xG, goalie mix, rest, overtime split

**Forecast:** Blackhawks 44.7%, Bruins 55.3% (including overtime and shootout). 80% rating interval for the Blackhawks: 41–48%. Baseline before cues: 46.8%.

| Blackhawks in regulation | Overtime needed | Bruins in regulation | Blackhawks if overtime |
|---|---|---|---|
| 32.4% | 25.0% | 42.6% | 48.9% |

Expected regulation goals: Blackhawks 2.83, Bruins 3.18.

**Facts**
- ESPN and the NHL schedule agree on teams, venue and start [S8][S10].
- Line-up facts below come from [NHL.com projected line-ups](https://www.nhl.com/news/boston-bruins-chicago-blackhawks-game-preview-january-1-2027), published and last revised 2026-12-31 19:49Z, unless marked.
- Out for Chicago: Connor Bedard (shoulder) and Bowen Byram. Patrick Kane could return. Out for Boston: Elias Lindholm, Zadorov, Hampus Lindholm and Borgen.
- Boston's coach said DiPietro and Swayman would split the weekend, and that Swayman could return Saturday at Columbus after a cardiac issue. That points to DiPietro here without confirming him.
- NHL.com says Commesso "could start" for Chicago. Daily Faceoff lists Knight [S9].
- MoneyPuck rates per 60 minutes, games through Dec. 30 [S11]:

| Team | 5v5 xG for / against | 5v5 goals for / against | Power-play xG for | Penalty-kill xG against |
|---|---|---|---|---|
| Blackhawks | 2.18 / 2.76 | 1.92 / 3.04 | 6.57 | 7.71 |
| Bruins | 2.60 / 2.60 | 2.70 / 2.39 | 6.95 | 8.18 |

**Inference**
- Chicago has the weakest 5v5 attack of these ten teams. Boston's penalty kill is poor and three of its defensemen are out, which the team rating only partly reflects.
- Assumed goalie start chances, with each goalie's shrunk saving effect against expected goals (positive is better): Drew Commesso 50% (+1.3%); Spencer Knight 50% (-0.7%); Michael DiPietro 90% (+5.4%); Jeremy Swayman 10% (+2.3%).

**Uncertainty:** the NHL model's tested edge over the baseline is small. The goalie cue is not validated. Skater injuries get no separate adjustment; longer absences are partly in the ratings.

**Unanswered:** Chicago's goalie, and Kane's status.

**Props, puck line, player minutes:** abstain. Empty-net goals sit inside the xG totals and are not modelled separately, which matters most for a puck line.

## 4. New Jersey Devils at Anaheim Ducks

Event ID `hockey:espn:401893044` (path `hockey/nhl`). Starts 2027-01-01T21:00Z.

**Agent / model / work:** specialist-stats (Sports Intelligence) / claude-opus-5-6 with `model/nhl.py` / schedule check, 5v5/PP/PK profile, opponent-adjusted xG, goalie mix, rest, overtime split

**Forecast:** Ducks 41.7%, Devils 58.3% (including overtime and shootout). 80% rating interval for the Ducks: 38–46%. Baseline before cues: 42.8%.

| Ducks in regulation | Overtime needed | Devils in regulation | Ducks if overtime |
|---|---|---|---|
| 30.0% | 24.2% | 45.8% | 48.3% |

Expected regulation goals: Ducks 2.83, Devils 3.39.

**Facts**
- ESPN and the NHL schedule agree on teams, venue and start [S8][S10].
- Line-up facts below come from [NHL.com projected line-ups](https://www.nhl.com/news/new-jersey-devils-anaheim-ducks-game-preview-january-1-2027), published and last revised 2026-12-31 21:06Z, unless marked.
- Laurent Brossoit starts for Anaheim; Daily Faceoff also marks him confirmed [S9]. Ville Husso is out 4–6 weeks. Terry, Washe and Malott are out.
- New Jersey is without Pesce and Silaev. Luke Hughes is expected back. Hellebuyck is listed first in goal.
- New Jersey has lost its last five games [S8].
- MoneyPuck rates per 60 minutes, games through Dec. 30 [S11]:

| Team | 5v5 xG for / against | 5v5 goals for / against | Power-play xG for | Penalty-kill xG against |
|---|---|---|---|---|
| Ducks | 2.43 / 2.80 | 2.72 / 2.96 | 7.06 | 6.79 |
| Devils | 2.74 / 2.33 | 3.13 / 2.51 | 8.42 | 6.41 |

**Inference**
- New Jersey's share of 5v5 chances is second only to Minnesota's among these ten teams. The losing streak is already in the results and gets no extra penalty.
- Assumed goalie start chances, with each goalie's shrunk saving effect against expected goals (positive is better): Laurent Brossoit 98% (-1.2%); Lukas Dostal 2% (-4.5%); Connor Hellebuyck 85% (+1.7%); Jake Allen 15% (-2.7%).

**Uncertainty:** the NHL model's tested edge over the baseline is small. The goalie cue is not validated. Skater injuries get no separate adjustment; longer absences are partly in the ratings.

**Unanswered:** confirmation of Hellebuyck.

**Props, puck line, player minutes:** abstain. Empty-net goals sit inside the xG totals and are not modelled separately, which matters most for a puck line.

## 5. Philadelphia Flyers at San Jose Sharks

Event ID `hockey:espn:401893045` (path `hockey/nhl`). Starts 2027-01-01T21:00Z.

**Agent / model / work:** specialist-stats (Sports Intelligence) / claude-opus-5-6 with `model/nhl.py` / schedule check, 5v5/PP/PK profile, opponent-adjusted xG, goalie mix, rest, overtime split

**Forecast:** Sharks 45.7%, Flyers 54.3% (including overtime and shootout). 80% rating interval for the Sharks: 41–49%. Baseline before cues: 45.5%.

| Sharks in regulation | Overtime needed | Flyers in regulation | Sharks if overtime |
|---|---|---|---|
| 33.3% | 25.3% | 41.5% | 49.1% |

Expected regulation goals: Sharks 2.82, Flyers 3.11.

**Facts**
- ESPN and the NHL schedule agree on teams, venue and start [S8][S10].
- Line-up facts below come from [NHL.com projected line-ups](https://www.nhl.com/news/philadelphia-flyers-san-jose-sharks-game-preview-january-1-2027), published and last revised 2026-12-31 21:09Z, unless marked.
- San Jose: Celebrini missed practice for maintenance but is expected to play. Misa could return. Askarov (hand) is day to day and practised in full.
- Philadelphia: Tippett and Grebenkin are out. Woll is listed first in goal.
- Both teams last played on Dec. 29, local date [S8].
- MoneyPuck rates per 60 minutes, games through Dec. 30 [S11]:

| Team | 5v5 xG for / against | 5v5 goals for / against | Power-play xG for | Penalty-kill xG against |
|---|---|---|---|---|
| Sharks | 2.29 / 2.61 | 2.15 / 2.69 | 6.41 | 9.54 |
| Flyers | 2.32 / 2.61 | 2.15 / 2.54 | 7.54 | 6.40 |

**Inference**
- The sides are close at 5v5. San Jose's penalty kill is the weakest of these ten teams by expected goals.
- Assumed goalie start chances, with each goalie's shrunk saving effect against expected goals (positive is better): Alex Nedeljkovic 75% (+0.2%); Eric Comrie 25% (-1.1%); Joseph Woll 65% (-1.4%); Dan Vladar 35% (+0.8%).

**Uncertainty:** the NHL model's tested edge over the baseline is small. The goalie cue is not validated. Skater injuries get no separate adjustment; longer absences are partly in the ratings.

**Unanswered:** both goalies. Askarov has no start probability in the model; if he is activated, rerun it.

**Props, puck line, player minutes:** abstain. Empty-net goals sit inside the xG totals and are not modelled separately, which matters most for a puck line.

## 6. Minnesota Wild at Pittsburgh Penguins

Event ID `hockey:espn:401893046` (path `hockey/nhl`). Starts 2027-01-01T23:00Z.

**Agent / model / work:** specialist-stats (Sports Intelligence) / claude-opus-5-6 with `model/nhl.py` / schedule check, 5v5/PP/PK profile, opponent-adjusted xG, goalie mix, rest, overtime split

**Forecast:** Penguins 37.5%, Wild 62.5% (including overtime and shootout). 80% rating interval for the Penguins: 33–40%. Baseline before cues: 41.4%.

| Penguins in regulation | Overtime needed | Wild in regulation | Penguins if overtime |
|---|---|---|---|
| 26.3% | 23.7% | 50.0% | 47.3% |

Expected regulation goals: Penguins 2.64, Wild 3.49.

**Facts**
- ESPN and the NHL schedule agree on teams, venue and start [S8][S10].
- Line-up facts below come from [NHL.com projected line-ups](https://www.nhl.com/news/minnesota-wild-pittsburgh-penguins-game-preview-january-1-2027), published and last revised 2026-12-31 22:10Z, unless marked.
- Kaprizov will play for Minnesota. Trenin and Bogosian are out. Daily Faceoff marks Wallstedt confirmed in goal [S9].
- Pittsburgh lost 6-3 at Ottawa on Dec. 31 and is on a back-to-back. Silovs played, so Murashov is likely. Rakell, Chinakhov, Lizotte and Graves are out.
- Minnesota has been idle since Dec. 28 [S8].
- MoneyPuck rates per 60 minutes, games through Dec. 30 [S11]:

| Team | 5v5 xG for / against | 5v5 goals for / against | Power-play xG for | Penalty-kill xG against |
|---|---|---|---|---|
| Penguins | 2.66 / 2.61 | 2.51 / 3.10 | 5.96 | 7.98 |
| Wild | 2.63 / 2.12 | 2.71 / 1.97 | 8.16 | 7.02 |

**Inference**
- Minnesota has the best 5v5 defence of these ten teams. Pittsburgh's back-to-back costs 0.09 goals after shrinkage, a small and statistically uncertain effect.
- Assumed goalie start chances, with each goalie's shrunk saving effect against expected goals (positive is better): Sergei Murashov 85% (-2.5%); Arturs Silovs 15% (-5.0%); Jesper Wallstedt 98% (+3.0%); Filip Gustavsson 2% (-3.1%).

**Uncertainty:** the NHL model's tested edge over the baseline is small. The goalie cue is not validated. Skater injuries get no separate adjustment; longer absences are partly in the ratings.

**Unanswered:** confirmation of Murashov.

**Props, puck line, player minutes:** abstain. Empty-net goals sit inside the xG totals and are not modelled separately, which matters most for a puck line.

## 7. West Ham United at Bristol City

Event ID `soccer:espn:401879664` (path `soccer/eng.2`). Starts 2027-01-01T15:00Z. 90 minutes plus stoppage time.

**Agent / model / work:** specialist-stats (Sports Intelligence) / claude-opus-5-6 with `model/soccer.py` / fixture check, goals and shot-proxy Poisson model, line-up and rotation audit

**Forecast:** Bristol City 17.6%, draw 22.8%, West Ham United 59.5%. 80% rating intervals, same order: 12–25%, 19–26%, 48–69%.

Expected goals: Bristol City 0.95, West Ham United 1.92. Over 2.5 goals 54.7%; both teams score 52.8%. Likeliest scores (home first): 1-1 (10.9%), 0-2 (10.5%), 0-1 (10.4%).

**Facts**
- ESPN lists Ashton Gate at 15:00Z; Sports Mole independently gives 3:00pm [S8][S12].
- Bristol City appointed Aaron Ramsey as head coach on Dec. 30. This is his first match, and the interim coaches have returned to the under-21s [S13].
- Bristol City are second from bottom; West Ham are sixth [S12]. West Ham won the reverse fixture 2-0 on Dec. 12 [S8].
- Reported out: Yah, Pring, Twine and Tolaj for Bristol City [S12]; Bowen, Álvarez, Solomon and Austbø for West Ham [S12][S14].
- Both sides played on Dec. 26 and 29, so they have equal rest [S8].
- League record per match, computed from ESPN results and shots [S8]. The proxy is shots on target times last season's conversion rate; **it is not true xG**.

| Team | Matches | Goals for / against | Proxy for / against |
|---|---|---|---|
| Bristol City, season | 24 | 0.88 / 1.88 | 1.26 / 1.30 |
| Bristol City, last 8 | 8 | 0.62 / 2.38 | 1.12 / 1.72 |
| West Ham United, season | 24 | 2.00 / 1.21 | 1.93 / 1.03 |
| West Ham United, last 8 | 8 | 1.25 / 0.62 | 1.72 / 0.92 |

**Inference**
- West Ham lead on both results and shots. The reverse fixture is already in the ratings and is not counted again.
- *Set plays:* centre-back Mavropanos has eight league goals [S12], which suggests a set-piece threat. I have no set-play data to size it.
- *Rotation:* one preview expects three or four West Ham changes [S15]. Sports Mole predicts a different XI [S12].
- *New manager, keepers and pressing:* no adjustment. I have no tested effect and no evidence on Ramsey's first XI.

**Uncertainty:** West Ham came down from the Premier League, so their Championship rating rests on 24 matches and the interval is wide. A new coach also makes Bristol City's recent form less informative.

**Validation:** weak. Log loss was 1.074 against 1.083 for last season's outcome frequencies (207 matches).

**Unanswered:** both XIs, Ramsey's shape, and how many West Ham starters rest.

**Props:** abstain; confirmed line-ups were not out at the cutoff.

## 8. San Antonio Spurs at Washington Wizards

Event ID `basketball:espn:401910235` (path `basketball/nba`). Starts 2027-01-01T22:00Z.

**Agent / model / work:** specialist-stats (Sports Intelligence) / claude-opus-5-6 with `model/nba.py` / schedule and injury-report check, opponent-adjusted scoring, pace and efficiency, availability and back-to-back cues

**Forecast:** Wizards 14.8%, Spurs 85.2% (overtime included). 80% rating interval for the Wizards: 10–20%.

Expected margin: Spurs by 14.9, standard deviation 14.3. Expected score about Wizards 102, Spurs 116.

| Step, from the Wizards side | Margin | Win probability |
|---|---|---|
| Baseline | -11.6 | 20.2% |
| Availability cue | -4.2 | |
| Back-to-back cue | +0.9 | |
| Forecast | -14.9 | 14.8% |

**Facts**
- Washington lists Davis (not with team), Kyshawn George, Justin Champagnie, Vukcevic and Watkins out, with Sarr and Riley questionable. San Antonio had **not submitted** its report [S16].
- Fox and Keldon Johnson are out with hamstring strains [S17]. Wembanyama recently returned from an ankle sprain and was off the report for Charlotte [S18].
- San Antonio won in Charlotte on Dec. 31 and plays its third road game in four nights. Washington last played on Dec. 30 [S8].
- Season profile computed from ESPN box scores [S8]. Adjusted figures are points per game against an average opponent; positive is good for both:

| Team | Pace | Points per 100, for / against | Adjusted offence / defence | Back-to-back |
|---|---|---|---|---|
| Wizards | 100.1 | 108.0 / 114.2 | -2.2 / -2.4 | no |
| Spurs | 99.4 | 114.4 / 104.0 | +1.1 / +7.1 | yes |

- Minutes per team game over the last five. Brackets show my play probability where I set one:
  - Wizards: Trae Young 33, AJ Dybantsa 33, Alex Sarr 31 [50%], Bilal Coulibaly 24, Will Riley 23 [50%], Tre Johnson 21, Bub Carrington 17, Kyshawn George 14 [0%], Anthony Davis 13 [0%]
  - Spurs: Dylan Harper 32, Stephon Castle 32, Devin Vassell 31, Julian Champagnie 31, Victor Wembanyama 25 [75%], Tobias Harris 24, Carter Bryant 21, Luke Kornet 15, Ja'Kobi Gillespie 15

**Inference**
- Washington's absences cost more than San Antonio's. I give Wembanyama a 75% chance to play because of the back-to-back and the recent ankle injury; this is a judgement.

**Uncertainty:** play probabilities are my reading of listed statuses. The model does not say who absorbs vacated minutes or usage. Injuries move the expected margin but not the expected *total*, whose error SD is 18 points.

**Unanswered:** San Antonio's injury report, above all Wembanyama.

**Props:** abstain; rotations are unsettled.

## 9. Orlando Magic at Detroit Pistons

Event ID `basketball:espn:401910236` (path `basketball/nba`). Starts 2027-01-02T00:30Z.

**Agent / model / work:** specialist-stats (Sports Intelligence) / claude-opus-5-6 with `model/nba.py` / schedule and injury-report check, opponent-adjusted scoring, pace and efficiency, availability and back-to-back cues

**Forecast:** Pistons 63.6%, Magic 36.4% (overtime included). 80% rating interval for the Pistons: 53–75%.

Expected margin: Pistons by 4.9, standard deviation 13.9. Expected score about Pistons 109, Magic 104.

| Step, from the Pistons side | Margin | Win probability |
|---|---|---|
| Baseline | +3.3 | 59.3% |
| Availability cue | +0.7 | |
| Back-to-back cue | +0.9 | |
| Forecast | +4.9 | 63.6% |

**Facts**
- Detroit lists Cunningham, Collins, Prince and Onyenso out. Orlando had **not submitted** its report [S16].
- Banchero, Isaac and Franz Wagner are listed out of Orlando's latest games, and Bitadze is out for the season [S17].
- Orlando won in Indiana on Dec. 31 and is on a back-to-back. Detroit last played on Dec. 30 [S8].
- Season profile computed from ESPN box scores [S8]. Adjusted figures are points per game against an average opponent; positive is good for both:

| Team | Pace | Points per 100, for / against | Adjusted offence / defence | Back-to-back |
|---|---|---|---|---|
| Pistons | 98.8 | 111.8 / 108.1 | -0.9 / +4.0 | no |
| Magic | 98.1 | 110.6 / 109.3 | -2.8 / +3.9 | yes |

- Minutes per team game over the last five. Brackets show my play probability where I set one:
  - Pistons: Daniss Jenkins 31, Isaiah Joe 30, Duncan Robinson 29, Ausar Thompson 28, Kevin Huerter 27, Paul Reed 21, Ronald Holland II 18, Ebuka Okorie 16, John Collins 11 [0%]
  - Magic: Tristan da Silva 33, Anthony Black 33, Desmond Bane 32, Jalen Suggs 31, Wendell Carter Jr. 30, Nikola Vucevic 26, Kevin Porter Jr. 18, Jamal Cain 15, Jevon Carter 10

**Inference**
- Both teams are short of stars, so availability nearly cancels out. Rest adds a little for Detroit.

**Uncertainty:** play probabilities are my reading of listed statuses. The model does not say who absorbs vacated minutes or usage. Injuries move the expected margin but not the expected *total*, whose error SD is 18 points.

**Unanswered:** Orlando's report, especially Wagner (15% assumed) and Banchero (5% assumed).

**Props:** abstain; rotations are unsettled.

## 10. LA Clippers at Toronto Raptors

Event ID `basketball:espn:401910237` (path `basketball/nba`). Starts 2027-01-02T00:30Z.

**Agent / model / work:** specialist-stats (Sports Intelligence) / claude-opus-5-6 with `model/nba.py` / schedule and injury-report check, opponent-adjusted scoring, pace and efficiency, availability and back-to-back cues

**Forecast:** Raptors 66.8%, Clippers 33.2% (overtime included). 80% rating interval for the Raptors: 60–74%.

Expected margin: Raptors by 6.1, standard deviation 14.0. Expected score about Raptors 114, Clippers 108.

| Step, from the Raptors side | Margin | Win probability |
|---|---|---|
| Baseline | +6.4 | 67.9% |
| Availability cue | -1.2 | |
| Back-to-back cue | +0.9 | |
| Forecast | +6.1 | 66.8% |

**Facts**
- Toronto lists Barnes, Leonard and Jackson-Davis out, with Poeltl and Quickley questionable. The Clippers had **not submitted** their report [S16].
- Garland missed the three games from Dec. 26 to 29 (local dates), then played 28 minutes in Cleveland on Dec. 31 [S8]. Beal and Jordan Miller are out [S17].
- The Clippers are on a back-to-back and play their third road game in four nights [S8].
- Season profile computed from ESPN box scores [S8]. Adjusted figures are points per game against an average opponent; positive is good for both:

| Team | Pace | Points per 100, for / against | Adjusted offence / defence | Back-to-back |
|---|---|---|---|---|
| Raptors | 99.0 | 110.9 / 111.4 | -1.4 / +0.7 | no |
| Clippers | 101.0 | 107.4 / 115.0 | -2.7 / -3.2 | yes |

- Minutes per team game over the last five. Brackets show my play probability where I set one:
  - Raptors: RJ Barrett 34, Collin Murray-Boyles 30, Ja'Kobe Walter 29, Jamal Shead 26, Allen Graves 25, Immanuel Quickley 24 [50%], Jakob Poeltl 17 [50%], Alijah Martin 16, Jamison Battle 12
  - Clippers: Max Strus 29, Aaron Gordon 27, Kobe Sanders 26, Brandon Ingram 25, Brook Lopez 24, Gradey Dick 19, Keaton Wagler 18, Jalen Pickett 18, Yanic Konan Niederhauser 16

**Inference**
- Toronto's absences roughly offset its rest edge. Hachimura, Jones and Dunn have not appeared in the Clippers' last eight games, so I treat them as unavailable; I did not confirm why.

**Uncertainty:** play probabilities are my reading of listed statuses. The model does not say who absorbs vacated minutes or usage. Injuries move the expected margin but not the expected *total*, whose error SD is 18 points.

**Unanswered:** the Clippers' report. I set Garland at 50%.

**Props:** abstain; rotations are unsettled.

## 11. Philadelphia 76ers at Milwaukee Bucks

Event ID `basketball:espn:401910238` (path `basketball/nba`). Starts 2027-01-02T01:00Z.

**Agent / model / work:** specialist-stats (Sports Intelligence) / claude-opus-5-6 with `model/nba.py` / schedule and injury-report check, opponent-adjusted scoring, pace and efficiency, availability and back-to-back cues

**Forecast:** Bucks 21.1%, 76ers 78.9% (overtime included). 80% rating interval for the Bucks: 15–31%.

Expected margin: 76ers by 11.1, standard deviation 13.9. Expected score about Bucks 108, 76ers 120.

| Step, from the Bucks side | Margin | Win probability |
|---|---|---|
| Baseline | -6.5 | 32.0% |
| Availability cue | -3.8 | |
| Back-to-back cue | -0.9 | |
| Forecast | -11.1 | 21.1% |

**Facts**
- Philadelphia lists Edgecombe and Caldwell-Pope questionable and Hukporti out. Embiid, James and Brown are not listed. Milwaukee had **not submitted** its report [S16].
- Rollins, Kuzma and Jaquez are listed out of recent games, and Turner has a knee sprain [S17].
- Milwaukee lost in Atlanta on Dec. 31 and is on a back-to-back. Philadelphia last played on Dec. 30, in Phoenix [S8].
- Season profile computed from ESPN box scores [S8]. Adjusted figures are points per game against an average opponent; positive is good for both:

| Team | Pace | Points per 100, for / against | Adjusted offence / defence | Back-to-back |
|---|---|---|---|---|
| Bucks | 101.2 | 107.0 / 118.1 | -1.9 / -6.0 | yes |
| 76ers | 99.8 | 111.7 / 111.7 | -0.1 / -0.1 | no |

- Minutes per team game over the last five. Brackets show my play probability where I set one:
  - Bucks: Brayden Burries 33, Kel'el Ware 32, AJ Green 31, Pete Nance 21, Tyler Herro 20, Ousmane Dieng 19, Ryan Rollins 19 [30%], Nate Ament 18, Jericho Sims 14
  - 76ers: Tyrese Maxey 34, VJ Edgecombe 31 [50%], Jaylen Brown 25, Dominick Barlow 24, Anfernee Simons 23, Dean Wade 21, Kentavious Caldwell-Pope 18 [50%], Adem Bona 17, Joel Embiid 12

**Inference**
- Philadelphia's season rating understates a side with Embiid, James and Brown all available, so the cue favours it. James and Embiid each played only two of the last five games, so a late scratch would cut this edge.

**Uncertainty:** play probabilities are my reading of listed statuses. The model does not say who absorbs vacated minutes or usage. Injuries move the expected margin but not the expected *total*, whose error SD is 18 points.

**Unanswered:** Milwaukee's report, and any late rest decision for James or Embiid.

**Props:** abstain; rotations are unsettled.

## 12. Dallas Mavericks at Houston Rockets

Event ID `basketball:espn:401910239` (path `basketball/nba`). Starts 2027-01-02T01:30Z.

**Agent / model / work:** specialist-stats (Sports Intelligence) / claude-opus-5-6 with `model/nba.py` / schedule and injury-report check, opponent-adjusted scoring, pace and efficiency, availability and back-to-back cues

**Forecast:** Rockets 80.5%, Mavericks 19.5% (overtime included). 80% rating interval for the Rockets: 75–86%.

Expected margin: Rockets by 12.1, standard deviation 14.1. Expected score about Rockets 120, Mavericks 108.

| Step, from the Rockets side | Margin | Win probability |
|---|---|---|
| Baseline | +3.8 | 60.9% |
| Availability cue | +8.3 | |
| Back-to-back cue | +0.0 | |
| Forecast | +12.1 | 80.5% |

**Facts**
- Dallas lists Irving, Washington, Lively, Howard and Lawal out, and **Flagg, Gafford and Martin doubtful**. Houston lists Eason questionable and Phillips out [S16].
- Houston has lost three straight and last played on Dec. 30. Dallas last played on Dec. 29 [S8].
- Season profile computed from ESPN box scores [S8]. Adjusted figures are points per game against an average opponent; positive is good for both:

| Team | Pace | Points per 100, for / against | Adjusted offence / defence | Back-to-back |
|---|---|---|---|---|
| Rockets | 100.0 | 117.3 / 110.0 | +3.7 / +1.8 | no |
| Mavericks | 99.9 | 114.1 / 111.1 | +2.0 / +0.8 | no |

- Minutes per team game over the last five. Brackets show my play probability where I set one:
  - Rockets: Alperen Sengun 36, Amen Thompson 34, Kevin Durant 27, Fred VanVleet 24, Marcus Smart 23, Jabari Smith Jr. 22, Reed Sheppard 21, Tari Eason 16 [50%], Bogdan Bogdanovic 9
  - Mavericks: Cooper Flagg 37 [20%], Morez Johnson Jr. 31, Daniel Gafford 31 [20%], Zaccharie Risacher 29, Caleb Martin 28 [20%], Santi Aldama 25, Max Christie 21, Naji Marshall 15, Walter Clayton Jr. 13

**Inference**
- This is the slate's biggest injury swing, at 8.3 points. Without it, Houston is a modest favourite. I give each doubtful player a 20% chance.

**Uncertainty:** play probabilities are my reading of listed statuses. The model does not say who absorbs vacated minutes or usage. Injuries move the expected margin but not the expected *total*, whose error SD is 18 points.

**Unanswered:** Flagg's final status. If he plays, move well back toward the baseline.

**Props:** abstain; rotations are unsettled.

## 13. Boston Celtics at Utah Jazz

Event ID `basketball:espn:401910240` (path `basketball/nba`). Starts 2027-01-02T02:30Z.

**Agent / model / work:** specialist-stats (Sports Intelligence) / claude-opus-5-6 with `model/nba.py` / schedule and injury-report check, opponent-adjusted scoring, pace and efficiency, availability and back-to-back cues

**Forecast:** Jazz 20.0%, Celtics 80.0% (overtime included). 80% rating interval for the Jazz: 15–29%.

Expected margin: Celtics by 11.8, standard deviation 14.1. Expected score about Jazz 105, Celtics 117.

| Step, from the Jazz side | Margin | Win probability |
|---|---|---|
| Baseline | -11.0 | 21.4% |
| Availability cue | -0.8 | |
| Back-to-back cue | +0.0 | |
| Forecast | -11.8 | 20.0% |

**Facts**
- Utah lists Bailey, Green, Hayes, Nurkic and Peterson out. Boston lists **Tatum and Robinson questionable (rest)** and Carter doubtful [S16].
- Both teams last played on Dec. 30 [S8].
- Season profile computed from ESPN box scores [S8]. Adjusted figures are points per game against an average opponent; positive is good for both:

| Team | Pace | Points per 100, for / against | Adjusted offence / defence | Back-to-back |
|---|---|---|---|---|
| Jazz | 102.3 | 108.7 / 114.1 | +0.4 / -3.9 | no |
| Celtics | 99.3 | 114.5 / 103.9 | +1.6 / +7.2 | no |

- Minutes per team game over the last five. Brackets show my play probability where I set one:
  - Jazz: Lauri Markkanen 37, Keyonte George 37, Ace Bailey 32 [0%], Svi Mykhailiuk 24, Jaren Jackson Jr. 21, Jaxson Hayes 20 [0%], Brice Sensabaugh 19, Cam Thomas 17, Josh Okogie 14
  - Celtics: Jayson Tatum 35 [50%], Paul George 34, Derrick White 32, Payton Pritchard 31, Baylor Scheierman 21, Mitchell Robinson 21 [50%], Neemias Queta 20, Sam Hauser 16, Jordan Walsh 16

**Inference**
- Utah's absences and the chance that Tatum rests roughly cancel out. Boston's defence drives the gap.

**Uncertainty:** play probabilities are my reading of listed statuses. The model does not say who absorbs vacated minutes or usage. Injuries move the expected margin but not the expected *total*, whose error SD is 18 points.

**Unanswered:** Tatum's status.

**Props:** abstain; rotations are unsettled.

## 14. Everton at Leeds United

Event ID `soccer:espn:401879182` (path `soccer/eng.1`). Starts 2027-01-01T20:00Z. 90 minutes plus stoppage time.

**Agent / model / work:** specialist-stats (Sports Intelligence) / claude-opus-5-6 with `model/soccer.py` / fixture check, goals and shot-proxy Poisson model, line-up and rotation audit

**Forecast:** Leeds United 44.7%, draw 28.0%, Everton 27.3%. 80% rating intervals, same order: 40–50%, 26–30%, 23–31%.

Expected goals: Leeds United 1.41, Everton 1.04. Over 2.5 goals 44.4%; both teams score 49.6%. Likeliest scores (home first): 1-1 (13.3%), 1-0 (11.5%), 0-0 (9.2%).

**Facts**
- ESPN lists Elland Road at 20:00Z; the Premier League gives 8pm GMT [S8][S19].
- Leeds: Aaronson (foot) and Joseph (knee) are out. Rodon, Okafor, Longstaff, Gudmundsson and Stach are being assessed before a third game in seven days [S20].
- Everton: Grealish is back after being ineligible against Manchester City, Armstrong is fit, and Nørgaard is the likely sole absentee [S19].
- Both played on Dec. 26 and 29. Leeds won 5-0 at Hull; Everton drew 0-0 with Manchester City [S8].
- League record per match, computed from ESPN results and shots [S8]. The proxy is shots on target times last season's conversion rate; **it is not true xG**.

| Team | Matches | Goals for / against | Proxy for / against |
|---|---|---|---|
| Leeds United, season | 18 | 1.50 / 0.78 | 1.33 / 1.28 |
| Leeds United, last 8 | 8 | 2.12 / 0.75 | 1.48 / 1.11 |
| Everton, season | 18 | 1.00 / 1.39 | 1.39 / 1.40 |
| Everton, last 8 | 8 | 0.75 / 1.88 | 1.07 / 1.52 |

**Inference**
- Leeds are favourites mainly on results and home advantage. They have conceded far fewer goals than the shot proxy suggests, which warns of regression.
- Everton's last eight matches are worse than their season on both goals and proxy. They are already in the ratings, so I add no form penalty.
- *Keepers, press, set plays:* Trafford and Pickford are predicted to start [S21]. I have no tested data on any of these, so no adjustment.
- *Rotation:* Leeds have more named doubts than Everton. That leans slightly against the headline number, but I cannot size it.

**Uncertainty:** Leeds' defensive record could be skill or luck, and the proxy ignores chance quality.

**Validation:** moderate. Log loss was 1.037 against 1.079 for last season's outcome frequencies (140 matches).

**Unanswered:** both XIs, and whether Okafor, Rodon and Stach start.

**Props:** abstain; confirmed line-ups were not out at the cutoff.

## Sources

Seen times are UTC on 2027-01-01. "n/s" means the source gave no time. Live feeds are revised continuously. Repeated wire copies were dropped.

| ID | Source | Type | Published / revised | Seen |
|---|---|---|---|---|
| S1 | [ESPN UFC scoreboard](https://site.api.espn.com/apis/site/v2/sports/mma/ufc/scoreboard?dates=20270116-20270118) | Independent data | live feed | 03:30 |
| S2 | [UFC.com: Magomed Zaynukov](https://www.ufc.com/athlete/magomed-zaynukov) | Official | n/s | 03:29–03:30 |
| S3 | [ESPN: Magomed Zaynukov](https://www.espn.com/mma/fighter/_/id/5311034) | Independent | n/s | 03:29–03:30 |
| S4 | ESPN bout logs: [Zaynukov](https://sports.core.api.espn.com/v2/sports/mma/athletes/5311034/eventlog?limit=40), [Guaylupo](https://sports.core.api.espn.com/v2/sports/mma/athletes/5369736/eventlog?limit=40) | Independent data | live feed | 03:33 |
| S5 | [Trome: Guaylupo v Connor](https://trome.com/deportes/ufc/peruano-piero-guaylupo-le-propino-una-paliza-al-ingles-callum-connor-en-el-dana-whites-contender-series-dcws-noticia/) | Independent | rev. 2026-09-22, 9:11 pm local | 03:30 |
| S6 | [AgentMMA: out of UFC Qatar](https://agentmma.com/news/90802-magomed-zaynukov-ruled-out-of-ufc-qatar-with-injury-won-t-fight-until-2027) | Independent, secondary | 2026-09-28, 3:56 PM (zone n/s) | 03:34 |
| S7 | [Yahoo Sports: returns at UFC Dallas](https://sports.yahoo.com/articles/john-pork-magomed-zaynukov-returns-130000511.html) | Independent | 2026-11-12 | 03:34 |
| S8 | ESPN scoreboards, event files and box scores: [NHL](https://site.api.espn.com/apis/site/v2/sports/hockey/nhl/scoreboard?dates=202612), [NBA](https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard?dates=202612), [Premier League](https://site.api.espn.com/apis/site/v2/sports/soccer/eng.1/scoreboard?dates=202612), [Championship](https://site.api.espn.com/apis/site/v2/sports/soccer/eng.2/scoreboard?dates=202612) | Independent data | live feed | 03:28–03:31 |
| S9 | [Daily Faceoff starting goalies](https://www.dailyfaceoff.com/starting-goalies/2027-01-01) | Independent | Wallstedt 2026-12-31T16:41Z; Brossoit 2026-12-31T19:55Z | 03:30 |
| S10 | [NHL schedule](https://api-web.nhle.com/v1/schedule/2027-01-01) | Official | live feed | 03:30 |
| S11 | MoneyPuck [game-by-game teams](https://moneypuck.com/moneypuck/playerData/careers/gameByGame/all_teams.csv) and [goalies](https://moneypuck.com/moneypuck/playerData/seasonSummary/2026/regular/goalies.csv) | Independent data | latest game 2026-12-30 | 03:31 |
| S12 | [Sports Mole: Bristol City v West Ham](https://www.sportsmole.co.uk/football/bristol-city/preview/bristol-city-vs-west-ham-prediction-team-news-lineups_612092.html) | Independent | 2026-12-30 12:59; rev. 2026-12-31 16:52 | 03:30 |
| S13 | [Bristol City: Ramsey appointed](https://www.bcfc.co.uk/city-men-news/ramsey-appointed-head-coach/) | Official | 2026-12-30 | 03:31 |
| S14 | [dave.sport: West Ham injuries](https://dave.sport/news/west-ham-injury-update-bowen/) | Independent | 2026-12-31 18:24 | 03:34 |
| S15 | [The West Ham Way: predicted XI](https://www.thewesthamway.com/2026/12/31/lots-of-changes-predicted-west-ham-lineup-vs-bristol-city/) | Independent, fan site | 2026-12-31 16:36 | 03:36 |
| S16 | [NBA injury report, 10:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-31_10_30PM.pdf) | Official | 2027-01-01T03:30Z | 03:37 |
| S17 | [ESPN NBA injuries](https://www.espn.com/nba/injuries) (read through its data feed) | Independent | feed stamped 03:29Z | 03:30 |
| S18 | [Yahoo Sports: Wembanyama update](https://sports.yahoo.com/nba/articles/spurs-announce-victor-wembanyama-injury-033721486.html), [Heavy: Dec. 31 Spurs report](https://heavy.com/sports/nba/san-antonio-spurs/injury-report-vs-hornets-december-31) | Independent; search extracts only | n/s | 03:39–03:40 |
| S19 | [Premier League: Everton team news](https://www.premierleague.com/en/news/4814880/everton-team-news-for-2027-opener-at-leeds) | Official | 2026-12-31 | 03:36 |
| S20 | [Fantasy Football Scout: team news](https://www.fantasyfootballscout.co.uk/2026/12/31/fpl-gameweek-19-team-news-thursdays-live-injury-updates) | Independent | 2026-12-31 | 03:36 |
| S21 | [Sports Mole: Leeds v Everton](https://www.sportsmole.co.uk/football/leeds-united/top-four-race/preview/leeds-vs-everton-prediction-team-news-lineups_612101.html) | Independent | 2026-12-30 15:10; rev. 2026-12-31 16:58 | 03:30 |
| S22 | [Open-Meteo forecast](https://api.open-meteo.com/v1/forecast?latitude=51.44,53.78&longitude=-2.62,-1.57&hourly=temperature_2m,precipitation,wind_speed_10m,wind_gusts_10m&start_date=2027-01-01&end_date=2027-01-01) | Independent data | live feed | 03:37 |
| S23 | [Gidstats: Zaynukov v Guaylupo](https://gidstats.com/events/ufc_fight_night-2027-01-17/magomed_zaynukov_vs_piero_guaylupo.html) | Independent | n/s | 03:29–03:30 |

The NHL.com line-up pages are official and linked in events 2–6. All were seen at 03:30Z.

**Other source conflicts:** Sports Mole calls Nørgaard's injury a calf problem; the Premier League reports Achilles surgery, and I follow the league. ESPN's direct event file for event 1 returned a 404 error, so I verified that bout through the card listing [S1].

**Reproducing the numbers:** the code and my assumed play and start probabilities are in `model/`. Machine-readable forecasts are in `forecasts.json`.
