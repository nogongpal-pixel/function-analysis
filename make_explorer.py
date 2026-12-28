"""Embed the archived data in a self-contained, offline Korean graph viewer."""
from pathlib import Path
import csv
import json
from decimal import Decimal as D, getcontext

HERE = Path(__file__).resolve().parent
getcontext().prec = 62
PERIOD = 2 * D(1).exp() * D('3.141592653589793238462643383279502884197169399375105820974945')


def tab(path):
    with (HERE / path).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def real_value(x):
    # Graph samples only. The certified comparisons use the FLINT scripts.
    return sum((x / n) ** n for n in range(1, 136))


def build():
    zeros = tab('roots/zeros.csv')
    real = tab('extrema/real.csv')
    points = [[row['re_center'], row['im_center'], row['height_correction']] for row in zeros]
    gaps = []
    for a, b in zip(points, points[1:]):
        h = D(b[1]) - D(a[1])
        gaps.append([f'{h:.18f}', f'{h - PERIOD:.20f}'])
    x = [D(row['root_center']) for row in real]
    steps = [f'{a-b:.18f}' for a, b in zip(x[:99], x[1:100])]
    derivatives = [[int(r['m']), r['root_center'], r['c_estimate'], r['exact_minus_approx'],
                    r['three_corrections']] for r in real]
    xx = sorted([D(i) / 10 for i in range(-240, 21)] + x[:2])
    curve = [[f'{t:.12f}', f'{real_value(t):.12f}'] for t in xx]
    data = dict(z=points, gaps=gaps, steps=steps, deriv=derivatives, curve=curve)
    template = (HERE / 'paper' / 'explorer_template.html').read_text(encoding='utf-8')
    assert template.count('@@DATA@@') == 1
    output = template.replace('@@DATA@@', json.dumps(data, separators=(',', ':')))
    (HERE / 'explorer.html').write_text(output, encoding='utf-8')


if __name__ == '__main__':
    build()
