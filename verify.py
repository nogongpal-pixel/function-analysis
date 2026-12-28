"""Verify the saved checksums, and optionally rerun the computations off-tree.

Only the Python standard library is needed to check the saved artifacts.
The --rerun option uses the current Python environment with python-flint.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse
import csv
import hashlib
import io
import json
import os
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
JOBS = (
    ('zeros', 'roots', 'zeros.csv'),
    ('real', 'extrema', 'real.csv'),
    ('audit', 'integral-check', 'check.txt'),
    ('bounds', 'tail-proof', 'bounds.txt'),
    ('spectral', 'spectral-check', 'positive.csv'),
)


def check_saved():
    for name, run, result in JOBS:
        meta = json.loads((ROOT / run / 'manifest.json').read_text(encoding='utf-8'))
        if (meta['claim_id'] != name or meta['run']['exit_status'] != 0 or
                meta['run']['status'] != 'completed' or
                not all(item['passed'] for item in meta['checks']) or
                meta['declared_results'] != [run + '/' + result]):
            raise ValueError('Invalid recorded job ' + name)
        entries = meta['input_artifacts'] + meta['outputs']
        for row in entries:
            path = (ROOT / row['path']).resolve()
            if not path.is_relative_to(ROOT):
                raise ValueError('Path outside project')
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            if digest != row['sha256'] or digest != row.get('sha256_after', digest):
                raise ValueError('Checksum mismatch for ' + row['path'])
        print(f'{name:6}  {len(entries)} recorded input/output checksums OK', flush=True)


def run_all():
    if not __debug__:
        raise SystemExit('Disable Python optimization to run the interval checks.')
    env = {k: v for k, v in os.environ.items() if k != 'PYTHONOPTIMIZE'}
    with TemporaryDirectory(prefix='function-analysis-') as temp:
        work = Path(temp)
        for name, run, result in JOBS:
            (work / run).mkdir()
            script = name + '.py'
            shutil.copyfile(ROOT / script, work / script)
            target = Path(run, result)
            print(f'Running {script} ...', flush=True)
            subprocess.run([sys.executable, script, target.as_posix()], cwd=work,
                           env=env, check=True, stdout=subprocess.DEVNULL)
            actual = (work / target).read_bytes()
            expected = (ROOT / target).read_bytes()
            if actual == expected:
                print(f'{target}: all checks passed, identical bytes.', flush=True)
            elif result.endswith('.csv'):
                # The integral check below reads the *newly generated* centers.
                # Differing digit strings are reported and require investigation.
                def rows(data):
                    return list(csv.reader(io.StringIO(data.decode('ascii'))))
                if rows(actual) != rows(expected):
                    raise ValueError(f'{target}: numerical table differs from archive')
                print(f'{target}: same rows, different line endings.', flush=True)
            else:
                raise ValueError(f'{target}: check output differs from archive')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--rerun', action='store_true', help='also recompute in a temporary directory')
    args = parser.parse_args()
    check_saved()
    if args.rerun:
        run_all()
    print('Finished. The analytical arguments are in research.pdf.')
