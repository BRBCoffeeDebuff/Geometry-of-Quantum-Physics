"""Cosine scores of affine chains. Full conditional moments with no sample draws."""
from itertools import product
import numpy as np
from scipy.linalg import polar
from common import save

pi=np.pi
C=1+2*(1+np.sqrt(2))**2


def circle(t):
    return np.stack((np.cos(t),np.sin(t)),axis=-1)


def spin(t):
    return np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]])


def frames(dims,rng):
    return [np.linalg.qr(rng.normal(size=(d,2)))[0] for d in dims]


def make(K,dims,phi,noise,kind,rng):
    W=frames(dims,rng)
    ts=2*pi*np.arange(K)/K
    x0=circle(ts)@W[0].T
    b=circle(phi-ts)@W[-1].T
    ops=[]
    for i,d in enumerate(dims[1:]):
        stack=[]
        for t in ts:
            shift=0.
            D=np.eye(2)
            v=np.zeros(d)
            if kind=="shift":
                shift=noise*rng.uniform(-1,1)
            if kind=="squeeze":
                D[1,1]=1-noise*rng.random()
            if kind=="drift":
                D*=1-noise
                v=rng.normal(size=d)
                v*=noise/np.linalg.norm(v)
            M=W[i+1]@D@spin(t+shift)@W[i].T
            assert np.linalg.norm(M,2)+np.linalg.norm(v)<1+1e-12
            stack.append(np.column_stack((M,v)))
        ops.append(np.array(stack))
    return x0,ops,b


def full(K,phi,x0,ops,b):
    vals=[]
    for digits in product(range(K),repeat=len(ops)+2):
        x=x0[digits[0]]
        for M,j in zip(ops,digits[1:-1]):
            x=M[j]@np.r_[x,1.]
        y=b[digits[-1]]@x
        target=np.cos(sum(digits)*2*pi/K-phi)
        vals.append((y*target,(y-target)**2))
    return np.mean(vals,axis=0)


def cross(K,phi,x0,ops,b):
    # Conditional means and second moments at each cut, given the modular sum.
    x=x0
    H=np.einsum("ki,kj->kij",x,x)
    prefix=[(x,H)]
    for stage in ops:
        Z=np.ones((K,x.shape[1]+1,x.shape[1]+1))
        Z[:,:-1,:-1]=H
        Z[:,:-1,-1]=Z[:,-1,:-1]=x
        H=sum(np.roll(M@Z@M.T,j,axis=0) for j,M in enumerate(stage))/K
        x=sum(np.roll(x@M[:,:-1].T+M[:,-1],j,axis=0) for j,M in enumerate(stage))/K
        prefix.append((x,H))
    v=b
    G=np.einsum("ki,kj->kij",v,v)
    suffix=[(v,G)]
    for stage in ops[::-1]:
        matrices=stage[:,:,:-1]
        v=sum(np.roll(v@M,j,axis=0) for j,M in enumerate(matrices))/K
        G=sum(np.roll(M.T@G@M,j,axis=0) for j,M in enumerate(matrices))/K
        suffix.append((v,G))
    t=2*pi*np.arange(K)/K
    p,q=circle(t),circle(phi-t)
    target=p@q.T
    score=np.mean(target*(x@b.T))
    yy=np.einsum("kd,ide,ke->ik",b,H,b)
    table_err=np.mean(yy-2*target*(x@b.T)+target**2)
    W=[]
    mse=[]
    gap=1-2*score
    assert gap>=-1e-10
    for (u,H),(v,G) in zip(prefix,suffix[::-1]):
        A=2*u.T@p/K
        B=2*v.T@q/K
        assert abs((A*B).sum()/4-score)<1e-10
        R,_=polar((A+B)/2)
        W.append(R)
        u2=np.trace(H,axis1=1,axis2=2).mean()
        v2=np.trace(G,axis1=1,axis2=2).mean()
        e=(u2+v2+2-np.sum(R*(A+B)))/2
        assert -1e-10<=e<=C*gap+1e-9
        mse.append(max(e,0))
    gate=[]
    for i,stage in enumerate(ops):
        g=[]
        for M,theta in zip(stage,t):
            diff=M[:,:-1]@W[i]-W[i+1]@spin(theta)
            g.append(np.sum(diff**2)/2+np.sum(M[:,-1]**2))
        gate.append(np.mean(g))
    assert max(gate,default=0)<=8*C*gap+1e-9
    assert table_err<=(np.sqrt(2)+2*np.sqrt(C))**2*gap+1e-9
    return score,max(table_err,0),max(mse),max(gate,default=0)


def main():
    rng=np.random.default_rng(54001)
    rows=[]
    for k,dims in ((12,[3]*9),(5,[2,5,3]),(7,[5,2,4]),(12,[2,3]),(16,[2]*32)):
        phi=23*pi/12
        for kind in ("shift","squeeze","drift"):
            for e in (0.,.001,.01,.03,.1,.3,.75):
                data=make(k,dims,phi,e,kind,rng)
                s,t,m,g=cross(k,phi,*data)
                discrepancy=""
                if len(dims)<=3:
                    discrepancy=np.max(abs(full(k,phi,*data)-[s,t]))
                    assert discrepancy<1e-10
                if e==0:
                    assert abs(s-.5)+m+g+t<1e-10
                rows.append(dict(ticks=k,links=len(dims),kind=kind,noise=e,score=s,
                                 max_cut_MSE=m,max_gate_MSE=g,table_MSE=t,
                                 cut_cap=C*max(0,1-2*s),direct_error=discrepancy))
    save("fringeplane-data",rows)
    t=np.arange(12)*2*pi/12-23*pi/12
    c=np.cos(t)
    variants={"ball":c,"tilted":c+.1*np.sin(t),"amplified":c/np.cos(pi/12)}
    assert max(max(abs(y)) for y in variants.values())<=1+1e-12
    assert abs(np.mean(c*variants["tilted"])-.5)<1e-12
    assert np.mean(c*variants["amplified"])>.51
    save("fringeplane-polygon",[dict(j=i,**{key:z[i] for key,z in variants.items()}) for i in range(12)])
    # A four-tick oblique frame. A legitimate disk model for the one-link test.
    R=np.array([[1.,.8],[0.,.6]])
    z=circle(np.arange(4)*pi/2)
    target=z@z.T
    measured=(z@R.T)@(z@R.T).T
    assert abs(np.mean(target*measured)-.5)<1e-12 and np.max(abs(target-measured))>.79
    # Normal component is not tested by the plane.
    assert all(np.linalg.norm(np.diag([1.,1.,q]),2)==1 for q in [-1.,0.,1.])
    gap=.1**2/C
    print("C, score floor for .1, trials at .0005",C,(1-gap)/2,np.ceil(2*np.log(100)/.0005**2))
    print("max discrepancy",max(a["direct_error"] for a in rows if a["direct_error"]!=""))
    print("polygon scores",[(key,np.mean(c*v)) for key,v in variants.items()])


if __name__=="__main__":
    main()
