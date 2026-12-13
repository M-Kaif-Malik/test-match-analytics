# Team guide — frozen analytical workflow

Stages 1–3 are complete. Kaif handles remaining integration/submission preparation; no further technical work is assigned to teammates. Preserve existing ownership and contributions. No new investigations are required.

## Responsibilities and execution order

Run from `notebooks/`, in this order:

| Order | Notebook | Owner / responsibility | Inputs and products |
| --- | --- | --- | --- |
| 1 | `match_lookup.ipynb` | Kaif: linking | Raw matches → match/date lookup |
| 2 | `matches_players.ipynb` | Hamza: matches/players | Raw inputs + lookup → cleaned matches/players, reductions, figures |
| 3 | `batting_clean.ipynb` | Kaif: batting cleaning | Raw batting + lookup → cleaned batting |
| 4 | `batting_reduction.ipynb` | Kaif: reduction | Cleaned batting → aggregates and reproducible sample |
| 5 | `batting_eda.ipynb` | Kaif: batting analysis | Reductions + cleaned players → figures, SR sensitivity, batter-era tables/HTML |
| 6 | `bowling.ipynb` | Maheen: bowling | Raw bowling + lookup + cleaned players → cleaned bowling, figures, bowler-era tables/HTML |
| 7 | `fow_partnership.ipynb` | Muzammil: FOW/partnerships | Raw scorecards + lookup + cleaned matches → verified outputs and figures |
| 8 | `integration.ipynb` | Kaif: integration/synthesis | Cleaned owner outputs + leaderboards → integrated outputs, Stage 3 A → B → D → C |

There is no `batting.ipynb`; its work is split across three notebooks. Both owner leaderboards must precede integration. See [README](README.md) for reproduction commands.

## Shared code and checks

- `style.py`: paths, colours, formatting and chart exports. HTML uses local Plotly assets; Plotly PNG export needs Kaleido and Chrome/Chromium. Export warnings are not successful PNG exports.
- `scorecard_validation.py`: played-innings mapping, FOW reconciliation, collapse eligibility and partnership sensitivity.
- Stage 3 calculations and charts are notebook-defined in `integration.ipynb`, with common setup and A/B/D/C function cells. Its tests load these definitions without executing analysis cells.
- `inspect_data.py`: historical inspection utility; not part of current reproduction.
- `validate_workflow.py`: isolated raw-to-output rebuild, output comparison and one regression-suite run; preserves workspace data/notebooks.
- `validate_html.py`: offline browser loading and selector checks; no cricket-statistic calculation.
- `test_scorecard_validation.py`, `test_era_leaderboards.py`, `test_stage3_analysis.py`: regression suite; run via `python -m unittest discover -s notebooks -p "test_*.py" -v`, or let the workflow runner run it once.

Evidence: [workflow_validation.json](workflow_validation.json), [html_validation.json](html_validation.json). Generators and historical files: [inventory](ANALYTICAL_INVENTORY.md).

## Interpretation and presentation

Join by match/player IDs, never names. Aggregate before joining scorecard rows to outcomes. Distinguish genuine zero scores from missing/unplayed innings. Use official totals for match situations, batter totals for batting averages, and credited wickets for bowling rates. Show eligible sample sizes and thresholds.

Use shared colours, readable labels and units; retain the approved Stage 3 win-percentage colour scale. Label partial-2020s coverage. Historical frequencies are not predictions; host comparisons do not isolate pitch effects. Share HTML with its adjacent `plotly.min.js`.

Local coverage is men's Test starts from March 1877 through March 2024; the final match ended in April. Historical coverage and scorecard discrepancies limit comparisons. See [provenance and reuse](README.md#provenance-and-reuse) for the public listing and unverified licence. Old Kaggle attribution is not a verified download record.

## Remaining submission work

After Stage 4 approval: select final visuals; prepare report/presentation from frozen results; verify captions, citations, attribution and accessibility; rehearse to the assignment duration; package offline charts with JavaScript assets. Existing report/slides are historical drafts. Do not delete earlier exploration, add analyses or commit automatically.
