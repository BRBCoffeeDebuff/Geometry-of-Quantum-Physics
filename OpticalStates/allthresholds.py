"""One-dimensional optimal feedback design for a pair of terminal count laws."""
import numpy as np
from scipy.stats import poisson,beta,norm
from scipy.special import ndtr,ndtri,logsumexp,rel_entr
from scipy.optimize import minimize,linprog,brentq
from scipy.integrate import quad_vec
from common import save

rng=np.random.default_rng(55625)
rows=[]


def add(case,b,l,e,k,j,value,ref="",check="",se="",m=""):
    rows.append(dict(case=case,blank=b,mean=l,epsilon=e,cap=k,index=j,
                     value=value,reference=ref,check=check,se=se,trials=m))


def tails(b,k):
    return poisson.sf(np.arange(k),b)


def law(x):
    return -np.diff(np.r_[1.,x,0.])


def power(z,x,e):
    return ndtr((np.sqrt(1-e)*np.asarray(z)[...,None]+ndtri(x))/np.sqrt(e))


def fit(x,y,e,h):
    r=np.arange(-34+h/2,34,h)
    lw=norm.logpdf(r)+np.log(h)
    G=power(r,x,e)

    def calc(t):
        v=lw+G@t
        m=logsumexp(v)
        p=np.exp(v-m)
        return m-y@t,p@G-y

    sol=minimize(calc,np.zeros(len(x)),jac=True,bounds=[(0,None)]*len(x),
                 method="L-BFGS-B",options={"ftol":1.e-15,"gtol":1.e-13,"maxiter":800})
    t=sol.x
    active=np.flatnonzero(t>1.e-6)
    t[t<=1.e-6]=0.
    for _ in range(8):
        v=lw+G@t
        w=np.exp(v-logsumexp(v))
        g=w@G
        A=(G-g)[:,active]
        H=(A.T*w)@A
        if np.max(abs(g[active]-y[active]))<2e-15:
            break
        t[active]-=np.linalg.solve(H,g[active]-y[active])
    c,grad=calc(t)
    assert t.min()>=0 and grad.min()>-1e-9 and abs(grad@t)<1e-8
    return -c,t,grad+y


def primal(x,e,t):
    # Integrate density, resulting terminal tails and unnormalised tilt moment.
    def measure(r):
        g=power(r,x,e)
        v=t@g
        return np.exp(norm.logpdf(r)+v)*np.r_[1.,v,g]
    assert t.sum()<450
    a,err=quad_vec(measure,-34,34,points=np.arange(-32.,33.,2.),epsabs=1e-11,epsrel=1e-11)
    assert err/a[0]<1e-8
    return a[1]/a[0]-np.log(a[0]),a[2:]/a[0]


def single(x,y,e):
    if y<x:
        x,y=1-x,1-y
    if abs(y-x)<1e-12:
        return 0.
    r=np.arange(-44.,44.,.005)
    h=power(r,np.array([x]),e)[:,0]
    lw=norm.logpdf(r)+np.log(.005)
    def g(t):
        v=lw+t*h
        return h@np.exp(v-logsumexp(v))-y
    t=brentq(g,0.,800.)
    return t*y-logsumexp(lw+t*h)


def reader(p,u,q):
    # p and u are blank and pulse probabilities in the raw Gaussian bins.
    j=len(p)
    A=np.vstack([np.kron(np.eye(j),np.ones(j)),np.kron(p,np.eye(j)),np.kron(u,np.eye(j))])
    sol=linprog(-np.eye(j).ravel(),A_eq=A,b_eq=np.r_[np.ones(j),p,q],
                bounds=(0,1),method="highs",options={"primal_feasibility_tolerance":1e-9})
    assert sol.success
    M=np.clip(sol.x.reshape(j,j),0,1)
    M/=M.sum(axis=1)[:,None]
    assert np.max(abs(np.r_[p@M-p,u@M-q]))<1e-7
    return M


def one(b,l,e,k):
    x,y=tails(b,k),tails(l,k)
    p,q=law(x),law(y)
    each=np.array([single(r,s,e) for r,s in zip(x,y)])
    c,t,w=fit(x,y,e,.009)
    a,_,_=fit(x,y,e,.02)
    cost,r=primal(x,e,t)
    assert abs(a-c)<1e-6 and abs(cost-c)<1e-6 and np.max(abs(r-w))<1e-7
    assert c+1e-8>=max(each)
    add("cost",b,l,e,k,"",c,max(each),sum(rel_entr(q,p)),abs(c-a),cost)
    for j in range(k):
        add("tail",b,l,e,k,j+1,t[j],y[j],w[j],each[j],x[j])
    return c,t,w

def samples(b,l,e,k,t,w):
    x,y=tails(b,k),tails(l,k)
    p,q=law(x),law(y)
    M=reader(p,law(w),q)
    for j,row in enumerate(M):
        for i,a in enumerate(row):
            add("matrix",b,l,e,k,j,i,a)
    # Exact rejection sampling with piecewise constant envelopes over normal quantiles.
    # These two examples have moderate exponential tilts.
    grid=np.r_[-np.inf,np.arange(-8.,8.01,.1),np.inf]
    bound=power(grid[1:],x,e)@t
    prob=np.diff(ndtr(grid))*np.exp(bound)
    for m in [12000,120000]:
        buf=[]
        while sum(map(len,buf))<m:
            i=rng.choice(len(prob),size=m,p=prob/prob.sum())
            r=ndtri(rng.uniform(ndtr(grid[i]),ndtr(grid[i+1])))
            keep=rng.random(m)<np.exp(power(r,x,e)@t-bound[i])
            buf.append(r[keep])
        stop=np.concatenate(buf)[:m]
        for label,z,target in [("blank",rng.normal(size=m),p),
              ("pulse",np.sqrt(1-e)*stop+np.sqrt(e)*rng.normal(size=m),q)]:
            bins=np.searchsorted(-ndtri(x),z)
            out=(M[bins].cumsum(axis=1)[:,:-1]<rng.random((m,1))).sum(axis=1)
            observed=np.bincount(out,minlength=k+1)/m
            raw=np.bincount(bins,minlength=k+1)/m
            se=np.sqrt(target*(1-target)/m)
            assert np.all(abs(observed-target)<6*se+5/m)
            for j in range(k+1):
                add(label,b,l,e,k,j,observed[j],target[j],raw[j],se[j],m)


def design():
    b,l,e,k,m=.04,.84,.25,2,200000
    tx=np.rint(tails(b,k)*m)
    ty=np.rint(tails(l,k)*m)
    x=beta.ppf(.998,tx+1,m-tx)+[.0004,.00005]
    y=beta.ppf(.002,ty,m-ty+1)-[.003,.003]
    t=np.array([4.5,5.5])
    z=np.r_[np.arange(-10,10.0001,.001),np.inf]
    upper=np.exp(t@power(z,x,e).T)@np.diff(np.r_[0.,ndtr(z)])
    lower=t@y-np.log(upper)
    assert lower>2.3
    for i in range(2):
        add("design",b,l,e,k,i+1,x[i],y[i],lower,tx[i],ty[i])


def main():
    for b,l in [(.04,.84),(.7,1.6),(2.4,4.1)]:
        for e in [.02,.25,.5,.8,.95]:
            c,t,w=one(b,l,e,2)
            if e==.25:
                samples(b,l,e,2,t,w)
            # 3 bins have only 3 deterministic binary questions up to complements.
            mid=single(law(tails(b,2))[1],law(tails(l,2))[1],e)
            add("middle",b,l,e,2,1,mid,c)
        for e in [.02,.25,.5]:
            for k in [1,3,4,5,6]:
                one(b,l,e,k)
    for b,l in [(.04,.84),(.7,1.6)]:
        for e in np.linspace(.01,.82,55):
            c,t,w=fit(tails(b,2),tails(l,2),e,.01)
            each=[single(x,y,e) for x,y in zip(tails(b,2),tails(l,2))]
            add("curve",b,l,e,2,1,c,*each,w[0]-tails(l,2)[0],t[0])
    design()
    save("allthresholds-data",rows)
    print(len(rows),rows[-2:])


if __name__=="__main__":
    main()
