"""Two optical projections with mixed reports. Deterministic finite tests."""
from itertools import combinations
import numpy as np
from scipy.linalg import helmert
from scipy.optimize import linprog
from common import save


def curve(t,m):
    return ((np.sqrt(max(0.,1+(m-1)*t))-np.sqrt(max(0.,1-t)))**2)/m


def signed(m,t):
    v = -np.full(m,np.sqrt((1-t)/m))
    v[0] = np.sqrt((1+(m-1)*t)/m)
    return v


def prices(rho):
    m = len(rho)
    T = (m-1)/m
    k = (m-2)/(m-1)
    P = np.eye(m)-1/m
    H = helmert(m)
    x = rho.diagonal().real
    D = np.trace(H@rho@H.T).real
    W = 0.
    for j in range(m):
        V = np.insert(helmert(m-1),j,0,axis=1)
        W += x[j]*np.trace(V@rho@V.T).real
    Q = x@x-1/m
    z = (P@rho@P).diagonal().real
    err = max(abs(sum(x)-1),abs(D-z.sum()),abs(W-D+x@z/T),
              np.linalg.norm(z-D/m)-k*np.sqrt(T)*D)
    assert err < 1.e-9 and min(x)>-1.e-12 and np.linalg.eigvalsh(rho)[0]>-1.e-11
    gap = 0.
    if D>1.e-10:
        t = 1-W/(k*D)
        gap = Q-D*curve(t,m)
        assert -1/(m-1)-1.e-9<=t<=1+1.e-9 and gap>=-1.e-9
    return np.array([D,W,Q,err,gap])


def physical(m,t,D):
    # Instrument rows are a coherent idle report and permuted signed states.
    v = signed(m,t)
    R = 1-v.sum()**2/m
    q = D/R
    ops = np.vstack([np.sqrt(max(0.,1-q))*np.ones(m),
                     np.sqrt(q)*np.array([np.roll(v,j) for j in range(m)])])
    c = 1-D*m/(m-1)
    assert abs(ops.T@ops-(np.eye(m)*(1-c)+c)).max()<1.e-9
    mean = np.zeros(3)
    for v in ops:
        if v@v>1.e-14:
            mean += (v@v)/m*prices(np.outer(v,v)/(v@v))[:3]
    return mean


def candidates(m):
    for t in np.linspace(0,1,101):
        v = signed(m,t)
        yield "signed",np.outer(v,v)
        v = abs(v)
        yield "positive",np.outer(v,v)
    # Nonuniform complex waves and increasingly mixed reports.
    for j in range(1,151):
        for rank in (1,2,m):
            n = np.arange(1,m*rank+1).reshape(m,rank)
            a = np.cos(j*n*np.sqrt(2))+1j*np.sin((j+1)*n*np.sqrt(3))
            yield "complex"+str(rank), (a@a.conj().T)/np.vdot(a,a).real
    for k in range(m):
        v = np.exp(2j*np.pi*k*np.arange(m)/m)/np.sqrt(m)
        yield "phase",np.outer(v,v.conj())
    for t in np.linspace(0,1,31):
        yield "concealed", t*np.eye(m)/m+(1-t)*np.ones((m,m))/m


data, tests = [],[]
for m in (3,4,5,8):
    T = (m-1)/m
    k = (m-2)/(m-1)
    samples = []
    for kind,rho in candidates(m):
        R,w,q,err,gap = prices(rho)
        samples.append([R,w,q])
        tests.append(dict(m=m,kind=kind,R=R,w=w,q=q,error=err,lower_gap=gap))
    R,w,q = np.array(samples).T
    for C in (0.,.5,.9):
        D = T*(1-C)
        for t in np.linspace(0,1,51):
            W = D*k*(1-t)
            low = D*curve(t,m)
            v = signed(m,t)
            mass = D/(1-v.sum()**2/m)
            ok = mass<=1+1.e-12
            if ok:
                pred = physical(m,t,D)
                assert max(abs(pred-[D,W,low]))<1.e-9
            # Restrict to the tested states, with arbitrary mixing and
            # permutation averaging. Minimize Q for the leakage allowance.
            res = linprog(q,A_ub=w[None,:],b_ub=[W],
                          A_eq=np.stack([np.ones_like(R),R]),b_eq=[1,D],
                          method="highs",options={"primal_feasibility_tolerance":1.e-10,
                                                  "dual_feasibility_tolerance":1.e-10})
            assert res.success and res.fun>=low-1.e-9
            if ok:
                assert abs(res.fun-low)<1.e-9
            data.append(dict(m=m,C=C,D=D,t=t,W=W,lower=low,saving_ceiling=D-low,
                             active=mass,realized=int(ok),grid=res.fun,grid_gap=res.fun-low))
save("mixedport-data",data)
save("mixedport-states",tests)
print(len(data),len(tests),max(r["error"] for r in tests),min(r["lower_gap"] for r in tests))
for m in (3,4,5,8):
    print(m,max(abs(r["grid_gap"]) for r in data if r["m"]==m),
          sum(not r["realized"] for r in data if r["m"]==m))
print([r for r in data if r["m"]==3 and r["C"]==.5 and abs(r["t"]-.94)<1.e-10])
