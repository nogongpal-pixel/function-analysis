"""Certify real zeros of the spectral zeta on s >= 3 by finite enclosures.

The proof in the paper supplies q_k = |z_1|/|z_k| < (256/255)/k (k>=2)
and one simple solution per specified window. All interval tests use the
enclosed centers of F. Truncated Newton iterates only propose centers.
"""
import csv
import sys
from flint import arb as R, acb as C, ctx

ctx.prec = 240
pi = R.pi()
Q = R(256) / 255
with open('roots/zeros.csv', encoding='ascii') as f:
    table = list(csv.DictReader(f))
assert len(table) == 500
roots = []
for k, row in enumerate(table, 1):
    assert int(row['k']) == k and row['disk_radius'] == '1e-28'
    eps = R(0, row['disk_radius'])
    roots.append(C(R(row['re_center'])+eps, R(row['im_center'])+eps))
r = abs(roots[0])
theta = [(-z).arg() * -1 for z in roots]
theta1 = theta[0]
assert r < 16 and R('1.25') < theta1 < R('1.31')
assert roots[0].real > -5 and roots[0].real-roots[1].real < 2
assert 2*pi*R(1).exp() > 17
assert Q**3/4 < (pi/12).sin()
assert Q**3*((R(2).log()+pi/2)/4+R(1)/16) < R('0.64')
assert theta1*(pi/12).cos() > R('1.2')
assert pi/2+pi/12 < 3*theta1 < 3*pi/2-pi/12
L = [R(0)] + [(r/abs(z)).log() for z in roots[1:]]


def finite(s):
    value, derivative = R(0), R(0)
    for t, l in zip(theta, L):
        a = (s*l).exp()
        sin, cos = (s*t).sin_cos()
        value += a*cos
        derivative += a*(l*cos-t*sin)
    return value, derivative


def sign(s):
    assert s > 3
    value = finite(s)[0]
    tail = Q**s * R(500)**(1-s)/(s-1)
    if value > tail:
        return 1
    if value < -tail:
        return -1
    raise ArithmeticError('insufficient separation at test point')


with open(sys.argv[1], 'w', newline='', encoding='ascii') as f:
    out = csv.writer(f)
    out.writerow(['n', 'positive_root_center', 'radius', 'left_sign', 'right_sign'])
    for n in range(1, 9):
        phase = pi*(R(n)+R(1)/2)
        x = (phase/theta1).mid()
        for _ in range(6):
            val, der = finite(x)
            x = (x-val/der).mid()
        center = x.str(32, radius=False)
        rad = {1:'4e-8', 2:'6e-15', 3:'1e-21'}.get(n, '1e-24')
        x = R(center)
        assert abs(x*theta1-phase)+R(rad)*theta1 < pi/12
        lo, hi = sign(x-R(rad)), sign(x+R(rad))
        assert lo*hi == -1
        out.writerow([n, center, rad, lo, hi])
        print(n, center, '+/-', rad, 'signs', lo, hi)
