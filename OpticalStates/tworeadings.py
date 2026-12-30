"""Sparse mean-table reconstruction with different affine gauges at every cut."""
from itertools import product
import numpy as np
from common import save

pi=np.pi
phi=23*pi/12
delta=pi/6
tri=(0,4,8)
readers=(0,9)


def z(t):
    return np.array([np.cos(t),np.sin(t)])


def rot(t):
    c,s=z(t)
    return np.array([[c,-s],[s,c]])


def make_gauges(rng,n):
    frames=[]
    for _ in range(n+1):
        G=np.eye(3)
        G[:2,:2]=rot(rng.uniform(-pi,pi))@np.diag(rng.uniform(.25,3,size=2))
        G[:2,2]=rng.normal(size=2)
        frames.append(G)
    return frames


def device(frames,slip=0.):
    n=len(frames)-1
    first=np.array([frames[0]@np.r_[z(t*delta),1.] for t in range(12)])
    last=np.array([np.r_[z(phi-t*delta),0]@np.linalg.inv(frames[-1]) for t in range(12)])
    gates=[]
    for i in range(n):
        block=[]
        for t in range(12):
            R=np.eye(3)
            R[:2,:2]=rot(t*delta+slip*(t!=0))
            block.append(frames[i+1]@R@np.linalg.inv(frames[i]))
        gates.append(np.array(block))
    def run(digits):
        v=first[digits[0]]
        for i,t in enumerate(digits[1:-1]):
            v=gates[i][t]@v
        return last[digits[-1]]@v
    return run


def extra(digits):
    # One extra real coordinate on the link between the first two interior devices.
    x=rot(delta*digits[1])@z(delta*digits[0])
    p,q=(0,x[0]) if digits[1] else (x[0],0)
    x=rot(delta*digits[2])@np.array([p+(-q if digits[2] else q),x[1]])
    for t in digits[3:-1]:
        x=rot(delta*t)@x
    return z(phi-delta*digits[-1])@x


def string(n,i,j,index=None,tick=0):
    mid=[0]*n
    if index is not None:
        mid[index]=tick
    return (i,*mid,j)


def design(n):
    out={string(n,i,j) for i,j in product(range(12),repeat=2) if i in tri or j in readers}
    for a,i,j,t in product(range(n),tri,readers,range(1,12)):
        out.add(string(n,i,j,a,t))
    return sorted(out)


def recover(means,n,check_margin=False):
    first=np.array([[means[string(n,i,j)] for j in readers]+[1.] for i in range(12)])
    basis=first[list(tri)]
    last=np.linalg.solve(basis,np.array([[means[string(n,i,j)] for j in range(12)] for i in tri]))
    gates=[]
    for a in range(n):
        block=[]
        for t in range(12):
            edited=np.array([[means[string(n,i,j,a,t)] for j in readers]+[1.] for i in tri])
            block.append(np.linalg.solve(basis,edited))
        gates.append(block)
    def predict(digits):
        v=first[digits[0]]
        for i,t in enumerate(digits[1:-1]):
            v=v@gates[i][t]
        return v@last[:,digits[-1]]
    if check_margin:
        dirs=np.stack([z(t*delta-phi) for t in range(12)])
        normals=dirs@rot(pi/12).T
        scale=np.linspace(1,1/np.cos(pi/12),n+3)[1:-1]
        poly=[np.column_stack([dirs*r,np.ones(12)]) for r in scale]
        margin=np.cos(pi/12)*scale[0]-np.max(first[:,:2]@normals.T)
        for i,stage in enumerate(gates):
            for M in stage:
                margin=min(margin,np.cos(pi/12)*scale[i+1]-np.max((poly[i]@M)[:,:2]@normals.T))
        margin=min(margin,1-np.max(abs(poly[-1]@last)))
        return predict,margin
    return predict


def tolerance(e,n):
    r=np.sqrt(2)*e
    L=np.sqrt(5)/(1-2*e)
    return r+2*r*n*L+(e+r)*L


def main():
    rng=np.random.default_rng(54002)
    controls=[]
    for n in (2,8):
        train=design(n)
        assert len(train)==54+66*n
        challenge=(11,1,1,*([0]*(n-2)),11)
        held=([a for a in product(range(12),repeat=4)] if n==2 else
              [tuple(a) for a in rng.integers(0,12,(12000,n+2))])+[challenge]
        held=sorted(set(held)-set(train))
        base=device(make_gauges(rng,n))
        ref={d:base(d) for d in train}
        assert max(abs(extra(d)-ref[d]) for d in train)<1e-10
        y=np.array([base(d) for d in held])
        predict=recover(ref,n)
        pred=np.array([predict(d) for d in held])
        assert np.max(abs(y-pred))<1e-10
        assert abs(extra(challenge)+np.cos(pi/12))<1e-10
        assert abs(predict(challenge)-np.cos(pi/12))<1e-10
        if n==8:
            table=[dict(ticks=".".join(map(str,d)),target=ref[d],extra=extra(d)) for d in train]
            save("tworeadings-design",table)
            save("tworeadings-witness",[dict(ticks=".".join(map(str,d)),target=predict(d),extra=extra(d))
                for d in [challenge,string(n,11,11),string(n,11,11,0,1),string(n,11,11,1,1)]])
        frames=make_gauges(rng,n)
        for e in (0.,.0001,.001,.0025,.005):
            drift=device(frames,slip=e)
            observed={d:drift(d) for d in train}
            calib=max(abs(ref[d]-observed[d]) for d in train)
            assert calib<=e+1e-10
            shifted=np.array([drift(d) for d in held])
            inferred=recover(observed,n)
            err=max(abs(inferred(d)-v) for d,v in zip(held,shifted))
            dev=np.max(abs(shifted-pred))
            assert err<1e-10 and dev<=tolerance(e,n)+1e-9
            controls.append(dict(interior=n,training=len(train),held=len(held),epsilon=e,
                                 largest_training_shift=calib,held_out_shift=dev,
                                 ceiling=tolerance(e,n),recovery_error=err))
    save("tworeadings-data",controls)
    stress=[]
    perturb=np.random.default_rng(54012)
    for e in (1e-6,1e-5,1e-4):
        for j in range(10):
            D={s:v+perturb.uniform(-e,e) for s,v in ref.items()}
            fit,margin=recover(D,8,check_margin=True)
            residual=max(abs(fit(d)-v) for d,v in D.items())
            assert margin>0 and residual<1e-10
            stress.append(dict(radius=e,index=j,strict_margin=margin,residual=residual))
    print("margin",min(x["strict_margin"] for x in stress),"error",max(x["residual"] for x in stress))
    save("tworeadings-margin",stress)
    bounds=[]
    for k in (6,12,24,48,96,192):
        ang=np.arange(k)*2*pi/k
        points=np.stack([np.cos(ang),np.sin(ang)])
        axes=rot(pi/k)@points
        outer=points/np.cos(pi/k)
        assert max(abs(axes.T@outer).flat)<1+1e-10
        assert np.max(abs(axes.T@points))<=1+1e-10
        bounds.append(dict(ticks=k,inner=np.cos(pi/k),outer=1/np.cos(pi/k)))
    save("tworeadings-bounds",bounds)
    a=np.sqrt(2*np.log(2*583/.01)/1_000_000)
    print("radius and worst bound",a,tolerance(.005,8))
    print("exact dimension checks",max(x["recovery_error"] for x in controls))
    print("control",np.cos(pi/12),extra(challenge))


if __name__=="__main__":
    main()
