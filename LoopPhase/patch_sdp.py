"""Optional 29R check. Optimize the whole channel and, separately, Gram blocks."""
import argparse
import csv
import numpy as np
import cvxpy as cp
from common import ROOT
from patch import example,instrument,SEED

TOL=1.e-6


def solve(variable,constraints,cost):
    m=cp.Problem(cp.Maximize(cp.real(cp.trace(cost@variable))),constraints)
    val=m.solve(solver="SCS",eps=2.e-9,max_iters=100000)
    assert m.status=="optimal",m.status
    mineig=np.linalg.eigvalsh(variable.value)[0]
    assert mineig>=-TOL,mineig
    return val


def channel(wave,edges):
    # Choi operator from time x accessible register to time.
    # The cost matrix is built from actual phase-cycled input and output states.
    n,_,a=wave.shape
    d=n*a
    h=np.zeros((d*n,d*n),complex)
    for i,j,w in edges:
        for phase in (1.,1j,-1.,-1j):
            plus=(np.eye(n)[i]+phase*np.eye(n)[j])/np.sqrt(2)
            minus=(np.eye(n)[i]-phase*np.eye(n)[j])/np.sqrt(2)
            test=np.outer(plus,plus.conj())-np.outer(minus,minus.conj())
            z=wave*plus[:,None,None]
            rho=np.einsum("iea,jeb->iajb",z,z.conj()).reshape(d,d)
            h+=w/4*np.kron(rho.T,test)
    J=cp.Variable(h.shape,hermitian=True)
    return solve(J,[J>>0,sum(J[u::n,u::n] for u in range(n))==np.eye(d)],h)


def gram(wave,edges):
    n,_,a=wave.shape
    h=np.zeros((n*a,n*a),complex)
    Y=cp.Variable(h.shape,hermitian=True)
    sl=[slice(i*a,(i+1)*a) for i in range(n)]
    limits=[Y>>0]+[Y[r,r]==np.eye(a) for r in sl]
    for i,j,w in edges:
        h[sl[j],sl[i]]+=w/2*(wave[i].conj().T@wave[j]).T
    return solve(Y,limits,h+h.conj().T)


def solve_examples():
    rows=[]
    for n in (3,4,5,8,13):
        a=np.cos(np.pi/n)
        ring=[(j,(j+1)%n,1/n) for j in range(n)]
        Z,lo,hi=example(n,a+.25*(1-a))
        for name,M in (("lower",lo),("upper",hi)):
            wave,_,row=instrument(n,Z,M)
            value=gram(wave,ring)
            if n==3:
                full=channel(wave,ring)
                assert abs(full-value)<TOL
            else:
                full=""
            assert abs(value-row["common"])<TOL
            rows.append([name,n,M.shape[1],value,full,row["common"]])
    rng=np.random.default_rng(SEED+2)
    for n,d in ((3,2),(4,2),(5,3),(8,4),(13,5)):
        Z=np.diag([1.,-1.]+[1.]*(d-2))
        M=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
        M/=np.linalg.norm(M)
        wave,_,row=instrument(n,Z,M)
        value=gram(wave,[(j,(j+1)%n,1/n) for j in range(n)])
        assert abs(value-row["common"])<TOL
        rows.append(["mixed",n,d,value,"",row["common"]])
    for n,d in ((3,2),(4,3),(5,2)):
        M=rng.normal(size=(n,d,d))+1j*rng.normal(size=(n,d,d))
        M/=np.linalg.norm(M,axis=(1,2))[:,None,None]
        e=[(i,j) for i in range(n) for j in range(i) if (i,j)!=(2,0) or n==3]
        w=rng.dirichlet(np.ones(len(e)))
        graph=[(*edge,weight) for edge,weight in zip(e,w)]
        a,b=channel(M,graph),gram(M,graph)
        assert abs(a-b)<TOL
        rows.append(["irregular",n,d,b,a,""])
    return rows


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--save",action="store_true")
    rows=solve_examples()
    if p.parse_args().save:
        with (ROOT/"patch-optima.tsv").open("w",newline="") as f:
            w=csv.writer(f,delimiter="\t",lineterminator="\n")
            w.writerow(["case","n","dimension","Gram","full_channel","formula"])
            for r in rows:
                w.writerow([format(x,".11g") if isinstance(x,float) else ("NA" if x=="" else x) for x in r])
    print("Cases",len(rows),"max error",max(abs(r[3]-v) for r in rows for v in r[4:] if v!=""))
