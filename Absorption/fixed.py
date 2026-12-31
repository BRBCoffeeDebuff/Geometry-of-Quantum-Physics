"""30C. One gain at every step, any finite spectrum."""
from fractions import Fraction as F
from math import gcd,cos,pi,sqrt
import numpy as np
from common import save,trial_plan
from deposit import incidence,rotation,energies,H

TOL=1.e-9
SEED=3000301


def shifts(A,r):
    # Integer indices into exact rational energy labels.
    v={x:i for i,x in enumerate(A)}
    P=np.zeros((len(A),len(A)))
    for i,x in enumerate(A):
        for j in range(2):
            if x+j-r in v:
                P[v[x+j-r],i]=.5
    return P


def block_rate(W,r):
    # A complete circuit on residues. Independently compare a matrix on at most N+1 levels.
    q=r.denominator
    n=int(W)+1
    a=F(0)
    product=np.eye(n)
    for _ in range(q):
        b=(a-r)%1
        u,v=int(W-a)+1,int(W-b)+1
        Q=np.zeros((v,u))
        for i in range(v):
            for j in range(u):
                if b+i-a-j+r in (0,1):
                    Q[i,j]=.5
        product=Q@product
        a=b
    return max(abs(np.linalg.eigvals(product)))**(2/q)


def ladder(W,r):
    q=r.denominator
    return [F(i,q) for i in range(int(W*q)+1)]


def grid():
    for N in (1,2,3,5,4,7):
        mid=cos(pi/(2*N+2))
        short=cos(pi/(2*N+1))
        for q in (*range(1,13),13,17):
            for a in range(q+1):
                if gcd(a,q)>1:
                    continue
                r=F(a,q)
                A=ladder(N,r)
                P=shifts(A,r)
                rate=max(abs(np.linalg.eigvals(P)))**2
                reduced=block_rate(N,r)
                assert abs(rate-reduced)<1.e-7,(N,r,rate,reduced)
                ceiling=[None,.25,mid**2][q] if q<=2 else (mid**2*short)**(2/3)
                assert rate<ceiling+TOL
                if q<=2:
                    assert abs(rate-ceiling)<TOL
                scores={}
                for k in (1,2,3,6,12):
                    M=np.linalg.matrix_power(P,k)
                    C=np.linalg.norm(M,2)**2
                    if q>1:
                        assert C<=mid**(2*k)+TOL
                    if q>2:
                        assert C<=(short/mid)**(2*(k//3))*mid**(2*k)+TOL
                    if q==2:
                        assert abs(C-mid**(2*k))<TOL
                    scores["k"+str(k)]=C
                yield dict(N=N,a=a,q=q,levels=len(A),rate=rate,block=reduced,
                           rate_error=abs(rate-reduced),ceiling=ceiling,**scores)


def propagate(A,r,k,E,z):
    # Full sector unitary for success, wrong label and blank. Stop at first invalid prefix.
    levels=np.array(A,dtype=float)
    M=incidence(levels,float(r))
    p=np.ones(len(A))/len(A)
    U=rotation(levels,float(r),p,M.sum(axis=1)*p)
    e=energies(levels,E,float(r))
    assert np.max(abs(U.T@U-np.eye(len(e))))<TOL
    assert np.max(abs((e[:,None]-e)*U))<TOL
    state=z.copy()
    fail=0.
    wrong0=blank0=0.
    for turn in range(k):
        branches=[]
        for sign in (0,1):
            src=np.kron(np.r_[H[sign],[0.,0.]],state)
            g=(U@src).reshape(4,len(A))
            wrong=np.sum(g[3-sign]**2)
            blank=np.sum(g[:2]**2)
            fail+=(wrong+blank)/2
            if not turn:
                wrong0+=wrong/2
                blank0+=blank/2
            branches.append(g[2+sign])
        assert np.max(abs(branches[0]-branches[1]))<TOL
        state=branches[0]
    C=state@state
    assert abs(C+fail-1)<TOL
    return C,wrong0,blank0,(state@z)**2/C if C>1.e-14 else ""


def controls():
    rng=np.random.default_rng(SEED)
    for W in (1,F(11,10),F(4,3),F(3,2),2,4):
        for r in (F(-1),F(0),F(1,3),F(1,2),F(2,3),F(1),F(2)):
            A=ladder(W,r)
            for case,A0 in (("full",A),("hole",A[:1]+A[2:])):
                P=shifts(A0,r)
                rate=max(abs(np.linalg.eigvals(P)))**2
                if case=="full" and 0<=r<=1:
                    assert abs(rate-block_rate(W,r))<1.e-7
                for k in (1,2,3,6,12):
                    M=np.linalg.matrix_power(P,k)
                    _,s,v=np.linalg.svd(M)
                    if case=="full" and r==F(1,2):
                        z=np.sin(pi*np.arange(1,len(A)+1)/(len(A)+1))
                        z/=np.linalg.norm(z)
                    else:
                        z=abs(v[0])
                    assert abs(np.linalg.norm(M@z)-s[0])<TOL
                    for E in (5.,11.):
                        C,w,b,f=propagate(A0,r,k,E,z)
                        assert abs(C-s[0]**2)<TOL
                        if case=="full" and r==F(1,2):
                            assert abs(f-1)<TOL
                        yield dict(width=float(W),r=str(r),case=case,k=k,E=E,Q=E+float(r),
                                   size=len(A0),rate=rate,correct=C,first_wrong=w,first_blank=b,
                                   return_given_correct=f,error=abs(C-s[0]**2))
    # Random holes, explicit immediate paths on perturbed spans.
    for _ in range(80):
        r=F(int(rng.integers(47,54)),100)
        W=F(11,10)
        A=ladder(W,r)
        A0=[a for a in A if rng.random()<.80]
        if not A0:
            A0=A
        M=shifts(A0,r)
        assert np.linalg.norm(M,2)**2<=.5+TOL
        C=np.linalg.norm(np.linalg.matrix_power(M,3),2)**2
        assert C<=.125+TOL
        yield dict(width=1.1,r=str(r),case="sparse",k=3,E=5,Q=5+float(r),
                   size=len(A0),rate="",correct=C,first_wrong="",first_blank="",
                   return_given_correct="",error="")


def detuning():
    # Irrational r = sqrt(2)-1. Label energies by the independent coefficients of 1 and r.
    states=[(0,0),(1,0)]
    for t in range(1,15):
        states.append((int(t*(sqrt(2)-1))+1,-t))
    P=np.zeros((len(states),len(states)))
    for i,(b,a) in enumerate(states):
        for j in (0,1):
            if (b+j,a-1) in states:
                P[states.index((b+j,a-1)),i]=.5
    assert np.all(np.linalg.matrix_power(P,len(states))==0)
    return [dict(offset="sqrt(2)-1",levels=len(states),k=k,
                 correct=np.linalg.norm(np.linalg.matrix_power(P,k),2)**2)
            for k in range(1,len(states)+1)]


if __name__=="__main__":
    save("fixed-data",list(grid()))
    save("fixed-control",list(controls()))
    save("fixed-detune",detuning())
    save("fixed-cost",trial_plan("three_identical_gains",.125,cos(pi/5)**6,.003,SEED+1))
