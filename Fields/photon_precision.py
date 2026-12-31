"""Resolve the narrow-coupling case where the optimal fraction printed as the ceiling."""
import mpmath as mp
from regions import save


def run():
    rows=[]
    for digits in (40,65):
        with mp.workdps(digits):
            y=mp.mpf(".1")
            energy=mp.mpf(".5")
            roots=[x*mp.sqrt(1-y*y)+z*y*mp.j for x in (-1,1) for z in (-1,1)]
            def gram(s,j):
                # Integrate the rational function on the positive real axis by partial fractions.
                poles=roots+[-s]
                coef=[r**(j+1)/mp.fprod(r-p for p in poles if p!=r) for r in poles]
                return -2*y/mp.pi*mp.re(mp.fsum(c*mp.log(-r) for c,r in zip(coef,poles)))
            def bound(t):
                s=mp.exp(t)
                a,b,c=[gram(s,j) for j in range(3)]
                return (1+s/energy)*(a+c+mp.sqrt((a-c)**2+4*b*b))/2
            v=mp.findroot(lambda t:mp.diff(bound,t),(-32,-31),tol=mp.mpf(10)**(-digits+10))
            ceiling=mp.mpf(".5")+mp.acos(y)/(mp.pi*mp.sqrt(1-y*y))
            assert 0<ceiling-bound(v)<mp.mpf("1e-14")
            rows.append(dict(digits=digits,s=mp.nstr(mp.exp(v),30),ceiling=mp.nstr(ceiling,30),
                             fraction=mp.nstr(bound(v),30),gap=mp.nstr(ceiling-bound(v),24)))
    save("photon-precision",rows)
    print(rows[-1])


if __name__=="__main__":
    run()
