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


def gap_chart(gaps):
    """One accessible static chart for readers using the GitHub front page."""
    xx = lambda k: 73 + (k - 17) * 862 / 83
    yy = lambda v: 225 - 1.42 * v
    delta = {k: float(gaps[k-1][1]) * 1e6 for k in range(17, 101)}
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 425" width="980" height="425" role="img" aria-labelledby="title desc">',
           '<title id="title">복소 영점 사이의 높이 차이</title>',
           '<desc id="desc">기준 간격보다 처음 작아지는 곳은 21번째이고 가장 작은 곳은 42번째다. 이후 간격은 다시 늘어난다.</desc>',
           '<rect width="980" height="425" rx="12" fill="#fafbf8"/>',
           '<g font-family="system-ui, sans-serif" font-size="14" fill="#456271">',
           '<text x="35" y="36" font-size="20" font-weight="bold" fill="#143548">복소 영점의 높이 차이</text>',
           '<text x="35" y="61">세로축은 기준 간격 2πe와의 차이를 백만 배로 확대한 값</text>']
    for tick in [-80, -40, 0, 40, 80]:
        y = yy(tick)
        line = '#81999e' if tick==0 else '#d8e4e3'
        out.append(f'<path d="M73 {y} H935" stroke="{line}" stroke-dasharray="5 4"/>')
        out.append(f'<text x="61" y="{y+5}" text-anchor="end">{str(tick).replace("-", "−")}</text>')
    for k in [17,21,30,42,50,60,70,80,90,100]:
        x = xx(k)
        out.append(f'<path d="M{x:.2f} 83 V365" stroke="#e3eae7"/>')
        out.append(f'<text x="{x:.2f}" y="388" text-anchor="middle">{k}</text>')
    coords = ' '.join(f'{xx(k):.2f},{yy(v):.2f}' for k,v in delta.items())
    out.append(f'<polyline points="{coords}" fill="none" stroke="#00766c" stroke-width="3" stroke-linejoin="round"/>')
    for k in range(17,101):
        if k>25 and k%4:
            continue
        out.append(f'<circle cx="{xx(k):.2f}" cy="{yy(delta[k]):.2f}" r="3.5" stroke="white" fill="#00766c"/>')
    for k, label in [(21, "21번째부터 기준 간격 미만"), (42, "42번째에서 최소")]:
        x, y = xx(k), yy(delta[k])
        out.extend([f'<path d="M{x:.2f} {y:.2f} l37 -51 h12" fill="none" stroke="#a6401d" stroke-width="1.4"/>',
                    f'<circle cx="{x:.2f}" cy="{y:.2f}" r="6.5" fill="#ad401c" stroke="white" stroke-width="2"/>',
                    f'<text x="{x+56:.2f}" y="{y-46:.2f}" fill="#a6401d" font-weight="bold" font-size="16">{label}</text>'])
    out.append('<text x="935" y="410" text-anchor="end">간격 번호 k</text></g></svg>')
    (HERE / 'paper' / 'gaps.svg').write_text(chr(10).join(out) + chr(10), encoding='utf-8')


def build():
    zeros = tab('roots/zeros.csv')
    real = tab('extrema/real.csv')
    points = [[row['re_center'], row['im_center'], row['height_correction']] for row in zeros]
    gaps = []
    for a, b in zip(points, points[1:]):
        h = D(b[1]) - D(a[1])
        gaps.append([f'{h:.18f}', f'{h - PERIOD:.20f}'])
    gap_chart(gaps)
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
