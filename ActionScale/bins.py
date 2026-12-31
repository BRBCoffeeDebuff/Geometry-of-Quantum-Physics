"""Finite coherent probes and two bounded numbers per launch. No fitted slopes."""
from math import comb,ceil,factorial,sqrt,pi,exp,log
import numpy as np
from scipy.special import ndtr
from common import read,save

h=1/8
a=np.array([sqrt(.5),1.])
sign=sqrt(2/pi)
tolerance=.005


def weights(m):
    x=np.array([i*h for i in range(-m,m+1) if i])
    w=np.array([(-1)**(abs(i)+1)*comb(2*m,m+abs(i))/(i*h*comb(2*m,m))
                for i in range(-m,m+1) if i])
    for j in range(2*m+1):
        assert abs(w@(x**j)-(j==1))<1e-12
    return x,w


def fock(m,K):
    x,w=weights(m)
    vecs=np.array([[exp(-y*y/2)*y**j/sqrt(factorial(j)) for j in range(K)] for y in x])
    D=vecs.T@(w[:,None]*vecs)
    D[0,1]-=1
    D[1,0]-=1
    # Analytic trace-norm tail for every coherent projector.
    tail=2*sum(abs(w)*np.sqrt(np.exp(-x*x)*x**(2*K)/factorial(K)/(1-x*x/(K+1))))
    return np.linalg.svd(D,compute_uv=False).sum(),tail


def gram(m):
    x,w=weights(m)
    G=np.eye(len(x)+2)
    G[:-2,:-2]=np.exp(-.5*(x[:,None]-x[None,:])**2)
    G[:-2,-2]=G[-2,:-2]=np.exp(-x*x/2)
    G[:-2,-1]=G[-1,:-2]=x*np.exp(-x*x/2)
    val,U=np.linalg.eigh(G)
    R=np.sqrt(np.maximum(0.,val))[:,None]*U.T
    c=np.diag(np.r_[w,0.,0.])
    c[-2,-1]=c[-1,-2]=-1.
    return abs(np.linalg.eigvalsh(R@c@R.T)).sum(),val.min()


def rigorous(m):
    # The (2m+1)th derivative of a displaced vacuum projector is a sum
    # of outer products with norms from vacuum Gaussian moments.
    def moment(j):
        return sqrt(factorial(2*j)/(2**j*factorial(j)))
    n=2*m+1
    return (factorial(m)*h**m)**2*sum(comb(n,j)*moment(j)*moment(n-j)
                for j in range(n+1))/factorial(n)


def alphabet(step):
    return np.array([-sign,sign]) if step==0 else np.arange(-3.,3.01,step)


def histogram(scores,mu):
    edges=(scores[:-1]+scores[1:])/2
    return np.diff(np.r_[0.,ndtr(edges-mu),1.])


def witness(m,scores,response,output=None):
    x,w=weights(m)
    d=np.zeros(2)
    for y,v in zip(np.r_[x,0.],np.r_[w,0.]):
        for i in range(2):
            ps=histogram(scores,2*y*a[i]*response[i])
            assert abs(sum(ps)-1.)<1.e-12 and min(ps)>=0
            d[i]+=v*(ps@scores)/a[i] if y!=0 else -(ps@(scores**2))
            if output is not None:
                output.extend(dict(theta=y,deadline=i,score=s,probability=p)
                              for s,p in zip(scores,ps))
    return d.sum()


def photon(m,scores):
    # Arithmetic control with zeros in its vacuum distribution. An ideal
    # full-mode counter is not, in general, an allowed early observable.
    x,w=weights(m)
    lo=scores[np.argmin(abs(scores))]
    hi=scores[-1]
    p=np.exp(-x*x)
    secant=w@(lo*p+hi*(1-p))
    assert abs(secant)<1e-12
    return secant*sum(1/a)-2*lo**2


def allocation(B,m,margin):
    x,w=weights(m)
    # Ranges of the combined per-shot score, with unknown dependence.
    widths=np.r_[2*B*abs(w)*sum(1/a),2*B**2]
    alpha=.01
    L=widths.sum()
    budget=630356
    equal=np.floor(budget*widths/L)
    old=sqrt(log(1/alpha)/2*sum(widths**2/equal))
    if margin<=0:
        return old,0,[]
    # Reserve 1% of the admissible statistical gap to avoid exact equality.
    n=ceil(log(1/alpha)/2*(L/(.99*margin))**2)
    counts=np.ceil(n*widths/L).astype(np.int64)
    allowance=sqrt(log(1/alpha)/2*sum(widths**2/counts))
    assert allowance<margin
    records=[dict(theta=y,coefficient=v,width=W,count=int(N),allowance=allowance)
         for y,v,W,N in zip(np.r_[x,0.],np.r_[w,0.],widths,counts)]
    return old,int(counts.sum()),records


def main():
    c=float(read("onepeak-data")[0]["c"])
    response=np.array([float(r["response"]) for r in read("onepeak-meter")
                   if float(r["span"])==64 and float(r["h"])==1/64])
    ceiling=1+sqrt(1-c*c)
    grid=[]
    outcomes=[]
    data=[]
    tests=[]
    for m in range(1,5):
        matrix,minimum=gram(m)
        err=rigorous(m)
        for K in (3,5,8,12,16,24):
            norm,tail=fock(m,K)
            grid.append(dict(order=2*m,dimension=K,truncated=norm,tail=tail,
                gram=matrix,gram_minimum=minimum,diff=abs(norm-matrix),analytic=err))
        assert abs(norm-matrix)<1e-6 and norm<=err+1e-9
        for step in (0.,.5,.25):
            scores=alphabet(step)
            B=scores[-1]
            primary=m==4 and step==.25
            value=witness(m,scores,response,outcomes if primary else None)
            extra=err*B*sum(1/a)
            upper=ceiling+extra
            margin=(value-upper)/2-tolerance
            old,n,allocation_rows=allocation(B,m,margin)
            if primary:
                tests=allocation_rows
            data.append(dict(order=2*m,step=step,bins=len(scores),signal=value,
                         quantum=ceiling,shift_error=extra,finite_ceiling=upper,
                         gap=value-upper,margin=margin,old_allowance=old,required=n,
                         midpoint=(value+upper)/2 if margin>0 else "",
                         independent_channels=witness(m,scores,np.ones(2)),
                         erased_late=witness(m,scores,[response[0],0.])+histogram(scores,0.)@(scores**2),
                         ideal_number=photon(m,scores)))
    save("bins-grid",grid)
    save("bins-data",data)
    save("bins-distributions",outcomes)
    if tests:
        save("bins-test",tests)


if __name__=="__main__":
    main()
