# Team preparation guide | Test Cricket Analytics

## The project in one minute

We asked how men's Test cricket changed from 1877 to March 2024 and what distinguishes situations in which teams won, lost or drew. A scorecard records a result, but also the individual performances and sequence of dismissals behind it. We connected those levels to explain changes in scoring, compare players with contemporaries and describe match situations. The unit behind each number matters. A match has one result but can have dozens of batter entries. The archive covers 2,537 match starts. The last match ended on 3 April 2024.

## Follow a match before reading a chart

Two teams of eleven take turns batting and bowling. A batter adds runs by running between the wickets or hitting a boundary (usually four or six). The fielding side tries to dismiss batters. A catch or bowled dismissal credits the bowler with a wicket. A run-out costs the batting side a wicket without crediting the bowler. Extras add to the team score. Some extras, such as byes, are not charged to the bowler.

An innings is one team's turn. At 120/3 it has scored 120 and lost three batters. Two bat together, so ten wickets usually end the innings. A captain may declare early. A batter still in is **not out**. A duck is a real dismissal for zero. Someone who did not bat (DNB) has no score at all. A century is 100 runs by one batter, while a century stand is 100 together. Openers start the innings, middle-order players follow, and the tail comprises the later batters.

Each side can bat twice. Usually the order is A, B, A, B, but a follow-on can send B in again. Suppose A makes 300, B makes 200 and A declares at 149 in its second innings. A led by 100 after each side's first innings. B now needs 250 to win. If it finishes all out on 249 the totals are level and the match is tied. If time expires at 220/6 the match is drawn. If A leads by more than B can erase even after B bats twice, A can win by an innings. This explains why so many matches have no fourth innings.

## Six views of the same game

All filenames below are in `dataset/raw/`. Match ID links scorecards to dates, participants and results. Player IDs link entries to profiles. Within matches the team and played innings identify the correct scorecard.

| File | What one row tells us | Where interpretation goes wrong |
|---|---|---|
| test_matches_data.csv | One Test, its sides, venue, result and official innings totals | Team1 batted first. It need not be at home. A blank innings slot need not be a played zero. |
| players_info.csv | One profile with identity, birth and style information | Names can coincide. Profile presence alone does not establish Test participation. Style or birth information may be absent. |
| test_batting_card.csv | One listed batter in a team innings, with runs, dismissal and sometimes balls and boundaries | Includes DNB. Older ball counts are selective. |
| test_bowling_card.csv | One bowler's combined figures in a team innings | May span several spells. Historical overs could contain different numbers of legal balls. |
| test_fow_card.csv | A recorded departure and the team score at that point | Retirement need not mean dismissal. Event order and terminal scores need checking. |
| test_partnership_card.csv | One recorded stand between two batters | Includes extras and can end without a wicket. Stand totals can disagree with official scores. |

## Who did what, and how the pieces fit

Read this sequence as a dependency chain. All eight files are in `notebooks/`. The date lookup goes into `dataset/data/`, owner tables into `dataset/cleaned/`, analytical comparisons into `dataset/analysis/` and visual outputs into `figures/`.

1. **Kaif**, `match_lookup.ipynb`, supplied a common match-to-date key so every owner used the same decades.
2. **Hamza**, `matches_players.ipynb`, studied changing match volume, draw frequency, calendar duration, toss decisions and outcomes, home advantage and leading teams by era. He used participation records to study debut ages and batting handedness. A long calendar span may include non-playing days. A toss win and a match win are separate events. His reductions summarize decades, teams within decades and debut cohorts.
3. **Kaif**, `batting_clean.ipynb`, distinguished participation from a scorecard listing, standardized dismissals and retained genuine exceptional scores. Missing balls, fours and sixes remain unknown. A recorded zero strike rate with missing exposure can falsely suggest an innings of scoreless batting.
4. **Kaif**, `batting_reduction.ipynb`, preserved full-data totals and produced three aggregation levels plus a smaller exploratory sample.
5. **Kaif**, `batting_eda.ipynb`, compared scoring speed, averages, mean versus median scores, ducks, centuries and conversion to larger scores, boundaries, dismissals, not-outs, teams, lineup roles and performance across innings. The top 15 career run-scorers averaged 57.6 in the first innings and 40.2 in the fourth when pooled, but Gavaskar averaged 58.2 in the fourth. Later work examined recorded-ball coverage, workload thresholds and player-era ranks.
6. **Maheen**, `bowling.ipynb`, compared historical over length, pooled economy and the spread among long entries, runs and balls per wicket, workload of leading wicket-takers, team differences and modern dot-ball and boundary detail. A dot ball yields no runs. Her long-entry median economy rose from 2.13 in the 1950s to 3.05 in the 2010s. Later work produced the bowler-era efficiency rankings and threshold checks.
7. **Muzammil**, `fow_partnership.ipynb`, studied stand sizes and century stands by wicket and period, collapse patterns by innings and team, and how much the last four stands contribute. Third- and fourth-wicket medians were 24 runs, tenth-wicket median seven. He distinguished retirements, corrected wicket numbering and tested stand totals against scorecards.
8. **Kaif**, `integration.ipynb`, combined official match situations, owner measures and the two owner-generated leaderboards. It progressed from historical tempo and innings patterns to targets, host styles, team profiles and first-innings leads. Joined conclusions depend on upstream owner work.

## How we made the rows meaningful

Removing 11,369 DNB listings reduced 101,574 batting entries to 90,205 played entries while retaining all 2,537 matches. In 136 innings a DNB listing preceded a batter. Counting the printed line number as batting position would move that batter down the order. Hamza distinguished played 0/0 from unplayed slots, separated draws from ties and used venue designation for home/away. Missing historical awards, styles or births cannot be filled reliably from modern patterns.

**Reconciliation** means comparing independent accounts of the same innings. Official runs matched batter runs plus extras in 9,217 of 9,232 innings. Partnership sums matched in 8,512. Use official totals for a lead. For wicket sequences, 145 retired-not-out entries were excluded. Nineteen unlinked sequences and 11 terminal discrepancies left 9,202 verified innings. Of these, 8,052 lost enough wickets to test five-for-30. A short successful chase ending one wicket down cannot tell us whether a five-wicket sequence happened in comparable circumstances.

**Join cardinality** means how many records can match each key. Three batter entries joined directly to two bowling entries on innings alone would create six rows, duplicating both sets of totals. Summarize each side at the common innings level first. Join a unique match result only after choosing whether the question counts matches, team perspectives or innings.

## Why reduce data we already have?

One row per decade (16), team within decade (94) or batter (3,154) answers different questions cheaply. Sum runs and dismissals before dividing to preserve pooled averages. Decade totals preserve scoring volume but lose player identities, spread and dismissal sequence. A career total hides which era supplied the runs. Keep detailed tables for questions those summaries cannot answer.

Sampling keeps complete individual rows but omits others. Kaif sampled within decade at a target of 12%, with at least 100 where available and seed 42. That produced 10,911 rows. Small decades get more representation than proportional sampling alone. A weight is the number of source rows represented by one sampled row in its decade. If 100 of 500 were selected, each would represent five. Use weights when estimating population totals from the sample. The headline pooled results use full eligible data.

## Read the findings as answers to questions

| Question | Read the visual this way | Explain the result aloud |
|---|---|---|
| Did the rhythm change? | Follow each decade line on its own scale. Economy counts runs per six legal balls. Bowling strike rate counts balls per credited wicket. | From the 1980s to 2010s economy rose 2.72 to 3.12 and balls per wicket fell 70.7 to 62.5. Runs and wickets came faster together, leaving runs per wicket similar (32.10 to 32.46). |
| Did draws change too? | Read the match counts alongside draw percentages. A Wilson band describes uncertainty in a proportion. Small groups generally give wider bands. | Draws fell from 122/266 (45.9%) to 84/433 (19.4%). The partial 2020s cannot represent a completed decade. |
| Do early wickets matter? | Compare first-two-innings wicket-taking groups formed within each decade of 1980–2019. | Draws ranged from 52.1% in the slowest group to 9.4% in the fastest. Taking wickets leaves more opportunity to finish a match. Weather, time and teams can influence both variables. |
| What changes across innings and positions? | Compare panels with their own denominators. Read a batting position as order of entry. | First to fourth innings, batting average fell 32.74 to 26.61 and median stand fell 19 to 15. Recent position four averaged 40.13, position eleven 8.64. Specialist selection, unfinished chases and not-outs affect comparisons. |
| What is a collapse? | Look for five wickets in a stretch of at most 30 runs in a verified sequence. Compare frequencies among eligible innings. | First innings 166/2,468 (6.7%), fourth 131/999 (13.1%). An ordinary third-wicket stand had median 24, yet 9.9% reached 100. A few long stands pull means upward. |
| Can we compare players fairly across eras? | Read 100 as the qualified era benchmark and grey bars as failing stricter workload. | Bradman's 99.94 against 38.56 gives 259.2. Recent batting leader Brook gives way to Sangakkara with stricter workload. Bowling changes from Mayers to Jamieson. An era segment is only part of a career. |
| How different are home and away results? | Connect the same team's two site values, requiring 20 matches at each. | India won 49/67 at home and 28/77 away in the recent era. Draws remain in both denominators. Schedules and opponents differ. |
| Does bowling style travel equally well? | Compare the pace circle and spin diamond within each host. Lower runs per wicket is better. | Recent Australian grounds recorded 30.46 pace versus 44.89 spin. India recorded 34.68 versus 29.90. Host means where the match took place, including UAE as its own host. |
| What does a successful team look like? | Locate the team relative to 100 on both scatter axes. Area gives matches and colour gives win percentage. | Recent South Africa scored 100.3 batting and 116.0 bowling. New Zealand scored 106.4 and 98.0. Two teams can win with different strengths. |
| What did chasing teams face? | Read each stacked bar as all outcomes within one target band, including draws and ties. | Of 1,721 positive reconstructible targets, chasers won 418/453 when needing 1–149, versus 13/538 when needing 350+. Target alone omits time remaining. |
| What did an early lead mean? | Compare bands from each team's perspective once both first innings ended. | With a lead of 200+, teams won 630/767. Teams facing that deficit won 7/767. Other games include draws. These paired views come from the same games. |

## Practice the arithmetic

- A batter makes 10 out, 40 out and 10 not out. Average is 60/2 = 30, although mean runs per appearance is 20. Scoring 30 off 50 balls gives a batting strike rate of 60 per 100 balls.
- A bowler concedes 40 in five historical eight-ball overs and takes two wickets. Forty legal balls give economy 6 × 40/40 = 6, average 40/2 = 20 and strike rate 40/2 = 20. Overs notation counts completed overs and leftover balls. In a six-ball game 4.2 means 26 balls.
- Pool 10 off 10 with 20 off 40. The combined strike rate is 100 × 30/50 = 60. Averaging the two individual rates would give 75 and overrepresent the shorter entry. A box plot answers a different question by showing the middle half of individual rates and their median.
- A batting index of 120 means an average 20% above the reference. Bowling reverses the ratio because fewer runs conceded per wicket is better. Primary batting needs 20 innings and 15 outs, stricter 40 and 30. Bowling needs 1,200 balls and 30 wickets, stricter 2,400 and 60. Holding the primary benchmark fixed makes a change of leader interpretable.
- Wilson intervals express plausible uncertainty around a counted share under a binomial model. Five draws in ten matches and fifty in a hundred both give 50%, but the latter gives a narrower interval. Neither interval corrects historical recording bias.

## Viva round

**Kaif: Why retain full batting data?** The 16 decade rows make a trend easy to plot, but cannot recover an innings distribution. The stratified sample supports lighter exploration and the full eligible rows support final estimates.

**Hamza: Why check the playing XI?** A profile can exist without evidence of a Test appearance. The first observed participation identifies a debut cohort. Geographic host and designated home can also differ, especially for Pakistan in the UAE.

**Maheen: Can economy improve while wickets come more slowly?** Yes. Economy measures run restriction per ball and bowling strike rate measures dismissal frequency. Specify which outcome defines “better.”

**Muzammil: Can we trust late stands if some totals disagree?** Late stands supplied 22.66% of recorded stand runs overall and 22.77% when restricted to reconciled innings. This sensitivity check supports the broad share while preserving the discrepancy in the record.

**Why three fourth-innings counts?** There are 1,722 played, 1,721 with a valid target and 999 verified with sufficient wickets for the collapse question.

**Did faster batting cause fewer draws?** We observe association. Time available, team strength, declarations, weather and schedules could affect both. This project describes the historical archive.

**Whose history is visible?** Men's Tests in the supplied snapshot. Early ball data are selective, eras broad and recent coverage incomplete. Document uncertain provenance and reuse rights, omit player photographs and avoid treating these comparisons as judgments of player worth.

**How would someone read the figures without hover or colour?** Give counts and units in captions, identify shapes and panel positions aloud, and state small outcome shares explicitly. Use the portfolio's larger report layouts for dense panels. Start with the denominator whenever interpreting a percentage.
