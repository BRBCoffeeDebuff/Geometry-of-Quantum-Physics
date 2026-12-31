"""Opposite delays and a weak tap. All readings are ensemble probabilities."""
from itertools import product
from math import ceil, cos, log, pi, prod, sqrt
import numpy as np
from common import save
from weak import packets

X,T = 1/8,pi/4
LAWS = {"empty": [(1,[])], "two": [(1,[1,1])], "three small": [(1,[2/3]*3)],
        "one large": [(1,[2])], "unequal": [(1,[.5,1.5])],
        "variable": [(.5,[]),(.5,[1]*4)], "other three": [(1,[.4,.6,1])],
        "other pair": [(1,[.25,1.75])], "lost": [(.25,[]),(.5,[1]),(.25,[1,1])],
        "below mean": [(1,[.5,.5])], "battery": [(1,[.5,1.5])]}


def exact(law,x=X,t=T,clock_units=False):
    def avg(f):
        return sum(w*f(a) for w,a in law)
    return dict(mean=avg(sum),weak=avg(len),variance=avg(lambda a: sum(u*u for u in a)),
                spread=avg(lambda a: sum((u-1)**2 for u in a)),
                trigger=avg(lambda a: 1-(1-x)**len(a)),
                minus=avg(lambda a: (1-prod(cos((1 if clock_units else u)*t) for u in a))/2))


def resolve(law,clock_units=False):
    # Enumerate both arms, accumulate the energy, recombine the control amplitudes.
    moments = np.zeros(5)
    for w,a in law:
        for flags in product(range(2),repeat=len(a)):
            d = sum(x*(2*z-1) for x,z in zip(a,flags))
            y = sum(2*z-1 for z in flags) if clock_units else d
            b = w*2.**(-len(a))
            g = (np.exp(1j*T*y)-1)/2
            px = w*prod(X if z else 1-X for z in flags)
            moments += [px*any(flags), b*abs(g)**2, b*d*d,
                        b*y*y, b*abs((np.exp(1j*T*sum(z*(1 if clock_units else u) for z,u in zip(flags,a)))-1)/2)**2]
    return moments


def cells(a,n):
    # Occupied cells and their squared readings from ordered addresses.
    v = np.zeros(4)
    for sites in product(range(n),repeat=len(a)):
        row = [0.]*n
        for i,r in zip(sites,a):
            row[i] += r
        count = sum(r>0 for r in row)
        sq = sum(r*r for r in row)
        v += [count,sq,sum((r-1)**2 for r in row if r>0),
              (sum(row[:n//2])-sum(row[n//2:]))**2]
    v /= n**len(a)
    assert abs(v[0]-n*(1-(1-1/n)**len(a)))<1e-9
    assert abs(v[1]-((1-1/n)*v[3]+sum(a)**2/n))<1e-9
    assert abs(v[2]-v[0]-v[1]+2*sum(a))<1e-9
    return dict(cells=n,number=len(a),occupied=v[0],squares=v[1],spread=v[2],variance=v[3])


def quantum(n):
    # Each one-particle column is multiplied into the symmetric tensor power.
    V = np.array([[1/sqrt(2),np.exp(1j*T)/sqrt(2),sqrt(1-X)],
                  [1/sqrt(2),np.exp(-1j*T)/sqrt(2),sqrt(X)]])
    amplitudes = packets(V,n)
    trigger = sum(abs(amplitudes[1:,2])**2)
    minus = np.linalg.norm((amplitudes[:,0]-amplitudes[:,1])/2)**2
    assert max(abs(trigger-(1-(1-X)**n)),abs(minus-(1-cos(T)**n)/2))<1e-9
    return dict(n=n,trigger=trigger,minus=minus)


def design(name,limit,alt):
    width = .5*(alt-limit)-.003
    assert width>0
    return dict(test=name,limit=limit,alternative=alt,threshold=(alt+limit)/2,
                bias=.003,directional=.005,trials=ceil(log(200)/(2*width**2)))


def main():
    data = []
    for name,law in LAWS.items():
        d = exact(law,clock_units=name=="battery")
        r = resolve(law,name=="battery")
        assert max(abs(r[:3]-[d["trigger"],d["minus"],d["variance"]]))<1e-9
        assert abs(d["weak"]+d["variance"]-2*d["mean"]-d["spread"])<1e-9
        data.append(dict(source=name,**d,phase_second=r[3],one_arm_minus=r[4]))
    data.append(dict(source="smooth",mean=2,weak="infinite",variance=0,spread="infinite",
                     trigger=1,minus=0,phase_second=0,one_arm_minus=(1-cos(T))/2))
    save("curvature-data",data)
    save("curvature-cells",[dict(source=k,**cells(LAWS[k][0][1],n))
                           for n in (2,4,8,16,32) for k in ("two","three small","one large","other pair")])
    save("curvature-number",[quantum(n) for n in (0,1,2,3,4,8,32,128)])
    curve = []
    for name,law in LAWS.items():
        for j in range(1,15):
            t = T*2**(1-j)
            x = 2.**(-j)
            d = exact(law,x,t,name=="battery")
            curve.append(dict(source=name,depth=j,x=x,phase=t,
                              tap_estimate=d["trigger"]/x,clock_estimate=4*d["minus"]/t**2,
                              phase_exact=resolve(law,name=="battery")[3],tap_exact=d["weak"]))
    save("curvature-curve",curve)
    save("curvature-test",[design("tap",2*X,exact(LAWS["three small"])["trigger"]),
                           design("delay",2*T*T/4,exact(LAWS["one large"])["minus"])])


if __name__=="__main__":
    main()
