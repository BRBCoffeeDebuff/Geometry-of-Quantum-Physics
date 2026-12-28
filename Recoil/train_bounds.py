"""Rational interval verification for 28E. No floating point, no fitted amplitudes."""
from fractions import Fraction as Q
from math import isqrt, factorial
from itertools import product
import csv
from pathlib import Path

S = 10**190


def floor(x):
    return (S*x.numerator//x.denominator)


class I:
    """Closed intervals in units 1/S, with outward rounding."""
    def __init__(self, a, b=None):
        self.a = a
        self.b = a if b is None else b
        assert self.a<=self.b

    def __neg__(self):
        return I(-self.b,-self.a)

    def __add__(self, y):
        return I(self.a+y.a,self.b+y.b)

    def __sub__(self,y):
        return self+-y

    def __mul__(self, y):
        p = [x*z for x in (self.a,self.b) for z in (y.a,y.b)]
        return I(min(p)//S,-(-max(p)//S))

    def square(self):
        return self*self

    def report(self):
        # Outward-rounded decimal endpoints at 12 digits.
        step = S//10**12
        def fmt(n):
            return ("-" if n<0 else "")+str(abs(n)//10**12)+"."+str(abs(n)%10**12).zfill(12)
        return fmt(self.a//step),fmt(-(-self.b//step))


def const(x,y=None):
    return I(floor(Q(x)),-floor(-Q(x if y is None else y)))


def atan_reciprocal(n):
    # Alternating sum through a negative term and the next positive one.
    s = sum(Q((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(40))
    return const(s, s+Q(1,81*n**81))


PI = const(16)*atan_reciprocal(5)-const(4)*atan_reciprocal(239)


def trig(frac,n,success):
    q = isqrt(S*S*(n+2)//2)
    x = PI*const(frac)*I(q,q+1)
    assert 0<=x.a and x.b<=10*S
    # Horner polynomial through degree 94 or 95, Taylor remainder using |x|<=10.
    start = int(success)
    highest = 94+start
    y = const(0)
    for j in range(47,-1,-1):
        y = y*x.square()+const(Q((-1)**j,factorial(2*j+start)))
    if start:
        y = y*x
    e = Q(10**(highest+1),factorial(highest+1))
    return y+const(-e,e)


def prove(name, areas):
    amp = {}
    for path in product((0,1),repeat=3):
        x = const(1)
        for t, bit in enumerate(path):
            x = x*trig(areas[t],sum(path[:t]),bit)
        amp["".join(map(str,path))] = x
    assert all(v.a>0 or v.b<0 for v in amp.values())
    row = {"case":name}
    for i,j in ((0,1),(0,2),(1,2)):
        p,q,z = const(0),const(0),const(0)
        for k in "01":
            def key(a,b):
                t = [k]*3
                t[i],t[j] = a,b
                return amp["".join(t)]
            p = p+key("0","0").square()
            q = q+key("1","1").square()
            z = z+key("1","0")*key("0","1")
        val = p*q-z.square()
        assert val.a>0
        row[f"pair{i+1}{j+1}"] = val
    # Unnormalized equal-port vector on sites 1,3 for transposition of site 3.
    row["last_minor"] = (amp["000"]*amp["101"]).square()-(amp["001"]*amp["100"]).square()
    row["first_minor"] = -(amp["100"]*(amp["010"]*amp["101"]-
                                          amp["001"]*amp["110"])).square()*const(Q(1,4))
    assert row["first_minor"].b<0
    if name=="primary":
        assert row["last_minor"].b<0
    else:
        assert row["last_minor"].a>0
    return [dict(case=name,quantity=k,lower=v.report()[0],upper=v.report()[1])
            for k,v in row.items() if k!="case"]


if __name__=="__main__":
    rows = prove("primary",[Q(3,4),Q(15,8),Q(5,8)])+prove("identical",[Q(29,16)]*3)
    with Path(__file__).with_name("train-bounds.csv").open("w",newline="") as f:
        w = csv.DictWriter(f, fieldnames=rows[0],lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print("Certified",len(rows),"signs")
