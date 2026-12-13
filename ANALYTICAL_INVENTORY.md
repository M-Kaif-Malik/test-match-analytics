# Final analytical output inventory

Analytical scope frozen after Stages 1?3. Stage 4 regenerated all outputs from raw inputs in a fresh temporary build. This inventory supports later visual selection; it does not add analyses or select the final presentation set.

## Validation status (Stage 4 evidence; before the bounded structural cleanup)

- All eight notebooks executed once in dependency order; all 12 regression tests passed in one suite run.
- Every existing output was regenerated. All generated CSVs were byte-identical to their workspace counterparts; raw files were unchanged.
- No PNG export warnings occurred. Figure exports differing from the current implementation were refreshed, with previous versions retained outside the repository in the temporary build backup.
- Notebook outputs were refreshed from that same build; code and markdown sources and ownership were preserved.
- Detailed evidence and generator mapping: [workflow_validation.json](workflow_validation.json). Browser/offline results: [html_validation.json](html_validation.json).
- All 16 interactive HTML charts rendered in headless Chromium with external HTTP(S) blocked; selector methods and hover calls completed. All 67 PNG files passed image-integrity verification. This is a functional check, not a final presentation-layout review.
- Full build uses Python 3.14.7. The pinned package versions in requirements.txt match the installed validation environment. Installation on a second machine was not attempted.

## Final notebooks

Execute from `notebooks/` in the following order. Each name links to the actual notebook.

1. [match_lookup.ipynb](notebooks/match_lookup.ipynb)
2. [matches_players.ipynb](notebooks/matches_players.ipynb)
3. [batting_clean.ipynb](notebooks/batting_clean.ipynb)
4. [batting_reduction.ipynb](notebooks/batting_reduction.ipynb)
5. [batting_eda.ipynb](notebooks/batting_eda.ipynb)
6. [bowling.ipynb](notebooks/bowling.ipynb)
7. [fow_partnership.ipynb](notebooks/fow_partnership.ipynb)
8. [integration.ipynb](notebooks/integration.ipynb)

Stage 3 definitions now live directly in integration, with shared setup followed by A/B/D/C function cells. Full execution needs only the existing shared style and scorecard-validation modules plus upstream data. With current upstream tables, the Stage 3 section can also run from its setup cell onward.

## Generated tables

All tables have generation paths demonstrated by the raw-only rebuild; no orphan or manually produced analytical CSV was required. The validation JSON lists individual upstream cleaned/lookup exports.

### dataset/data ? 1 CSV files

| File | Generator |
| --- | --- |
| [match_lookup.csv](dataset/data/match_lookup.csv) | `match_lookup.ipynb` |

### dataset/cleaned ? 15 CSV files

| File | Generator |
| --- | --- |
| [batting_by_decade.csv](dataset/cleaned/batting_by_decade.csv) | `batting_reduction.ipynb` |
| [batting_by_decade_team.csv](dataset/cleaned/batting_by_decade_team.csv) | `batting_reduction.ipynb` |
| [batting_by_player.csv](dataset/cleaned/batting_by_player.csv) | `batting_reduction.ipynb` |
| [batting_clean.csv](dataset/cleaned/batting_clean.csv) | `batting_clean.ipynb` |
| [batting_sample.csv](dataset/cleaned/batting_sample.csv) | `batting_reduction.ipynb` |
| [bowling_clean.csv](dataset/cleaned/bowling_clean.csv) | `bowling.ipynb` |
| [fow_clean.csv](dataset/cleaned/fow_clean.csv) | `fow_partnership.ipynb` |
| [innings_summary.csv](dataset/cleaned/innings_summary.csv) | `fow_partnership.ipynb` |
| [matches_by_decade.csv](dataset/cleaned/matches_by_decade.csv) | `matches_players.ipynb` |
| [matches_by_team_decade.csv](dataset/cleaned/matches_by_team_decade.csv) | `matches_players.ipynb` |
| [matches_clean.csv](dataset/cleaned/matches_clean.csv) | `matches_players.ipynb` |
| [partnership_by_decade_wicket.csv](dataset/cleaned/partnership_by_decade_wicket.csv) | `fow_partnership.ipynb` |
| [partnership_clean.csv](dataset/cleaned/partnership_clean.csv) | `fow_partnership.ipynb` |
| [players_by_debut_decade.csv](dataset/cleaned/players_by_debut_decade.csv) | `matches_players.ipynb` |
| [players_clean.csv](dataset/cleaned/players_clean.csv) | `matches_players.ipynb` |

### dataset/analysis ? 46 CSV files

| File | Generator |
| --- | --- |
| [batter_era_all.csv](dataset/analysis/batter_era_all.csv) | `batting_eda.ipynb` |
| [batter_era_qualified.csv](dataset/analysis/batter_era_qualified.csv) | `batting_eda.ipynb` |
| [batter_era_sensitivity.csv](dataset/analysis/batter_era_sensitivity.csv) | `batting_eda.ipynb` |
| [batter_era_strict.csv](dataset/analysis/batter_era_strict.csv) | `batting_eda.ipynb` |
| [batting_position_era.csv](dataset/analysis/batting_position_era.csv) | `integration.ipynb` |
| [batting_sr_coverage_sensitivity.csv](dataset/analysis/batting_sr_coverage_sensitivity.csv) | `batting_eda.ipynb` |
| [bowler_era_all.csv](dataset/analysis/bowler_era_all.csv) | `bowling.ipynb` |
| [bowler_era_qualified.csv](dataset/analysis/bowler_era_qualified.csv) | `bowling.ipynb` |
| [bowler_era_sensitivity.csv](dataset/analysis/bowler_era_sensitivity.csv) | `bowling.ipynb` |
| [bowler_era_strict.csv](dataset/analysis/bowler_era_strict.csv) | `bowling.ipynb` |
| [bowling_style_detail_era.csv](dataset/analysis/bowling_style_detail_era.csv) | `integration.ipynb` |
| [bowling_style_era.csv](dataset/analysis/bowling_style_era.csv) | `integration.ipynb` |
| [debut_age_era.csv](dataset/analysis/debut_age_era.csv) | `integration.ipynb` |
| [decade_tempo.csv](dataset/analysis/decade_tempo.csv) | `integration.ipynb` |
| [draw_by_early_wickets.csv](dataset/analysis/draw_by_early_wickets.csv) | `integration.ipynb` |
| [draw_common_pairings.csv](dataset/analysis/draw_common_pairings.csv) | `integration.ipynb` |
| [draw_early_shared_pair_decades.csv](dataset/analysis/draw_early_shared_pair_decades.csv) | `integration.ipynb` |
| [era_tempo.csv](dataset/analysis/era_tempo.csv) | `integration.ipynb` |
| [fourth_innings_targets.csv](dataset/analysis/fourth_innings_targets.csv) | `integration.ipynb` |
| [fow_reconciled.csv](dataset/analysis/fow_reconciled.csv) | `integration.ipynb` |
| [ground_era.csv](dataset/analysis/ground_era.csv) | `integration.ipynb` |
| [home_designation_sensitivity.csv](dataset/analysis/home_designation_sensitivity.csv) | `integration.ipynb` |
| [host_era.csv](dataset/analysis/host_era.csv) | `integration.ipynb` |
| [innings_comparison.csv](dataset/analysis/innings_comparison.csv) | `integration.ipynb` |
| [innings_era_comparison.csv](dataset/analysis/innings_era_comparison.csv) | `integration.ipynb` |
| [match_metrics.csv](dataset/analysis/match_metrics.csv) | `integration.ipynb` |
| [partnership_reconciliation_sensitivity.csv](dataset/analysis/partnership_reconciliation_sensitivity.csv) | `integration.ipynb` |
| [partnership_wicket_era.csv](dataset/analysis/partnership_wicket_era.csv) | `integration.ipynb` |
| [stage3_chase_records.csv](dataset/analysis/stage3_chase_records.csv) | `integration.ipynb` |
| [stage3_era_benchmarks.csv](dataset/analysis/stage3_era_benchmarks.csv) | `integration.ipynb` |
| [stage3_first_lead_matches.csv](dataset/analysis/stage3_first_lead_matches.csv) | `integration.ipynb` |
| [stage3_first_lead_outcomes.csv](dataset/analysis/stage3_first_lead_outcomes.csv) | `integration.ipynb` |
| [stage3_first_lead_perspectives.csv](dataset/analysis/stage3_first_lead_perspectives.csv) | `integration.ipynb` |
| [stage3_host_styles.csv](dataset/analysis/stage3_host_styles.csv) | `integration.ipynb` |
| [stage3_style_coverage.csv](dataset/analysis/stage3_style_coverage.csv) | `integration.ipynb` |
| [stage3_target_collapses.csv](dataset/analysis/stage3_target_collapses.csv) | `integration.ipynb` |
| [stage3_target_outcomes.csv](dataset/analysis/stage3_target_outcomes.csv) | `integration.ipynb` |
| [stage3_team_era_performance.csv](dataset/analysis/stage3_team_era_performance.csv) | `integration.ipynb` |
| [stage3_team_site_performance.csv](dataset/analysis/stage3_team_site_performance.csv) | `integration.ipynb` |
| [team_era.csv](dataset/analysis/team_era.csv) | `integration.ipynb` |
| [team_era_head_to_head.csv](dataset/analysis/team_era_head_to_head.csv) | `integration.ipynb` |
| [team_era_home_away.csv](dataset/analysis/team_era_home_away.csv) | `integration.ipynb` |
| [team_innings_metrics.csv](dataset/analysis/team_innings_metrics.csv) | `integration.ipynb` |
| [unmatched_official_innings.csv](dataset/analysis/unmatched_official_innings.csv) | `integration.ipynb` |
| [validation.csv](dataset/analysis/validation.csv) | `integration.ipynb` |
| [visiting_team_era.csv](dataset/analysis/visiting_team_era.csv) | `integration.ipynb` |

`fourth_innings_targets.csv` retains the earlier target-band innings/collapse summaries. `stage3_target_outcomes.csv` supplies the new outcome counts/percentages; these are complementary, not duplicate statistics. Player-era tables remain owned by batting/bowling, even though their HTML charts are stored in Integration.

## Static and interactive figures

Total: **67 PNG files**, **16 interactive HTML files**, and **4 local Plotly JavaScript assets**. HTML needs the asset in its own folder. Stage 3 intentionally provides four principal interactive charts, without redundant static copies.

### figures/Batting_EDA

| Figure stem | Formats | Generator |
| --- | --- | --- |
| `batting_01_scoring_rate_by_decade` | [PNG](figures/Batting_EDA/batting_01_scoring_rate_by_decade.png) | `batting_eda.ipynb` |
| `batting_02_average_by_decade` | [PNG](figures/Batting_EDA/batting_02_average_by_decade.png) | `batting_eda.ipynb` |
| `batting_03_mean_vs_median_runs` | [PNG](figures/Batting_EDA/batting_03_mean_vs_median_runs.png) | `batting_eda.ipynb` |
| `batting_04_centuries_rate_by_decade` | [PNG](figures/Batting_EDA/batting_04_centuries_rate_by_decade.png) | `batting_eda.ipynb` |
| `batting_05_ducks_rate_by_decade` | [PNG](figures/Batting_EDA/batting_05_ducks_rate_by_decade.png) | `batting_eda.ipynb` |
| `batting_06_boundaries_by_decade` | [PNG](figures/Batting_EDA/batting_06_boundaries_by_decade.png) | `batting_eda.ipynb` |
| `batting_07_dismissal_mix_by_decade` | [HTML](figures/Batting_EDA/batting_07_dismissal_mix_by_decade.html) / [PNG](figures/Batting_EDA/batting_07_dismissal_mix_by_decade.png) | `batting_eda.ipynb` |
| `batting_07b_dismissal_trends_facets` | [HTML](figures/Batting_EDA/batting_07b_dismissal_trends_facets.html) / [PNG](figures/Batting_EDA/batting_07b_dismissal_trends_facets.png) | `batting_eda.ipynb` |
| `batting_08_century_conversion` | [PNG](figures/Batting_EDA/batting_08_century_conversion.png) | `batting_eda.ipynb` |
| `batting_09_strike_rate_by_era` | [PNG](figures/Batting_EDA/batting_09_strike_rate_by_era.png) | `batting_eda.ipynb` |
| `batting_10_runs_vs_average_players` | [HTML](figures/Batting_EDA/batting_10_runs_vs_average_players.html) / [PNG](figures/Batting_EDA/batting_10_runs_vs_average_players.png) | `batting_eda.ipynb` |
| `batting_11_average_and_rate_by_innings_number` | [PNG](figures/Batting_EDA/batting_11_average_and_rate_by_innings_number.png) | `batting_eda.ipynb` |
| `batting_12_dismissal_mix_by_innings_number` | [PNG](figures/Batting_EDA/batting_12_dismissal_mix_by_innings_number.png) | `batting_eda.ipynb` |
| `batting_13_centuries_rate_by_innings_number` | [PNG](figures/Batting_EDA/batting_13_centuries_rate_by_innings_number.png) | `batting_eda.ipynb` |
| `batting_14_top_players_average_by_innings_number` | [PNG](figures/Batting_EDA/batting_14_top_players_average_by_innings_number.png) | `batting_eda.ipynb` |
| `batting_15_scoring_rate_by_team` | [HTML](figures/Batting_EDA/batting_15_scoring_rate_by_team.html) / [PNG](figures/Batting_EDA/batting_15_scoring_rate_by_team.png) | `batting_eda.ipynb` |
| `batting_16_runs_histogram` | [PNG](figures/Batting_EDA/batting_16_runs_histogram.png) | `batting_eda.ipynb` |
| `batting_17_not_out_rate_by_decade` | [PNG](figures/Batting_EDA/batting_17_not_out_rate_by_decade.png) | `batting_eda.ipynb` |
| `batting_18_average_by_role_by_decade` | [PNG](figures/Batting_EDA/batting_18_average_by_role_by_decade.png) | `batting_eda.ipynb` |
| `batting_19_centuries_timeline` | [HTML](figures/Batting_EDA/batting_19_centuries_timeline.html) / [PNG](figures/Batting_EDA/batting_19_centuries_timeline.png) | `batting_eda.ipynb` |
| `batting_20_top_six_average_by_decade` | [PNG](figures/Batting_EDA/batting_20_top_six_average_by_decade.png) | `batting_eda.ipynb` |
| `batting_final_01_top15_average_by_innings` | [PNG](figures/Batting_EDA/batting_final_01_top15_average_by_innings.png) | `batting_eda.ipynb` |
| `batting_final_02_strike_rate_spread_by_era` | [PNG](figures/Batting_EDA/batting_final_02_strike_rate_spread_by_era.png) | `batting_eda.ipynb` |
| `batting_final_03_top_six_average_by_decade` | [PNG](figures/Batting_EDA/batting_final_03_top_six_average_by_decade.png) | `batting_eda.ipynb` |

### figures/Bowling_EDA

| Figure stem | Formats | Generator |
| --- | --- | --- |
| `bowling_01_over_length_by_decade` | [PNG](figures/Bowling_EDA/bowling_01_over_length_by_decade.png) | `bowling.ipynb` |
| `bowling_02_economy_by_decade` | [PNG](figures/Bowling_EDA/bowling_02_economy_by_decade.png) | `bowling.ipynb` |
| `bowling_03_economy_spread_by_decade` | [PNG](figures/Bowling_EDA/bowling_03_economy_spread_by_decade.png) | `bowling.ipynb` |
| `bowling_04_average_and_strike_rate` | [PNG](figures/Bowling_EDA/bowling_04_average_and_strike_rate.png) | `bowling.ipynb` |
| `bowling_05_top_bowlers_wickets_per_innings` | [PNG](figures/Bowling_EDA/bowling_05_top_bowlers_wickets_per_innings.png) | `bowling.ipynb` |
| `bowling_06_team_economy_heatmap` | [PNG](figures/Bowling_EDA/bowling_06_team_economy_heatmap.png) | `bowling.ipynb` |
| `bowling_07_dots_and_boundaries_since_2002` | [PNG](figures/Bowling_EDA/bowling_07_dots_and_boundaries_since_2002.png) | `bowling.ipynb` |
| `bowling_final_01_economy_rise` | [PNG](figures/Bowling_EDA/bowling_final_01_economy_rise.png) | `bowling.ipynb` |
| `bowling_final_02_top_bowlers_interactive` | [HTML](figures/Bowling_EDA/bowling_final_02_top_bowlers_interactive.html) / [PNG](figures/Bowling_EDA/bowling_final_02_top_bowlers_interactive.png) | `bowling.ipynb` |

### figures/FOW_Partnership_EDA

| Figure stem | Formats | Generator |
| --- | --- | --- |
| `fow_05_collapse_rate_by_decade` | [PNG](figures/FOW_Partnership_EDA/fow_05_collapse_rate_by_decade.png) | `fow_partnership.ipynb` |
| `fow_06_collapses_by_innings` | [PNG](figures/FOW_Partnership_EDA/fow_06_collapses_by_innings.png) | `fow_partnership.ipynb` |
| `fow_07_collapse_rate_by_team` | [PNG](figures/FOW_Partnership_EDA/fow_07_collapse_rate_by_team.png) | `fow_partnership.ipynb` |
| `fow_partnership_final_01_runs_by_wicket` | [PNG](figures/FOW_Partnership_EDA/fow_partnership_final_01_runs_by_wicket.png) | `fow_partnership.ipynb` |
| `fow_partnership_final_02_collapses_and_tail` | [PNG](figures/FOW_Partnership_EDA/fow_partnership_final_02_collapses_and_tail.png) | `fow_partnership.ipynb` |
| `partnership_01_runs_by_wicket` | [PNG](figures/FOW_Partnership_EDA/partnership_01_runs_by_wicket.png) | `fow_partnership.ipynb` |
| `partnership_02_median_and_big_stands` | [PNG](figures/FOW_Partnership_EDA/partnership_02_median_and_big_stands.png) | `fow_partnership.ipynb` |
| `partnership_03_median_heatmap` | [PNG](figures/FOW_Partnership_EDA/partnership_03_median_heatmap.png) | `fow_partnership.ipynb` |
| `partnership_04_century_stands_by_decade` | [PNG](figures/FOW_Partnership_EDA/partnership_04_century_stands_by_decade.png) | `fow_partnership.ipynb` |
| `partnership_08_tail_share_by_decade` | [PNG](figures/FOW_Partnership_EDA/partnership_08_tail_share_by_decade.png) | `fow_partnership.ipynb` |
| `partnership_09_tail_by_wicket` | [PNG](figures/FOW_Partnership_EDA/partnership_09_tail_by_wicket.png) | `fow_partnership.ipynb` |

### figures/Integration

| Figure stem | Formats | Generator |
| --- | --- | --- |
| `01_tempo_and_draws` | [PNG](figures/Integration/01_tempo_and_draws.png) | `integration.ipynb` |
| `02_early_wickets_and_draws` | [HTML](figures/Integration/02_early_wickets_and_draws.html) / [PNG](figures/Integration/02_early_wickets_and_draws.png) | `integration.ipynb` |
| `03_batter_leaderboard` | [HTML](figures/Integration/03_batter_leaderboard.html) | `batting_eda.ipynb` |
| `03_bowler_leaderboard` | [HTML](figures/Integration/03_bowler_leaderboard.html) | `bowling.ipynb` |
| `03_player_leaders` | [PNG](figures/Integration/03_player_leaders.png) | `integration.ipynb` |
| `04_innings_comparison` | [PNG](figures/Integration/04_innings_comparison.png) | `integration.ipynb` |
| `05_batting_position` | [PNG](figures/Integration/05_batting_position.png) | `integration.ipynb` |
| `06_bowling_style` | [PNG](figures/Integration/06_bowling_style.png) | `integration.ipynb` |
| `07_team_era` | [HTML](figures/Integration/07_team_era.html) / [PNG](figures/Integration/07_team_era.png) | `integration.ipynb` |
| `08_host_conditions` | [PNG](figures/Integration/08_host_conditions.png) | `integration.ipynb` |
| `09_home_advantage_eda` | [HTML](figures/Integration/09_home_advantage_eda.html) / [PNG](figures/Integration/09_home_advantage_eda.png) | `integration.ipynb` |
| `09b_same_team_home_away_eda` | [PNG](figures/Integration/09b_same_team_home_away_eda.png) | `integration.ipynb` |
| `10_batting_and_bowling_averages` | [PNG](figures/Integration/10_batting_and_bowling_averages.png) | `integration.ipynb` |
| `stage3_a_target_outcomes` | [HTML](figures/Integration/stage3_a_target_outcomes.html) | `integration.ipynb` |
| `stage3_b_host_styles` | [HTML](figures/Integration/stage3_b_host_styles.html) | `integration.ipynb` |
| `stage3_c_first_leads` | [HTML](figures/Integration/stage3_c_first_leads.html) | `integration.ipynb` |
| `stage3_d_team_performance` | [HTML](figures/Integration/stage3_d_team_performance.html) | `integration.ipynb` |

### figures/Matches_EDA

| Figure stem | Formats | Generator |
| --- | --- | --- |
| `matches_01_matches_per_decade` | [PNG](figures/Matches_EDA/matches_01_matches_per_decade.png) | `matches_players.ipynb` |
| `matches_02_results_by_decade` | [PNG](figures/Matches_EDA/matches_02_results_by_decade.png) | `matches_players.ipynb` |
| `matches_03_match_length` | [PNG](figures/Matches_EDA/matches_03_match_length.png) | `matches_players.ipynb` |
| `matches_04_toss_choice_by_decade` | [PNG](figures/Matches_EDA/matches_04_toss_choice_by_decade.png) | `matches_players.ipynb` |
| `matches_05_toss_advantage` | [PNG](figures/Matches_EDA/matches_05_toss_advantage.png) | `matches_players.ipynb` |
| `matches_06_home_away_by_decade` | [PNG](figures/Matches_EDA/matches_06_home_away_by_decade.png) | `matches_players.ipynb` |
| `matches_07_home_vs_away_by_team` | [PNG](figures/Matches_EDA/matches_07_home_vs_away_by_team.png) | `matches_players.ipynb` |
| `matches_08_team_win_heatmap` | [PNG](figures/Matches_EDA/matches_08_team_win_heatmap.png) | `matches_players.ipynb` |
| `matches_final_01_draws_collapse` | [PNG](figures/Matches_EDA/matches_final_01_draws_collapse.png) | `matches_players.ipynb` |
| `matches_final_02_team_dominance_interactive` | [HTML](figures/Matches_EDA/matches_final_02_team_dominance_interactive.html) / [PNG](figures/Matches_EDA/matches_final_02_team_dominance_interactive.png) | `matches_players.ipynb` |

### figures/PLayers_EDA

| Figure stem | Formats | Generator |
| --- | --- | --- |
| `players_01_left_handed_debutants` | [PNG](figures/PLayers_EDA/players_01_left_handed_debutants.png) | `matches_players.ipynb` |
| `players_02_age_at_debut` | [PNG](figures/PLayers_EDA/players_02_age_at_debut.png) | `matches_players.ipynb` |

## Historical material and submission boundary

- **No orphan analytical tables or figures were found:** every pre-existing file under the generated-output folders was produced by the clean workflow. Earlier EDA and final-labelled owner figures remain available; ?final? in a filename is not a Stage 5 selection decision.
- Existing files in `submission/` are historical report/presentation drafts and were not edited or certified against the frozen analyses. Update them in Stage 5.
- `inspect_data.py`, `inspection_report.md` and `CLAUDE.md` are historical project/inspection material, not current reproduction instructions. Some contain old scheduling or notebook-name references; use README and TEAM_GUIDE for the current workflow. They were retained rather than deleted.
- The published listing supports attribution to bhuvaneshprasad, but the exact original download and snapshot licence remain unverified. Confirm redistribution terms before public data distribution.
- No new research, metrics or charts were introduced. Stage 5 remains visual selection, report/slides, accessibility/citation checks, rehearsal and packaging.

## Bounded structural cleanup validation

Stage 3 functions were moved unchanged into integration and the two external Stage 3 scripts removed. Integration executed once; all six directly affected tests passed. All 11 Stage 3 CSVs (and all 46 analytical CSVs) remained byte-identical. The four Stage 3 HTML data/layout/config specifications were unchanged. Raw and cleaned inputs were unchanged. The eight-notebook workflow and unrelated tests were not rerun. See the separate structural-cleanup entry in the sanitized validation JSON.
