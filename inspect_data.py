"""
Test Cricket dataset: first inspection (read-only, changes nothing).

How to run:
  1. Put this file in your project folder.
  2. Put the 6 CSVs in a folder (default: data/raw/) or change DATA_DIR below.
  3. Run:  python inspect_data.py
  4. It prints everything and also saves inspection_report.md. Share that file with the team.
"""
import glob
import os
import re
import sys
from contextlib import redirect_stdout
from io import StringIO

import numpy as np
import pandas as pd

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Datasets")
pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 60)
pd.set_option("display.max_colwidth", 40)

# words that usually mean "missing" in scraped cricket data
HIDDEN_NA = {"", "-", "--", "na", "n/a", "nan", "none", "null", "dnb", "tdnb", "absent", "sub", "?"}

FILES = {  # name in report -> keyword in the file name
    "matches": "matches",
    "batting": "batting",
    "bowling": "bowling",
    "fow": "fow",
    "partnership": "partnership",
    "players": "players",
}


def find_file(keyword):
    hits = [f for f in glob.glob(os.path.join(DATA_DIR, "*.csv")) if keyword in os.path.basename(f).lower()]
    return hits[0] if hits else None


def to_num(s):
    """Convert a column to numbers: strips '*' (not out) and commas; non-numbers become NaN."""
    return pd.to_numeric(s.astype(str).str.replace(r"[*,\s]", "", regex=True), errors="coerce")


def section(title):
    print(f"\n\n## {title}\n")


def profile_table(name, df):
    section(f"{name}: {len(df):,} rows × {df.shape[1]} columns")
    print(f"Fully duplicated rows: {df.duplicated().sum():,}\n")
    rows = []
    for c in df.columns:
        s = df[c]
        as_txt = s.astype(str).str.strip().str.lower()
        hidden = as_txt.isin(HIDDEN_NA) & s.notna()
        num = to_num(s)
        text_in_num = s.notna() & num.isna() & ~hidden
        numeric_like = num.notna().mean() > 0.5 and not pd.api.types.is_numeric_dtype(s)
        rows.append({
            "column": c,
            "dtype": str(s.dtype),
            "missing %": round(s.isna().mean() * 100, 1),
            "hidden missing": int(hidden.sum()),
            "unique": s.nunique(dropna=True),
            "numbers stored as text": "YES" if numeric_like else "",
            "non-numeric examples": ", ".join(map(str, s[text_in_num].unique()[:4])) if numeric_like else "",
            "values with *": int(s.astype(str).str.contains(r"\*", regex=True).sum()) if numeric_like else "",
            "examples": ", ".join(map(str, s.dropna().unique()[:3]))[:60],
        })
    print(pd.DataFrame(rows).to_markdown(index=False))

    # small categorical columns: show all values (spot inconsistent spellings)
    cats = [c for c in df.columns if not pd.api.types.is_numeric_dtype(df[c]) and 1 < df[c].nunique() <= 40]
    for c in cats:
        print(f"\n**Values of `{c}`:**")
        print(df[c].value_counts(dropna=False).to_markdown())

    # numeric summary
    nums = {c: to_num(df[c]) for c in df.columns}
    nums = pd.DataFrame({c: v for c, v in nums.items() if v.notna().mean() > 0.5})
    if not nums.empty:
        print("\n**Numeric summary (after converting text to numbers):**")
        print(nums.describe().T[["count", "min", "50%", "max"]].round(2).to_markdown())


def main():
    out = StringIO()
    tables = {}
    for name, kw in FILES.items():
        path = find_file(kw)
        if path is None:
            print(f"!! Could not find a CSV with '{kw}' in its name inside {DATA_DIR}")
            continue
        tables[name] = pd.read_csv(path, low_memory=False)
        print(f"Loaded {name:12s} <- {path}  ({os.path.getsize(path) / 1e6:.1f} MB)")

    with redirect_stdout(out):
        print("# Test Cricket dataset — inspection report\n")
        print("| table | rows | columns |\n|---|---|---|")
        for n, d in tables.items():
            print(f"| {n} | {len(d):,} | {d.shape[1]} |")

        for n, d in tables.items():
            profile_table(n, d)

        m = tables.get("matches")
        # ---------------- matches-specific checks ----------------
        if m is not None:
            section("Matches: dates, keys and redundant columns")
            for c in ["Match Start Date", "Match End Date"]:
                if c in m:
                    d = pd.to_datetime(m[c], errors="coerce", dayfirst=False)
                    print(f"- `{c}`: earliest {d.min()}, latest {d.max()}, failed to parse: {d.isna().sum()} "
                          f"(examples of raw values: {list(m[c].dropna().astype(str).unique()[:3])})")
            if {"Match Start Date", "Match End Date"} <= set(m.columns):
                s = pd.to_datetime(m["Match Start Date"], errors="coerce")
                e = pd.to_datetime(m["Match End Date"], errors="coerce")
                length = (e - s).dt.days + 1
                print(f"- Match length (days): {length.value_counts().sort_index().to_dict()}")
                dec = (s.dt.year // 10 * 10)
                print("\n**Matches per decade:**")
                print(dec.value_counts().sort_index().to_markdown())
            print(f"\n- Duplicate `Match ID`: {m['Match ID'].duplicated().sum()}")
            for c in m.columns:
                if m[c].nunique(dropna=True) <= 1:
                    print(f"- Constant column (redundant): `{c}` = {m[c].dropna().unique()[:1].tolist()}")
            if {"Team1 Name", "Team2 Name"} <= set(m.columns):
                teams = pd.concat([m["Team1 Name"], m["Team2 Name"]]).value_counts()
                print("\n**All team names (check for inconsistent spellings):**")
                print(teams.to_markdown())
            for c in ["Team1 Playing 11", "Debut Players", "Team1 Captain", "MOM Player"]:
                if c in m and m[c].notna().any():
                    print(f"\n- Example `{c}`: {str(m[c].dropna().iloc[0])[:200]}")
            if "Match Result Text" in m:
                pattern = (m["Match Result Text"].astype(str)
                           .str.replace(r"\d+", "N", regex=True).str.replace(r"won by .*", "won by ...", regex=True))
                print("\n**Result text patterns (numbers replaced by N):**")
                print(pattern.value_counts().head(15).to_markdown())
            if {"Toss Winner", "Match Winner"} <= set(m.columns):
                print(f"\n- Toss Winner values look like: {m['Toss Winner'].dropna().unique()[:4]}")
                print(f"- Match Winner values look like: {m['Match Winner'].dropna().unique()[:4]}")

        # ---------------- linking checks ----------------
        section("Linking: Match ID across tables")
        if m is not None:
            mids = set(m["Match ID"])
            print("| table | rows | distinct Match IDs | IDs not found in matches (orphans) | matches with no rows here |")
            print("|---|---|---|---|---|")
            for n in ["batting", "bowling", "fow", "partnership"]:
                if n in tables and "Match ID" in tables[n]:
                    ids = set(tables[n]["Match ID"])
                    print(f"| {n} | {len(tables[n]):,} | {len(ids):,} | {len(ids - mids):,} | {len(mids - ids):,} |")

        section("Linking: which player ID do the other tables use?")
        p = tables.get("players")
        if p is not None:
            pid = set(p["player_id"].dropna())
            pobj = set(p["player_object_id"].dropna())
            pname = set(p["player_name"].dropna().astype(str))
            print(f"players_info: {p['player_id'].nunique():,} player_id values, "
                  f"duplicate player_id: {p['player_id'].duplicated().sum()}\n")
            print("| table.column | example values | % match player_id | % match player_object_id | % match player_name |")
            print("|---|---|---|---|---|")
            checks = [("batting", "batsman"), ("batting", "bowler"), ("batting", "fielders"),
                      ("bowling", "bowler id"), ("fow", "player"),
                      ("partnership", "player1"), ("partnership", "player2")]
            for t, c in checks:
                if t in tables and c in tables[t]:
                    v = tables[t][c].dropna()
                    num = to_num(v).dropna()
                    a = num.isin(pid).mean() * 100 if len(num) else 0
                    b = num.isin(pobj).mean() * 100 if len(num) else 0
                    nm = v.astype(str).isin(pname).mean() * 100
                    print(f"| {t}.{c} | {', '.join(map(str, v.unique()[:3]))} | {a:.1f}% | {b:.1f}% | {nm:.1f}% |")
            print("\n→ The column with ~100% in one of the last three columns tells you how to join to players_info.")

        # ---------------- derivable / redundant checks ----------------
        section("Derivable columns (redundant?)")
        b = tables.get("batting")
        if b is not None and {"runs", "balls", "strikeRate"} <= set(b.columns):
            r, bl, sr = to_num(b["runs"]), to_num(b["balls"]), to_num(b["strikeRate"])
            calc = r / bl * 100
            ok = (calc - sr).abs() < 0.6
            valid = calc.notna() & sr.notna() & np.isfinite(calc)
            print(f"- batting `strikeRate` = runs/balls×100 for {ok[valid].mean() * 100:.1f}% of rows where both exist")
        if b is not None and "isOut" in b:
            print(f"- batting `isOut` values: {b['isOut'].value_counts(dropna=False).to_dict()}")
        bw = tables.get("bowling")
        if bw is not None and {"overs", "conceded", "economy"} <= set(bw.columns):
            ov = to_num(bw["overs"])
            balls_from_overs = np.floor(ov) * 6 + (ov - np.floor(ov)).round(1) * 10
            true_overs = balls_from_overs / 6
            calc = to_num(bw["conceded"]) / true_overs
            valid = calc.notna() & to_num(bw["economy"]).notna() & np.isfinite(calc)
            ok = (calc - to_num(bw["economy"])).abs() < 0.06
            print(f"- bowling `economy` = conceded/overs (overs like 12.3 = 12 overs 3 balls) for "
                  f"{ok[valid].mean() * 100:.1f}% of rows")
            if "balls" in bw:
                okb = (balls_from_overs - to_num(bw["balls"])).abs() < 1
                print(f"- bowling `balls` derivable from `overs` (6-ball overs) for {okb[balls_from_overs.notna() & to_num(bw['balls']).notna()].mean() * 100:.1f}% of rows "
                      "(old matches may use 8-ball overs!)")
        pt = tables.get("partnership")
        if pt is not None and {"player1 runs", "player2 runs", "partnership runs"} <= set(pt.columns):
            s = to_num(pt["player1 runs"]) + to_num(pt["player2 runs"])
            diff = to_num(pt["partnership runs"]) - s
            print(f"- partnership runs = player1 + player2 runs exactly for {(diff == 0).mean() * 100:.1f}% of rows; "
                  f"median difference (extras) = {diff.median()}")

        # ---------------- detail coverage over time ----------------
        section("How data detail changes over time (non-missing % by decade)")
        if m is not None and "Match Start Date" in m:
            dec = m[["Match ID"]].assign(decade=pd.to_datetime(m["Match Start Date"], errors="coerce").dt.year // 10 * 10)
            for n, cols in [("batting", ["balls", "fours", "sixes", "strikeRate"]),
                            ("bowling", ["maidens", "dots", "wides", "noballs", "balls"]),
                            ("partnership", ["partnership balls"])]:
                if n in tables:
                    d = tables[n].merge(dec, on="Match ID", how="left")
                    present = [c for c in cols if c in d]
                    cov = d.groupby("decade")[present].apply(lambda g: g.apply(lambda s: to_num(s).notna().mean() * 100)).round(0)
                    print(f"\n**{n}:**")
                    print(cov.to_markdown())

        if p is not None:
            section("players_info: privacy / redundant columns")
            for c in ["gender", "image_url", "image_metadata", "dod", "dob"]:
                if c in p:
                    print(f"- `{c}`: {p[c].notna().mean() * 100:.0f}% filled, {p[c].nunique()} unique, "
                          f"e.g. {list(p[c].dropna().astype(str).unique()[:2])}")

    report = out.getvalue()
    print(report)
    with open("inspection_report.md", "w", encoding="utf-8") as f:
        f.write(report)
    print("\nSaved: inspection_report.md")


if __name__ == "__main__":
    main()