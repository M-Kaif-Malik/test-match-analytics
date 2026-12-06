# Team guide: Test Cricket data visualization project

Overall question: **"How has Test cricket changed in 147 years?"**
Dataset: Test Cricket Matches Dataset 1877–2024 (Kaggle, bhuvaneshprasad). Raw files are in `dataset/raw/` (never edit them).

## 1. Set up (10 minutes)

1. Clone the repo and open the folder in VS Code.
2. Install packages: `pip install pandas numpy matplotlib plotly kaleido nbformat ipykernel jupyter`
3. Open `notebooks/match_lookup.ipynb`, choose your Python kernel, and run it top to bottom. It must create `dataset/data/match_lookup.csv` with **2,537 rows**. If you get 2,537, your setup works.

## 2. Who owns what

| Person | Tables | Notebook | Questions to answer |
|---|---|---|---|
| Kaif | Batting + linking all tables + story | `batting.ipynb`, `integration.ipynb` | Has scoring got faster? Centuries/ducks over time? Dismissal types over time? |
| Hamza | Matches + players_info (needed first) | `matches_players.ipynb` | Are draws dying out? Does the toss help? Home advantage? Team dominance by era |
| Muzammil | Fall of wickets + partnerships | `fow_partnership.ipynb` | Which wicket partnerships give most runs? Are collapses more common? Tail-end contribution? |
| Maheen | Bowling + ethics/design/limitations | `bowling.ipynb` | Has economy gone up? Wickets per innings for top bowlers over time? |

## 3. The tables

| File | Rows | One row = |
|---|---|---|
| `test_matches_data.csv` | 2,537 | one Test match |
| `test_batting_card.csv` | 101,574 | one batter in one innings |
| `test_bowling_card.csv` | 49,120 | one bowler in one innings |
| `test_fow_card.csv` | 78,728 | one fall of wicket |
| `test_partnership_card.csv` | 81,223 | one partnership |
| `players_info.csv` | 6,701 | one player |

Rules for joining tables:
- Join tables on **`Match ID`** (no orphans, every match is in every table).
- Join players on **`player_id`** (not `player_object_id`).
- **Never join on player names** (74 names are shared by different players).
- Batting, bowling, FOW and partnership tables have **no date**. Get it by merging with `dataset/data/match_lookup.csv` on `Match ID`:
  ```python
  lookup = pd.read_csv('../dataset/data/match_lookup.csv', parse_dates=['start_date'])
  df = df.merge(lookup[['Match ID', 'year', 'decade']], on='Match ID', how='left')
  ```
- Never change `Match ID` or `player_id` values.
- All known problems in each table are listed in `inspection_report.md`. Read the part for your tables first.

## 4. Every notebook uses the SAME sections

1. **Raw profile** ("before" snapshot): `profile_table(df)`
2. **Cleaning**: one sub-step per problem. For each: the problem, the fix, why, and counts before/after. End with a cleaning-log table (`CleaningLog` in `style.py`).
3. **Reduction**: one technique (aggregation, sampling or PCA), why, and size before/after.
4. **Exploratory analysis**: charts. After each chart a markdown cell with: *What this shows / Findings (exact numbers) / Why it matters*.
5. **Top 3 insights**: finding + number + real-world meaning.
6. **2 final polished charts**: the title states the finding.
7. **Save the cleaned table** to `dataset/cleaned/<table>_clean.csv`.

Start every notebook with:
```python
import pandas as pd, numpy as np
import matplotlib.pyplot as plt
import plotly.express as px
from style import *
setup_style()
```

## 5. Chart rules (marks are lost for breaking these)

- Use the shared colours from `style.py`. **A team has the same colour in every chart** (`team_color('India')`).
- Bar charts start at zero. Label axes with units. Titles say the finding.
- Use the **median** for skewed data and say why.
- The **2020s decade is partial** (data ends March 2024): leave it out of trend comparisons or label it (`decade_label(2020)` gives "2020s*").
- At least **6 good charts** per person's part, and at least **2 interactive** (Plotly) in the whole project. Kaif and Hamza make one each.
- Save charts with `save_chart(fig, 'bowling_01_economy_by_decade')` (name pattern: `<table>_XX_name`). They go to `figures/`.
- Show tables with `display()`, whole numbers, with units.
- **Every number in your text must come from running code.** Never guess or type a number from memory.
- Write for a beginner: short code comments, plain-English markdown. You will present your own part.

## 6. Git: how not to break each other's work

- Work **only in your own notebook** (and your own files in `dataset/cleaned/` and `figures/`).
- Do not edit `style.py` or `match_lookup.ipynb`. If you need a change, message Kaif.
- Before you start: `git pull`. When you finish something: `git add <your files>`, `git commit -m "short message"`, `git push`.
- If git shows a conflict, stop and message Kaif. Do not delete anything.

## 7. Deadlines

| When | What |
|---|---|
| Tue 12 pm | Hamza: cleaned matches table pushed |
| Tue 2 pm | Everyone: cleaned table pushed + your top 3 insights with numbers |
| Tue 6 pm | 2 final charts each |
| Tue night | Report section (Kaif ~6 pages, Hamza ~4, Muzammil ~3, Maheen ~2–3 incl. ethics) |
| Wed 12 pm | Slides (2–3 each) |
| Wed afternoon | Timed rehearsal, submit |

Ethics section (Maheen leads, everyone contributes notes): colourblind-friendly colours, bias in the data (mostly men's cricket, old records are incomplete), privacy (`dod` = date of death, player photos are copyrighted so we drop them).
