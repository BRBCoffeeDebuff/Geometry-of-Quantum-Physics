"""Finite probability bounds via orthogonal grade restrictions and product tests."""
from fractions import Fraction as F
import numpy as np
from common import save
from longring import probabilities
from purity import compressed

GRID=range(-24,9)


def blocks(K,exact=False):
    # Stop only after the greedy relaxation is full and no later grade can outrank it.
    stop=4*K
    if exact:
        p=[[F(1),F(0)] for _ in range(stop+1)]
        for n in range(K,stop+1):
            a,b=p[n-K]
            prev=p[n-1]
            p[n]=[prev[0]-a/n,prev[1]+(a-b)/n]
        rows=[(n,p[n][1],max(p[n-j][0]/j for j in range(K,n+1))) for n in range(K,stop+1)]
    else:
        p=probabilities(K,stop)
        rows=[(n,p[n,1],np.max(p[n-K::-1,0]/np.arange(K,n+1))) for n in range(K,stop+1)]
    out=[]
    left=F(1) if exact else 1.
    for n,b,c in sorted(rows,key=lambda row:-row[1]):
        z=min(left,c/b)
        out.append((n,b,c,z))
        left-=z
        if left<=0:
            break
    assert not left and out[-1][1]>p[-1][1] and stop>=3*K
    return out


def purity_cap(h):
    h=min(1,h)
    k=int(1/h)
    return k*h*h+(1-k*h)**2


def bound(rows,p,exact=False):
    star=rows[0][1]
    def trial(i):
        t=F(2)**i if exact else 2.**i
        return (star-p+t)*sum(z*b/(t+star-b) for _,b,c,z in rows)/p
    h,i=min((trial(i),i) for i in GRID)
    return i,min(1,h),purity_cap(h)


def test():
    from math import exp
    k=64
    table=blocks(k,True)
    save("ratepurity-certificate",[dict(n=n,B=float(b),entry=float(c),fraction=float(z))
                                   for n,b,c,z in table])
    i,h,u=bound(table,F(82,100),True)
    rate=(F(9,10)*F(82,100))**2*(1-u)/2
    coarse=F(int(rate*100000),100000)
    assert rate>=coarse>=F(11131,100000) and h<F(71357,100000) and u<F(59123,100000)
    n=524288
    rng=np.random.default_rng(3224000)
    p=float(table[0][1])
    q=float(coarse)-.004
    nominal=probabilities(k,4*k)
    grade=table[0][0]
    r=np.arange(k,grade+1)
    wt=nominal[grade-r,0]/(p*r)
    rho=wt@wt
    prediction=.81*p*p*(1-rho)/2
    records=[]
    for source,coincidence in (("fixed",prediction),("direct",0.)):
        hits=int(rng.binomial(n,p))
        # Pair passes and all other attempts retained.
        double=int(rng.binomial(n,p*p))
        both=int(rng.binomial(double,coincidence/(p*p)))
        records.append(dict(source=source,n=n,K=k,grade=grade,rate=p,purity=(rho if source=="fixed" else 1.),
              predicted_pair=coincidence,t_exp=i,lambda_cap=float(h),purity_cap=float(u),
              pair_floor=float(coarse),cutoff=q,single_hits=hits,pair_pass=double,
              coincidence=both,reject=hits/n>.824 and both/n<q,
              false_alarm=exp(-2*n*.003**2),
              direct_miss=min(1.,exp(-2*n*max(0.,p-.825)**2)+exp(-2*n*max(0.,q-.001)**2))))
    save("ratepurity-test",records)


def checks(K,rows):
    n=rows[0][0]
    grades=np.arange(4*K+1)
    checks=[]
    for width in (0,.02,.08,.2,.5):
        envelope=(grades==n).astype(float) if not width else np.exp(-.25*((grades-n)/(K*width))**2)
        envelope/=np.linalg.norm(envelope)
        base=compressed(K,envelope)
        for name,v in [("aligned",base),("translated",compressed(K,envelope*np.exp(.27j*grades))),
                       ("chirped",compressed(K,envelope*np.exp(.21j*grades**2))),("dephased",None)]:
            if v is None:
                eigen=np.sum(abs(base)**2,axis=1)
            else:
                eigen=np.linalg.svd(v,compute_uv=False)**2
            p=eigen.sum()
            eig=max(eigen)/p
            u=(eigen/p)@(eigen/p)
            i,h,cap=bound(rows,p)
            assert eig<=h+1e-9 and u<=cap+1e-9
            checks.append(dict(K=K,width=width,case=name,rate=p,largest=eig,largest_cap=h,
                               purity=u,purity_cap=cap))
    return checks


def main():
    test()
    curves=[]
    ck=[]
    for K in (16,37,64,256):
        rows=blocks(K)
        for p in list(np.linspace(.68,.828,149))+[rows[0][1]]:
            i,h,u=bound(rows,p)
            curves.append(dict(K=K,p=p,exp=i,largest_cap=h,purity_cap=u,
                             coincidence_floor=.81*p*p*(1-u)/2))
        if K==64:
            i,h,u=bound(rows,.82)
            print("K=64",i,h,u,.81*.82**2*(1-u)/2)
        ck+=checks(K,rows)
        # A geometric tail gives an exactly pure visible wave.
        from purity import statistics
        p=statistics(K,.5268)
        _,h,u=bound(rows,p)
        assert h>=1-1e-10
        ck.append(dict(K=K,width="",case="geometric",rate=p,largest=1.,largest_cap=h,
                         purity=1.,purity_cap=u))
    save("ratepurity-data",curves)
    save("ratepurity-check",ck)


if __name__=="__main__":
    main()
