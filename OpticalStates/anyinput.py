"""Compare a common display height with fractional information across priors."""
from math import comb
from itertools import combinations
import numpy as np
from common import save


def knot(m,j,s):
    chance = 1-comb(m-s,j)/comb(m,j)
    return (m*chance/j-1)/s


def envelope(m,c):
    r = 1+(m-1)*c
    j = min(m-1,int(r))
    a = r-j
    return [(j,1-a),(j+1,a)]


def costs(m,c):
    s = range(2,m+1)
    low = [sum(w/k for k,w in envelope(i,c))-1/i for i in s]
    up = [sum(w*knot(m,k,i) for k,w in envelope(m,c)) for i in s]
    return max(low), max(up), 2+np.argmax(low),2+np.argmax(up)


def probe(m,c):
    rows = []
    for j,t in envelope(m,c):
        for S in combinations(range(m),j):
            q = np.zeros(m)
            q[list(S)] = t/comb(m-1,j-1)
            rows.append(q)
    return np.array(rows)


def score(P,L):
    w = P@L.T
    u = (P*P)@(L*L).T
    base = (P*P).sum(axis=1)
    charge = np.divide(u,w,out=np.zeros_like(w),where=w>0).sum(axis=1)-base
    return charge, np.divide(charge,1-base,out=np.zeros_like(base),where=base<1-1.e-14)


def grid(m,n):
    if m==1:
        yield [n]
    else:
        for h in range(n+1):
            for x in grid(m-1,n-h):
                yield [h]+x


def soft(m,c):
    # Symmetric noisy readout. Difference of the two square roots sets C.
    d = np.sqrt(1-c)
    v = (np.sqrt(d*d+m*c)-d)/m
    return (d*np.eye(m)+v)**2


rows, checks = [],[]
for m in (2,3,4,5,6,8,12,24):
    for c in np.unique(np.r_[np.linspace(0,1,121),1/3,.27,.72]):
        lo,hi,s,z = costs(m,c)
        assert lo<=hi+1.e-11 and hi<=(1-1/m)*(1-c)+1.e-11
        if m<=3:
            assert abs(lo-hi)<1.e-11
        rows.append(dict(m=m,C=c,lower=lo,mask=hi,reveal=(1-1/m)*(1-c),
                         lower_face=s,mask_face=z,gap=hi-lo,fraction=1-c))
    if m>8 or m in (5,6):
        continue
    for n in ([7,8] if m==8 else [11,12,24]):
        P = np.array(list(grid(m,n)),dtype=float)/n
        faces = np.array([[1/i]*i+[0.]*(m-i) for i in range(2,m+1)])
        for c in [.12,.27,1/3,.5,.72,.93]:
            mask = probe(m,c)
            noisy = soft(m,c)
            hi = costs(m,c)[1]
            for L in [mask,noisy]:
                assert abs(np.sqrt(L).T@np.sqrt(L)-((1-c)*np.eye(m)+c)).max()<1.e-11
            a,b = score(P,mask)
            at,bt = score(faces,mask)
            _,bad = score(faces,noisy)
            err = max(abs(max(at)-hi),abs(max(bt)-1+c))
            assert err<1.e-9 and max(a)<=hi+1.e-9 and max(b)<=1-c+1.e-9
            assert bad[0]>1-c+1.e-7
            near = np.array([[1-1.e-6,1.e-6]+[0.]*(m-2)])
            assert abs(score(near,mask)[1][0]-1+c)<1.e-9
            checks.append(dict(m=m,C=c,grid=n,priors=len(P),grid_max=max(a),bound=hi,
                               gap=hi-max(a),fraction=max(b),soft_pair=bad[0],error=err))
save("anyinput-data",rows)
save("anyinput-grid",checks)
print(len(rows),len(checks),max(r["error"] for r in checks))
for m in (3,4,5,6,8,12,24):
    print(m,max(r["gap"] for r in rows if r["m"]==m))
print(max((r for r in rows if r["m"]==8),key=lambda r:r["gap"]))
