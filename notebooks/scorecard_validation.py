"""Shared scorecard checks for owner and integration notebooks; no file writes.

These checks establish analytical eligibility, not corrections to disputed scores.
Raw batting slots retain chronological innings numbers, including unplayed slots.
"""
import numpy as np
import pandas as pd

KEY = ["Match ID", "innings"]


def scorecard_innings(matches, raw_batting):
    """Map chronological innings to team innings; retain only evidenced batting."""
    matches = matches.rename(columns={"Team1 Name": "team1", "Team2 Name": "team2"})
    base = raw_batting[KEY + ["team"]].drop_duplicates().sort_values(KEY)
    assert not base.duplicated(KEY).any()
    base["team_innings"] = base.groupby(["Match ID", "team"]).cumcount() + 1
    scores = []
    for t in (1, 2):
        for i in (1, 2):
            fields = [f"Innings{i} Team{t} {label}" for label in
                      ("Runs Scored", "Wickets Fell", "Extras Rec")]
            score = matches[["Match ID", f"team{t}", *fields]].copy()
            score.columns = ["Match ID", "team", "score_runs", "score_wickets", "score_extras"]
            score["team_innings"] = i
            scores.append(score)
    scores = pd.concat(scores, ignore_index=True)
    joined = base.merge(scores, on=["Match ID", "team", "team_innings"], validate="one_to_one")
    assert len(joined) == len(base)
    missing = scores.dropna(subset=["score_runs"]).merge(
        base, on=["Match ID", "team", "team_innings"], how="left", validate="one_to_one")
    played = raw_batting.loc[raw_batting["wicketType"].ne("DNB"), KEY].drop_duplicates()
    return joined.merge(played, on=KEY, validate="one_to_one"), missing[missing["innings"].isna()].copy()


def reconcile_fow(raw_fow, raw_batting, innings):
    """Return retained dismissal events, reason flags and conditional collapse metrics.

    Unlinked events remain visible but cannot certify a collapse. An all-out score
    below/above the final wicket score is unresolved, not silently repaired.
    """
    fow = raw_fow.dropna(subset=["wicket"]).copy()
    fow = fow.merge(raw_batting[KEY + ["team", "batsman", "wicketType"]],
                    left_on=KEY + ["team", "player"], right_on=KEY + ["team", "batsman"],
                    how="left", validate="one_to_one")
    retired = int(fow["wicketType"].eq("retired not out").sum())
    fow = fow.loc[~fow["wicketType"].isin(["retired not out", "DNB", "not out"])].copy()
    fow = fow.sort_values(KEY + ["runs"], kind="stable")
    fow["wicket_no"] = fow.groupby(KEY).cumcount() + 1
    fow["fow_gap"] = fow["runs"] - fow.groupby(KEY)["runs"].shift(fill_value=0)
    fow["invalid_score"] = fow["runs"].isna() | fow["runs"].lt(0)
    for k in (4, 5):
        previous = fow.groupby(KEY)["runs"].shift(k)
        previous = previous.mask(fow["wicket_no"].eq(k), 0)
        fow[f"stretch{k}"] = fow["runs"] - previous
    agg = fow.groupby(KEY).agg(
        fow_wickets=("player", "size"), last_fow=("runs", "max"),
        unknown_events=("wicketType", lambda x: x.isna().sum()),
        invalid_fow_scores=("invalid_score", "sum"),
        recorded_worst4=("stretch4", "min"), recorded_worst5=("stretch5", "min"),
    ).reset_index()
    agg = innings[KEY + ["score_runs", "score_wickets"]].merge(
        agg, on=KEY, how="left", validate="one_to_one")
    for col in ["fow_wickets", "unknown_events", "invalid_fow_scores"]:
        agg[col] = agg[col].fillna(0).astype(int)
    agg["missing_official_score"] = agg[["score_runs", "score_wickets"]].isna().any(axis=1)
    agg["fow_count_mismatch"] = agg["score_wickets"].notna() & agg["score_wickets"].ne(agg["fow_wickets"])
    agg["fow_exceeds_total"] = agg["last_fow"].fillna(0).gt(agg["score_runs"])
    agg["terminal_fow_mismatch"] = agg["score_wickets"].eq(10) & agg["last_fow"].ne(agg["score_runs"])
    agg["unlinked_fow_event"] = agg["unknown_events"].gt(0)
    agg["invalid_fow_score"] = agg["invalid_fow_scores"].gt(0)
    reasons = ["missing_official_score", "fow_count_mismatch", "fow_exceeds_total",
               "terminal_fow_mismatch", "unlinked_fow_event", "invalid_fow_score"]
    agg["fow_verified"] = ~agg[reasons].any(axis=1)
    agg["fow_validation_reason"] = agg[reasons].apply(
        lambda row: ";".join(row.index[row]) if row.any() else "verified", axis=1)
    for k, limit in [(4, 20), (5, 30)]:
        agg[f"eligible{k}"] = agg["fow_verified"] & agg["fow_wickets"].ge(k)
        agg[f"worst{k}"] = agg[f"recorded_worst{k}"].where(agg[f"eligible{k}"])
        agg[f"collapse{k}"] = agg[f"worst{k}"].le(limit).astype("boolean").where(agg[f"eligible{k}"])
        assert agg.loc[~agg[f"eligible{k}"], f"collapse{k}"].isna().all()
    fow = fow.merge(agg[KEY + ["fow_verified", "fow_validation_reason"]],
                    on=KEY, how="left", validate="many_to_one")
    return fow.drop(columns=["batsman", "invalid_score"]), agg.drop(columns=["score_runs", "score_wickets"]), retired


def partnership_reconciliation(innings, runs_col="recorded_partnership_runs"):
    """Flag whole-innings agreement without rejecting individual recorded stands."""
    data = innings.copy()
    data["partnership_difference"] = data[runs_col] - data["score_runs"]
    known = data[[runs_col, "score_runs"]].notna().all(axis=1)
    data["partnership_reconciled"] = known & data["partnership_difference"].eq(0)
    data["partnership_status"] = np.select(
        [~known, data["partnership_reconciled"]], ["missing_total", "agrees"], default="disagrees")
    return data


def partnership_sensitivity(innings, period="decade"):
    """Compare all recorded stands with official totals on reconciled innings only."""
    rows = []
    for group, frame in [("All", innings), *list(innings.groupby(period, observed=True))]:
        for scope, selected in [("All recorded innings", frame),
                                ("Reconciled innings", frame[frame["partnership_reconciled"]])]:
            denominator = selected["recorded_partnership_runs"].sum()
            late = selected["late_partnership_runs"].sum()
            rows.append({period: group, "scope": scope, "innings": len(selected),
                         "recorded_runs": denominator, "late_stand_runs": late,
                         "late_stand_pct": 100 * late / denominator if denominator > 0 else np.nan})
    return pd.DataFrame(rows)
