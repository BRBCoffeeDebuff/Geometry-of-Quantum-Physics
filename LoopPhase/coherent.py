"""29C. Coherent alarm versus an ordinary sequential check."""
from math import sqrt,pi
from itertools import combinations
import numpy as np
from scipy.stats import binom
from clock import direct,angle_rule
from common import save

SEED=291203
TOL=1.e-9


def bounds(d,outside,D):
    z=sqrt(1-D)
    if d==1 or (d==2 and not outside):
        return z*z,z*z
    lo=d*z*z-(d-1)*z if outside else 1-d*D/2
    return max(-z,lo),z


def edge(d,outside,D,upper):
    """Construct attaining measurements for a uniform coherent input."""
    eye=np.eye(d)
    s=np.ones(d)/sqrt(d)
    J=np.outer(s,s)
    ideal=np.array([np.outer(row,row) for row in eye])
    if d==1:
        assert outside or D==0
        return np.array([(1-D)*eye,D*eye]) if outside else ideal
    if d==2 and not outside:
        return (1-D)*ideal+D*ideal[::-1]
    z=sqrt(1-D)
    if not upper and z>=(d-2)/d:
        if not outside:
            weight=D*d*d/(4*(d-1))
            alt=np.array([np.outer(row,row) for row in eye-2*J])
            return weight*alt+(1-weight)*ideal
        B=eye-d*(1-z)*J
        return np.array([np.outer(row,row) for row in B]+[eye-B@B])
    c=z if upper else -z
    t=(d*c-1)/(d-1)
    B=J+t*(eye-J)
    assert abs(t)<=1+1.e-12
    rows=[np.outer(row,row) for row in B]
    if outside:
        rows.append((1-t*t)*(eye-J))
    else:
        for j,k in combinations(range(d),2):
            i=next(a for a in range(d) if a not in (j,k))
            rows[i]+=(1-t*t)*np.outer(eye[j]-eye[k],eye[j]-eye[k])/d
    return np.array(rows)


def evaluate(rho,F,levels,labels):
    # Use coherent and sequential Born probabilities, including degeneracies.
    C=0.
    L=0.
    for y,effect in zip(labels,F):
        proj=np.diag((levels==y).astype(float))
        C+=np.trace(effect@proj@rho).real
        L+=np.trace(effect@proj@rho@proj).real
    return C,1-L


def roots(n):
    return 2*pi*np.arange(n)/n,np.full(n,1/n)


def ranges():
    rows=[]
    for d in range(1,8):
        psi=np.ones(d)/sqrt(d)
        rho=np.outer(psi,psi)
        for outside in (0,1):
            vals=(0.,) if d==1 and not outside else (0.,.01,.10,.40,.75,4*(d-1)/d**2,.9,.94,.99,1.)
            for D in sorted(set(vals)):
                lo,hi=bounds(d,outside,D)
                err=0.
                for upper,x in enumerate((lo,hi)):
                    f=edge(d,outside,D,upper)
                    y=np.arange(len(f))
                    C,w=evaluate(rho,f,np.arange(d),y)
                    coarse=direct(rho,f,y,roots(d+outside))
                    fine=direct(rho,f,y,roots(2*(d+outside)+1))
                    seq=direct(np.diag(np.diag(rho)),f,y,roots(d+outside))
                    err=max(err,abs(C-x),abs(w-D),abs(1-2*coarse-C),abs(1-2*fine-C),abs(2*seq-D))
                assert err<TOL
                rows.append(dict(d=d,outside=outside,D=D,C_min=lo,C_max=hi,
                                 alarm_min=.5*(1-hi),alarm_max=.5*(1-lo),check=err))
    save("coherent-range",rows)
    print(len(rows),"exact examples, worst error",max(r["check"] for r in rows))


def controls():
    rows=[]
    def add(label,w,fx,y):
        r=np.outer(w,w.conj())
        C,D=evaluate(r,fx,np.arange(len(w)),y)
        p=direct(r,fx,y,angle_rule(48,2*pi))
        h=direct(r,fx,y,angle_rule(48,pi))
        q=direct(np.diag(np.diag(r)),fx,y,angle_rule(48,pi))
        assert max(abs(p-(1-C)/2),abs(q-D/2))<TOL
        rows.append(dict(case=label,full=p,half=h,randomized=q,wrong=D,ordered=C))
        return p,h,D
    s=np.ones(3)/sqrt(3)
    I=np.eye(3)
    ref=np.array([np.outer(v,v) for v in I-2*np.outer(s,s)])
    p,h,D=add("reflection",s,ref,np.arange(3))
    assert abs(p-2/3)<TOL and abs(D-8/9)<TOL
    add("shift_reference",s*np.exp(-2j*pi*np.arange(3)/3),ref,np.arange(3))
    t=np.array([1.,1.,0.])/sqrt(2)
    v=np.array([1.,1j,0.])/sqrt(2)
    f=np.outer(v,v.conj())
    fx=np.array([f,0*f,I-f])
    p,h,D=add("half_fails",t,fx,np.arange(3))
    assert abs(p-.375)<TOL and abs(h-p-1/(2*pi))<TOL
    for upper in (0,1):
        add("same_alarm_"+str(upper),s,edge(3,0,.75 if upper else 1/3,upper),np.arange(3))
    # In both cases p=.25.
    assert all(abs(r["full"]-.25)<TOL for r in rows[-2:])
    # An angle-dependent lie can select a multiple k with k*theta near a full turn.
    theta,w=angle_rule(512,2*pi)
    spoof=(np.sin(theta[:,None]*np.arange(1,257)[None,:]/2)**2).min(axis=1)
    print("Alarm with angle leakage",spoof@w)
    assert max(spoof)<(pi/256)**2
    save("coherent-data",rows)


def random_checks():
    rng=np.random.default_rng(SEED)
    errs=[]
    for i in range(360):
        d=rng.integers(2,8)
        levels=np.repeat(np.arange(d)*2,1+(np.arange(d)+i)%2)
        n=len(levels)
        y=np.append(np.unique(levels),2*d) if i%2 else np.unique(levels)
        def a(shape):
            return rng.normal(size=shape)+1j*rng.normal(size=shape)
        t=a((n,1 if i%3 else n))
        rho=t@t.conj().T
        rho/=np.trace(rho)
        q,_=np.linalg.qr(a((len(y)*n,n)))
        f=np.array([v.conj().T@v for v in q.reshape(len(y),n,n)])
        C,D=evaluate(rho,f,levels,y)
        lo,hi=bounds(d,i%2,D)
        assert lo-TOL<C<hi+TOL
        # Evolve the degenerate generator explicitly. No projector products in this check.
        l=2*d+1
        vals=[]
        for theta in 2*pi*np.arange(l)/l:
            phase=np.exp(-1j*theta*levels)
            weights=np.exp(1j*theta*y)
            joint=np.einsum("bij,ji->b",f,phase[:,None]*rho)
            vals.append((weights@joint).real)
        errs.append(abs(np.mean(vals)-C))
    assert max(errs)<TOL
    print(len(errs),"adversarial tests, largest error",max(errs))


def plans():
    rows=[]
    for d in range(2,9):
        for out in (0,1):
            null=(1-bounds(d,out,.01)[0])/2+.005
            alt=(1-bounds(d,out,.1)[1])/2-.005
            n=k=0
            size=power=None
            if null<alt:
                # Find one feasible design using multiples of 100. No optimality claim.
                n=100
                while n<10**7:
                    k=int(binom.ppf(.99,n,null))+1
                    size=binom.sf(k-1,n,null)
                    power=binom.sf(k-1,n,alt)
                    if size<=.01 and power>=.95:
                        break
                    n+=100 if n<10000 else 1000
                assert n<10**7
            rows.append(dict(d=d,outside=out,null=null,alternative=alt,n=n,k=k,size=size,power=power))
    save("coherent-cost",rows)


if __name__=="__main__":
    ranges()
    controls()
    random_checks()
    plans()
