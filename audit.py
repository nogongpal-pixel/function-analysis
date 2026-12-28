"""Verify every disk from the defining integral, without using a power series.
Check all gap, convexity and crossing inequalities on the printed data.
No approximation of F by an asymptotic expansion enters these tests.
"""
import csv,sys
from flint import arb as R,acb as C,ctx

ctx.prec=170
e=R(1).exp()
period=2*e*R.pi()
tail=(-R(120)).exp()
def integrate(f):
    # The callbacks below are entire, also on the complex integration boxes.
    return C.integral(f,0,120,abs_tol=R('1e-42'),eval_limit=900000)

def check_zeros(fp):
    with open('roots/zeros.csv') as f: rows=list(csv.DictReader(f))
    assert len(rows)==500
    zs=[]
    residual=R(0);mind=R(1)
    for k,row in enumerate(rows,1):
        c=C(row['re_center'],row['im_center'])
        rad=R('1e-28')
        assert k==int(row['k']) and row['disk_radius']=='1e-28'
        assert c.real+rad<0 and c.imag-rad>period*(k-R('0.5')) and c.imag+rad<period*(k+R('0.5'))
        def fun(u,_):return (c*u*(-u).exp()-u).exp()
        def dfun(u,_):
            v=c*u*(-u).exp()
            return (1+v)*(v-u).exp()
        fbound=abs(c*integrate(fun))+abs(c)*tail
        dbound=abs(integrate(dfun))-(1+abs(c)/e)*tail
        assert fbound+rad**2*(2/e+(abs(c)+rad)/e**2)/2 < rad*dbound
        residual=residual.max(fbound)
        mind=mind.min(dbound)
        q=R(0,rad)
        zs.append(c+C(q,q))
    print('500 disks. Upper bound for centre residuals',residual.upper().str(8),
          'lower bound for absolute derivatives',mind.lower().str(8),file=fp)
    phase=[z.imag-period*(k-R(1)/8) for k,z in enumerate(zs,1)]
    gaps=[z-w for w,z in zip(zs,zs[1:])]
    for k,d in enumerate(gaps,1):
        assert d.real<0
        assert (d.imag>period if k<=20 else d.imag<period)
    for k,(d,g) in enumerate(zip(gaps,gaps[1:]),1):
        assert d.real<g.real
        assert (d.imag>g.imag if k<42 else d.imag<g.imag)
    assert all(0<a<R('0.048') for a in phase)
    print('499 gaps, 498 second differences, 500 phases passed.',file=fp)
    for k in [1,20,21,22,41,42,43,499]:
        print('gap',k,gaps[k-1].imag.str(24),'difference from 2*pi*e',
              (gaps[k-1].imag-period).str(17),file=fp)
    print('peak phase correction',phase[20].str(22),file=fp)
    print('minimum phase correction in sample',phase[0].str(22),file=fp)

def check_real(fp):
    with open('extrema/real.csv') as f: rows=list(csv.DictReader(f))
    orders=list(range(1,101))+[125,150,175,200,250,300,400,500,750,1000]
    assert [int(z['m']) for z in rows]==orders
    for m,row in zip(orders,rows):
        assert row['radius']=='1e-25'
        for delta in [-1,1]:
            r=-(R(row['root_center'])+delta*R('1e-25'))/e
            assert r>0 and (r<4 if m==1 else r<4*(m-1))
            def g(u,_):
                v=u*(1-u).exp()
                return (m-r*v)*v**(m-1)*(r*(1-v)-u).exp()
            val=integrate(g)
            assert delta*val.real>100*(m+r)*tail
    print('All 220 real endpoints passed the integral sign check.',file=fp)

if __name__=='__main__':
    with open(sys.argv[1],'w') as fp:
        check_zeros(fp)
        check_real(fp)
    print(open(sys.argv[1]).read())
