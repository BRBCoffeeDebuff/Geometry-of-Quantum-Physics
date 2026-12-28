"""31Y. Binary time masks versus equal optical attenuation."""
from itertools import combinations_with_replacement, product
from math import comb
import numpy as np
from scipy.stats import binom
from scipy.optimize import brentq,minimize_scalar
from common import save


def rates(occ,z,eta):
    a = 1-eta
    b = z+(1-z)*a
    return np.prod(z+(1-z)*a**np.asarray(occ)),b**int(sum(occ))


def gap(occ,z,eta):
    x,y = rates(occ,z,eta)
    return x-y


def floor(d,z,eta):
    if eta==0 or z==0 or z==1:
        return 0.
    b = 1-eta*(1-z)
    first = z*(1-z)*eta**2*b**(d-1)
    second = (z+(1-z)*(1-eta)**2)**d-b**(2*d)
    return min(first,second,z**d)


def optimum(d,eta):
    if not eta:
        return .5
    def f(z):
        return (1-2*z)*(1-eta*(1-z))+(d-1)*eta*z*(1-z)
    z = brentq(f,.5,1.)
    def compare(z):
        return (z/(1-eta*(1-z)))**(d-1)-eta**2*(1-z)
    if compare(z)<0:
        return brentq(compare,z,1.)
    return z


def optical(n,t,eta):
    # Allocate photons to loss or transmission at a splitter by binomial expansion.
    return sum(comb(n,k)*t**k*(1-t)**(n-k)*(1-eta)**k for k in range(n+1))


def enumerate_masks(occ,z,eta):
    p = 0.
    for mask in product((0,1),repeat=len(occ)):
        n = sum(mask)
        prob = (1-z)**n*z**(len(occ)-n)
        p += prob*optical(sum(x*j for x,j in zip(mask,occ)),1.,eta)
    return p,optical(sum(occ),1-z,eta)


def examples():
    rng = np.random.default_rng(3125000)
    rows,compare = [],[]
    for d in (1,2,4,8,5):
        for eta in (0.,.2,.5,.8,1.,.65):
            star = optimum(d,eta)
            if eta:
                opt = minimize_scalar(lambda z:-floor(d,z,eta),method="bounded",
                                      bounds=(.001,.99999),options={"xatol":1e-13})
                assert opt.success and abs(opt.x-star)<1e-6
            for z in dict.fromkeys((.25,.5,.75,.9,star)):
                for lab,occ in (("vacuum",[0]*d),("single",[1]+[0]*(d-1)),
                                ("one_pair",[2]+[0]*(d-1)),("separated",[1]*d),
                                ("full_pair",[2]+[1]*(d-1)),("two_each",[2]*d),
                                ("random",list(rng.integers(0,5,size=d)))):
                    m,u = rates(occ,z,eta)
                    a,b = enumerate_masks(occ,z,eta)
                    assert max(abs(a-m),abs(b-u))<1e-9
                    assert m-u>=(floor(d,z,eta) if max(occ)>1 else 0)-1e-9
                    rows.append(dict(d=d,eta=eta,hold=int(eta==.65 or d==5),block=z,
                                     case=lab,n=sum(occ),mask=m,dim=u,contrast=m-u,
                                     direct=a-b,floor=floor(d,z,eta)))
                if eta and z==star:
                    compare.append(dict(d=d,eta=eta,z=star,numerical=opt.x,
                                        worst=floor(d,star,eta),unoptimized=floor(d,.5,eta),
                                        saturated=star**d))
    save("mask-data",rows)
    save("mask-opt",compare)


def exhaustive():
    data = []
    for d in (1,2,4,5,8):
        occ = np.array([t for t in combinations_with_replacement(range(7),d) if max(t)>=2])
        for eta in (.2,.5,.65,.8,1.):
            for z in (.25,.5,.75,.9,optimum(d,eta)):
                a,b = 1-eta,1-eta*(1-z)
                y = np.prod(z+(1-z)*a**occ,axis=1)-b**occ.sum(axis=1)
                # Dense long sequences separately test a limiting infimum.
                dense = gap([2048]*d,z,eta)
                found = min(min(y),dense)
                predicted = floor(d,z,eta)
                assert abs(found-predicted)<1e-9
                data.append(dict(d=d,eta=eta,z=z,patterns=len(y),truncated=min(y),
                                 dense=dense,global_bound=predicted,error=found-predicted,
                                 weak=z**d*(1-z)*eta**2))
    save("mask-grid",data)
    plot = []
    for d in (4,8):
        for z in np.linspace(.01,.99,197):
            plot.append(dict(d=d,z=z,eta=.8,guarantee=floor(d,z,.8),
                             pair=gap([2]+[1]*(d-1),z,.8),dense=z**d))
    save("mask-curve",plot)

def controls():
    z,eta = .8,.8
    c = []
    def line(name,m,u):
        c.append(dict(model=name,mask=m,dim=u,gap=m-u))
    for key,occ in (("pair",[2,0]),("split",[1,1]),("one",[1,0])):
        line(key,*rates(occ,z,eta))
    # Perfectly correlated switches, or a common random bit for both photons.
    line("common_mask_split",z+(1-z)*(1-eta)**2,(1-eta*(1-z))**2)
    line("blind_pair",1.,1.)
    # Three pairwise independent fair binary shutters of even parity, z=.5.
    m = np.mean([(1-eta)**sum(x) for x in product((0,1),repeat=3) if sum(x)%2==0])
    line("even_parity_fair",m,(1-eta*.5)**3)
    for mu in (.1,.5,1.,2.):
        line("coherent_"+str(mu),z+(1-z)*np.exp(-mu*eta),np.exp(-mu*eta*(1-z)))
    line("threshold_uniform",1-eta*(1-z),1-eta*(1-z))
    save("mask-controls",c)
    large = []
    for d,eta in ((16,.05),(32,.1),(64,.01),(128,.2)):
        z = optimum(d,eta)
        opt = minimize_scalar(lambda y:-floor(d,y,eta),bounds=(.0001,.99999),method="bounded",
                              options={"xatol":1e-13})
        assert abs(z-opt.x)<1e-6
        large.append(dict(d=d,eta=eta,z=z,checked=opt.x,worst=floor(d,z,eta),
                          dense=z**d,one_extra=gap([2]+[1]*(d-1),z,eta)))
    save("mask-dense",large)


def experiment():
    rows = []
    z,eta = .8,.8
    for n,seed in ((65536,3125001),(1048576,3125002)):
        rng = np.random.default_rng(seed)
        for mode in ("pair","split"):
            s1,s2 = rates([1,0],z,eta)
            t1,t2 = rates([2,0] if mode=="pair" else [1,1],z,eta)
            truth = [.9*s1+.1*t1,.9*s2+.1*t2]
            counts = []
            for setting in ("mask","dim"):
                pair = rng.random(n)<.10
                on1 = rng.random(n)>z
                on2 = on1 if setting=="mask" and mode=="pair" else rng.random(n)>z
                first = on1 & (rng.random(n)<eta)
                second = pair & on2 & (rng.random(n)<eta)
                counts.append(np.count_nonzero(~(first|second)))
            gap_est = (counts[0]-counts[1])/n
            low,high = binom.interval(1-.01/8,n,truth)
            assert np.all((counts>=low)&(counts<=high))
            for label,k,p,l,h in zip(("mask","dim"),counts,truth,low,high):
                rows.append(dict(n=n,seed=seed,model=mode,cell=label,quiet=k,
                                 any_click=n-k,true_quiet=p,observed=k/n,
                                 diff=gap_est,low=int(l),high=int(h),
                                 reject=int(abs(gap_est)>.004) if n==1048576 else ""))
    N = 1048576
    size = 2*np.exp(-N*(.004-.001)**2)
    effect = z*(1-z)*eta**2*.10
    miss = np.exp(-N*(effect-.004-.001)**2)
    assert size<.01 and miss<.05
    save("mask-test",rows)
    save("mask-design",[dict(n=N,eta=eta,z=z,size=size,miss=miss,effect=effect,
                             lower=effect/z,upper=effect/floor(4,z,eta))])


if __name__=="__main__":
    examples()
    exhaustive()
    controls()
    experiment()
