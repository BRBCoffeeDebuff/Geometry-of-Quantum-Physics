"""Which mixtures see a rotation? Three-position readings on a real circle."""
from itertools import combinations,product
import numpy as np
from scipy.linalg import hadamard,expm
from common import save

rng=np.random.default_rng(55521)
t=np.arange(3)*2*np.pi/3


def close(a,b):
    assert np.max(abs(np.asarray(a)-b))<1e-8,(a,b)


def port(A,p,n):
    # Combine both real quadratures before computing any intensities.
    x=p+n
    y=1j*(p-n)
    X=x.real[:,None]*np.cos(t)+y.real[:,None]*np.sin(t)
    Y=x.imag[:,None]*np.cos(t)+y.imag[:,None]*np.sin(t)
    close((X**2+Y**2).sum(axis=0),1.)
    I=(A.real@X+A.imag@Y)**2+(A.real@Y-A.imag@X)**2
    mod=2*abs(I@np.exp(-2j*t)/3)
    close(mod,2*abs((A.conj()@p)*(A.conj()@n)))
    return mod


def design(m):
    S=np.array([(1,)+x for x in product([1,-1],repeat=m-1)])/np.sqrt(m)
    return (np.vstack((np.eye(m),S)),
            np.r_[np.full(m,2/m),np.full(len(S),m/len(S))]/(m+2))


def probe(case,A,p,n,param):
    m=len(p)
    close(np.vdot(p,n),0.)
    r=port(A,p,n)
    D,w=design(m)
    h=w@port(D,p,n)**2
    bound=np.sqrt(m*(m+2)*h)/2
    best=np.linalg.norm(p)*np.linalg.norm(n)
    close(bound**2,best**2+abs(p@n)**2)
    if best>1e-12:
        c=(p/np.linalg.norm(p)+1j*n/np.linalg.norm(n))/np.sqrt(2)
    else:
        c=np.ones(m)/np.sqrt(m)
    z=port(c,p,n)
    close(z,best)
    assert z<=bound+1e-8
    return dict(case=case,arms=m,ports=len(A),parameter=param,largest=max(r),
                held=z,average_squared=h,cap=bound)


def vand(nodes,m):
    A=np.vander(nodes,m,increasing=True)
    return A/np.linalg.norm(A,axis=1,keepdims=True)


def normal(A):
    return np.linalg.svd(A,full_matrices=True)[2][-1]


def main():
    p=np.array([1.,1.,0,0])/2
    n=np.array([0.,0,1.,-1])/2
    H=hadamard(4)/2
    R=rng.normal(size=(4,4))
    rows=[]
    for a in np.r_[0,np.geomspace(1e-6,.4,24)]:
        A=np.vstack((np.eye(4),expm(a*(R-R.T))@H))
        r=probe("near_hadamard",A,p,n,a)
        if a==0:
            close(r["largest"],0.)
        rows.append(r)
    for m in range(2,8):
        V=vand(np.arange(1.,2*m-1)/(2*m),m)
        # The angle between normals of every balanced partition.
        overlaps=[]
        for s in combinations(range(len(V)),m-1):
            take=np.zeros(len(V),bool)
            take[list(s)]=True
            overlaps.append(abs(normal(V[take])@normal(V[~take])))
        assert min(overlaps)>1e-5
        P=normal(V[:m-1])
        N=normal(np.vstack((V[m-1:-1],P)))
        r=probe("one_missing",V[:-1],P/np.sqrt(2),N/np.sqrt(2),m)
        close([r["largest"],r["held"]],[0.,.5])
        rows.append(r)
        rows.append(probe("restored",V,P/np.sqrt(2),N/np.sqrt(2),m))
        assert rows[-1]["largest"]>0
        Q=np.linalg.qr(rng.normal(size=(m,m)))[0]
        A=np.vstack((np.eye(m),Q))
        sig=min(np.linalg.svd(A[list(s)],compute_uv=False)[-1]
                for s in combinations(range(2*m),m))
        assert sig>1e-8
        for a in np.linspace(0,np.pi/2,11):
            U=np.linalg.qr(rng.normal(size=(m,2))+1j*rng.normal(size=(m,2)))[0]
            r=probe("two_bases",A,U[:,0]*np.cos(a),U[:,1]*np.sin(a),a)
            assert r["largest"]+1e-8>=2*sig**2*r["held"]/m
            rows.append(r)
    save("flatports-data",rows)
    print(len(rows),rows[0],rows[1],rows[-12])


if __name__=="__main__":
    main()
