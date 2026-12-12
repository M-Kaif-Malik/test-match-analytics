# How men's Test cricket changed

CS-366 project by Kaif, Hamza, Maheen and Muzammil. Using the six original project CSVs, we analyze **2,537 men's Tests from 1877 through March 2024** to see how scoring, wicket-taking and match results changed, and how those patterns vary by era, player role, innings and venue.

- [Technical report](submission/test_cricket_report.pdf)
- [Presentation with speaker notes](submission/test_cricket_presentation.pptx)
- [Integration notebook](notebooks/integration.ipynb)
- [Analysis tables and audits](dataset/analysis/)
- [Early wickets and draws](figures/Integration/02_early_wickets_and_draws.html)
- [Top 15 batters](figures/Integration/03_batter_leaderboard.html) · [Top 15 bowlers](figures/Integration/03_bowler_leaderboard.html) · [Team results](figures/Integration/07_team_era.html)

Keep the interactive charts beside `plotly.min.js` in the figures directory. They work without an internet connection.

## What the analysis shows

| Question | Finding |
| --- | --- |
| **Did Test cricket get faster?** | From the 1980s to the 2010s, batting scoring rose from **44.2 to 51.2 runs per 100 recorded balls**. Bowling economy rose from **2.72 to 3.12 runs per six legal balls**, while bowling strike rate fell from **70.7 to 62.5 balls per credited wicket**. Runs conceded per credited wicket moved only from **32.10 to 32.46**. |
| **How did draws change?** | Draws fell from **45.9% to 19.4%** between those decades. Using fixed weights for 19 team pairings that appeared in both decades gave a similar decline, from **43.8% to 18.9%**. Across 1980–2019, **52.1%** of Tests in the slowest early-wicket quartile were drawn, compared with **9.4%** in the fastest. Quartiles were calculated within each decade from the first two innings. |
| **Who stood out in each era?** | The leaderboards rank qualified batters and bowlers against their own era benchmarks and show workload alongside average. Bradman averaged **99.94** in 1914–1949. Marshall took **326 wickets at 20.55** in 1970–1989. Among teams with at least 20 Tests per era, West Indies led 1970–1989 in win percentage, and Australia led four of the six eras. |
| **Which roles performed best?** | Listed batting positions **3, 4 or 5** led the average in each era. From 2010 through March 2024, pace took a wicket every **58.1 legal balls**, compared with **66.6** for spin. Their economy rates were close at **3.13** and **3.10** runs per six legal balls. |
| **What changes by innings?** | From the first to the fourth innings, batting average fell from **32.74 to 26.61** and the median partnership fell from **19 to 15 runs**. The share of eligible innings with five wickets falling for 30 runs or fewer rose from **6.7% to 13.1%**. Only **1,722** Tests reached a fourth innings, so the comparison reflects which matches reached that stage and the targets teams faced. |
| **What changes by venue?** | From 2010 through March 2024, a bowler-credited wicket took **53.6 legal balls in South Africa** versus **70.4 in the UAE**. These are observed differences between the matches played at each host. |

The 2020s are partial. Historical ball-count coverage varies, and batting strike rate uses innings with at least ten recorded balls. Bowling positions, pitch readings, weather and scheduled playing time are outside the original tables. The draw analysis shows an association with early wicket pace. It cannot determine what caused the decline.

## Rebuild

The report and slides can be regenerated from the checked-in cleaned tables. Use Python 3.14, the version used to build the deliverables. Open notebooks with their working directory set to `notebooks/`.

```powershell
python -m pip install -r requirements.txt
python notebooks/integration_analysis.py
python notebooks/integration_charts.py
python notebooks/build_submission.py
```

To rebuild the cleaned inputs from the raw CSVs, run `match_lookup.ipynb`, then `batting_clean.ipynb`, `batting_reduction.ipynb`, `bowling.ipynb`, `fow_partnership.ipynb`, and `matches_players.ipynb`. `batting_eda.ipynb` provides the standalone batting analysis. `integration.ipynb` can be used in place of the analysis and chart scripts above. Raw CSVs are never edited by the analysis.

The original owner notebooks document the exploration. Use `dataset/analysis/fow_reconciled.csv`, `team_innings_metrics.csv`, and `innings_comparison.csv` for the final collapse results. These tables supersede the exploratory FOW event and collapse counts. They preserve scorecard disagreements for inspection and hold unverifiable innings out of the collapse denominators.

The historical scorecards are the workspace snapshot attributed to [bhuvaneshprasad](https://huggingface.co/datasets/bhuvaneshprasad/test-cricket-dataset-1877-2014/tree/main). The public listing shows the six source tables; the local match dates define the March 2024 cutoff. A reuse licence for that historical snapshot has not been verified.

## Analysis tables

The 27 CSVs in `dataset/analysis/` are reproducible outputs from `notebooks/integration_analysis.py`. The two main joined tables have one row per match and one row per team innings. The remaining files summarize results by period or group, or record validation checks. The owner notebooks' original cleaned outputs are in `dataset/cleaned/`.

| Files in `dataset/analysis/` | Use |
| --- | --- |
| `match_metrics.csv`, `team_innings_metrics.csv` | Match- and innings-level metrics, with the totals behind each rate |
| `fow_reconciled.csv`, `validation.csv`, `unmatched_official_innings.csv` | Wicket events and reconciliation checks; the unmatched table is empty for this dataset |
| `decade_tempo.csv`, `era_tempo.csv`, `draw_*.csv` | Pace, results, uncertainty, and schedule sensitivity |
| `batter_era_qualified.csv`, `bowler_era_qualified.csv` | Era rankings and denominators; `rank <= 15` gives the leaderboards |
| `team_era*.csv`, `home_designation_sensitivity.csv`, `host_era.csv`, `ground_era.csv`, `visiting_team_era.csv` | Team, opponent, home, away, host, and ground comparisons, including Pakistan's UAE home-designation check |
| `batting_position_era.csv`, `bowling_style*_era.csv`, `debut_age_era.csv` | Batting positions, bowling styles, and Test debut ages |
| `innings_comparison.csv`, `innings_era_comparison.csv`, `fourth_innings_targets.csv`, `partnership_wicket_era.csv` | Innings progression, chase bands, late stands, and collapses |

Batting average uses runs per dismissal. Bowling average uses runs conceded per credited wicket. Economy uses runs conceded per six legal balls. The tempo tables report how many batter innings qualify for batting strike rate.
