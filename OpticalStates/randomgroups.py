"""47A. One random pair, one partition and ordinary optical projections."""
from itertools import combinations,permutations,product
from math import pi,sqrt,cos,sin,comb
import numpy as np
from scipy.linalg import expm,block_diag
from common import save
from movingmean import q,R,witness
from windowclock import power


def floor(d,m,k,delta=0.):
    return (q*max(0.,k*d*m/(2*(d-1))-delta)/(6*R))**2


def layout(d):
    x=np.eye(d)
    r=.2*d/(d-2)
    for j in range(1,d-1):
        x[j,j-1:j+2]=[r/2,1-r,r/2]
    return x


def counted(d,a):
    # Draw j in S, k in its complement. Only adjacent labels affect this fault.
    r=.2*d/(d-2)
    mass=0
    mean=0.
    bins=np.zeros(5,dtype=object)
    for j,k in permutations(range(d),2):
        J=[j-1,j+1] if 0<j<d-1 else []
        K=[k-1,k+1] if 0<k<d-1 else []
        chosen=sorted(set(J+K)-{j,k})
        rest=d-2-len(chosen)
        for bit in product([0,1],repeat=len(chosen)):
            need=a-1-sum(bit)
            if not 0<=need<=rest:
                continue
            n=comb(rest,need)
            S={j}|{l for l,b in zip(chosen,bit) if b}
            count=sum(u not in S for u in J)+sum(u in S for u in K)
            bins[count]+=n
            mass+=n
    assert mass==d*(d-1)*comb(d-2,a-1)
    fail=sum(n/mass*sin(q*r*i/4)**2 for i,n in enumerate(bins))/3
    mean=sum(n/mass*r*i/4 for i,n in enumerate(bins))
    assert abs(mean-.2*d/(2*(d-1)))<1.e-12
    return fail,mean


def pairtests(A,B,phases):
    # Read a prepared pair through the physical block unitary, trace the memory.
    H=np.array([[1.,1.],[1.,-1.]])/sqrt(2)
    n=len(A)
    v=np.eye(n)[:,0]
    gate=block_diag(A,B)
    errors=[]
    for x in np.vstack((np.eye(2),H)):
        y=(gate@np.kron(x,v)).reshape(2,n)
        target=x*phases
        errors.append(1-np.linalg.norm(target.conj()@y)**2)
    m=np.mean(errors)
    expected=np.linalg.norm(A[:,0]/phases[0]-B[:,0]/phases[1])**2/8
    assert abs(m-expected)<1.e-9
    return m


def exact(d,a):
    # Exhaust the full distribution in a different order, with direct amplitudes.
    X=layout(d)
    err=[]
    mass=[]
    for S in combinations(range(d),a):
        mask=np.isin(np.arange(d),S)
        for j,k in product(S,np.flatnonzero(~mask)):
            mass.append((1-X[j,mask].sum()+X[k,mask].sum())/2)
            for b in (np.zeros(d),mask,~mask):
                z=np.exp(1j*q*(X@b))
                err.append(pairtests(np.array([[z[j]]]),np.array([[z[k]]]),
                                     np.exp(1j*q*b[[j,k]])))
    return np.mean(err),np.mean(mass)


def moving():
    rng=np.random.default_rng(4701)
    rows=[]
    for d in (3,5,7):
        for lam in (0.,.25,.95,1.,1.05,2.,3.,21.,151.):
            U=[]
            x=[]
            for j in range(2):
                steps=[]
                xj=0.
                for dt in (.35,.65):
                    V=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
                    F=rng.dirichlet(np.ones(d+1),size=d).T[:-1]
                    xj+=dt*(F@abs(V[0])**2)
                    steps.append((dt,V,F))
                U.append(steps)
                x.append(xj)
            for a in sorted({1,d//2}):
                # Pair (first, last) on opposite sides.
                mask=np.arange(d)<a
                probs=[]
                rev=[]
                overlaps=[]
                for b in (mask,~mask):
                    targets=np.exp(1j*q*b[[0,-1]])
                    pair=[]
                    reverse=[]
                    for steps in U:
                        Z=Zr=np.eye(d)
                        y=np.eye(d,dtype=complex)[:,0]
                        for dt,V,F in steps:
                            w=q*lam*dt*(b@F)
                            G=expm(1j*(V*w)@V.conj().T)
                            Z=G@Z
                            Zr=Zr@G
                            y=V@(np.exp(1j*w)*(V.conj().T@y))
                        assert np.linalg.norm(Z[:,0]-y)<1.e-9
                        pair.append(Z)
                        reverse.append(Zr)
                    overlaps.append([z[0,0] for z in pair])
                    probs.append(pairtests(*pair,targets))
                    rev.append(pairtests(*reverse,targets))
                G=np.mean([witness(overlaps[j][j],overlaps[1-j][j]) for j in range(2)])
                loss=lam*(1-(mask@x[0]+(~mask)@x[1])/2)
                p=sum(probs)/3
                assert .005*q*loss<=q*lam-G+1.e-9
                assert abs(G-q)<=6*R*sqrt(max(0.,p))+1.e-9
                rows.append(dict(d=d,a=a,lam=lam,actual=loss,miss=p,G=G,
                                 slack=q*lam-G,needed=.005*q*loss,
                                 reversed=sum(rev)/3,order=max(abs(np.array(probs)-rev))))
    save("randomgroups-moving",rows)


def main():
    data=[]
    tests=[]
    checks=[]
    for d in (3,4,5,6,7,10,17,32,49,80,129):
        X=layout(d)
        r=.2*d/(d-2)
        c=np.stack([np.cos(np.linspace(0,q,d)),np.sin(np.linspace(0,q,d))])
        old=np.mean(np.sin(q*(c@X.T-c)/2)**2)
        one=(d-2)/d*sin(q*r/2)**2
        row=dict(paths=d,old=old,clock=one,stationary=floor(d,.2,1/pi),
                 moving=floor(d,.2,.005),clock_floor=sin(q*(1-1/sqrt(3))*.2/2)**2)
        for name,a in (("singleton",1),("balanced",d//2)):
            p,m=counted(d,a)
            row[name]=p
            row['mean_cross']=m
            if d<=7:
                P,M=exact(d,a)
                assert abs(P-p)+abs(M-m)<1.e-9
                checks.append(dict(d=d,a=a,law=name,analytic=p,operator=P,
                                   cross=m,direct=M,error=abs(P-p)+abs(M-m)))
            assert p>=row['stationary']
        data.append(row)
        if d==49:
            for name in ('balanced','singleton','clock'):
                p=row[name]
                tests.append(dict(design=name,miss=p,**power(p,.0002,.01/3)))
    save("randomgroups-data",data)
    save("randomgroups-test",tests)
    save("randomgroups-checks",checks)
    moving()


if __name__=="__main__":
    main()
