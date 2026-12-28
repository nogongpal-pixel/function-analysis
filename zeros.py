"""Locate and rigorously enclose 500 zeros of F using complex ball arithmetic.
This code only proves finite inequalities; research.pdf gives the global argument.
"""
import csv, sys
from flint import arb as R, acb as C, ctx

def both(z,cs,N):
    f=C(cs[N]); d=C(0)
    for n in range(N-1,-1,-1):
        d=d*z+f
        f=f*z+cs[n]
    return f,d

def dyadic(z):
    p=ctx.prec
    ctx.prec=171
    answer=(z+C(0)).mid()
    ctx.prec=p
    return answer

def enclose(k,cs,prev):
    e=R(1).exp(); pi=R.pi()
    if prev is None:
        z=dyadic(e*C(-(4*pi*pi*k).log()/2,2*pi*k-pi/4))
    else:
        z=dyadic(prev+e*C(-(R(k)/(k-1)).log()/2,2*pi))
    N=18*k+220
    for i in range(12):
        f,d=both(z,cs,N)
        if abs(f)<R('1e-40'): break
        z=dyadic(z-f/d)
    # The CSV centre itself (decimal exact), not just a hidden Newton iterate.
    re=z.real.str(40,radius=False); im=z.imag.str(40,radius=False)
    c=C(R(re),R(im)); r=R('1e-28')
    f,d=both(c,cs,N)
    mod=abs(c)
    assert 1<mod<N+1
    tail=(mod/(N+1))**(N+1)
    Fbound=abs(f)+2*tail
    Dbound=abs(d)-2*(N+2)*tail/mod
    assert c.real+r<0
    assert Fbound+(2/e+(mod+r)/e**2)*r*r/2 < r*Dbound
    assert (2*k-1)*pi*e < c.imag-r and c.imag+r < (2*k+1)*pi*e
    # Additional rounded disk coordinates for comparisons across adjacent rows.
    with ctx.workprec(200):
        b=C(R(re)+R(0,'1e-28'),R(im)+R(0,'1e-28'))
    return re,im,b,z

def main(path):
    prev=None; last=None
    with open(path,'w',newline='') as out:
        wr=csv.writer(out)
        wr.writerow(['k','re_center','im_center','disk_radius','height_correction','gap_from_previous_minus_2pi_e'])
        for first in range(1,501,25):
            end=first+24
            ctx.prec=10*end+240
            cs=[R(0)]+[R(n)**(-n) for n in range(1,18*end+221)]
            for k in range(first,end+1):
                re,im,b,prev=enclose(k,cs,prev)
                with ctx.workprec(200):
                    period=2*R.pi()*R(1).exp()
                    correction=b.imag-period*(k-R(1)/8)
                    assert 0<correction<R('0.048')
                    gg=''
                    if last is not None:
                        assert b.real<last.real
                        gap=b.imag-last.imag-period
                        assert (gap>0 if k<=21 else gap<0)
                        gg=gap.str(17,radius=False)
                    wr.writerow([k,re,im,'1e-28',correction.str(18,radius=False),gg])
                    last=b
                    if k in (1,20,21,22,23,43,500):
                        print(k, re, im, correction.str(17), gg, flush=True)
            out.flush()
    print('Passed all 500 disks and all 499 spacing tests.')

if __name__=='__main__':
    main(sys.argv[1])
