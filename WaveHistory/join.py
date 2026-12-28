"""Unforced positive costs of wave histories and an optical test using output powers."""
from pathlib import Path
import csv
from math import log, sqrt, ceil
import numpy as np
from scipy.linalg import expm,solve
from scipy.optimize import brentq

ROOT=Path(__file__).resolve().parent
TOL=1e-10


def save(name,rows):
    with (ROOT/(name+".csv")).open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=rows[0],lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow({k:format(v,".15g") if isinstance(v,float) else v for k,v in row.items()})


def inv(a):
    return solve(a,np.eye(len(a)))


def transfer(section):
    a,g,w=section
    return expm(np.block([[a,inv(g)],[w,-a.conj().T]]))


def terms(matrix):
    # Phase-space propagation. Natural condition on the final momentum.
    n=len(matrix)//2
    b=matrix[:n,n:]
    d=matrix[n:,n:]
    p=solve(d,matrix[n:,:n])
    f=matrix[:n,:n]-b@p
    c=b@inv(d)
    assert np.max(abs(f-inv(d).conj().T))<TOL
    assert np.max(abs(c-c.conj().T))<TOL and np.linalg.eigvalsh(c).min()>0
    assert np.max(abs(p-p.conj().T))<TOL and np.linalg.eigvalsh(p).min()>-TOL
    return f,c,p


def direct(sections,steps):
    # Minimize the full midpoint action. Only the first value is prescribed.
    # The interface is an ordinary shared grid point. No terminal formula.
    n=len(sections[0][0])
    h=1./steps
    eye=np.eye(n)
    mid=np.hstack([eye,eye])/2
    vel=np.hstack([-eye,eye])/h
    m=(len(sections)*steps+1)*n
    q=np.zeros((m,m),complex)
    start=0
    for a,g,w in sections:
        residual=vel-a@mid
        block=h*(residual.conj().T@g@residual+mid.T@w@mid)
        for _ in range(steps):
            stop=start+2*n
            q[start:stop,start:stop]+=block
            start+=n
    return solve(q[n:,n:],-q[n:,:n],assume_a="pos")[-n:]


def continuous():
    seed=270001
    rng=np.random.default_rng(seed)
    rows=[]
    for n in (1,2,3):
        def rand():
            return (rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))/sqrt(2*n)
        def section():
            a,b,c=rand(),rand(),rand()
            return .23*a,np.eye(n)+.4*b.conj().T@b,.22*c.conj().T@c
        for task in range(4):
            l,r=section(),section()
            if task==0:
                r=r[:2]+(np.zeros_like(r[0]),)
            m1,m2=transfer(l),transfer(r)
            f,c,_=terms(m1)
            g,_,p=terms(m2)
            target=terms(m2@m1)[0]
            ratio=inv(g)@target@inv(f)
            identity=np.linalg.norm(inv(ratio)-np.eye(n)-c@p)
            assert identity<TOL
            q=np.linalg.eigvals(ratio)
            assert np.max(abs(q.imag))<TOL and min(q.real)>0 and max(q.real)<=1+TOL
            last=1e9
            for steps in (8,16,32,64):
                est=direct([l,r],steps)
                error=np.linalg.norm(target-est,2)
                assert error<last
                last=error
                rows.append(dict(seed=seed,modes=n,case=task,steps=steps,error=error,
                        matrix_check=identity,noncommute=np.linalg.norm(c@p-p@c),
                        relative_volume=np.linalg.det(ratio).real))
            assert last<.001
    print("largest final error",max(t["error"] for t in rows if t["steps"]==64))
    save("join-mesh",rows)


def coupler(t):
    # Independent ordinary coupled-wave generator. The second output is retained.
    return expm(-1j*np.arctan(t)*np.array([[0,1],[1,0]]))


def optical():
    panels=[]
    keep=[]
    tangents=[.4,.8]
    block=np.diag([1.,0.])
    for kind,link in (("open",np.eye(2)),("flip",np.diag([1.,-1.])),("block",block)):
        single=[]
        pair=[]
        for side in ("left","right"):
            for i,t in enumerate(tangents):
                state=coupler(t)[:,0]
                power=abs(state)**2
                single.append(power[0])
                panels.append(dict(kind=kind,setting=side+str(i+1),first=power[0],
                                   second=power[1],absorbed=0.,ratio=""))
        for i,t in enumerate(tangents):
            for j,u in enumerate(tangents):
                incoming=coupler(t)[:,0]
                removed=abs(incoming[1])**2 if kind=="block" else 0.
                out=coupler(u)@link@incoming
                power=abs(out)**2
                assert abs(sum(power)+removed-1)<TOL
                pair.append(power[0])
                r=sqrt(single[i]*single[2+j]/power[0])-1
                if kind=="open": assert abs(r-t*u/(1-t*u))<TOL
                if kind=="block": assert abs(r)<TOL
                if kind=="flip": assert r<0
                panels.append(dict(kind=kind,setting=str(i+1)+str(j+1),first=power[0],
                                   second=power[1],absorbed=removed,ratio=r))
        if kind=="open": keep=np.array(single+pair)
    save("join-optics",panels)
    return keep


def ratios(t):
    return np.sqrt(np.outer(t[:2],t[2:4])/t[4:].reshape(2,2))-1


def bounds(t,rad):
    low,high=np.maximum(0,t-rad),np.minimum(1,t+rad)
    assert np.all(low>0)
    a=ratios(np.r_[low[:4],high[4:]])
    b=ratios(np.r_[high[:4],low[4:]])
    if np.any(b<0): raise ValueError("A pair alone rejects")
    a=np.maximum(a,0.)
    return a[0,0]*a[1,1],b[0,0]*b[1,1],a[0,1]*a[1,0],b[0,1]*b[1,0]


def experiment(t):
    seed=270002
    r=np.random.default_rng(seed)
    N=400000
    alpha=.01
    bias=.001
    rad=sqrt(log(16/alpha)/(2*N))+bias
    hits=r.binomial(N,t)
    observed=hits/N
    names=["left1","left2","right1","right2","11","12","21","22"]
    save("join-counts",[dict(setting=label,seed=seed,n=N,predicted=p,hits=count,
                   remaining=N-count,obs=v,low=v-rad,high=v+rad)
                   for label,p,count,v in zip(names,t,hits,observed)])
    def margin(x):
        a,_,_,d=bounds(t,x)
        return a-d
    threshold=brentq(margin,0.,.015,xtol=1e-14)
    safe=np.floor(threshold*1e5)/1e5
    assert margin(safe)>0
    sufficient=ceil(log(16/alpha)/(2*(safe/2-bias)**2))
    rows=[]
    for name,m,b in (("exact",t,0),("central",t,rad),("sample",observed,rad),
                     ("adverse",t,2*rad),("design",t,safe)):
        a1,b1,a2,b2=bounds(m,b)
        rows.append(dict(kind=name,radius=b,diagonal_low=a1,diagonal_high=b1,
                       cross_low=a2,cross_high=b2,reject=int(a1>b2 or a2>b1),
                       sufficient_n=sufficient))
    for row in rows: print(row)
    save("join-test",rows)
    return ratios(t)


def reconstruction(t,R):
    # Fit three pairs only and realize that fit with continuous scalar costs.
    # Left endpoint compliance. Right state penalty.
    c=np.array([1.,R[1,0]/R[0,0]])
    p=R[0]
    rows=[]
    for i in range(2):
        left=sqrt(t[i])
        for j in range(2):
            right=sqrt(t[2+j])
            # Moving frames y on both intervals, with constant quadratic cost in y.
            w=brentq(lambda s:s*np.tanh(s)-p[j],0.,8.)
            g=left**2/c[i]
            m1=transfer((np.zeros((1,1)),np.array([[g]]),np.zeros((1,1))))
            m2=transfer((np.zeros((1,1)),np.eye(1),np.array([[w*w]])))
            # Convert frame momenta contragrediently to the physical variables.
            scale1=left
            scale2=right*np.cosh(w)
            m1=np.diag([scale1,1/scale1])@m1
            m2=np.diag([scale2,1/scale2])@m2
            f=terms(m1)[0][0,0]
            h=terms(m2)[0][0,0]
            out=terms(m2@m1)[0][0,0]
            assert abs(f-left)+abs(h-right)<TOL
            target=t[4+2*i+j]
            if i*j==0: assert abs(out**2-target)<TOL
            rows.append(dict(setting=str(i+1)+str(j+1),fit=int(i*j==0),
                        c=c[i],p=p[j],freq=w,power=target,predicted=out**2))
    save("join-fit",rows)
    print("last",rows[-1])


if __name__=="__main__":
    continuous()
    powers=optical()
    reconstruction(powers,experiment(powers))
