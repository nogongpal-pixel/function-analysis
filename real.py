"""Ball enclosures of the real roots of derivatives and constants."""
import math, sys, csv
from flint import arb as R, ctx

def I(k,c):
    # The terms of the same parity obey an explicit ratio.
    assert k in [0,1] and 0<c<1
    val=R(0)
    for j in [0,1]:
        u=(2**(R(j+k)/2-R(3)/4))*((R(j+k)/2+R(1)/4).gamma())*c**j
        for n in range(j,180,2):
            val+=u
            u*=c*c*(n+k+R(1)/2)/((n+1)*(n+2))
        val+=R(0,2*u)
    return val

def phi(x):
    return I(1,x)-x*I(0,x)

def coeffs(m,M):
    # c_j = (m+j)!/j! * (m+j)^(-m-j); omit n=0 for F.
    out=[]
    v=math.factorial(m)
    for j in range(M+1):
        n=m+j
        out.append(R(v)/R(n)**n if n else R(0))
        v=v*(n+1)//(j+1)
    return out

def both(z,cs):
    f=cs[-1]; d=R(0)
    for c in reversed(cs[:-1]):
        d=d*z+f
        f=f*z+c
    return f,d

def value(z,cs):
    M=len(cs)-1
    assert abs(z)<M+1
    f,_=both(z,cs)
    return f+R(0,abs(cs[-1]*z**M))

def findroot(m,c):
    e=R(1).exp()
    n=R(m)
    approx=-e*(n+c*n.sqrt()+(4*c*c+1)/12+c*(4*c*c+9)/(144*n.sqrt()))
    x=approx.mid()
    cs=coeffs(m,6*m+200)
    for _ in range(9):
        f,d=both(x,cs)
        if abs(f/d)<R('1e-33'):break
        x=(x-f/d).mid()
    s=x.str(37,radius=False)
    y=R(s);tol=R('1e-25')
    assert value(y-tol,cs)<0 and value(y+tol,cs)>0
    return s, y+R(0,tol),approx

def main(file):
    ctx.prec=310
    c=R('0.7649508673897595660273914194125885251869')
    delta=R('1e-39')
    assert phi(c-delta)>0 and phi(c+delta)<0
    c+=R(0,delta)
    print('c',c.str(39),'d',((4*c*c+1)/12).str(34),'b',(c*(4*c*c+9)/144).str(34))
    direct=coeffs(0,256)
    print('at -1',value(R(-1),direct).str(25),'at 1',value(R(1),direct).str(25))
    with open(file,'w',newline='') as fp:
        w=csv.writer(fp)
        w.writerow(['m','root_center','radius','minus_root_over_e','three_corrections','exact_minus_approx','c_estimate'])
        for m in [*range(1,101),125,150,175,200,250,300,400,500,750,1000]:
            ctx.prec=4*m+280
            s,x,approx=findroot(m,c)
            r=-x/R(1).exp()
            with ctx.workprec(240):
                if m<=2:
                    print('m',m,'x',x.str(22),'F(x)',value(x,direct).str(18))
                if m in [1,2,3,5,10,100,500,1000]:
                    print('m',m,'zero',s,'error',(x-approx).str(14))
                w.writerow([m,s,'1e-25',r.str(19,radius=False),approx.str(19,radius=False),
                            (x-approx).str(15,radius=False),((r-m)/R(m).sqrt()).str(18,radius=False)])

if __name__=='__main__':main(sys.argv[1])
