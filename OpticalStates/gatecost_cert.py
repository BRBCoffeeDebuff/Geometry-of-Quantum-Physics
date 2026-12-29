"""39Q. Check the copy counts and the finite linear weight."""
from decimal import Decimal as D,localcontext
from fractions import Fraction as F
from math import factorial
from common import read,save
from pilot_cert import normal,table,witness


def enclose(a,b,n=2048):
    # Independent intervals for the angular sums. Use decimal arguments exactly.
    with localcontext() as ctx:
        ctx.prec=55
        a,b=D(str(a)),D(str(b))
        L=1+a+b
        assert 1<=L<=9
        def angles(t):
            z=(2*t-1+a-b)/L
            if t==0 and a==0:
                z=D(-1)
            if t==1 and b==0:
                z=D(1)
            assert abs(z)==1 or abs(z)<D(".99")
            h=(1-z*z).sqrt()
            # For |z|, tan of a quarter of the angle is at most sqrt(2)-1.
            q=h/(1+abs(z))
            r=q/(1+(1+q*q).sqrt())
            y=-r*r
            acc=D(0)
            for j in reversed(range(80)):
                acc=1/D(2*j+1)+y*acc
            theta=4*r*acc
            if z<0:
                theta=D("3.141592653589793238462643383279502884197169399375")-theta
            s=[0,h]
            for k in range(2,n+2):
                s.append(2*z*s[-1]-s[-2])
            return [theta]+[s[k]/k for k in range(1,n+2)]
        p,q,r=[angles(t) for t in (D(0),D(".5"),D(1))]
        h=[L*(2*v-u-w)/4 for u,v,w in zip(p,q,r)]
        v=2*sum((h[k-1]-h[k+1])**2/k for k in range(1,n+1))
        # Enlarge both ways well beyond rounding, and include unresolved modes.
        lo=(v-D("1e-20"))/D(".693148")
        hi=(v+D("1e-20")+4*L**2/n**2)/D(".693147")
        low_count=int(D("10.15")/hi)+1
        high_count=int(D("10.8")/lo)+1
        assert (low_count-1)*hi<=D("10.15") and high_count*lo>=D("10.8")
        return float(lo),float(hi),low_count,high_count


def filters():
    # Nodes t=j/65536, heights y/10^8. Bound the unnormalized variance
    # from above by integrating -log against the two step derivatives.
    rows=read("gatecost-filter")
    t=[int(r["j"]) for r in rows]
    w=[F(int(r["height"]),10**8) for r in rows]
    assert len(t)==65 and t[0]==0 and t[-1]==65536 and t[32]==32768
    assert w[0]==w[-1]==0 and all(a<b for a,b in zip(t,t[1:]))
    dx=[F(h-l,65536) for l,h in zip(t,t[1:])]
    slope=[(b-a)/s for a,b,s in zip(w,w[1:],dx)]
    mean=sum(h*(a+b)*(-1 if i<32 else 1)/2
             for i,(a,b,h) in enumerate(zip(w,w[1:],dx)))
    assert mean>0
    # The two integrations by parts reduce to products of slope jumps.
    jumps=[a-b for a,b in zip(slope+[0],[0]+slope)]
    with localcontext() as ctx:
        ctx.prec=55
        primitive={0:0}
        for i in t:
            for j in t:
                k=abs(i-j)
                if k not in primitive:
                    x=D(k)/65536
                    primitive[k]=F(int(D(10**25)*x*x*(x.ln()/2-D(".75"))),10**25)
    val=sum(a*b*primitive[abs(i-j)] for i,a in zip(t,jumps) for j,b in zip(t,jumps))
    assert val>0
    err=sum(map(abs,jumps))**2*F(1,10**20)
    S=15*F(314159,100000)**2*mean*mean/((val+err)*F(693148,10**6))
    assert S>F(108,10)
    return float(mean),float(val),float(err),float(S)


def check():
    # Bounds for ln(2), sqrt(2), asinh(1).
    lo=2*sum(F(1,(2*k+1)*3**(2*k+1)) for k in range(10))
    assert F(693147,10**6)<lo<lo+F(3,3**21)<F(693148,10**6)
    a,b=F(1414213,10**6),F(1414214,10**6)
    assert a*a<2<b*b
    u=F(88138,10**5)
    assert sum(u**j/factorial(j) for j in range(12))>1+b
    assert 14/(2*lo)<F(203,20) and 11*(4-3*a+u)/lo<F(203,20)
    # Identical nine-state prior, with the Gram exponent for S=10.15.
    lower=witness(F(203,20),F(215,10000))
    mean,val,err,S=filters()
    # Gaussian reading at S=10.8. Reuse 39P signs, bins and decoder.
    cdf=normal("21.6",2)
    risk=[]
    for j in range(2001):
        c=[0]+[cdf[i*140-j] for i in range(-15,16)]+[10**12]
        assert all(a<=b for a,b in zip(c,c[1:]))
        risk.append(F(sum((2*r-j)**2*(b-a) for r,a,b in zip(table,c,c[1:])),4*10**18))
    upper=max(risk)+F(256,10**10)+F(412,8*2000**2)
    assert upper<F(2122,10**5)
    low=F(466,10**5)*F(215,10000)
    high=F(4665,10**6)*F(2122,10**5)+F(9,10**7)+F(4,10**9)
    assert high<F(1,10000)<low
    save("gatecost-risk",[dict(amplitude=i/2000,risk=float(r)) for i,r in enumerate(risk)])
    save("gatecost-bounds",[dict(witness=lower,load=mean,pi_variance=val,kernel_error=err,
          effective_lower=S,grid_max=float(max(risk)),uniform_upper=float(upper),
          excess_lower=float(low),excess_upper=float(high))])
    print("lower, effective, upper, failure, success",lower,S,float(upper),float(low),float(high))


if __name__=="__main__":
    check()
