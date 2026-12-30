"""Separate local gates on a signal, a stored copy and matching control bits."""
from itertools import combinations
import numpy as np
from common import save


def near(a,b):
    assert np.linalg.norm(a-b)<1.e-9,np.linalg.norm(a-b)


def lift(x):
    m=x.shape[0]
    v=np.zeros((2**m,x.shape[1]),complex)
    v[1<<np.arange(m)]=x
    return v


def evaluate(p,B,x,mode):
    m=len(p)
    ref=np.sqrt(p)[:,None]
    z=lift(x)
    v=lift(ref)[:,0]
    a=np.sqrt([1-B,B])
    # Final index is the external register. The two common control words
    # stay orthogonal, so only the all-0 and all-1 blocks are stored.
    out=np.einsum("g,ie,j->gije",a,z,v)
    dims=(2,)*(2*m)+(x.shape[1],)
    block=out[1].reshape(dims)
    for site in range(m):
        U=np.eye(4)
        if mode=="exchange":
            U[[1,2]]=U[[2,1]]
        else:
            t=(-1)**site*np.pi/4
            U[1:3,1:3]=[[np.cos(t),np.sin(t)],[-np.sin(t),np.cos(t)]]
        charge=np.array([0,1,1,2])
        near(U.T@U,np.eye(4))
        near(U*charge,U*charge[:,None])
        axes=(m-1-site,2*m-1-site)
        y=np.moveaxis(block,axes,(0,1))
        y=(U@y.reshape(4,-1)).reshape(y.shape)
        block=np.moveaxis(y,(0,1),axes)
    out[1]=block.reshape(out[1].shape)
    near(np.linalg.norm(out),1)
    # Keep the external register in the signal density operator.
    A=out.transpose(1,3,0,2).reshape(z.size,-1)
    rho=A@A.conj().T
    pred=(1-B)*np.outer(z.ravel(),z.ravel().conj())+B*np.kron(np.outer(v,v),z.T@z.conj())
    resid=np.linalg.norm(rho-pred)
    ret=np.linalg.norm(np.einsum("gije,g,j->ie",out,a,v))**2
    overlap=np.linalg.norm(v@z)**2
    prob=np.sum(abs(out)**2,axis=(0,2,3))
    weights=np.array([i.bit_count() for i in range(len(v))])
    bad=prob[weights!=1].sum()
    left=sum(prob[1::2])
    if mode=="exchange":
        near(resid,0.)
        near(ret,1-B*(2-B)*(1-overlap))
        near(bad,0.)
    return dict(reference_overlap=overlap,return_F=ret,first=left,unusual=bad,residual=resid)


def constraints(p):
    # Test cancellation of double occupations for arbitrary local raising terms.
    m=len(p)
    occ=lift(np.sqrt(p)[:,None])[:,0]
    cols=[]
    for i in range(m):
        v=np.zeros(2**m)
        for j in range(2**m):
            if not j&(1<<i):
                v[j+(1<<i)]=occ[j].real
        cols.append(v)
    C=np.array(cols).T
    s=np.linalg.svd(C,compute_uv=False)
    near(np.linalg.matrix_rank(C),m if m>=3 else 1)
    incidence=np.zeros((m*(m-1)//2,m))
    for k,(i,j) in enumerate(combinations(range(m),2)):
        incidence[k,[i,j]]=1.
    near(incidence.T@incidence,(m-2)*np.eye(m)+np.ones((m,m)))
    return s[-1]


def main():
    data=[]
    rng=np.random.default_rng(54024)
    for p in ([.5,.5],[.6,.3,.1],[1/3]*3,[.03,.47,.5],[.7,.299,.001],
              [.52,.23,.17,.08],[.1,.3,.24,.15,.21]):
        p=np.array(p)
        m=len(p)
        s=constraints(p)
        ref=np.sqrt(p)[:,None]
        x=rng.normal(size=(m,3))+1j*rng.normal(size=(m,3))
        y=rng.normal(size=(m,1))+1j*rng.normal(size=(m,1))
        probes=[("match",ref),("arm",np.eye(m)[:,:1]),("phase",ref*np.exp(1j*np.arange(m)[:,None]*np.pi)),
                ("random",y/np.linalg.norm(y)),("external",x/np.linalg.norm(x))]
        for mode in ("exchange","rotation"):
            for B in ((0.,.25,.68,1.) if mode=="exchange" else (1.,)):
                for name,x in probes:
                    ans=evaluate(p,B,x,mode)
                    if name=="match" and mode=="rotation":
                        if m==2:
                            near(ans["return_F"],1.)
                        else:
                            assert ans["return_F"]<1-1.e-6 and ans["unusual"]>1.e-6
                    data.append(dict(m=m,p=" ".join(map(str,p)),B=B,mode=mode,probe=name,
                                     smallest_singular=s,**ans))
    save("thirdport-data",data)
    print(max(a["residual"] for a in data if a["mode"]=="exchange"))
    print([(a["m"],float(a["return_F"])) for a in data if a["mode"]=="rotation" and a["probe"]=="match"])


if __name__=="__main__":
    main()
