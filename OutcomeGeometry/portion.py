"""A joint consistency test for two energy totals. No resolved count enters a score."""
from math import ceil, log, sqrt
from itertools import product
import numpy as np
from common import save
from weak import packets

P = (sqrt(5)-1)/2
B = 1-P


def scores(a,b):
    m = a+b
    y = P**m
    balance = a-P*m
    return np.array([(a==0)-2*y*(b==0)+y*y,
                     (balance*balance/(P*B)-m)/max(1,m)**2])


def theory(e):
    m = sum(e)
    return np.array([(P**len(e)-P**m)**2,
                     (sum(x*x for x in e)-m)/max(1,m)**2])


def send(e,p=P,policy="free",gain=1.):
    # Route the list directly. Grouped pairs are a deliberately broken control.
    n = len(e)
    m = sum(e)
    out = []
    groups = (n+1)//2 if policy=="locked" else n
    for flags in product((0,1),repeat=groups):
        k = sum(flags)
        prob = p**k*(1-p)**(groups-k)
        sides = [flags[i//2 if policy=="locked" else i] for i in range(n)]
        a,b = (sum(v for v,i in zip(e,sides) if i==side) for side in [1,0])
        if policy=="battery":
            a,b = sum(sides),len(e)-sum(sides)
        else:
            a,b = a*gain,b*gain
        g,h = scores(a,b)
        out.append(dict(total=m,probability=prob,large=a,small=b,first=g,second=h))
    expected = sum(z["probability"]*np.array([z["first"],z["second"]]) for z in out)
    assert abs(sum(z["probability"] for z in out)-1)<1e-12
    if p==P and policy=="free" and gain==1:
        assert max(abs(expected-theory(e)))<1e-9
    return expected,out


def number(n):
    state = packets(np.array([[sqrt(P)],[sqrt(B)]]),n)[:,0]
    prob = abs(state)**2
    z = prob@np.array([scores(n-j,j) for j in range(n+1)])
    assert max(abs(z))<1e-9 and abs(sum(prob)-1)<1e-9
    return dict(number=n,first=z[0],second=z[1],normalization=sum(prob))


def design(label,delta,width):
    bias = .002
    trials = ceil(width**2*log(200)/(2*(delta/2-bias)**2))
    return dict(score=label,mean_gap=delta,reject_above=delta/2,range=width,systematic=bias,
                one_sided=.005,individual_trials=trials)


def main():
    rows,outs = [],[]
    cases = [("empty",[]),("unit",[1]),("pair",[1,1]),("two together",[2]),
             ("unequal",[.5,1.5]),("half",[.5]),("mixed",[.4,.6,2]),
             ("four",[.75,1.25,1,1]),("variance alone",[.5,(1+sqrt(2))/2]),
             ("locked",[.5]*4),("battery",[.5,1.5]),("wrong p",[1,1]),("gain",[1,1])]
    for name,e in cases:
        p = .65 if name=="wrong p" else P
        gain = 1.02 if name=="gain" else 1.
        policy = name if name in ("locked","battery") else "free"
        actual,occur = send(e,p,policy,gain)
        rows.append(dict(case=name,count=len(e),input=sum(e),first=actual[0],second=actual[1],
                         assumed_first=theory(e)[0],assumed_second=theory(e)[1]))
        outs.extend(dict(case=name,**z) for z in occur)
    save("portion-data",rows)
    save("portion-outcomes",outs)
    save("portion-number",[number(n) for n in (0,1,2,3,8,16,64,127,256,512)])
    # Shared random redistribution of the same two units.
    same = send([1,1])[0]
    diff = send([.5,1.5])[0]
    assert abs(diff[0])<1e-12 and abs(diff[1]-.125)<1e-12
    assert max(abs(same))<1e-12
    test = [design("total",theory([2])[0],3.),design("partition",.125,1+P/B)]
    for row in test:
        row["joint_trials"] = max(z["individual_trials"] for z in test)
    save("portion-test",test)
    # Each launch has n marks. Half carry .5, half 1.5. Compare a second law of twos.
    tail = []
    for n in (2,4,8,16,32,64,128,256,512):
        g,h = theory([.5,1.5]*(n//2))
        a,b = theory([2]*n)
        tail.append(dict(n=n,first_unequal=g,second_unequal=h,
                         first_doubled=a,second_doubled=b))
    save("portion-tail",tail)
    curve = []
    for v in np.linspace(.05,1,96):
        for name,e in (("unequal",[v,2-v]),("equal",[v,v])):
            g,h = send(e)[0]
            curve.append(dict(law=name,width=v,first=g,second=h))
    save("portion-curve",curve)
    # Each unit survives independently, including the case where neither survives.
    lost = []
    for eta in (0.,.1,.6,.9,1.):
        law = [(1-eta)**2,2*eta*(1-eta),eta**2]
        means = np.array(law)@np.array([send([1]*i)[0] for i in range(3)])
        assert max(abs(means))<1e-10
        lost.append(dict(efficiency=eta,empty=law[0],one=law[1],two=law[2],first=means[0],second=means[1]))
    save("portion-loss",lost)


if __name__=="__main__":
    main()
