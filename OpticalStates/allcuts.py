"""50B. Compare a single setting's input-independent share to the memory budget."""
from itertools import permutations,product
from math import pi,sqrt
import numpy as np
from common import save
from sixrays import effective,PHI
from twodials import S


def analytic(theta):
    # Each effect encoded by its trace/2 and its two Bloch coefficients.
    z=np.exp(1j*np.asarray(theta))
    w=S@z
    u=(4*w+3*np.prod(S*z,axis=1)*w.conj()**2)/128
    return np.column_stack([(1+abs(w)**2)/32,u.real,u.imag,np.zeros(8)])


def trivial(E):
    return sum(E[:,0]-np.linalg.norm(E[:,1:],axis=1))


def main():
    rows=[]
    rng=np.random.default_rng(5002)
    cases=[*[a+PHI for a in rng.uniform(-pi,pi,16)],*rng.uniform(-pi,pi,(128,3))]
    cases.extend([np.array(p)+pi*np.array(s)+.176 for p in sorted(set(permutations([0.,0.,pi/2])))
                  for s in product([0,1],repeat=3)])
    for h in cases:
        E=effective(h)
        err=max(abs(analytic(h)-E).ravel())
        assert err<1.e-10
        rows.append(dict(a=h[0],b=h[1],c=h[2],share=trivial(E),error=err))
    save("allcuts-data",rows)
    test=trivial(effective([0,0,pi/2]))
    assert abs(test-(25-sqrt(569))/32)<1.e-10 and test<1/16
    grid=[]
    for n in [12,24,48,96]:
        Y=[(trivial(analytic([0.,a*pi/n,b*pi/n])),a,b) for a,b in product(range(n),repeat=2)]
        val,i,j=min(Y)
        grid.append(dict(divisions=n,minimal=val,i=i,j=j,maximum=max(Y)[0]))
    save("allcuts-grid",grid)
    cases=[]
    for n in [1,2,3,4,8,32,128]:
        q=max(0,1-n/16/(n-1)) if n>1 else 0.
        # Explicit early guess and retained branch for the restricted family.
        a=(1-q)/n
        p=q+a
        if n==1:p=15/16
        assert abs(p-15/16)<1.e-10
        cases.append(dict(choices=n,stored=q,directional=p,scalar=1-p))
    save("allcuts-choices",cases)
    print(test,len(rows),max(k["error"] for k in rows))


if __name__=="__main__":
    main()
