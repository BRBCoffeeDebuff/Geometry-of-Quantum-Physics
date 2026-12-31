"""One photon gap, finer local rungs. Exact joint transfer in each residue."""
import numpy as np
from commonstore import one_step
from common import save


def close(x,y):
    assert np.max(abs(x-y))<1.e-9


def weights(d,s,j):
    u=1/(1+d*d)
    t=(1-2*u)/(s-1)
    lo=u+j*t
    return (np.array([lo]) if j==0 else np.full(d,lo/d),
            np.array([1-lo]) if j==s-1 else np.full(d,(1-lo)/d))


def tensor(d,s,j):
    l,h=weights(d,s,j)
    x,y=weights(d,s,(j-1)%s)
    if j==0:
        terms=[]
        for i,(ea,a),(eb,b),m,z in one_step(d):
            # B is indexed by its paired initial source label (1-eb,b).
            terms.append((i,a+ea*d,b+(1-eb),m,z))
    else:
        terms=[]
        t=l.sum()-x.sum()
        for i in range(d):
            terms.append((i,len(x)+i,i,0,np.sqrt(t/d)))
        m=0
        for i in range(d):
            for a in range(len(x)):
                for b in range(d):
                    z=(l[b]/d-(t/d if i==b else 0))/len(x)
                    assert z>=-1.e-12
                    if z>1.e-14:
                        m+=1
                        terms.append((i,a,b,m,np.sqrt(z)))
            for a in range(d):
                for b in range(len(h)):
                    z=(y[a]/d-(t/d if i==a else 0))/len(h)
                    assert z>=-1.e-12
                    if z>1.e-14:
                        m+=1
                        terms.append((i,a+len(x),b+d,m,np.sqrt(z)))
    M=max(t[3] for t in terms)
    p,q=np.r_[l,h],np.r_[x,y]
    T=np.zeros((d,len(q),len(p),M+1))
    for i,a,b,m,z in terms:
        initial=j+s*(b>=len(l))
        final=(j-1)%s+s*(a>=len(x))
        assert initial+s-1==final+s*(m!=0)
        # Both local isometries must conserve energy in ticks.
        assert 2*s-1-initial+s*(m!=0)==2*s-1-final+s-1
        T[i,a,b,m]+=z
    return T,p,q


def local(d,s,j):
    T,p,q=tensor(d,s,j)
    # Encoder input indices i (unknown), b (initial source index).
    E=T.transpose(1,3,0,2)*np.sqrt(d/p)
    # Receiver takes initial paired index c and optical index m only.
    D=T*np.sqrt(d/q)[None,:,None,None]
    col=E.reshape(-1,d*len(p))
    row=D.reshape(d*len(q),-1)
    close(col.T@col,np.eye(len(p)*d))
    close(row@row.T,np.eye(len(q)*d))
    # Complement of these decoder rows is flagged on a damaged input.
    return E,D,p,q


def step(E,D,G,sign=1):
    # G is the incoming shared amplitude matrix. Return Q,i,A',B' amplitudes.
    phased=E.copy()
    phased[:,1:]*=sign
    return np.einsum("amib,bc,qrcm->qiar",phased,G,D,optimize=True)


def test(d,s,details):
    allmaps=[local(d,s,j) for j in range(s)]
    p0=0
    disturbed=0
    first=0
    second=0
    for j,(E,D,p,q) in enumerate(allmaps):
        Z=np.diag(np.sqrt(p))
        target=np.diag(np.sqrt(q))
        A=step(E,D,Z)
        close(A,np.einsum("qi,ar->qiar",np.eye(d),target))
        first+=np.einsum("iiar,ar->",A,target)/(s*d)
        bad=step(E,D,Z,-1)
        disturbed+=np.einsum("iiar,ar->",bad,target)/(s*d)
        U,V,r,h=allmaps[(j-1)%s]
        close(r,q)
        for i in range(d):
            twice=step(U,V,A[i,i])
            close(twice,np.einsum("qi,ar->qiar",np.eye(d),np.diag(np.sqrt(h))))
            second+=np.einsum("iiar,ar->",twice,np.diag(np.sqrt(h)))/(s*d*d)
        v=np.sum(E[:,0]**2*p)/d
        p0+=v/s
        details.append(dict(d=d,s=s,j=j,initial_low=weights(d,s,j)[0].sum(),
                            final_low=weights(d,s,(j-1)%s)[0].sum(),vacuum=v,
                            levels_in=len(p),levels_out=len(q),modes=E.shape[1]-1))
    close(p0,1/s)
    close(first,1.)
    close(second,1.)
    close(disturbed,2*p0-1)
    return dict(d=d,s=s,receipt=(s-1)/s,carrier_mean=1-p0,vacuum=p0,
                first=first**2,twice=second**2,phase_read=(1+disturbed**2)/2,
                modes=max(E.shape[1]-1 for E,_,_,_ in allmaps),
                shared_rank=sum(len(p) for E,D,p,q in allmaps))


def main():
    rows=[]
    detail=[]
    for d in [2,3,4]:
        limit=1+(d-1)*(d*d-1)
        for s in [limit,limit+1,limit+4]:
            rows.append(test(d,s,detail))
        try:
            tensor(d,limit-1,1)
        except AssertionError:
            pass
        else:
            raise AssertionError("shortened ladder unexpectedly feasible")
    save("smallerstep-data",rows)
    save("smallerstep-levels",detail)
    print(rows[0],rows[3])


if __name__=="__main__":
    main()
