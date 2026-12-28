"""Interval check of the endpoint inequalities in the large-index proof.
Monotonicity for L between endpoints and the integral reduction are in the note.
"""
from flint import arb as A, ctx
import sys
ctx.prec=192
pi=A.pi()
def E(k):return A(-k).exp()
assert 960*pi-pi > A(8).exp()
assert A(8)-A(32).log()>4 and A(8).log()/8<A('.30')
assert A(32)*E(8)<A('.011')
assert (pi/2)*(1+1/A('5.6'))<A('1.86')
assert A('1.86')/A('5.6')<1/A(3)
assert A(1)+A('1.86')**2/(2*A('6.6')) < A('1.27')
assert A('3.2')-A('.58')-(A('11.2')+A('1.27')).log()>0
assert (-A(1).digamma()+33*E(32))/(1-E(32))<A('.58')
assert ((9-A(2).log())/2).log()>A('1.35')
assert A('4.93')*E(8)<A('.002')
assert pi/2-A('.002').asin()>A('1.56')
assert (2*pi).log()/2+2*E(8)<A('.93')
assert 1-(1-E(8)*2/A(1).exp()-(-A(8).exp()/2).exp())<E(8)
assert 3*A('1.56')/A('5.6')<1
# Small inverse series: coefficients <=1; leading coefficient exp(-1).
delta=A('.011')
assert 2*A('1.03')/(1-delta)**3<3
assert (2/(1-delta)**3-2)*A('1.03')<A('.09')
assert (A(1).exp()**(-1))*A('1.56').sin()>A('.36')
# Contribution of the part t > 4L is bounded by 100 exp(-4L).
tail3=100*8**3*E(32)
assert tail3<A('1e-8')
g=A('3.12')*A('1.4')/(A('1.4')**2+(A('1.56')/8)**2)**2
assert (1-E(32))*g>A('1.094')
assert A('2.97')*A(26)/20>A('3.85')
assert 10*(1-A(1)/9)/(1+A(1)/9)**2>7
with open(sys.argv[1],'w') as out:
    for low,div,j,k,m,n,v in [(8,'1.15','1.55','.95','1.22','1.25','.93'),(9,'1','1.92','1.16','1.47','1.51','.56')]:
        L=A(low); p,b,d,q,h,v=map(A,(div,j,k,m,n,v))
        M=[(1-E(2))/p**r+E(2)-E(4)+E(4)/A('.7')**r for r in range(6)]
        tail=100*L**2*E(4*L)
        aa=1+M[1]/L+2*E(L)+tail/L**2
        ii=A('1.86')*M[2]+2*L**2*E(L)+tail
        kk=M[2]+M[3]/L+2*L**2*E(L)+tail
        nn=M[2]+3*M[3]/L+5*M[4]/L**2+3*M[5]/L**3+3*L**2*E(L)+tail
        print('case L>=',low,'upper constants for |A|^2, L^2 ImA, L^2 |K|, L^2 |K-DK|',file=out)
        print(' '.join(x.str(12) for x in [aa**2+(ii/L**2)**2,ii,kk,nn]),file=out)
        assert aa**2+(ii/L**2)**2<A('1.24')
        assert ii<b and kk<d and nn<q
        assert d/(A('.999')*L**2)<A('.015')
        assert q+A('.03')*d<h
        assert q/(A('.999')*L**2)+A('.015')**2+E(L)/11<A('.03')
        f=A('.97')
        if low==8:f+=A('3.85')/A('12.6')+7/A('12.6')**2
        assert f*A('1.094')-tail3>f*A('1.09')
        actual=(A('.999')*A('1.09')*f-h*b/L)/A('1.24')-L**3*E(L)/11
        needed=A('2.001')*A('.53')*(L/2+A('.93'))*L**3*E(L)
        print('lower and required bounds for L^3 Im V',actual.str(12),needed.str(12),file=out)
        assert actual>v>needed
    print('Numerical inequalities passed. See analytic proof for application.',file=out)
print(open(sys.argv[1]).read())
