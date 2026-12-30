"""51R. Report exact certificate values and compare to a library binomial CDF."""
from math import pi,sqrt
import numpy as np
from scipy.stats import binom as law
from clockcertificate import proof,test,C,T,binom,F
from common import save


def main():
    refs=proof()
    trial=test()
    for bad in [(1,)+(0,)*255,tuple(reversed(C))]:
        try:
            proof(bad)
        except AssertionError:
            continue
        raise ValueError("A broken control passed")
    save("clocktest-data",[{k:float(v) for k,v in {**refs,**trial}.items()}])
    rows=[]
    for n in [1,16,256,1024,4096,16384,65536]:
        for K in [1,64,256,1024,4096,16384]:
            edge=1/sqrt(K*float(T))
            mesh=2*sqrt(pi/(2*n))/3
            rows.append(dict(cells=n,cycles=K,edge=edge,grid=mesh,
                floor=max(0.,float(refs["lower"])-edge-mesh-.008)))
    save("clocktest-grid",rows)
    k=trial["cutoff"]
    curve=[]
    for j in range(1,141):
        p=F(j,1000)
        expected=binom(k,p)
        calc=law.cdf(k,300,float(p))
        assert abs(float(expected)-calc)<1.e-11
        curve.append(dict(error=float(p),rejection=calc))
    save("clocktest-power",curve)
    # Early and one-cell controls. A fixed measurement aligned with a known
    # diameter distinguishes both states, regardless of the hidden cycle.
    for s in [0.,pi/2,.35,1.28]:
        basis=np.array([[1.,1.],[np.exp(-1j*s),-np.exp(-1j*s)]])/sqrt(2)
        waves=np.exp(-1j*np.outer([0,1],[s,s+pi]))/sqrt(2)
        assert np.max(abs(abs(basis.conj().T@waves)**2-np.eye(2)))<1.e-12
    print(k,float(trial["size"]),float(trial["power"]))


if __name__=="__main__":
    main()
