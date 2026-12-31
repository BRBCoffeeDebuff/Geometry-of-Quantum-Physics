"""Occupied ports, deletion and reciprocity. No quantum law enters the marginal inversion."""
from math import factorial,comb,prod,sqrt,log,ceil
from fractions import Fraction as F
from itertools import product,permutations
import numpy as np
from common import save


def basis(d,n):
    if d==1:
        return [(n,)]
    return [(i,)+v for i in range(n+1) for v in basis(d-1,n-i)]


def drop(d,n):
    lower = {v:i for i,v in enumerate(basis(d,n-1))}
    cols = basis(d,n)
    D = np.zeros((len(lower),len(cols)))
    for j,v in enumerate(cols):
        for i,num in enumerate(v):
            if num:
                w = list(v)
                w[i] -= 1
                D[lower[tuple(w)],j] = num/n
    return D


def optical(U,n):
    # Send creation amplitudes one at a time, including bosonic normalization.
    d = len(U)
    occ = basis(d,n)
    T = np.zeros((len(occ),len(occ)))
    for i,v in enumerate(occ):
        wave = {(0,)*d:1.+0j}
        for b,k in enumerate(v):
            for a in range(k):
                new = {}
                for y,amp in wave.items():
                    for h in range(d):
                        z = list(y)
                        z[h] += 1
                        z = tuple(z)
                        new[z] = new.get(z,0)+U[h,b]*amp*sqrt(z[h]/(a+1))
                wave = new
        T[:,i] = [abs(wave[y])**2 for y in occ]
    return T


def marginal(x,p):
    # Reverse pure probabilities for a uniformly chosen smaller input sample.
    n = sum(x)
    f = np.zeros(n+1)
    for r in product(*(range(k+1) for k in x)):
        j = sum(r)
        ways = prod(comb(k,l) for k,l in zip(x,r))
        rev = factorial(j)*prod(v**l/factorial(l) for v,l in zip(p,r))
        f[j] += ways*rev
    return np.array([sum((-1)**(j-i)*comb(j,i)*f[j] for j in range(i,n+1))
                     for i in range(n+1)])


def design(d,n):
    v = basis(d,n)
    D = drop(d,n)
    pure = [i for i,x in enumerate(v) if max(x)==n]
    a = np.vstack([D,np.eye(len(v))[pure]])
    _,s,V = np.linalg.svd(a,full_matrices=True)
    r = (s>1e-10).sum()
    W = V[r:].T
    return v,D,pure,W


def check(U,n,T,prev):
    d = len(U)
    v,D,pure,W = design(d,n)
    assert np.min(T)>=-1e-12
    assert np.max(abs(T.sum(axis=1)-1))<1e-9
    assert np.max(abs(T.sum(axis=0)-1))<1e-9
    assert np.max(abs(D@T-prev@D))<1e-9
    truth = abs(U)**2
    err = 0.
    for i,x in enumerate(v):
        for a in range(d):
            freq = np.bincount([y[a] for y in v],T[:,i],minlength=n+1)
            err = max(err,np.max(abs(freq-marginal(x,truth[a]))))
    assert err<1e-9
    return err


def exact(d,n,v,w):
    # Permanent with integer real and imaginary parts, no floating-point operations.
    inp = [j for j,k in enumerate(v) for _ in range(k)]
    out = [j for j,k in enumerate(w) for _ in range(k)]
    A = B = 0
    for perm in permutations(range(n)):
        a,b = 1,0
        for j,r in enumerate(perm):
            c = d*int(out[j]==inp[r])-1
            a,b = a*c-b,b*c+a
        A += a
        B += b
    return F(A*A+B*B,d**(2*n)*prod(factorial(k) for k in v+w))


def sign(x):
    if sorted(x)!=[0,1,2]:
        return 0
    return (-1)**sum(x[i]<x[j] for i in range(3) for j in range(i+1,3))


def text(v):
    return "".join(map(str,v))


def counter(U,n,T,prev):
    d = len(U)
    v,D,pure,W = design(d,n)
    if d==3:
        h = np.array(list(map(sign,v)))
        P = np.outer(h,h)/6
        assert np.max(abs(P-W@W.T))<1e-9
    else:
        P = W@W.T
    # Negative coefficient entries impose the upper limit on the positive shift.
    lim = np.min(T[P < -1e-9]/(-P[P < -1e-9]))
    alt = T+lim/2*P
    assert lim>1e-9 and np.max(abs(alt-T))>1e-9
    check(U,n,alt,prev)
    assert np.max(abs(alt-alt.T))<1e-9 and np.max(abs(alt[pure]-T[pure]))<1e-9
    for perm in permutations(range(d)):
        ids = [v.index(tuple(x[j] for j in perm)) for x in v]
        assert np.max(abs(alt[np.ix_(ids,ids)]-alt))<1e-9
    rows = []
    for i,x in enumerate(v):
        for j,y in enumerate(v):
            w = exact(d,n,x,y)
            assert abs(float(w)-T[j,i])<1e-9
            rows.append(dict(inputs=text(x),outputs=text(y),boson_exact=str(w),
                             boson=T[j,i],changed=alt[j,i],difference=alt[j,i]-T[j,i]))
    save("reverse-joint"+str(d),rows)
    if d==3:
        k = v.index((2,1,0))
        a,b = h@T[:,k],h@alt[:,k]
        assert b>a+.004
        samples = ceil(2*log(100)/((b-a)/2-.002)**2)
        save("reverse-test",[dict(boson=a,changed=b,maximum_projector=lim,chosen=lim/2,
                                  boundary=(a+b)/2,bias=.002,risk=.01,n=samples)])
    return lim


def main():
    rows,controls = [],[]
    for p in [.5,.7,.23,0,1]:
        U = np.array([[sqrt(p),sqrt(1-p)],[sqrt(1-p),-sqrt(p)]])
        prev = np.ones((1,1))
        for n in range(1,9):
            T = optical(U,n)
            err = check(U,n,T,prev)
            assert np.max(abs(T-T.T))<1e-9
            rows.append(dict(modes=2,levels=n,p=p,states=len(T),kernel=0,
                             symmetric_directions=0,highest_error=err,max_projector=0))
            assert design(2,n)[-1].shape[1]==0
            if n==3 and p==.7:
                D = drop(2,n)
                a = np.outer([1,-3,3,-1],[0,1,-1,0])
                u = min(T[a<0]/-a[a<0])/2
                change = T+u*a
                assert u>0 and change.min()>=0
                assert max(np.max(abs(change.sum(axis=k)-1)) for k in (0,1))<1e-9
                assert np.max(abs(change[:,[0,3]]-T[:,[0,3]]))<1e-9
                assert np.max(abs(D@change-prev@D))<1e-9
                assert np.max(abs(change-change.T))>1e-6
                for i,j in product(range(4),repeat=2):
                    controls.append(dict(input_left=i,output_left=j,
                                         boson=T[j,i],changed=change[j,i]))
            prev = T
    for d in [3,4]:
        U = np.eye(d)+(1j-1)*np.ones((d,d))/d
        assert np.max(abs(U@U.conj().T-np.eye(d)))<1e-10
        prev = np.ones((1,1))
        for n in range(1,7-d):
            T = optical(U,n)
            assert np.max(abs(T-optical(U.conj().T,n).T))<1e-9
            err = check(U,n,T,prev)
            r = design(d,n)[-1].shape[1]
            lim = counter(U,n,T,prev) if r else 0.
            rows.append(dict(modes=d,levels=n,p="",states=len(T),kernel=r,
                             symmetric_directions=r*(r+1)//2,highest_error=err,
                             max_projector=lim))
            prev = T
    save("reverse-data",rows)
    save("reverse-binary",controls)


if __name__=="__main__":
    main()
