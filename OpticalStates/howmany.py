"""50Z. Identical photons, addressable copies and the number of questions."""
from itertools import product,combinations_with_replacement
from math import factorial,sqrt,pi,sin,prod
import numpy as np
from common import save


def mode(t,complexmode):
    if complexmode:
        return np.array([1,np.exp(1j*t)])/sqrt(2)
    return np.array([1,np.cos(t),np.sin(t)])/sqrt(2)


def fock(v,k):
    cols=[]
    for idx in combinations_with_replacement(range(len(v)),k):
        scale=sqrt(factorial(k)/prod(factorial(a) for a in np.bincount(idx,minlength=len(v))))
        cols.append(scale*prod(v[i] for i in idx))
    return np.array(cols)


def rankcheck(t,k,c,case):
    m=len(t)
    V=np.column_stack([mode(a+b*pi,c) for a in t for b in [0,1]])
    F=np.column_stack([fock(v,k) for v in V.T])
    gram=abs(F.conj().T@F-(V.conj().T@V)**k).max()
    span=np.linalg.matrix_rank(F,tol=1.e-8)
    low=[]
    for bits in product([0,1],repeat=m):
        wrong=F[:,2*np.arange(m)+bits]
        sv=np.linalg.svd(wrong,compute_uv=False)
        low.append((np.count_nonzero(sv>1.e-8),sv[min(m,span)-1]))
    bound=m if c else (m+1)//2
    if case!="duplicate":
        assert min(z[0] for z in low)==min(m,span)
        assert (span>m)==(k>=bound)
    assert gram<1.e-9
    return dict(case=case,m=m,phase=c,k=k,span=span,wrong_rank=min(z[0] for z in low),
                min_sv=min(z[1] for z in low),gram=gram)


def local(t,c):
    if len(t)==1:
        rows=[mode(t[0]+b*pi,c).conj() for b in [0,1]]
        if not c:
            rows.append(np.array([0.,-np.sin(t[0]),np.cos(t[0])]))
        return np.array(rows)
    U=np.array([[np.cos(a),np.sin(a)] for a in t])
    g=np.cos(t[1]-t[0])
    return np.array([sqrt((1+s*v*g)/4)*np.r_[1.,np.linalg.solve(U,[s,v])]
                     for s,v in product([-1,1],repeat=2)])


def separate(t,c):
    r=1 if c else 2
    rows=[local(t[i:i+r],c) for i in range(0,len(t),r)]
    V=np.column_stack([mode(a+b*pi,c) for a in t for b in [0,1]])
    out=np.ones((1,V.shape[1]))
    for W in rows:
        out=np.einsum("aj,bj->abj",out,W@V).reshape(-1,V.shape[1])
    gram=abs(out.conj().T@out-(V.conj().T@V)**len(rows)).max()
    p=abs(out)**2
    err=np.minimum(p[:,::2],p[:,1::2]).sum()/(2*len(t))
    assert max(gram,err)<1.e-9
    return dict(m=len(t),phase=c,k=len(rows),records=len(out),error=err,gram_error=gram)


def passive(m,c,k):
    t=pi*np.arange(m)/m
    V=np.column_stack([mode(a+b*pi,c) for a in t for b in [0,1]])
    phi=pi*(np.arange(2*m)+(m-1)/2)/m
    if c:
        W=np.array([[1,np.exp(-1j*z)] for z in phi])/sqrt(2*m)
    else:
        W=np.array([[1,sqrt(2)*np.cos(z),sqrt(2)*np.sin(z)] for z in phi])/sqrt(2*m)
    p=abs(W@V)**2
    assert abs(p.sum(axis=0)-1).max()<1.e-9
    raw=np.array([abs(fock(np.sqrt(v),k))**2 for v in p.T])
    err=np.minimum(raw[::2],raw[1::2]).sum()/(2*m)
    err1=.5-.5*sqrt(2-c)/(m*sin(pi/(2*m)))
    bound=.5*max(0,2*err1)**k
    assert err>=bound-1.e-9 and np.max(abs(raw.sum(axis=1)-1))<1.e-9
    if k==1:
        assert abs(err-err1)<1.e-9
    return dict(m=m,phase=c,k=k,error=err,lower=bound,one=err1,early=0.)


def main():
    ranks=[]
    separate_cases=[]
    for m,c in product(range(2,8),[0,1]):
        for case in ["regular","irregular"]:
            t=np.arange(m)*pi/m
            if case=="irregular":
                t=t+.11*np.sin(2*t+.25)
            limit=m if c else (m+1)//2
            for k in range(limit+1):
                ranks.append(rankcheck(t,k,c,case))
            separate_cases.append(dict(case=case,**separate(t,c)))
    ranks.append(rankcheck(np.array([0,pi/2,pi]),1,0,"duplicate"))
    save("howmany-ranks",ranks)
    save("howmany-slots",separate_cases)
    data=[passive(m,c,k) for m,c,k in product([2,3,4,5],[0,1],range(1,7))]
    save("howmany-data",data)
    print(max(z["gram_error"] for z in separate_cases),[z for z in data if z["m"]==3 and z["k"]==2])


if __name__=="__main__":
    main()
