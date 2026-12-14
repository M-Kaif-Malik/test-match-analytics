# Historical change, performance context and match outcomes in men's Test cricket

## Abstract

This CS-366 study links six scorecard and player tables covering 2,537 men's Tests starting between 15 March 1877 and 30 March 2024. It examines historical tempo, contextual performance and the relationship between match situations and outcomes. Historical over normalization, reconciliation against official innings totals and fixed era benchmarks address differences in measurement, scorecard consistency and workload. Between the 1980s and 2010s, draws fell from 45.9% to 19.4% as scoring and wicket-taking both accelerated. Player rankings changed under stricter qualification. Successful fourth-innings chases ranged from 92.3% in the lowest target band to 2.4% in the highest. These results describe eligible historical observations under explicitly different denominators.

## Introduction, problem and objectives

A result alone does not distinguish rapid scoring from rapid wicket-taking. A career average spans different competitive environments. A fourth-innings score can reflect an early successful finish, dismissal or the expiry of playing time. The research problem is to compare these records without confounding a change of observational unit with a change of performance. The objectives are to characterize historical variation, compare like workloads within eras and relate verified innings situations to eventual results. The design is retrospective and descriptive.

## Data, provenance and exploratory assessment

The supplied local snapshot is attributed in project records to bhuvaneshprasad. The public listing cited in README has a title ending in 2014. Local match dates determine coverage here. Exact download chain, byte identity with the listing and reuse licence are unverified. The final included match ended on 3 April 2024.

| Raw table in dataset/raw/ | Unit and analytical role | Assessment issue |
|---|---|---|
| test_matches_data.csv | Match, official totals, dates, venue and result | Team1 is first batting side. Unused innings slots, home designations and exceptional outcomes require interpretation. |
| players_info.csv | Profile, demographic and style attributes | Repeated names, incomplete styles and profiles lacking participation evidence. |
| test_batting_card.csv | Listed batter within innings | DNB, not-outs, selective ball and boundary recording, placeholder rates. |
| test_bowling_card.csv | Bowler within innings | Variable historical over length, uncertain older extras and incomplete dot-ball detail. |
| test_fow_card.csv | Recorded batter departure at a team score | Non-dismissal retirements, event numbering, linkage and terminal discrepancies. |
| test_partnership_card.csv | Recorded stand within innings | Stand totals include extras and can disagree with official totals. |

Assessment examined uniqueness, date consistency, missingness by period, extreme values, group denominators and agreement across scorecards. For example, only 224 of 1,077 batter innings in the 1880s have recorded balls, with 138 reaching ten balls. A historical scoring series therefore represents a selected subset. Extreme legitimate scores remain observations.

## Preprocessing and before-and-after evidence

Dates were standardized through a unique match lookup. Owner notebooks distinguished observed zeros from missing quantities, standardized dismissal and result categories, identified actual participants, retained incomplete historical detail as unknown and removed unnecessary player photographs. Bowling economy uses legal balls on a six-ball basis. FOW order excludes retirements without dismissal. Played innings were linked to official scores with innings order and team identity preserved. Aggregate to compatible keys before joining to prevent multiple batter and bowler rows multiplying one another.

| Evidence | Initial population | Result and analytical consequence |
|---|---:|---|
| Listed batting entries | 101,574 | 11,369 DNB removed, 90,205 played entries, all 2,537 matches represented |
| Lineup positions | 136 innings with a DNB before a batter | Use actual batting order for position comparisons |
| Official score agreement | 9,232 team innings | 9,217 agree with batter runs plus extras, 8,512 with stand sums |
| FOW reconciliation | 9,232 team innings | 145 retired-not-out events excluded. 19 unlinked innings and 11 terminal discrepancies held out, leaving 9,202 verified innings |
| Collapse eligibility | 9,202 verified innings | 8,052 eligible for five-for-30, 8,314 for four-for-20 |

Evidence comes from the saved batting cleaning comparison and `dataset/analysis/validation.csv`. The last two rows count different units at different stages. Restricting a metric does not remove the corresponding match from other analyses.

## Data reduction

From 90,205 cleaned batter innings, `batting_reduction.ipynb` generated 16 decade rows, 94 team-decade rows and 3,154 player rows. Group totals enable exact ratio-of-sums statistics at compatible levels. They discard within-group dispersion, sequence and some cross-classifications. For interactive exploration a decade-stratified sample kept 10,911 entries using target fraction 0.12, minimum 100 capped at available records, seed 42 and stored inverse sampling fractions. Population estimates from sampled rows require stratum weights N_h/n_h. The full eligible data supply reported pooled results. Hamza also reduced matches by decade and team-decade and players by debut decade. Muzammil summarized stands by wicket and decade and reduced sequences to innings-level summaries.

## Statistical specification

For a group, sum numerators and denominators over the same eligible records. Batting average = batter runs / dismissals. Batting strike rate = 100 × eligible runs / recorded balls faced. Bowling economy = 6 × charged runs / legal balls, average = charged runs / credited wickets and strike rate = legal balls / credited wickets. Historical overs notation is converted using the applicable balls per over and remainder deliveries. Unweighted entry medians characterize typical entries rather than exposure-weighted rates.

Draw share = draws / matches. Team win share includes draws in matches played unless explicitly restricted to decided matches. For observed proportion p and group size n, the 95% Wilson interval has centre (p + z²/2n)/(1 + z²/n) and half-width z√[p(1−p)/n + z²/(4n²)]/(1 + z²/n), with z approximately 1.96. It describes binomial proportion uncertainty and cannot remove selection or schedule effects.

Player indices compare a player-era average with a pooled primary-qualified era benchmark. Batting uses 100 × individual/reference, bowling 100 × reference/individual. Stricter qualification retains the primary reference. Team indices use analogous ratios against all-team pooled era benchmarks. Official scores, including extras, supply first-innings leads and fourth-innings targets. Target is opponents' cumulative runs minus chasers' pre-chase runs plus one. The signed lead is own first-innings total minus opponent's first-innings total.

## Individual investigations and contributions

- **Kaif, batting and reduction.** Decade and team series examined speed, averages, centuries and ducks per 100 innings, boundary frequency, dismissal mix and not-out rates. Distribution plots separated means from medians and exposed skew. Position and innings comparisons distinguished entry role from career run totals. Positions 1–6 averaged 43.0 in the 1940s, 33.9 in the 1950s and 37.9 in the 2010s. The top 15 by career runs pooled 57.6 in first innings versus 40.2 in fourth innings. Recorded-ball sensitivity and qualified batter-era leaderboards extended this work (R3, R5–R6).
- **Hamza, matches and players.** Match-decade result charts, toss comparisons, team heatmaps and debut-cohort summaries described match volume, duration, decisions, performance, age and handedness. Toss winners won 53.3% of 1,747 decided Tests (95% interval 51.0–55.7%). Home sides won 61.3% of 1,705 decided matches in the home comparison. Australia led five of eight decade comparisons since the 1950s. Calendar durations of at least five days fell from 91% in the 1980s to 54% in the 2010s. Calendar duration does not measure overs played.
- **Maheen, bowling.** Pooled decade series and long-entry box plots distinguished run restriction, wicket-taking frequency and the typical entry. The top-ten wicket-takers' wickets-per-entry ratio relative to other bowlers narrowed from 1.84 in the 1990s to 1.47 in the partial 2020s. This compares leaderboard groups, not concentration within an XI. Team comparisons and modern dot/boundary analysis complemented the historical trends. Later bowler-era rankings supplied the bowling panel of R5 and R7.
- **Muzammil, FOW and partnerships.** By-wicket distributions, century-stand shares, decade summaries and innings/team collapse comparisons examined how teams accumulated or lost runs. The seventh-and-later stands supplied 22.66% of all recorded partnership runs and 22.77% among the 8,512 reconciled innings. The numerator includes both partners and extras. Reconciliation and alternative collapse criteria made eligibility explicit (R11–R12).
- **Kaif, integration.** Shared keys and innings/match summaries connected owner outputs and enabled the historical, team and match-situation comparisons below. Integration consumes both player leaderboards. Their analytical authorship remains with their batting and bowling owners.

## Integrated investigations and design

Read R1–R14 below as the figure-level methods and results register. R1–R2 ask whether scoring and wicket-taking tempo accompanied changing draw frequencies, using decade totals and within-decade quartiles. R3–R4 compare typical entries with pooled trends. R5–R7 ask how qualification changes within-era comparisons. R8 asks whether batting and bowling strength coincide among successful teams. R9–R10 distinguish geographic host/style comparisons from paired home/away comparisons. R11–R12 track innings construction and conditional failure. R13–R14 connect official score situations to results.

A complementary lineup investigation groups played batter entries by position and era. In 2010–March 2024, position four produced 79,850 runs for 1,990 dismissals (40.13), versus 7,176 for 831 (8.64) at eleven. Use `dataset/analysis/batting_position_era.csv` as a supporting table. The groups differ in role and opportunity. Other sensitivity tables retain common team pairings, designated-home alternatives and scoring-rate estimates using all positive-ball entries versus at least ten balls.

Chronological lines expose changes over ordered periods. Box plots preserve distributional comparisons. Paired points show within-host or within-team differences. Stacked percentages preserve competing outcomes with different group sizes. Fixed scatter axes permit era switching, while hover reveals workload and exact rates. Use numerical captions for static readers.

## Principal findings, interpretation and limitations

The reduction in draws coincided with faster scoring and more frequent wickets. Contemporary performance depends on whether the comparison emphasizes volume, efficiency or minimum exposure. Large targets and deficits were associated with few wins, yet both situations admit exceptions. Different playing schedules, era boundaries, weather, declarations, time remaining, player selection and historical recording prevent causal attribution. Short successful chases seldom qualify for collapse analysis. Very early decades and the partial 2020s particularly require visible sample sizes.

## Validation, robustness and reproducibility

The recorded Stage 4 rebuild used Python 3.14.7, pinned dependencies and an isolated raw-input workspace. Order within `notebooks/`: match_lookup → matches_players → batting_clean → batting_reduction → batting_eda → bowling → fow_partnership → integration (all .ipynb). The inventory records eight notebooks executed, 12 regression tests passed, byte-identical generated CSVs and unchanged raw files. Offline checks covered 16 HTML charts and integrity checks covered 67 PNGs. These are historical validation results. Later portfolio refinements affected chart text, labels and selector headings. Installation on a second machine remains unverified. Reconciliation restrictions, qualification changes, workload cutoffs and common-pair comparisons probe specific sources of sensitivity.

## Ethics, accessibility and communication

Attribute the supplied archive and qualify uncertain redistribution rights. Omit photographs. Coverage represents men's Test cricket in this snapshot. Avoid turning selective historical measurements into claims about personal merit or host pitches. Provide counts, units, partial-period notes, text summaries and labelled shapes. Keep local Plotly assets beside HTML. Use ample page width for multiple panels and place tiny shares in captions. The common lookup, owner notebooks, shared style and validation helpers, frozen CSVs and figure portfolio document collaboration across independently developed analyses.

## Conclusion and future work

Historical change is visible in both the pace of play and the distribution of results. The archive supports conditional, era-aware comparisons when the unit and eligibility rules are explicit. Future research could incorporate time remaining and playing conditions in chase models and adjust team comparisons for opposition. Those variables and adjusted estimates are outside the current results.

## Sources and report figure register

Repository references are relative to project root. Consult `README.md` for provenance, `TEAM_GUIDE.md` for ownership, `ANALYTICAL_INVENTORY.md` for generator mappings, `VISUALIZATION_PORTFOLIO.md` for visual selection and `workflow_validation.json` and `html_validation.json` for recorded checks. The local notebook and CSV references below identify the underlying evidence. For 18–20 pages allow about two pages for background/data, three for processing and reduction, three for historical results, five for context, three for match dynamics and the balance for interpretation and references. Typeset the two cleaning/reduction comparisons above as compact tables. For HTML figures use the specified view in the final layout.

### R1 | Historical tempo and results

`figures/Integration/01_tempo_and_draws.png`

“Between the 1980s and 2010s, draws became less common while scoring and wicket-taking accelerated.” Draws fell from **45.9% (122/266)** to **19.4% (84/433)**; economy rose **2.72 → 3.12 runs per six legal balls**, while bowling strike rate fell **70.7 → 62.5 balls per wicket**. Bowling average was comparatively similar: **32.10 → 32.46**.

full-page-width, preferably about three-quarters of a page; four panels are too dense for a small inset. Different panels have different units and scales. The draw band is a 95% Wilson interval, not uncertainty about causal explanations. The small earliest decades and partial 2020s need caution.

Evidence: `notebooks/integration.ipynb`; `dataset/analysis/decade_tempo.csv`.

### R2 | Early wickets and draws

`figures/Integration/02_early_wickets_and_draws.png`

“In 1980–2019, draws were more common in matches with slower early wicket-taking.” The slowest group had **52.1% draws, n=376**, versus **9.4%, n=374** in the fastest; intermediate groups were **34.9%, n=373** and **18.8%, n=372**.

half-page, full text width. Quartiles are defined within decade using the first two innings. Retain sample labels and describe error bars as 95% Wilson intervals. The connected groups show association, not a continuous predictive model or proof of why draws declined.

Evidence: `notebooks/integration.ipynb`; `dataset/analysis/draw_by_early_wickets.csv`.

### R3 | Batting scoring-rate distributions

`figures/Batting_EDA/batting_final_02_strike_rate_spread_by_era.png`

“Recorded batter-innings scoring-rate distributions shifted upward across broad periods.” Medians are **38.1**, **39.5** and **46.7 runs per 100 balls**; eligible counts are **3,774**, **20,124** and **29,831**.

half-page or larger. Explain box = middle 50%, dark line = median, extreme observations hidden but retained. Eligibility is at least ten recorded balls. Pre-1970 recording is selective; these are distributions of recorded innings, not pooled team scoring rates. Its three broad periods differ from the six player-ranking eras.

Evidence: `notebooks/batting_eda.ipynb`, saved figure and accompanying outputs.

### R4 | Bowling economy distributions

`figures/Bowling_EDA/bowling_03_economy_spread_by_decade.png`

“Long bowler-innings entries generally conceded more runs per six balls in recent decades.” Median economy was **2.13** in the 1950s (**2,216 entries**) and **3.05** in the 2010s (**6,025 entries**).

full text width; repeat the eligibility rule in the caption because the footnote becomes small when reduced. Entries require **60+ legal balls**; each observation is a bowler's innings entry, not necessarily one uninterrupted spell. These are unweighted entry medians, not the pooled economy in R1. Outliers are hidden, not removed.

Evidence: `notebooks/bowling.ipynb`, saved `long_entries`/`med` outputs.

### R5 | Recent player performance and workload sensitivity

`figures/Integration/03_player_leaders.png`

“Recent-era efficiency leaders depend on the minimum workload required.” Harry Brook leads primary batting qualification at **191.3**, based on **20 innings**; stricter qualification changes the leader to Kumar Sangakkara (**188.9**, **86 innings**). Kyle Mayers leads primary bowling qualification at **164.2**, with **34 wickets**; the stricter leader is Kyle Jamieson (**152.2**, **80 wickets**).

full width, two panels together. Explain grey bars explicitly: below the stricter workload threshold. Indices use the fixed primary-qualified benchmark. Player era segments are not full-career or “greatest ever” rankings. Batting and bowling panels have separate benchmark populations and horizontal scales.

Evidence: `notebooks/integration.ipynb`, consuming the batting/bowling owner leaderboards and sensitivity CSVs.

### R6 | Historical era-relative batting

`figures/Integration/03_batter_leaderboard.html`

“Bradman's recorded 1914–1949 segment stands well above the qualified contemporary batting benchmark.” Average **99.94**, index **259.2**, **80 innings** and **70 dismissals**; era benchmark **38.56**.

a full-page figure or large inset with readable names; do not shrink all 15 labels into a small slide. Primary requires **20 innings and 15 dismissals**; stricter requires **40 and 30**. Both views use the primary benchmark. Exact ties share rank; displayed bars are the first 15 display slots. Higher index is better, not “259% more runs”.

Evidence: `notebooks/batting_eda.ipynb`; `dataset/analysis/batter_era_qualified.csv` and `batter_era_sensitivity.csv`.

Selected view: **1914–1949 · Primary**.

### R7 | Historical era-relative bowling

`figures/Integration/03_bowler_leaderboard.html`

“Marshall's 1970–1989 bowling segment leads the qualified contemporary efficiency comparison.” **326 wickets**, average **20.55**, index **146.3** against a benchmark average of **30.07**.

same large-format treatment as R6. Primary requires **1,200 legal balls and 30 wickets**; stricter requires **2,400 and 60**. Bowling index reverses the average ratio so higher is better. It does not adjust for opposition, host mix or teammate support. This is not his full-career wicket count.

Evidence: `notebooks/bowling.ipynb`; `dataset/analysis/bowler_era_qualified.csv` and `bowler_era_sensitivity.csv`.

Selected view: **1970–1989 · Primary**.

### R8 | Team batting, bowling and success

`figures/Integration/stage3_d_team_performance.html`

“Successful teams have different relative batting and bowling profiles.” Australia in 1990–2009 won **133/223 (59.6%)**, with indices **119.2/116.7**. Recent South Africa is bowling-led (**100.3/116.0**, **58/118 wins**); New Zealand is batting-led (**106.4/98.0**, **48/114 wins**).

full-width, large plot. State **area = matches; colour = win percentage**. Lines at 100 denote all-team pooled era benchmarks, which differ from R5–R7 player benchmarks. Plot qualification: **20 matches, 200 batting dismissals and 200 bowling wickets**. Keep fixed axes/colour scale across eras; do not imply causality from the scatter. Add these exact workloads to surrounding text because they otherwise require hover.

Evidence: `notebooks/integration.ipynb`, `team_chart`; `dataset/analysis/stage3_team_era_performance.csv`.

Selected view: **2010–Mar 2024** for the principal report image; discuss **1990–2009** in the caption/text or live view.

### R9 | Pace and spin across host environments

`figures/Integration/stage3_b_host_styles.html`

“The pace/spin comparison differs across recorded host environments in 2010–March 2024.” Australia: **30.46 pace vs 44.89 spin**; India: **34.68 vs 29.90**; Sri Lanka: **36.43 vs 31.56**. Both styles qualify in **11 hosts**.

full width; blue circles and orange diamonds provide shape as well as colour. Lower averages are better. Each host-style needs **10 matches, 3,000 balls and 100 wickets**; Ireland is excluded by workload. Unknown/mixed styles represent **0.28% of recorded balls**. Host is not designated home team: UAE stays separate, and West Indies is the source's regional label. This does not establish pitch effects. Different metric choices can rank styles differently.

Evidence: `notebooks/integration.ipynb`, `host_chart`; `dataset/analysis/stage3_host_styles.csv` and `stage3_style_coverage.csv`.

Selected view: **Runs / credited wicket**.

### R10 | Same-team home and away context

`figures/Integration/09b_same_team_home_away_eda.png`

“The same teams won more frequently at home than away in the recent era.” India won **49/67 home Tests (73.1%)** and **28/77 away Tests (36.4%)**.

half-page or larger, full width. Include the numerical example in the caption because individual point values and counts are not printed. Requires **20+ matches at both sites**. Draws count in the denominator; neutral matches are excluded from the pairs. Pakistan's UAE venue designation and the earlier sensitivity analysis must not be conflated with a geographic host-country comparison. Schedules are not opposition-adjusted.

Evidence: `notebooks/integration.ipynb`; `dataset/analysis/team_era_home_away.csv`.

### R11 | Innings, partnerships and conditional collapses

`figures/Integration/04_innings_comparison.png`

“Fourth innings have lower batting averages and higher collapse frequencies within the eligible sample.” First-to-fourth batting average: **32.74 → 26.61**; median partnership: **19 → 15**. Five-for-30 collapse frequency: **166/2,468 (6.7%) → 131/999 (13.1%)**.

large full-width four-panel figure. Define five-for-30 as five wickets falling within a stretch of at most 30 runs. **999** is the eligible fourth-innings collapse denominator, not all **1,722** played fourth innings or the **1,721** eligible target observations. Partnership medians use recorded stands; panels do not share one common denominator. Do not conclude that every fourth innings is intrinsically harder.

Evidence: `notebooks/integration.ipynb`; `dataset/analysis/innings_comparison.csv`.

### R12 | Partnership size and rare large stands

`figures/FOW_Partnership_EDA/partnership_02_median_and_big_stands.png`

“Typical partnerships are much smaller than memorable century stands.” Third- and fourth-wicket median stands are **24 runs**; tenth-wicket median is **7**. Only **9.9%** of third-wicket stands reach 100 runs; the overall recorded median is **17**.

full-width two-panel figure. Clarify that “17” in the title is the overall median, not the third-wicket median. Wicket number identifies the partnership's place in an innings, not a player's identity. Runs include extras. The recorded partnership data contain scorecard disagreements, so do not equate their totals with reconciled official innings totals. Do not invent a common per-wicket sample size; the plot displays percentages of the recorded stands in each wicket group.

Evidence: `notebooks/fow_partnership.ipynb`, saved figure cell and accompanying by-wicket table.

### R13 | Fourth-innings targets and outcomes

`figures/Integration/stage3_a_target_outcomes.html`

“Successful chases were less frequent in higher target bands.” Successes: **418/453 (92.3%)** for 1–149; **152/334 (45.5%)** for 150–249; **64/396 (16.2%)** for 250–349; **13/538 (2.4%)** for 350+.

full-width stacked bars. Include the **2.4%** value in the caption: small segments are deliberately not labelled inside the chart. Two ties remain in their correct bands; the exceptional category is retained even when empty. Only played fourth innings with reconstructible positive targets qualify. One played fourth innings is excluded. Time remaining, declarations and weather are uncontrolled. This is a historical distribution, not a chase-probability forecast.

Evidence: `notebooks/integration.ipynb`, `stacked`; `dataset/analysis/stage3_target_outcomes.csv`.

Selected view: **All eras**.

### R14 | First-innings lead and eventual result

`figures/Integration/stage3_c_first_leads.html`

“Larger first-innings leads accompanied more eventual wins.” A lead of at least 200 accompanied **630/767 wins (82.1%)**; the corresponding deficit was overcome in **7/767 cases (0.9%)**.

full width. There are **2,456 matches but 4,912 team perspectives**; mirrored bands are dependent views of the same matches. The level-score band contains only **16 perspectives**, so do not emphasize its 25% win share. Both first innings require closure evidence; missing/unplayed and unfinished comparisons and an awarded result are excluded. Repeat the tiny **0.9%** segment in the caption instead of forcing a label into it.

Evidence: `notebooks/integration.ipynb`, `stacked`; `dataset/analysis/stage3_first_lead_outcomes.csv` and `stage3_first_lead_matches.csv`.
