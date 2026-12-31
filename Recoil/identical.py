"""28F. The short identical-pulse rule versus the general support test."""
from itertools import product
import sympy as sp
from support import report,save


def train(n, f):
    g = [(-sp.I)**(j+1)*sp.sqrt(1-sp.expand(val*sp.conjugate(val))) for j,val in enumerate(f)]
    amps = {}
    for x in product("01",repeat=n):
        a,j = sp.S.One,0
        for bit in x:
            if bit=="0":
                a *= f[j]
            else:
                a *= g[j]
                j += 1
        amps["".join(x)] = sp.expand(a)
    return amps


def run():
    data = []
    for n in range(2,7):
        for name,f0,z in (("flat",sp.Rational(1,2),1),
                          ("smaller",sp.Rational(1,2),sp.Rational(2,3)),
                          ("rotating",sp.Rational(1,2),sp.I*sp.Rational(3,4)),
                          ("larger",sp.Rational(1,4),sp.Rational(6,5)),
                          ("phase_flip",sp.Rational(1,2),sp.Rational(2,3))):
            f = [f0*z**j*(-1 if name=="phase_flip" and j==2 else 1) for j in range(n)]
            geometric = all(f[i+1]*f[0]==f[1]*f[i] for i in range(1,n-1))
            expected = geometric and abs(f[1])<=abs(f[0])
            out = report(name, train(n,f),bool(expected))
            out.pop("accounts")
            data.append(dict(**out,f0=str(f0),ratio=str(z),geometric=int(geometric)))
    save("support-pulse",data)
    print(len(data),"identical-pulse comparisons passed")


if __name__=="__main__":
    run()
