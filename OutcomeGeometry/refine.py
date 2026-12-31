"""Compare complete exchangeable arrays with assignment of their occupied entries."""
from itertools import permutations, product
from math import log, ceil, prod
import numpy as np
from common import save


def scores(a):
    m = sum(a)
    y = .5**m
    first = float(sum(a[len(a)//4:])==0)
    half = float(sum(a[len(a)//2:])==0)
    return np.array([first-2*y*half+y*y,
                     ((2*sum(a[:len(a)//2])-m)**2-m)/max(m,1)**2])


def direct(e,n,replace):
    seq = product(range(n),repeat=len(e)) if replace else permutations(range(n),len(e))
    val = np.zeros(2)
    count = 0
    for pos in seq:
        bins = [0.]*n
        for j,z in zip(pos,e):
            bins[j] += z
        val += scores(bins)
        count += 1
    return val/count


def hyper(n,k,d):
    return prod((n//d-i)/(n-i) for i in range(k)) if k<=n//d else 0.


def finite(n,k,m,sq):
    y = .5**m
    return np.array([hyper(n,k,4)-2*y*hyper(n,k,2)+y*y,
                     ((n*sq-m*m)/(n-1)-m)/max(1,m)**2])


def limit(k,m,sq):
    return np.array([(.5**k-.5**m)**2,(sq-m)/max(1,m)**2])


def compare(n,e):
    k,m,sq = len(e),sum(e),sum(x*x for x in e)
    a = direct(e,n,False)
    b = direct(e,n,True)
    err = max(max(abs(a-finite(n,k,m,sq))),max(abs(b-limit(k,m,sq))))
    assert err<1e-9
    return dict(cells=n,list_amounts=" ".join(map(str,e)) or "none",actual_G=a[0],actual_S=a[1],
                independent_G=b[0],independent_S=b[1],error=err)


def check(n):
    k = np.arange(n+1,dtype=float)
    gaps = []
    for d in (2,4):
        r = np.maximum(n//d-k[:-1],0)/(n-k[:-1])
        miss = np.r_[1.,np.cumprod(r)]
        err = (1./d)**k-miss
        assert min(err)>-1e-14 and max(err)<(1.5/d if d==2 else .25)/n+1e-14
        gaps.append(err)
    lo = min(-gaps[1])
    hi = max(2*gaps[0]-gaps[1])
    assert hi<=1.5/n+1e-14 and lo>=-.25/n-1e-14
    pair = finite(n,2,2,2)
    avg = pair*(1-1/n)+finite(n,1,2,4)/n
    assert max(abs(avg))<1e-12
    return dict(cells=n,low_G=lo,high_G=hi,bound_G=1.5/n,max_abs_S=1/n,
                separate_two_G=pair[0],separate_two_S=pair[1],
                unit_collision_rate=1/n,unit_G=avg[0],unit_S=avg[1])


def invisible(n):
    # Generate two coarse addresses. Under the control both children share the amount.
    # Under continued independent routing, enumerate the two new address bits.
    base,flat = np.zeros(2),np.zeros(2)
    for i,j in product(range(n),repeat=2):
        bins = [0.]*n
        bins[i] += 1
        bins[j] += 1
        a = np.repeat(np.array(bins)/2,2)
        assert np.all(a.reshape(-1,2).sum(1)==bins)
        flat += [a[0]*a[1],a[0]*a[2]]
        for u,v in product(range(2),repeat=2):
            c = np.zeros(2*n)
            c[2*i+u] += 1
            c[2*j+v] += 1
            assert np.all(c.reshape(-1,2).sum(1)==bins)
            base += np.array([c[0]*c[1],c[0]*c[2]])/4
    base /= n**2
    flat /= n**2
    assert abs(flat[0]-flat[1]-.5/n)<1e-12 and abs(base[0]-base[1])<1e-12
    return dict(cells=n,unit_same=base[0],unit_different=base[1],
                smooth_same=flat[0],smooth_different=flat[1],contrast=flat[0]-flat[1])


def main():
    save("refine-data",[compare(n,e) for n in (4,8,16)
                        for e in ([],[1],[1,1],[.5,1.5],[.5,.5,.5,.5],[.4,.6,2])])
    save("refine-depth",[check(2**j) for j in range(2,18)])
    save("refine-hidden",[invisible(n) for n in (4,8,16,32,64)])
    controls = []
    for name,score in (("vacuum",scores([0.]*4)),("two units",direct([1,1],4,True)),
                        ("unequal",direct([.5,1.5],4,True)),("diffuse",scores([.5]*4)),
                        ("double",direct([2],4,True)),("asymmetric",scores([2,0,0,0]))):
        controls.append(dict(control=name,first=score[0],second=score[1]))
    save("refine-controls",controls)
    trials = []
    for i,r in ((3,3),(2,2)):
        gap = controls[i]["first" if i==3 else "second"]
        trials.append(dict(control=controls[i]["control"],gap=gap,threshold=gap/2,
                           width=r,bias=.002,risk=.005,
                           trials=ceil(r*r*log(200)/(2*(gap/2-.002)**2))))
    save("refine-test",trials)


if __name__=="__main__":
    main()
