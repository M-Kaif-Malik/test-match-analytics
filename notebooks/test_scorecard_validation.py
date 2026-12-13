"""Run with: python -B -m unittest discover -s notebooks -p test_scorecard_validation.py

Small hand-built scorecards exercise eligibility semantics independently of the
historical data. No source files or generated outputs are written.
"""
import unittest
import pandas as pd
from scorecard_validation import reconcile_fow, partnership_reconciliation


class ScorecardValidationTests(unittest.TestCase):
    def test_dismissal_and_terminal_semantics(self):
        innings = pd.DataFrame({
            "Match ID": [1, 2, 3, 4, 5, 6], "innings": [1] * 6,
            "score_runs": [0, 40, 40, 30, 50, 30],
            "score_wickets": [0, 5, 10, 5, 5, 5],
        })
        events, batters = [], []
        for mid, scores in [(2, [0, 5, 10, 20, 30]), (3, list(range(1, 11))),
                            (4, [0, 5, 10, 20, 30]), (5, [0, 5, 10, 20, 30]),
                            (6, [0, 5, 10, 20, 35])]:
            for player, score in enumerate(scores, 1):
                events.append({"Match ID": mid, "innings": 1, "team": "A",
                               "player": player, "wicket": player, "runs": score})
                if not (mid == 4 and player == 5):
                    batters.append({"Match ID": mid, "innings": 1, "team": "A",
                                    "batsman": player, "wicketType": "caught"})
        events.append({"Match ID": 5, "innings": 1, "team": "A", "player": 99,
                       "wicket": 3, "runs": 12})
        batters.append({"Match ID": 5, "innings": 1, "team": "A", "batsman": 99,
                        "wicketType": "retired not out"})
        _, audit, retired = reconcile_fow(pd.DataFrame(events), pd.DataFrame(batters), innings)
        audit = audit.set_index("Match ID")
        self.assertTrue(audit.loc[1, "fow_verified"])
        self.assertTrue(pd.isna(audit.loc[1, "collapse5"]))
        # Five wickets at 30, then more runs: valid non-all-out terminal gap.
        self.assertTrue(audit.loc[2, "collapse5"])
        self.assertTrue(audit.loc[3, "terminal_fow_mismatch"])
        self.assertTrue(audit.loc[4, "unlinked_fow_event"])
        self.assertEqual(retired, 1)
        self.assertTrue(audit.loc[5, "collapse5"])
        self.assertTrue(audit.loc[6, "fow_exceeds_total"])
        self.assertTrue(audit.loc[[3, 4, 6], "collapse5"].isna().all())

    def test_partnership_zero_is_not_missing(self):
        data = partnership_reconciliation(pd.DataFrame({
            "recorded_partnership_runs": [0, 30, 31, 20],
            "score_runs": [0, 30, 30, None],
        }))
        self.assertEqual(data["partnership_status"].tolist(),
                         ["agrees", "agrees", "disagrees", "missing_total"])


if __name__ == "__main__":
    unittest.main()
