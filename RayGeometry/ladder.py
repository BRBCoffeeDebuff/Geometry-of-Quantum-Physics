"""Compare two forces with identical exact ground energies by direct diagonalization."""
from math import ceil, exp, log, sqrt
import numpy as np
from scipy.linalg import eigh
from common import save


def matrices(case,cut):
    # First arm 0, a, c. Second arm b1,...,b_cut has no vacuum of its own.
    if case=="fold":
        numbers=np.r_[0.,1.,2.,np.arange(1,cut+1)]
        B=np.zeros((len(numbers),len(numbers)))
        B[1,0]=B[2,3]=1.
        B[2,1]=sqrt(2.)
        for n in range(1,cut):
            B[3+n,2+n]=sqrt(n+1.)
    else:
        numbers=np.arange(cut+1,dtype=float)
        weights=np.sqrt(numbers[1:])
        if case=="fault":
            weights[2]*=.8
        B=np.diag(weights,-1)
    assert np.allclose((numbers[:,None]-numbers[None,:])*B,B)
    return numbers,B


def solve(case,z,cut):
    numbers,B=matrices(case,cut)
    h=np.diag(numbers)-z*B-z.conjugate()*B.T
    d,V=eigh(h)
    v=V[:,0]
    v*=v[0].conjugate()/abs(v[0])
    assert abs(np.linalg.norm(v)-1)<1e-10
    return d[0],d[1]-d[0],v,numbers


def numerator(case,x,y):
    t=x.conjugate()*y
    if case=="fold":
        return 1+t+.5*t**2+.5*abs(t)**2*np.expm1(t)
    return np.exp(t)


def overlap(case,x,y):
    norm=np.sqrt(numerator(case,x,x)*numerator(case,y,y))
    return numerator(case,x,y)/norm


def metrics(case,r,cut):
    e,g,v,levels=solve(case,r,cut)
    probs=abs(v)**2
    n=levels@probs
    var=levels**2@probs-n*n
    u=r*r
    p=probs[0]
    exact=1/numerator(case,r,r)
    vref=u-(u**3*exact if case=="fold" else 0.)
    err=max(abs(e+u),abs(n-u),abs(p-exact),abs(var-vref))
    return dict(case=case,r=r,cut=cut,e=e,gap=g,mean=n,vacuum=p,variance=var,
                energy_err=e+u,largest_error=err)


def compare():
    rows=[]
    grid=[]
    holds=[]
    for case in ("usual","fold","fault"):
        for r in np.linspace(0.,2.,81):
            row=metrics(case,r,48)
            if case!="fault":
                assert row["largest_error"]<1e-8
            rows.append(row)
        for r in (.3,.5,1.,2.):
            for cut in (3,4,6,8,12,16,24,32,48):
                grid.append(metrics(case,r,cut))
        for x,y in ((.5,-.5),(.5,.5j),(.3,.3j),(.5,.501),(.3,.5j),(1.,1j)):
            e,_,v,levels=solve(case,x,36)
            w=solve(case,y,36)[2]
            K=np.vdot(v,w)
            delta=.41
            w2=solve(case,np.exp(-1j*delta)*x,36)[2]
            residual=np.linalg.norm(w2-np.exp(-1j*delta*levels)*v)
            assert residual<1e-9
            if case!="fault":
                assert abs(K-overlap(case,x,y))<1e-8
            holds.append(dict(case=case,x=x,y=y,real=K.real,imag=K.imag,
                         phase=np.angle(K),probability=abs(K)**2,
                         ratio=(1-abs(K)**2)/abs(x-y)**2,clock_error=residual))
    assert next(t["ratio"] for t in holds if t["case"]=="fold" and t["y"]==.501)>1.01
    assert abs(rows[-1]["energy_err"])>.001
    save("ladder-data",rows)
    save("ladder-cutoff",grid)
    save("ladder-pairs",holds)


def test():
    rows=[]
    for r in (.5,1.,1.5):
        p,q=[metrics(case,r,48)["vacuum"] for case in ("usual","fold")]
        bias=(p-q)/4
        m=ceil(log(100)/(2*bias*bias))
        rows.append(dict(r=r,ordinary=p,fold=q,difference=p-q,cut=(p+q)/2,
                         max_bias=bias,n=m,risk=exp(-2*m*bias*bias)))
    save("ladder-test",rows)


if __name__=="__main__":
    compare()
    test()
