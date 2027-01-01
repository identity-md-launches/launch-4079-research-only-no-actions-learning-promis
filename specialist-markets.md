# IMD PICKS | Market intelligence for 14 events

**Evidence frozen 2027-01-01 03:47:12 UTC.** First scheduled start 15:00 UTC, Bristol City against West Ham. Research only. The [statistical report](specialist-stats.md) and [forecast data](forecasts.json) supply the 03:41 UTC baseline, IDs, news and uncertainty in event order. [Machine-readable results](report.json) preserve the underlying probabilities.

**Three events had a time-bounded public price comparison.** On the other eleven, only model probabilities survived verification. No independent same-term move was established. Among priced spreads, Boston −7.5 showed the largest gap, 10.9 percentage points. Boston's projected lead of 11.8 would have to shrink by 4.3 points to center the model on that line. Tatum and Robinson remained questionable. A large modeled return on Milwaukee is especially fragile because the team had yet to file and a 1 percentage point change in win probability changes estimated net return by 6.25 points.

## Evidence and timing

The [Bovada NBA feed](https://www.bovada.lv/services/sports/event/v2/events/A/description/basketball/nba) served the three matched games on the [US-facing site with state exclusions](https://www.bovada.lv/help/common-faq/which-countries-are-restricted). At 03:45:56 UTC its HTTP age was 576 seconds against a 600-second lifetime, implying a cache origin around 03:36:20. The displayed games matched both teams and start times, with event status U, live false, and O on every included market and both outcomes. I interpret these as open pregame displays. Account acceptance and state-specific availability are unknown.

The [03:30 NBA report](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-31_10_30PM.pdf) preceded that cache origin. All nine page content streams matched the [03:45 edition](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-31_10_45PM.pdf) after normalizing the clock label. Event last-modified times were earlier still, 02:11:14 for 35392421 (#11), 00:04:24 for 35392240 (#12) and 00:52:19 for 35393204 (#13), all Jan 1 UTC. These are event metadata, insufficient to date any individual repricing or infer a response to news.

The 03:46:14 read repeated the same cached body. An attempted refresh at 03:46:26 returned HTTP 403. **The table describes only the in-lifetime observation at 03:45:56.** No later availability is asserted. Alternate handicaps, suspended entries and repeated copies cannot establish movement.

## Outcomes and comparable terms

The first probability column includes OT and shootouts where applicable, 90 minutes plus stoppage for football and a decisive outcome for MMA. H/X/A means home, tied, away. The comparison column uses fixed research thresholds for consistency across fixtures. Only the subsequent price table identifies quoted lines. News comes from the matching numbered sections of the stats report, including [goalie evidence](https://www.dailyfaceoff.com/starting-goalies/2027-01-01) and [Everton availability](https://www.premierleague.com/en/news/4814880/everton-team-news-for-2027-opener-at-leeds). Rounding can leave 0.1 point discrepancies.

| Event | ID and start UTC | Model result | Other model probabilities and means | News or uncertainty |
|---|---|---|---|---|
| 1. Magomed Zaynukov vs Piero Guaylupo | mma:espn:401936038<br>2027-01-17T01:00Z | Zaynukov 53.8% · Guaylupo 46.2% | Finish by Zaynukov / Guaylupo 21.2% / 32.2%. Decision by same order 32.7% / 14.0%. | Return from injury and sparse observations widen the Zaynukov range to 46.7–63.3%. |
| 2. Florida Panthers at Nashville Predators | hockey:espn:401893042<br>2027-01-01T19:00Z | Predators 51.9% · Panthers 48.1% | 60 min H/X/A 39.4% / 24.7% / 35.9%. Full game home −1.5 / over 6.5 25.6% / 49.0% | Neither Saros nor Markstrom confirmed in the stats review. |
| 3. Boston Bruins at Chicago Blackhawks | hockey:espn:401893043<br>2027-01-01T20:00Z | Blackhawks 44.7% · Bruins 55.3% | 60 min H/X/A 32.4% / 25.0% / 42.6%. Full game home −1.5 / over 6.5 19.8% / 45.6% | Chicago missing Bedard and Byram. Kane’s return uncertain. |
| 4. New Jersey Devils at Anaheim Ducks | hockey:espn:401893044<br>2027-01-01T21:00Z | Ducks 41.7% · Devils 58.3% | 60 min H/X/A 30.0% / 24.2% / 45.8%. Full game home −1.5 / over 6.5 18.0% / 48.8% | Brossoit confirmed for Anaheim, Husso out. |
| 5. Philadelphia Flyers at San Jose Sharks | hockey:espn:401893045<br>2027-01-01T21:00Z | Sharks 45.7% · Flyers 54.3% | 60 min H/X/A 33.3% / 25.3% / 41.5%. Full game home −1.5 / over 6.5 20.2% / 44.3% | Woll versus Vladar still matters for Philadelphia’s defensive projection. |
| 6. Minnesota Wild at Pittsburgh Penguins | hockey:espn:401893046<br>2027-01-01T23:00Z | Penguins 37.5% · Wild 62.5% | 60 min H/X/A 26.3% / 23.7% / 50.0%. Full game home −1.5 / over 6.5 15.0% / 47.1% | Wallstedt confirmed for Minnesota. Pittsburgh on consecutive days. |
| 7. West Ham United at Bristol City | soccer:espn:401879664<br>2027-01-01T15:00Z | Bristol City 17.6% · Draw 22.8% · West Ham United 59.5% | Over 2.5 / both score 54.7% / 52.8%. Away draw-no-bet win given decisive result 77.2% | Bowen reported out. Bristol City’s coaching change adds uncertainty. |
| 8. San Antonio Spurs at Washington Wizards | basketball:espn:401910235<br>2027-01-01T22:00Z | Wizards 14.8% · Spurs 85.2% | Home margin -14.9, total 218.2. Home −5.5 cover 7.7% | Spurs filing missing. Sarr and Riley questionable for Washington. |
| 9. Orlando Magic at Detroit Pistons | basketball:espn:401910236<br>2027-01-02T00:30Z | Pistons 63.6% · Magic 36.4% | Home margin +4.9, total 212.3. Home −5.5 cover 48.3% | Orlando filing missing. Detroit lists Cunningham out. |
| 10. LA Clippers at Toronto Raptors | basketball:espn:401910237<br>2027-01-02T00:30Z | Raptors 66.8% · Clippers 33.2% | Home margin +6.1, total 222.3. Home −5.5 cover 51.7% | Clippers filing missing. Poeltl and Quickley questionable for Toronto. |
| 11. Philadelphia 76ers at Milwaukee Bucks | basketball:espn:401910238<br>2027-01-02T01:00Z | Bucks 21.1% · 76ers 78.9% | Home margin -11.1, total 228.1. Home −5.5 cover 11.6% | Milwaukee filing missing. Edgecombe and Caldwell-Pope questionable. |
| 12. Dallas Mavericks at Houston Rockets | basketball:espn:401910239<br>2027-01-02T01:30Z | Rockets 80.5% · Mavericks 19.5% | Home margin +12.1, total 227.1. Home −5.5 cover 68.0% | Flagg, Gafford and Martin doubtful. Availability adds 8.3 points to Houston’s modeled margin. |
| 13. Boston Celtics at Utah Jazz | basketball:espn:401910240<br>2027-01-02T02:30Z | Jazz 20.0% · Celtics 80.0% | Home margin -11.8, total 222.7. Home −5.5 cover 11.0% | Tatum and Robinson questionable for rest. |
| 14. Everton at Leeds United | soccer:espn:401879182<br>2027-01-01T20:00Z | Leeds United 44.7% · Draw 28.0% · Everton 27.3% | Over 2.5 / both score 44.4% / 49.6%. Away draw-no-bet win given decisive result 37.9% | Grealish available again. Nørgaard expected out. |

## Same-book comparisons

Full game including OT, decimal odds in selection order. The last column gives the model for the first outcome and its gap to proportional no-vig in percentage points, or the projected score mean. EV pairs are model-implied net fractions expressed as percentages at the observation, conditional on the game having action. No payout forecast is made for a void game.

| # | Terms | Decimal | Margin | Proportional | Power | Model comparison |
|---|---|---|---:|---|---|---|
| 11 | Moneyline Philadelphia 76ers  / Milwaukee Bucks  | 1.125 / 6.250 | 4.89% | 84.7% / 15.3% | 87.5% / 12.5% | 78.9% (-5.8 pp) · EV -11.2% / 31.9% |
| 11 | Total Over 224.5 / Under 224.5 | 1.909091 / 1.909091 | 4.76% | 50.0% / 50.0% | 50.0% / 50.0% | Mean 228.1 |
| 11 | Point Spread Philadelphia 76ers -11.5 / Milwaukee Bucks 11.5 | 1.909091 / 1.909091 | 4.76% | 50.0% / 50.0% | 50.0% / 50.0% | 48.9% (-1.1 pp) · EV -6.7% / -2.4% |
| 12 | Moneyline Dallas Mavericks  / Houston Rockets  | 6.750 / 1.111111 | 4.81% | 14.1% / 85.9% | 11.3% / 88.7% | 19.5% (+5.4 pp) · EV 31.6% / -10.6% |
| 12 | Point Spread Dallas Mavericks 15.0 / Houston Rockets -15.0 | 1.870 / 1.952381 | 4.70% | 51.1% / 48.9% | 51.2% / 48.8% | 58.4% (+7.3 pp), push 2.8% · EV 8.9% / -18.2% |
| 12 | Total Over 221.0 / Under 221.0 | 1.909091 / 1.909091 | 4.76% | 50.0% / 50.0% | 50.0% / 50.0% | Mean 227.1 |
| 12 | Total Points - Dallas Mavericks Over 103.0 / Under 103.0 | 1.870 / 1.870 | 6.95% | 50.0% / 50.0% | 50.0% / 50.0% | Mean 107.5 |
| 12 | Total Points - Houston Rockets Over 118.0 / Under 118.0 | 1.870 / 1.870 | 6.95% | 50.0% / 50.0% | 50.0% / 50.0% | Mean 119.6 |
| 13 | Moneyline Boston Celtics  / Utah Jazz  | 1.3125 / 3.600 | 3.97% | 73.3% / 26.7% | 74.7% / 25.3% | 80.0% (+6.7 pp) · EV 5.0% / -28.0% |
| 13 | Point Spread Boston Celtics -7.5 / Utah Jazz 7.5 | 1.870 / 1.952381 | 4.70% | 51.1% / 48.9% | 51.2% / 48.8% | 62.0% (+10.9 pp) · EV 15.9% / -25.8% |
| 13 | Total Over 224.5 / Under 224.5 | 1.909091 / 1.909091 | 4.76% | 50.0% / 50.0% | 50.0% / 50.0% | Mean 222.7 |
| 13 | Total Points - Boston Celtics Over 116.0 / Under 116.0 | 1.870 / 1.870 | 6.95% | 50.0% / 50.0% | 50.0% / 50.0% | Mean 117.3 |
| 13 | Total Points - Utah Jazz Over 108.5 / Under 108.5 | 1.870 / 1.870 | 6.95% | 50.0% / 50.0% | 50.0% / 50.0% | Mean 105.4 |

**Interpretation.** Philadelphia's win probability sits below both market estimates, while the spread is within 1.1 points of the proportional estimate. Dallas's team mean exceeds its line by 4.5 points, accounting for most of the 6.1-point gap on the game total. Houston's modeled lead includes an 8.3-point availability adjustment. The power approach shifts Houston from 85.9% to 88.7%, amplifying the difference from the model's 80.5%. Neither a scoring mean nor a lineup assumption determines the probability of crossing a total.

## How probabilities and refunds were handled

- Each price row is a separate exhaustive two-way pair on decisive settlement. For decimal d, set q = 1/d and S = sum(q). Margin = S − 1, proportional probability = q/S. Power probabilities are q raised to a common k solved so they sum to one. Refundable lines condition these probabilities on no push. No normalization across alternate lines, overlapping outcomes or top-k lists.
- For probabilities conditional on action, EV = (win + halfWin/2) × (d − 1) − loss − halfLoss/2. Push contributes zero. There were no verified quarter lines. For Dallas +15 the normal margin model allocates the interval 14.5 to 15.5 to a push. Its conditional cover probability excludes that mass and its EV restores the non-push weight. Team and game totals lack a fitted score distribution, so EV is omitted.
- NBA spreads use the [stats margin model](model/nba.py) with published rounded mean and standard deviation, treating half points as integer score boundaries. The cover extension has no separate validation. NHL comparisons approximate the [regulation model](model/nhl.py) with independent Poisson goals at published rates, rescaling diagonal and off-diagonal mass to the supplied tie and non-tie probabilities. A regulation tie adds one final goal and can never produce a two-goal win. Football draw-no-bet divides away wins by home plus away wins. A draw refunds the stake under this modeled term.
- Zaynukov leads overall but Guaylupo has the higher finish probability. The [MMA model](model/mma.py) gives 46.6% aggregate decision probability. Its finish buckets cannot separate KO, submission or DQ, and a technical decision can differ from reaching the scheduled end. No exact method or round EV follows.

## Settlement and remaining gaps

These are Bovada rules reviewed for the comparison, with no transfer of terms to other operators.

- [Basketball](https://www.bovada.lv/help/common-faq/basketball-betting-rules) counts OT for these full games, requires 43 minutes for NBA official status and grades postponed regular-season games no action. Quarter markets exclude OT. [General rules](https://www.bovada.lv/help/sports-faq/general-betting-rules) return the stake on exact spreads or totals. An injury after game start generally leaves player props in force. No matched player line with confirmed participation and DNP terms was verified. Play probabilities in the stats file measure availability alone.
- [Hockey](https://static.bovada.lv/help/common-faq/hockey-betting-rules) uses 55 minutes for official status and includes OT in whole-game markets, adding one goal to the shootout winner. A 60-minute draw is a distinct result. Goalie assumptions cannot settle starter-specific props.
- [Soccer](https://www.bovada.lv/help/common-faq/soccer-betting-rules) includes stoppage time and excludes extra time by default. Abandonment before 90 minutes generally means no action subject to resumption within 24 hours of scheduled start or already determined outcomes. The three-way draw wins outright. Starting elevens and scorer participation terms remained unresolved.
- [MMA](https://www.bovada.lv/help/common-faq/boxing-mma-betting-rules) starts at the first bell. A two-way draw is no action, a three-way draw wins the draw selection. No contest voids unsettled outcomes. A changed round count voids method markets but leaves winner bets standing. Bout completion and replacement risk remain unresolved.

**Coverage limits.** At 03:45:25 UTC direct Bovada [NHL](https://www.bovada.lv/services/sports/event/v2/events/A/description/hockey/nhl), [England](https://www.bovada.lv/services/sports/event/v2/events/A/description/soccer/england) and [MMA](https://www.bovada.lv/services/sports/event/v2/events/A/description/ufc-mma) requests returned 403. Games 8–10 were absent from the retrieved NBA body. Betfair Sportsbook pages for [Florida](https://www.betfair.com/betting/ice-hockey/nhl/florida-panthers-nashville-predators/e-36479809), [Philadelphia hockey](https://www.betfair.com/betting/ice-hockey/nhl/philadelphia-flyers-san-jose-sharks/e-36479808), [Bristol City](https://www.betfair.com/betting/football/english-sky-bet-championship/bristol-city-v-west-ham/e-36474112) and [Leeds](https://www.betfair.com/betting/football/english-premier-league/leeds-v-everton/e-36475492) showed market categories in indexed copies without sufficient active regional quote timing. Their prices were excluded. Missing evidence leaves availability unknown.
