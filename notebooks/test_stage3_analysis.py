"""Focused checks for new Stage 3 calculations; does not run earlier notebooks/tests."""
import ast
import json
from pathlib import Path
from types import SimpleNamespace
import unittest
import numpy as np
import pandas as pd


def notebook_definitions():
    """Load only tagged imports, constants and definitions; never run analyses."""
    path = Path(__file__).with_name('integration.ipynb')
    notebook = json.loads(path.read_text(encoding='utf-8'))
    namespace = {}
    for cell in notebook['cells']:
        if cell['cell_type'] != 'code' or not cell.get('metadata', {}).get('stage3_definitions'):
            continue
        tree = ast.parse(''.join(cell['source']))
        if any(not isinstance(node, (ast.Import, ast.ImportFrom, ast.Assign, ast.FunctionDef))
               for node in tree.body):
            raise AssertionError('Stage 3 definition cells must not execute analysis')
        exec(compile(tree, path.name, 'exec'), namespace)
    required = {'sources', 'fourth_innings', 'host_styles', 'team_performance', 'first_leads'}
    if not required.issubset(namespace):
        raise AssertionError('Stage 3 notebook definitions are missing')
    return SimpleNamespace(**namespace)


s = notebook_definitions()


class Stage3Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m, cls.i = s.sources()

    def test_target_outcomes_and_denominators(self):
        f, summary, collapse = s.fourth_innings(self.m, self.i)
        ok = f[f.exclusion.eq('Included')]
        self.assertTrue(ok['Match ID'].is_unique)
        self.assertEqual(len(ok), summary[summary.era.eq('All eras')]['count'].sum())
        totals = summary.groupby(['era', 'target_band']).agg(count=('count', 'sum'), n=('n', 'first'), pct=('pct', 'sum'))
        np.testing.assert_array_equal(totals['count'], totals.n)
        np.testing.assert_allclose(totals.loc[totals.n.gt(0), 'pct'], 100)
        self.assertTrue(collapse.collapse_eligible.le(collapse.chases).all())
        # Independent arithmetic from opponents' innings, including actual follow-ons.
        for row in ok.itertuples(index=False):
            mid, team, target = row[0], row[2], getattr(row, 'target')
            p = self.i[self.i['Match ID'].eq(mid) & self.i.innings.lt(4)]
            expected = p.loc[p.team.ne(team), 'score_runs'].sum() - p.loc[p.team.eq(team), 'score_runs'].sum() + 1
            self.assertEqual(target, expected)

    def test_follow_on_target_and_chasing_attribution(self):
        m = pd.DataFrame([{'Match ID': 1, 'team1': 'A', 'team2': 'B', 'Match Winner': 'A', 'Match Result Text': 'A won'}])
        i = pd.DataFrame({'Match ID': [1]*4, 'innings': [1, 2, 3, 4], 'team': ['A', 'B', 'B', 'A'],
                          'score_runs': [400, 200, 250, 51], 'target': [np.nan]*4,
                          'era': [s.ERAS[0]]*4, 'result': ['Win']*4, 'collapse5': [np.nan]*4})
        f, _, _ = s.fourth_innings(m, i)
        self.assertEqual(f.iloc[0].target, 51)
        self.assertEqual(f.iloc[0].outcome, 'Win')
        i.loc[1, 'score_runs'] = np.nan
        f, _, _ = s.fourth_innings(m, i)
        self.assertEqual(f.iloc[0].exclusion, 'Incomplete prior scores')

    def test_host_pooled_workload(self):
        g, coverage = s.host_styles(self.m)
        np.testing.assert_allclose(g.bowling_avg, g.conceded/g.wickets.replace(0, np.nan), equal_nan=True)
        np.testing.assert_allclose(g.economy, 6*g.conceded/g.legal_balls)
        np.testing.assert_allclose(g.bowling_sr, g.legal_balls/g.wickets.replace(0, np.nan), equal_nan=True)
        self.assertTrue(g[g.paired_qualified].groupby('host_country')['style'].nunique().eq(2).all())
        self.assertEqual(g.legal_balls.sum(), coverage.balls.sum())
        self.assertEqual(coverage.rows.sum(), coverage.valid_rows.sum())

    def test_team_grain_and_benchmarks(self):
        g, context, bench, long = s.team_performance(self.m, self.i)
        self.assertEqual(len(long), 2*len(self.m))
        self.assertFalse(long.duplicated(['Match ID', 'team']).any())
        self.assertEqual(g.matches.sum(), 2*len(self.m))
        self.assertTrue(g[['wins', 'losses', 'draws', 'ties', 'exceptional']].sum(axis=1).eq(g.matches).all())
        self.assertEqual(g.batter_runs.sum(), self.i.batter_runs.sum())
        self.assertEqual(g.wickets.sum(), self.i.credited_wickets.sum())
        self.assertEqual(context.matches.sum(), g.matches.sum())
        np.testing.assert_allclose(bench.batting_benchmark, bench.batter_runs/bench.outs)
        np.testing.assert_allclose(bench.bowling_benchmark, bench.conceded/bench.wickets)
        np.testing.assert_allclose(g.batting_index, 100*g.batting_avg/g.batting_benchmark)
        np.testing.assert_allclose(g.bowling_index, 100*g.bowling_benchmark/g.bowling_avg)

    def test_first_lead_pair_symmetry(self):
        match, p, summary = s.first_leads(self.m, self.i)
        self.assertEqual(len(p), 2*match.exclusion.eq('Included').sum())
        self.assertTrue(p.groupby('Match ID').lead.sum().eq(0).all())
        self.assertEqual(p.outcome.eq('Win').sum(), p.outcome.eq('Loss').sum())
        self.assertEqual(summary['count'].sum(), len(p))

    def test_first_leads_zero_missing_follow_on_and_incomplete(self):
        m = pd.DataFrame([{'Match ID': 1, 'era': s.ERAS[0], 'team1': 'A', 'team2': 'B',
                           'result': 'Draw', 'Match Winner': np.nan, 'Match Result Text': 'Drawn'}])
        i = pd.DataFrame({'Match ID': [1]*3, 'innings': [1, 2, 3], 'team': ['A', 'B', 'B'],
                          'score_runs': [100, 0, 250], 'score_wickets': [5, 10, 3]})
        match, p, _ = s.first_leads(m, i)
        self.assertEqual(match.iloc[0].team1_lead, 100)  # first B innings, genuine zero
        self.assertEqual(len(p), 2)  # A's declaration closed by next innings
        match, p, _ = s.first_leads(m, i.iloc[:2].assign(score_wickets=[5, 3]))
        self.assertEqual(match.iloc[0].exclusion, 'Unfinished first innings')
        self.assertEqual(len(p), 0)
        i.loc[1, 'score_runs'] = np.nan
        match, _, _ = s.first_leads(m, i)
        self.assertEqual(match.iloc[0].exclusion, 'Missing/unplayed first innings')


if __name__ == '__main__':
    unittest.main()
