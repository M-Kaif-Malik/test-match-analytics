"""Rebuild once in isolation, then run regression tests once; never rewrite raw data.

Run from the project root: python notebooks/validate_workflow.py
The retained temporary build and JSON log allow inspection/resumption after failure.
No package downloads or installation. Existing workspace outputs are only compared.
"""
from pathlib import Path
import hashlib
import importlib.metadata
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone

import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parent.parent
ORDER = ['match_lookup', 'matches_players', 'batting_clean', 'batting_reduction',
         'batting_eda', 'bowling', 'fow_partnership', 'integration']
LOG = ROOT / 'workflow_validation.json'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def outputs(root):
    return {p.relative_to(root).as_posix(): p for folder in ['dataset/data', 'dataset/cleaned', 'dataset/analysis', 'figures']
            for p in (root / folder).rglob('*') if p.is_file()}


def main():
    build = Path(tempfile.mkdtemp(prefix='test_cricket_stage4_'))
    print(f'Local temporary build (not stored as an absolute path in JSON): {build}', flush=True)
    log = {'started_utc': datetime.now(timezone.utc).isoformat(), 'build_directory': str(build),
           'order': ORDER, 'notebooks': [], 'outputs': {}, 'status': 'running', 'python': sys.version,
           'versions': {p: importlib.metadata.version(p) for p in
                        ['numpy', 'pandas', 'matplotlib', 'plotly', 'nbformat', 'nbclient', 'ipykernel', 'kaleido']}}
    raw_hashes = {p.name: digest(p) for p in (ROOT / 'dataset/raw').glob('*.csv')}
    original = outputs(ROOT)
    original_hashes = {k: digest(v) for k, v in original.items()}

    def save():
        def sanitize(value):
            if isinstance(value, dict):
                return {key: sanitize(item) for key, item in value.items()}
            if isinstance(value, list):
                return [sanitize(item) for item in value]
            if isinstance(value, str):
                for path, label in [(build, '<TEMP_BUILD>'), (ROOT, '<PROJECT_ROOT>'),
                                    (Path.home(), '<USER_HOME>')]:
                    value = value.replace(str(path), label).replace(path.as_posix(), label)
            return value
        LOG.write_text(json.dumps(sanitize(log), indent=2), encoding='utf-8')

    save()
    try:
        (build / 'notebooks').mkdir()
        for p in (ROOT / 'notebooks').iterdir():
            if p.suffix in ['.py', '.ipynb']:
                shutil.copy2(p, build / 'notebooks' / p.name)
        shutil.copytree(ROOT / 'dataset/raw', build / 'dataset/raw')
        # Isolate Jupyter state from the user's profile as well as generated outputs.
        env = dict(os.environ, IPYTHONDIR=str(build / '.ipython'), JUPYTER_RUNTIME_DIR=str(build / '.runtime'),
                   MPLBACKEND='Agg', PYTHONIOENCODING='utf-8')
        for name in ORDER:
            print(f'Executing {name}.ipynb', flush=True)
            start = time.monotonic()
            before = {k: digest(p) for k, p in outputs(build).items()}
            path = build / 'notebooks' / f'{name}.ipynb'
            notebook = nbformat.read(path, as_version=4)
            client = NotebookClient(notebook, timeout=300, resources={'metadata': {'path': str(path.parent)}})
            try:
                client.execute(env=env)
            finally:
                nbformat.write(notebook, path)
            generated = [k for k, p in outputs(build).items() if before.get(k) != digest(p)]
            for key in generated:
                log['outputs'][key] = name + '.ipynb'
            skipped = [o.text for c in notebook.cells if c.cell_type == 'code' for o in c.outputs
                       if o.output_type == 'stream' and 'PNG export skipped' in o.text]
            log['notebooks'].append({'name': name, 'seconds': round(time.monotonic()-start, 2),
                                     'status': 'passed', 'generated_count': len(generated), 'export_warnings': skipped})
            save()
            print(f'Passed {name}: {len(generated)} generated files', flush=True)
        result = subprocess.run([sys.executable, '-m', 'unittest', 'discover', '-s', 'notebooks', '-p', 'test_*.py', '-v'],
                                cwd=build, env=env, capture_output=True, text=True, encoding='utf-8')
        log['regression'] = {'returncode': result.returncode, 'output': result.stdout + result.stderr}
        print(result.stdout + result.stderr, flush=True)
        rebuilt = outputs(build)
        log['not_regenerated'] = sorted(set(original) - set(rebuilt))
        log['new_outputs'] = sorted(set(rebuilt) - set(original))
        log['changed_bytes'] = [k for k in rebuilt if k in original_hashes and digest(rebuilt[k]) != original_hashes[k]]
        log['csv_changed_bytes'] = [k for k in log['changed_bytes'] if k.endswith('.csv')]
        log['raw_unchanged'] = raw_hashes == {p.name: digest(p) for p in (ROOT / 'dataset/raw').glob('*.csv')}
        log['raw_build_matches'] = raw_hashes == {p.name: digest(p) for p in (build / 'dataset/raw').glob('*.csv')}
        log['status'] = 'passed' if result.returncode == 0 and log['raw_unchanged'] and log['raw_build_matches'] else 'failed'
        log['finished_utc'] = datetime.now(timezone.utc).isoformat()
        save()
        print(json.dumps({k: log[k] for k in ['status', 'not_regenerated', 'new_outputs', 'csv_changed_bytes']}, indent=2), flush=True)
        return 0 if log['status'] == 'passed' else 1
    except Exception as exc:
        log['status'] = 'failed'
        log['error'] = f'{type(exc).__name__}: {exc}'
        save()
        raise


if __name__ == '__main__':
    raise SystemExit(main())
