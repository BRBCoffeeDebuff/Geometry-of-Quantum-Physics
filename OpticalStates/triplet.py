"""51W. One launch, three frequencies, and a stored symbol before disclosure."""
from math import pi,sqrt,comb
from itertools import product
import numpy as np
from scipy.stats import binom
from scipy.special import roots_legendre
from common import save


dark=1.e-5
pnum=[.004,.994,.002]
scramble=.005
angles=np.arange(3)*2*pi/3


def mode(u):
    j=np.arange(3)
    U=np.exp(-1j*np.outer(j,angles))/sqrt(3)
    c=np.array([3.,sqrt(6.),1.])/4.
    p=abs((np.exp(1j*np.outer(u,j))*c)@U)**2
    d=u[:,None]-angles
    assert np.max(abs(p-(1+sqrt(6)/2*np.cos(d)+.375*np.cos(2*d))/3))<1.e-11
    return p


def masks(p,eta):
    # Probability that the observed set is contained in a given mask.
    out=np.zeros((len(p),8))
    for mask in range(8):
        miss=eta*(p@np.array([int((mask&(1<<j))==0) for j in range(3)]))
        out[:,mask]=(1-dark)**(3-mask.bit_count())*sum(w*(1-miss)**n
                                                       for n,w in enumerate(pnum))
    for bit in [1,2,4]:
        for mask in range(8):
            if mask&bit:
                out[:,mask]-=out[:,mask^bit]
    return out


def enumerate_clicks(p,eta):
    prob=np.column_stack((np.full(len(p),1-eta),eta*p))
    out=np.zeros((len(p),8))
    for n,w in enumerate(pnum):
        for hit in product(range(4),repeat=n):
            signal=0
            mass=w*np.ones(len(p))
            for x in hit:
                mass*=prob[:,x]
                if x:
                    signal|=1<<(x-1)
            for noise in range(8):
                b=noise.bit_count()
                out[:,signal|noise]+=mass*dark**b*(1-dark)**(3-b)
    return out


def run(eta,n=24):
    x,w=roots_legendre(n)
    edges=np.r_[0,pi*(1+2*np.arange(6))/6,2*pi]
    u=((edges[1:,None]+edges[:-1,None]+np.diff(edges)[:,None]*x)/2).ravel()
    q=(np.diff(edges)[:,None]*w/(4*pi)).ravel()
    p=mode(u)
    wrong=np.cos(u[:,None]-angles)<0
    ideal=q@np.sum(p*wrong,axis=1)
    assert abs(ideal-(.5-sqrt(6)/(2*pi)))<1.e-10
    events=masks(p,eta)
    diff=np.max(abs(events-enumerate_clicks(p,eta)))
    assert diff<1.e-10 and np.min(events)>-1.e-12
    events=(1-scramble)*events+scramble*(q@events)[None,:]
    probs=q@events
    singles=events[:,[1,2,4]]
    symbols=singles+(1-singles.sum(axis=1))[:,None]/3
    error=q@np.sum(wrong*symbols,axis=1)
    return dict(efficiency=eta,n=n,ideal=ideal,none=probs[0],one=probs[[1,2,4]].sum(),
                two=probs[[3,5,6]].sum(),three=probs[7],error=error,mask_error=diff)


def exact_cut():
    # Integer recursion at p=3/20. No floating point near the cutoff.
    n=10000
    den=20**n
    term=17**n
    s=term
    k=0
    while True:
        term,r=divmod(term*3*(n-k),17*(k+1))
        assert r==0
        if 40*(s+term)>den:
            break
        k+=1
        s+=term
    assert 40*s<=den
    return k,s/den


def midpoint(M,eta):
    # Opposite times share the same grid of offsets, so any scrambled
    # symbol independent of the sign has mean error 1/2.
    res=0.
    for start in range(0,2*M,32768):
        u=pi*(np.arange(start,min(start+32768,2*M))+.5)/M
        delta=u[:,None]-angles
        p=(1+sqrt(6)/2*np.cos(delta)+.375*np.cos(2*delta))/3
        F=lambda x:sum(w*x**j for j,w in enumerate(pnum))
        single=(1-dark)**2*F(1-eta+eta*p)-(1-dark)**3*F(1-eta)
        res+=np.sum((np.cos(delta)<0)*(single+(1-single.sum(axis=1))[:,None]/3))
    return scramble/2+(1-scramble)*res/(2*M)


def main():
    k,size=exact_cut()
    assert abs(size-binom.cdf(k,10000,.15))<1.e-10
    rows=[]
    for eta in [.85,.95,.98]:
        for n in [8,16,24,48]:
            a=run(eta,n)
            rows.append({**a,"cutoff":k,"size":size,"power":binom.cdf(k,10000,a["error"])})
    save("triplet-data",rows)
    truth=run(.95)["error"]
    mesh=[]
    for b in [4,8,12,16,20]:
        val=midpoint(2**b,.95)
        mesh.append(dict(cells=2**b,risk=val,gap=val-truth,margin=2*sqrt(pi/(2*2**b))/3))
    assert abs(val-truth)<1.e-8
    save("triplet-grid",mesh)
    scan=[]
    low=.5-(3*sqrt(3)/pi**2)*(.625+(pi**2/9-1)/sqrt(10))
    assert low>.154 and low-mesh[-1]["margin"]-.003>.15
    for eta in np.linspace(.8,1.,81):
        p=run(eta)["error"]
        scan.append(dict(efficiency=eta,error=p,cutoff=k,power=binom.cdf(k,10000,p),floor=low))
    save("triplet-power",scan)
    print(rows[6],low,mesh[-1])


if __name__=="__main__":
    main()
