"""Neyman-Pearson bounds on a fixed input pair and explicit filters."""
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.stats import norm
from fixed import inputs
from regions import save


def pair(r,u,v,size):
    # Purification in two number bases, with one extra partner level.
    N = size+1
    a = np.diag(np.sqrt(np.arange(1., N)),1)
    vac = np.diag(np.sqrt((1-r)*r**np.arange(N)))
    # |n+1,n> and |n,n+1> from excitations of the squeezed vacuum.
    state = np.sqrt(1-r)*(u*a.T@vac+v*vac@a)
    p = (1-u*u-v*v)*(vac@vac.T)+state@state.T
    return p[:size,:size]


def reduced(r,u,v,size):
    k = np.arange(size)
    vac = (1-r)*r**k
    offset = 1-u*u-r*v*v
    slope = (1-r)*(u*u/r+v*v)
    diag = vac*(offset+slope*k)
    cross = (1-r)*u*v/np.sqrt(r)*np.sqrt((k[2:]-1)*k[2:]*vac[2:]*vac[:-2])
    p = np.diag(diag)+np.diag(cross,2)+np.diag(cross,-2)
    return vac,p


def number(r,u,v,d):
    k = np.floor(np.log(d)/np.log(r))
    slope = (1-r)*(u*u/r+v*v)
    return (1-u*u-r*v*v+slope*k)*d+slope*r**(k+1)/(1-r)


def solve(r,u,v,d,size,iters=56):
    vac,p = reduced(r,u,v,size)
    assert np.max(abs(pair(r,u,v,size)-p)) < 1e-9
    diag,off = np.diag(p),np.diag(p,2)

    def project(t):
        E = np.zeros((size,size))
        for j in (0,1):
            eig,U = eigh_tridiagonal((diag-t*vac)[j::2],off[j::2],lapack_driver="stev")
            Z = U[:,eig>0]
            E[j::2,j::2] = Z@Z.T
        return np.diag(E)@vac, np.sum(E*p), E

    left,right = 0., 1.
    while project(right)[0] > d:
        right *= 2
    for _ in range(iters):
        mid = (left+right)/2
        if project(mid)[0] > d:
            left = mid
        else:
            right = mid
    dl,pl,L = project(left)
    dr,pr,R = project(right)
    # Convex interpolation gives an effect at the budget, including jumps.
    assert dl >= d-1e-15 and dr <= d+1e-15
    f = np.clip((d-dr)/(dl-dr),0.,1.) if dl > dr else 0.
    effect = f*L+(1-f)*R
    dark = np.diag(effect)@vac
    power = np.sum(effect*p)
    upper = pr+right*(d-dr)
    tail = number(r,u,v,r**size)  # dark mass of levels >= size is r**size
    assert abs(dark-d) < 1e-14 and upper >= power-1e-13
    reverse = np.sum(effect*pair(r,u,-v,size))
    return dict(dark=dark, hit=power, reverse=reverse, threshold=right,
                dual=upper, omitted_signal=tail, upper=min(1.,upper+2*np.sqrt(tail))), effect


def tests():
    checks, rows, matrix = [], [], []
    for m in (3,2,5):
        r,u,v = inputs(m)
        for j in (2,3,4,5,6,8,10,12):
            d = 10.**-j
            for size, iters in [(16,56),(24,56),(40,8),(40,16),(40,56)]:
                rec,E = solve(r,u,v,d,size,iters)
                checks.append(dict(power=m, decades=j, size=size, steps=iters,
                                   **rec, gap=rec["upper"]-rec["hit"]))
            assert rec["upper"]-rec["hit"] < 1e-7
            if m == 3 and j == 4:
                matrix = [dict(row=i,col=k,value=E[i,k]) for i in range(size)
                          for k in range(i,size) if (i-k)%2==0]
            count = number(r,u,v,d)
            z = norm.isf(d/2)
            hom = d+2*z*norm.pdf(z)*(u+np.sqrt(r)*v)**2/(1+r)
            assert rec["hit"] >= max(count,hom)-1e-12
            rows.append(dict(power=m, decades=j, budget=d, count=count, quadrature=hom,
                             **rec, gain=rec["hit"]-count,
                             scaled=rec["hit"]/(-d*np.log(d)),
                             count_scaled=count/(-d*np.log(d))))
        print(m, "d=1e-4",rows[-6])
    save("fixed-efficiency",rows)
    save("fixed-resolution",checks)
    save("fixed-effect",matrix)


if __name__ == "__main__":
    tests()
