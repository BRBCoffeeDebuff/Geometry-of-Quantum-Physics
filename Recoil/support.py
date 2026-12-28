"""28F. Exact decision for scalar histories with at most one vector per weight."""
from itertools import product, combinations
from functools import reduce
from math import sqrt
from pathlib import Path
import csv
import sympy as sp
import numpy as np

ROOT = Path(__file__).resolve().parent


class Obstruction(ValueError):
    pass


def normsq(x):
    return sp.simplify(x*sp.conjugate(x))


def subsets(mask,t,n):
    return {sum(1<<i for i in a)
            for a in combinations([j for j in range(n) if mask & (1<<j)],t)}


def psd(a, complete=False):
    # Eliminate the leading rows exactly. If complete, the last diagonal
    # initially equals 0 and we return the smallest possible replacement.
    while len(a)>int(complete):
        x, y = a[0][0], a[0][1:]
        if x<0:
            raise Obstruction("negative pivot")
        if x==0 and any(v!=0 for v in y):
            raise Obstruction("singular obstruction")
        a = [[sp.cancel(v-(u*w/x if x!=0 else 0)) for v,w in zip(row[1:],y)]
             for row,u in zip(a[1:],y)]
    return -a[0][0] if complete else sp.S.Zero


def demand(h):
    # h=[left,h1,...,h_(d-1)] with missing final moment.
    d = len(h)
    terms = h+[sp.S.Zero]
    for off in (1-d%2,d%2):
        size = (d-off)//2+1
        m = [[terms[i+j+off] for j in range(size)] for i in range(size)]
        val = psd(m,off==d%2)
    return val


def decide(a):
    """Input dictionary of binary strings and exact amplitudes. No threshold."""
    n = len(next(iter(a)))
    assert all(len(x)==n and not (set(x)-set("01")) for x in a)
    amps = {int(x,2):sp.simplify(z) for x,z in a.items() if sp.simplify(z)!=0}
    assert amps and all(not x.has(sp.Float) for x in amps.values())
    slices = [{i for i in amps if i.bit_count()==s} for s in range(n+1)]
    funds = {next(iter(b)):normsq(amps[next(iter(b))]) for b in slices if len(b)==1}
    faces = {(reduce(int.__and__,b),reduce(int.__or__,b)) for b in slices if len(b)>1}
    ledger = []
    try:
        for lo,hi in sorted(faces,key=lambda t:t[0].bit_count()):
            mask = hi^lo
            d = mask.bit_count()
            groups = [subsets(mask,t,n) for t in range(d+1)]
            for j,g in enumerate(groups):
                if slices[lo.bit_count()+j]!={lo|s for s in g}:
                    raise Obstruction("support mismatch")
            ratios = {i:amps[lo|i] for i in groups[1]}
            h = [funds[lo]]
            for g in groups[1:-1]:
                coefs = [sp.simplify(amps[lo|s]/sp.prod(r for i,r in ratios.items() if i&s)) for s in g]
                if any(sp.simplify(v-coefs[0])!=0 for v in coefs):
                    raise Obstruction("ratio mismatch")
                h.append(normsq(coefs[0]))
            need = sp.simplify(demand(h)*normsq(sp.prod(ratios.values())))
            ledger.append(f"{lo:0{n}b}-{hi:0{n}b} uses {funds[lo]} needs {need} of {funds[hi]}")
            if need>funds[hi]:
                raise Obstruction("insufficient endpoint")
            funds[hi] -= need
            funds[lo] = 0
        return True,"passes"," / ".join(ledger)
    except Obstruction as e:
        return False,str(e)," / ".join(ledger)


def test_pt(a):
    n = len(next(iter(a)))
    dim = 2**n
    v = np.array([complex(a.get(f"{j:0{n}b}",0)) for j in range(dim)])
    w = np.array([j.bit_count() for j in range(dim)])
    r = np.outer(v,v.conj())*np.equal.outer(w,w)/np.vdot(v,v)
    lo = 1.
    for mask in range(1,dim//2):
        p = r.reshape([2]*(2*n))
        for j in range(n):
            if mask & (1<<j):
                p = np.swapaxes(p,j,n+j)
        lo = min(lo,np.linalg.eigvalsh(p.reshape(dim,dim))[0])
    return lo


def report(name,a,expected=None):
    ok,why,ledger = decide(a)
    if expected is not None:
        assert ok==expected, (name,why,ledger)
    pt = test_pt(a)
    if ok:
        assert pt>-1.e-8
    return dict(name=name,length=len(next(iter(a))),strings=len(a),
                separable=int(ok),reason=why,min_PT=format(pt,".10g"),accounts=ledger)


def save(stem,rows):
    with (ROOT/(stem+".csv")).open("w",newline="") as f:
        w = csv.DictWriter(f,fieldnames=rows[0],lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def full(ratios):
    return {"".join(map(str,x)):sp.prod(t for t,b in zip(ratios,x) if b)
            for x in product((0,1),repeat=len(ratios))}


def run():
    tests = []
    def case(name,a,expected):
        tests.append(report(name,a,expected))
    for n in range(2,7):
        a = full([sp.I**j*(j+1) for j in range(n)])
        case("phase_average",a,True)
        case("two_radii",{s:v*sp.sqrt(1+4**s.count("1")) for s,v in a.items()},True)
    case("endpoints",{"000":1,"111":1},True)
    case("missing_endpoint",{"01":1,"10":1,"11":1},False)
    b = full([1,1,1])
    case("missing_middle",{k:v for k,v in b.items() if k!="101"},False)
    case("phase_failure",dict(b,**{"110":-1}),False)
    case("tiny_nonzero",dict(b,**{"110":1+sp.Rational(1,10**30)}),False)
    case("mixed_block_pure_impostor",{"01":1,"10":1},False)
    for name,z,allowed in (("insufficient",1,False),("touch",1+sp.I,True),("spare",2,True)):
        c = dict.fromkeys(["0000","1000","0100","1101","1110","1111"],1)
        c["1100"] = z
        case(name,c,allowed)
    d = full([1]*4)
    case("singular_ok",d,True)
    case("singular_fail",{k:2 if k.count("1")==3 else v for k,v in d.items()},False)
    case("negative_pivot",{k:2 if k.count("1")==1 else v for k,v in d.items()},False)
    case("zero_trap",{"00000":1,"00001":sp.I,"01101":2,"01001":1,"00101":1},True)
    save("support-data",tests)
    strings = list(full([1,1,1]))
    rows = [report(f"{code:08b}",{k:1 for j,k in enumerate(strings) if (1<<j)&code})
            for code in range(1,256)]
    save("support-three",rows)
    print("exact fixtures",len(tests),"3-site patterns",len(rows),
          "separable",sum(r["separable"] for r in rows),
          "negative PT",sum(float(r["min_PT"])<-1.e-8 for r in rows))


if __name__=="__main__":
    run()
