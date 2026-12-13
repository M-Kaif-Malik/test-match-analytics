# Test Match Analytics

CS-366 Data Visualization project by **Kaif, Hamza, Muzammil and Maheen**. Stages 1–3 are analytically frozen. Kaif handles final integration and submission preparation.

The local snapshot covers **2,537 men's Tests**, starting **15 March 1877–30 March 2024**. The final match ended **3 April 2024**; “through March 2024” refers to match starts. The 2020s are partial.

- [Integration notebook](notebooks/integration.ipynb)
- [Ownership and execution guide](TEAM_GUIDE.md)
- [Final output inventory](ANALYTICAL_INVENTORY.md)
- [Rebuild evidence](workflow_validation.json) and [offline HTML checks](html_validation.json)
- [Existing submission files](submission/) — retained drafts, not certified as updated for Stages 1–3.

## Repository

| Location | Contents |
| --- | --- |
| `dataset/raw/` | Six supplied source CSVs; never modified |
| `dataset/data/` | Generated match/date lookup |
| `dataset/cleaned/` | Cleaned owner tables, reductions and batting sample |
| `dataset/analysis/` | Integration tables, owner era leaderboards and Stage 3 outputs |
| `notebooks/` | Eight notebooks, helpers, runners and regression tests |
| `figures/` | Owner/integration PNGs, interactive HTML and local Plotly assets |
| `submission/` | Existing report and presentation; communication work remains separate |

## Reproduce

Use the versions in `requirements.txt` with a compatible Python environment. The validated versions and status are in `workflow_validation.json`. Plotly PNG export additionally requires Chrome/Chromium through Kaleido. The validator installs nothing.

```powershell
python -m pip install -r requirements.txt
python notebooks/validate_workflow.py
```

The runner copies **only raw inputs and notebook/helper code** to a fresh temporary directory, executes eight notebooks in order, then runs the regression suite once against rebuilt outputs. It records output generators, comparisons with workspace files, raw-file integrity and export warnings. It retains the temporary build for inspection and does not overwrite workspace datasets/notebooks. The local build path is printed to the console; saved JSON uses placeholders instead of personal absolute paths. Diagnose failures before restarting completed notebooks.

For an in-place rebuild, run each notebook top to bottom with its working directory set to `notebooks/`:

1. `match_lookup.ipynb`
2. `matches_players.ipynb`
3. `batting_clean.ipynb`
4. `batting_reduction.ipynb`
5. `batting_eda.ipynb`
6. `bowling.ipynb`
7. `fow_partnership.ipynb`
8. `integration.ipynb`

Integration consumes both owner-generated era leaderboards: it is **not self-contained from raw inputs**. Its earlier sections generate the innings/match tables used by Stage 3. All Stage 3 functions now live in integration: shared constants/utilities in its setup cell and investigation functions immediately before A, B, D and C. A full run includes everything. With current upstream tables, a partial refresh can run from the Stage 3 setup cell onward. No manually generated analytical tables or external Stage 3 runner are required.

Standalone checks, when needed separately:

```powershell
python -m unittest discover -s notebooks -p "test_*.py" -v
python notebooks/validate_html.py
```

The workflow runner already runs the regression suite; do not repeat it immediately afterward. HTML validation uses Kaleido's installed browser-control dependency with external HTTP(S) requests blocked.

## Outputs and interpretation

The [inventory](ANALYTICAL_INVENTORY.md) maps analytical tables and figures to generators. Batting and bowling owners generate player-era rankings, sensitivity tables and leaderboard HTML; integration consumes them.

Stage 3 principal charts: [targets](figures/Integration/stage3_a_target_outcomes.html), [pace/spin](figures/Integration/stage3_b_host_styles.html), [teams](figures/Integration/stage3_d_team_performance.html), [first-innings leads](figures/Integration/stage3_c_first_leads.html). **Keep each HTML beside its folder's `plotly.min.js`** for offline sharing. Download the folder and open HTML locally; GitHub's file viewer does not execute it.

Batting average uses batter runs/dismissals; bowling average uses charged runs/credited wickets. Economy is per six legal balls, with historical over-length handling. Player/team indices use different benchmarks. Missing historical ball counts are not zero. Collapse eligibility requires verified FOW and sufficient wickets, so denominators differ from all innings/chases. First-innings leads require evidence both innings ended. Host country is not designated home team. Frequencies and environment comparisons are descriptive, not predictions or causal estimates.

## Provenance and reuse

Project records attribute the supplied snapshot to **bhuvaneshprasad**. The [public Hugging Face listing](https://huggingface.co/datasets/bhuvaneshprasad/test-cricket-dataset-1877-2014/tree/main) contains six correspondingly named tables. Its title says “1877-2014”; the **local snapshot's dates** determine project coverage. Older notes mention Kaggle, but an exact original download URL and chain of custody have not been established. The listing does not establish byte-for-byte identity with local files.

A reuse licence for the snapshot has **not been verified**. Do not label it public domain or invent a licence; confirm permission before public dataset redistribution. Player images are not used. Historical missingness, unequal schedules, broad eras and workload thresholds remain limitations.

`inspect_data.py` and `inspection_report.md` are historical inspection material, not part of the current reproduction workflow.
