"""Full source-probe spectra versus analytic blocks of a tunable exchange test."""
from math import ceil,exp,log,sqrt
import numpy as np
from common import save
from ladder import matrices


def model(case,cut):
    if case in ("joint","mix","first"):
        H=np.array([0.,1.,1.,2.])
        V=np.zeros((2,4,4))
        V[0,0,1]=V[1,0,2]=1.
        V[0,1,3]=V[1,2,3]=sqrt(2)
        if case=="mix":
            V=np.array([(V[0]+1j*V[1])/sqrt(2.)])
        elif case=="first":
            V=V[:1]
        return H,V
    H,B=matrices("fold" if case=="fold" else "usual",cut)
    return H,np.array([B.T])


def direct(case,s,gamma,cut=10,broken=False):
    H,V=model(case,cut)
    d=len(H)
    X=np.diag(np.r_[H,np.tile(H+s,len(V))]).astype(complex)
    bottom=V.reshape(-1,d)
    if broken:
        bottom+=.1*V.transpose(0,2,1).conj().reshape(-1,d)
    X[d:,:d]=-gamma*sqrt(s)*bottom
    X[:d,d:]=X[d:,:d].conj().T
    charges=np.r_[H,np.tile(H+1.,len(V))]
    err=np.linalg.norm((charges[:,None]-charges[None,:])*X)
    sec=np.flatnonzero(charges==2)
    e,U=np.linalg.eigh(X[np.ix_(sec,sec)])
    full=np.linalg.eigvalsh(X)[0]
    v=U[:,0]
    cost=np.vdot(v,X.diagonal()[sec]*v).real
    return e[0],full,err,cost,cost-e[0]


def analytic(case,s,gamma):
    top=4. if case in ("joint","fold") else 2.
    return (s+3-sqrt((s-1)**2+4*gamma**2*s*top))/2


def study():
    rows=[]
    for case in ("usual","fold","joint","first","mix"):
        for s in (.25,.5,1.,2.,4.,8.,16.,64.,256.):
            for gamma in (.5,.8,.95,1.):
                m,l,c,w,off=direct(case,s,gamma)
                ref=analytic(case,s,gamma)
                assert c<1e-10 and abs(m-ref)<1e-10 and abs(l-min(0.,m))<1e-10
                rows.append(dict(case=case,s=s,gamma=gamma,sector=m,full=l,
                     formula=ref,charge_err=c,off_cost=off,free_after=w))
    save("probe-data",rows)
    grid=[]
    for case in ("usual","fold"):
        for cut in (2,3,5,10,20,40):
            m,l,c,w,off=direct(case,8.,.95,cut)
            grid.append(dict(case=case,cut=cut,sector=m,full=l,
                  err=abs(m-analytic(case,8.,.95)),charge_err=c))
    save("probe-cutoff",grid)
    wrong=[]
    for cut in (2,4,8,12,18):
        m,l,c,w,off=direct("usual",8.,.95,cut,True)
        wrong.append(dict(cut=cut,restricted=m,lowest=l,charge_err=c))
    assert c>1 and l<-.001
    save("probe-broken",wrong)
    scan=[]
    for s in np.geomspace(.25,256,121):
        scan.append(dict(s=s,usual=analytic("usual",s,.95),fold=analytic("fold",s,.95),
                         ratio=(s+1)/s))
    save("probe-scan",scan)


def high():
    rows=[]
    for n in (2,10,100,1000):
        for s in (8.,100.,2000.):
            # Only one live link, from n to n-1, squared norm 2n.
            e=np.linalg.eigvalsh([[n,-sqrt(2*n*s)],[-sqrt(2*n*s),n-1+s]])[0]
            threshold=s>n-1
            assert (e< -1e-10)==threshold
            rows.append(dict(n=n,s=s,sector=e,visible=int(threshold)))
    save("probe-high",rows)


def test():
    rows=[]
    for case in ("usual","fold"):
        value=analytic(case,8.,.95)
        margin=abs(value)-.02
        sd=.5
        n=ceil(2*sd**2*log(100)/margin**2)
        rows.append(dict(case=case,value=value,bias=.02,threshold=0,scale=sd,n=n,
                    risk=exp(-n*margin**2/(2*sd**2))))
    save("probe-test",rows)


if __name__=="__main__":
    study()
    high()
    test()
