"""Regression checks for the ranking functions actually used by both owner notebooks.

Run: python -B -m unittest discover -s notebooks -p test_era_leaderboards.py
Only function definitions are loaded; no notebook analysis or writes execute.
"""
import ast
import json
from fractions import Fraction
from pathlib import Path
import unittest

import pandas as pd
import numpy as np


def owner_rank(name):
    notebook = json.loads(Path(__file__).with_name(name + '.ipynb').read_text(encoding='utf-8'))
    for cell in notebook['cells']:
        if cell['cell_type'] != 'code':
            continue
        tree = ast.parse(''.join(cell['source']))
        for node in tree.body:
            if isinstance(node, ast.FunctionDef) and node.name == 'rank_player_eras':
                namespace = {'pd': pd, 'Fraction': Fraction, 'LEADER_ERAS': ['Era A', 'Era B']}
                exec(compile(ast.Module(body=[node], type_ignores=[]), name, 'exec'), namespace)
                return namespace[node.name]
    raise AssertionError('Owner ranking function missing')


class EraLeaderboardTests(unittest.TestCase):
    def test_exact_ties_workload_and_id_order(self):
        # Equal ratios 10/2 and 15/3 share rank, even with different workload.
        data = pd.DataFrame({'era': ['Era A'] * 4, 'id': [9, 2, 1, 4],
                             'numerator': [10, 15, 15, 9], 'denominator': [2, 3, 3, 2],
                             'workload': [20, 40, 40, 100]})
        for name in ['batting_eda', 'bowling']:
            with self.subTest(owner=name):
                rank = owner_rank(name)
                result = rank(data, 'id', 'numerator', 'denominator', ['workload'])
                self.assertEqual(result['id'].tolist(), [1, 2, 9, 4])
                self.assertEqual(result['rank'].tolist(), [1, 1, 1, 4])
                self.assertEqual(result['display_order'].tolist(), [1, 2, 3, 4])
                pd.testing.assert_frame_equal(result, rank(data.sample(frac=1, random_state=7),
                                                          'id', 'numerator', 'denominator', ['workload']))

    def test_display_rounding_does_not_create_ties(self):
        data = pd.DataFrame({'era': ['Era A', 'Era A', 'Era B'], 'id': [2, 1, 3],
                             'numerator': [50001, 50002, 1], 'denominator': [10000, 10000, 1],
                             'workload': [100, 20, 20]})
        for name in ['batting_eda', 'bowling']:
            result = owner_rank(name)(data, 'id', 'numerator', 'denominator', ['workload'])
            self.assertEqual(result['id'].tolist(), [1, 2, 3])
            self.assertEqual(result['rank'].tolist(), [1, 2, 1])

    def test_undefined_inverse_denominator_is_rejected(self):
        data = pd.DataFrame({'era': ['Era A'], 'id': [1], 'numerator': [30],
                             'denominator': [0], 'workload': [1200]})
        for name in ['batting_eda', 'bowling']:
            with self.assertRaises(AssertionError):
                owner_rank(name)(data, 'id', 'numerator', 'denominator', ['workload'])


class GeneratedLeaderboardTests(unittest.TestCase):
    def test_raw_records_benchmarks_and_qualification(self):
        root = Path(__file__).resolve().parents[1]
        matches = pd.read_csv(root / 'dataset/raw/test_matches_data.csv')
        years = pd.to_datetime(matches.set_index('Match ID')['Match Start Date']).dt.year
        for kind, key in [('batter', 'batsman'), ('bowler', 'bowler id')]:
            with self.subTest(kind=kind):
                out = root / 'dataset/analysis'
                all_rows = pd.read_csv(out / f'{kind}_era_all.csv')
                primary = pd.read_csv(out / f'{kind}_era_qualified.csv')
                strict = pd.read_csv(out / f'{kind}_era_strict.csv')
                batting = kind == 'batter'
                raw = pd.read_csv(root / ('dataset/raw/test_batting_card.csv' if batting else 'dataset/raw/test_bowling_card.csv'))
                if batting:
                    raw = raw[raw.wicketType.ne('DNB')].copy()
                    raw['outs'] = ~raw.wicketType.isin(['not out', 'retired not out'])
                    raw['batter_innings'] = 1
                    raw = raw.rename(columns={'runs': 'batter_runs'})
                    columns = ['batter_innings', 'batter_runs', 'outs']
                    workload, numerator, denominator = columns
                    thresholds = [(20, 15), (40, 30)]
                else:
                    raw = raw.rename(columns={'balls': 'legal_balls', 'wickets': 'credited_wickets'})
                    columns = ['legal_balls', 'conceded', 'credited_wickets']
                    workload, numerator, denominator = columns
                    thresholds = [(1200, 30), (2400, 60)]
                raw['era'] = pd.cut(raw['Match ID'].map(years), [1877, 1914, 1950, 1970, 1990, 2010, 2025], labels=all_rows.era.unique(), right=False)
                self.assertTrue(raw.era.notna().all())
                expected = raw.groupby(['era', key], observed=True)[columns].sum()
                actual = all_rows.set_index(['era', key]).reindex(expected.index)
                np.testing.assert_allclose(actual[columns], expected, rtol=0, atol=0)
                for frame, (minimum_work, minimum_events) in zip([primary, strict], thresholds):
                    selected = all_rows[all_rows.valid_average & all_rows[workload].ge(minimum_work) & all_rows[denominator].ge(minimum_events)]
                    self.assertEqual(set(map(tuple, selected[['era', key]].values)), set(map(tuple, frame[['era', key]].values)))
                    for era, group in frame.groupby('era'):
                        base = primary[primary.era.eq(era)]
                        benchmark = base[numerator].sum() / base[denominator].sum()
                        average = group[numerator] / group[denominator]
                        np.testing.assert_allclose(group.era_avg, benchmark, rtol=1e-10)
                        np.testing.assert_allclose(group.relative_avg, 100 * (average / benchmark if batting else benchmark / average), rtol=1e-10)
                        strict_base = strict[strict.era.eq(era)]
                        strict_benchmark = strict_base[numerator].sum() / strict_base[denominator].sum()
                        np.testing.assert_allclose(group.qualified_strict_era_avg, strict_benchmark, rtol=1e-10)
                        np.testing.assert_allclose(group.index_strict_benchmark, 100 * (average / strict_benchmark if batting else strict_benchmark / average), rtol=1e-10)


if __name__ == '__main__':
    unittest.main()
