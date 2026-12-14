# Presenting Test Cricket Analytics | 13 slides in 13:30

**Opening question:** What changed about how Tests reach a result, and what can a scorecard tell us about a team's chances once play is underway?

Build toward three findings. Runs and wickets came faster while draws declined. Performance comparisons change with era, workload and playing environment. Finally, an early lead and a late target describe very different routes to victory. Introduce the data work where the audience first needs to trust the counts.

The times below include handovers and demonstrations. Paths start at repository root. Use the listed tables as sources for compact on-slide extracts. Show one main figure per results slide.

### 1. One Test, several ways to measure it | Hamza · 0:45

**Purpose and screen.** Establish scope with “2,537 men's Tests · 1877–March 2024” and the question above. Use the Matches row in `dataset/analysis/validation.csv`.

**Say.** “Each team can bat twice. Ten wickets usually end a turn. If neither side wins before time expires, the match may be drawn. We first count results, then look inside the innings that produced them.” Explain that March refers to start dates. Introduce all four owners by their data responsibilities.

### 2. Which entries represent play? | Hamza · 1:05

**Purpose and screen.** Establish the six source levels: match, player, batter, bowler, dismissal event and stand. Show 101,574 batting listings → 90,205 played entries from `notebooks/batting_clean.ipynb` (saved before/after table) and 9,202 verified wicket sequences / 9,232 innings from `dataset/analysis/validation.csv`.

**Say.** “A player can be listed without batting. Removing that entry preserves a genuine duck. A team can also finish with no fourth innings. Treat an unused score slot as zero and you invent a match situation.” Describe linking player IDs and match IDs, then summarizing by innings before attaching the result. Credit Kaif's batting cleaning and Muzammil's wicket checks.

### 3. Fewer games ended in draws | Hamza · 1:10

**Purpose and screen.** Give the audience an outcome to explain. Show `figures/Matches_EDA/matches_final_01_draws_collapse.png`. Mark 122/266 draws in the 1980s and 84/433 in the 2010s.

**Say.** “The share fell from 45.9% to 19.4%. More matches were played in the later decade, so counts and percentages answer different questions.” Mention 14.4% only as partial-2020s context. Hamza's original work also distinguished decided-match toss outcomes and examined debut cohorts.

**Hand over.** “The scoreboard tells us how often a match finished. Kaif looked inside the scorecards to see how runs accumulated.”

### 4. From individual entries to historical rates | Kaif · 1:10

**Purpose and screen.** Explain reduction. Use the saved sizes table in `notebooks/batting_reduction.ipynb`. Display “90,205 entries → 16 decades / 94 team-decades / 3,154 players” with “10,911 sampled entries for exploration” underneath.

**Say.** “The 16 rows still contain totals from every contributing decade. They can tell us how fast a decade scored, but cannot reproduce its distribution of individual scores. For lighter exploration we kept individual rows from every decade, targeting 12%, with a floor of 100 where available and seed 42. Weights compensate for differing sampling fractions.” Emphasize that the headline estimates use full eligible records.

### 5. Batters scored faster | Kaif · 0:55

**Purpose and screen.** Give the batting explanation for changing tempo. Show `figures/Batting_EDA/batting_01_scoring_rate_by_decade.png`. Label 44.2 → 51.2 runs per 100 balls, 1980s to 2010s.

**Say.** “Sum runs and balls among innings with at least ten recorded balls, then divide. A hundred-ball innings should contribute more exposure than a ten-ball innings. Earlier scorecards often omit balls faced.” The comparison complements the owner's original work on dismissals, centuries and batting positions.

### 6. A leaderboard needs a workload rule | Kaif · 1:05

**Purpose and screen.** Show `figures/Integration/03_player_leaders.png`. Display “100 = contemporary benchmark” and “Brook 191.3 · 20 innings”.

**Say.** “Grey marks players who fail the stricter workload. Doubling the threshold moves the batting lead to Sangakkara, 188.9 across 86 innings. Maheen found the bowling leader likewise changed from Mayers to Jamieson. The reference stays fixed, so we can see precisely what changing eligibility does.”

**Hand over.** “Individual efficiency is only one part of winning. Maheen will show how batting and bowling fit together at team level.”

### 7. Teams won with different strengths | Maheen · 1:25

**Purpose and screen.** Demonstrate `figures/Integration/stage3_d_team_performance.html`. Label the reference lines at 100, point area as matches and colour as win percentage.

**Say and do.** Start in 1990–2009. Hover Australia: batting 119.2, bowling 116.7, wins 133/223. Switch to 2010–March 2024. South Africa sits near average for batting (100.3) and high for bowling (116.0). New Zealand has the opposite emphasis (106.4 and 98.0). Give these values aloud. Allow 45 seconds for interaction. Team benchmarks pool all teams in the era. Team workload requires 20 matches, 200 dismissals and 200 credited wickets.

### 8. Bowling efficiency depends on the host | Maheen · 1:00

**Purpose and screen.** Use the “Runs / credited wicket” view of `figures/Integration/stage3_b_host_styles.html`. Highlight Australia (pace 30.46, spin 44.89) and India (34.68, 29.90).

**Say.** “Find the lower point in each pair. Pace bowlers conceded fewer runs per wicket in Australia, spin bowlers fewer in India. Compare shapes as well as colours. Eleven hosts qualify for both styles. Host geography, visiting teams and bowler selection are mixed together here.”

### 9. Wickets also came faster | Maheen · 0:50

**Purpose and screen.** Close the historical question with a two-row extract of `dataset/analysis/decade_tempo.csv`: 1980s and 2010s, 70.7 → 62.5 balls per wicket and 2.72 → 3.12 runs per six legal balls.

**Say.** “Historical overs varied in length. Using legal deliveries gives comparable units. Faster scoring and shorter waits for wickets can coexist. Runs per wicket barely moved, from 32.10 to 32.46.” Link to the original bowling investigation of economy distributions and leading wicket-takers.

**Hand over.** “A decade rate hides the sequence of wickets. Muzammil studied what happens between dismissals and how the situation changes late in the game.”

### 10. Two batters build an innings | Muzammil · 0:50

**Purpose and screen.** Show `figures/FOW_Partnership_EDA/partnership_02_median_and_big_stands.png`. Highlight the third-wicket median of 24 runs and the 9.9% reaching 100.

**Say.** “A stand includes the runs the team adds while two batters are together, including extras. The typical tenth-wicket stand is seven runs. A memorable century stand is an unusual event. That is why we show a median next to a large-stand frequency.”

### 11. Wickets sometimes fell in clusters | Muzammil · 1:05

**Purpose and screen.** Use `figures/Integration/04_innings_comparison.png`. Label five wickets within at most 30 runs and show first 166/2,468 versus fourth 131/999.

**Say.** “Across innings, batting average goes from 32.74 to 26.61. Among verified innings with enough wickets, the collapse rate goes from 6.7% to 13.1%. A team that wins one wicket down cannot contribute to this comparison.” Point to those two panels only.

### 12. How much did the chase require? | Muzammil · 1:15

**Purpose and screen.** Demonstrate `figures/Integration/stage3_a_target_outcomes.html`. Show all-era target bands and retain draw and tie categories.

**Say and do.** Hover the success segments for 1–149 (418/453, 92.3%) and 350+ (13/538, 2.4%). Switch once to the recent era, point to the changed counts and return to All eras. Allow 40 seconds for interaction. “Here the denominator is every played fourth innings with a positive reconstructible target. That gives us 1,721 chases. Weather and time remaining vary.”

**Hand over.** “A target tells us about the final turn. Kaif will take us back to the point where each side had batted once.”

### 13. The result was often taking shape earlier | Kaif · 0:55

**Purpose and screen.** Use `figures/Integration/stage3_c_first_leads.html`. Highlight 200+ lead: 82.1% wins. Corresponding deficit: 0.9% wins.

**Say.** “After both first innings had ended, teams leading by at least 200 won 630 of 767 games. Their opponents recovered to win seven. The two views describe the same games. Across the project we saw faster runs and wickets, context-dependent performance, and a strong association between the scoreboard and the eventual result.” Close on historical frequencies and unequal schedules. Leave this figure visible for questions.

## Backup material and questions

Reserve full historical player leaderboards, batting-position detail, common-pair draw comparisons, toss and debut findings, sensitivity tables and same-team home/away comparisons for questions or the report. For workload questions open `figures/Integration/03_bowler_leaderboard.html` at recent era, switch Primary to Stricter and explain the fixed benchmark.

- **Why did a bowler's index increase when their average decreased?** Fewer runs conceded per credited wicket means greater efficiency. The index divides the reference average by the player's average.
- **Did pace cause the host differences?** Host groups contain different bowlers and opponents. Each qualifying style needs ten matches, 3,000 balls and 100 wickets. The chart describes those exposures.
- **How can a team win at home in the UAE?** Designated home and geographic host answer different questions. The home/away analysis handles designations separately.
- **Did faster wickets cause fewer draws?** In 1980–2019, the slowest early-wicket group drew 52.1% and the fastest 9.4%. These within-decade comparisons leave weather, opposition and time uncontrolled.
- **Why trust the cleaning?** Official score comparisons identify disagreements. FOW held out 30 of 9,232 innings. Only reconciled sequences with sufficient wickets enter the collapse rate. The recorded raw-only rebuild reproduced the analytical CSVs.
- **Why do mirrored results fail to sum to 100% wins?** Draws and other outcome categories remain in the denominator. The 4,912 team perspectives represent 2,456 matches.
- **Can we share the source files publicly?** The repository attributes the snapshot but does not establish a reuse licence.

## Rehearsal and presentation day

- Rehearse to 13:30 with handovers. Hamza has 3:00, Kaif 4:05, Maheen 3:15 and Muzammil 3:10. If switching windows runs long, skip the second era in the target demo.
- Open the two demo files locally with `figures/Integration/plotly.min.js` beside them. Set the starting views before speaking. Keep the exact counts printed on slides as a fallback if the browser or projector fails.
- Check label sizes from the back of the room. Read both values in a paired comparison aloud. Keep axes, units, eligibility and the partial-2020s note visible.
- Each owner should rehearse one sentence on their raw unit, one cleaning decision and one limitation. End each handover on the next speaker's research question.
