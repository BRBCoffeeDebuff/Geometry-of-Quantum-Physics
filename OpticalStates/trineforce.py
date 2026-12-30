"""50I. Recover an unsymmetrized third moment from contact with zero."""
from itertools import permutations
from math import pi
import numpy as np
from common import save
from phaseprice import maps,out
from twodials import S,quantum


def axis(t):
    return np.array([np.cos(t),np.sin(t)])


def tensor(u,a):
    return np.einsum('i,j,k,l->ijkl',np.r_[1.,u],*a).ravel()


def contact():
    # Solve directly in 24 real coefficients. No symmetry constraints on T.
    A=[];b=[]
    for angle in (0.,.21,.53,1.37):
        tri=angle+2*pi*np.arange(3)/3
        a=axis(tri).T
        for i in range(3):
            for m in [1,-1]:
                s=np.full(3,-m);s[i]=m
                u=-m*a[i]
                for j in [-1,0,1,2]:
                    arr=a.copy()
                    if j==-1:
                        y=1+.625*sum((s*a.T).T@u)
                    else:
                        arr[j]=axis(tri[j]+pi/2)
                        y=.625*s[j]*(arr[j]@u)
                    for l,k in [(0,1),(0,2),(1,2)]:
                        if j in (-1,l,k):
                            y+=.5*s[l]*s[k]*(arr[l]@arr[k])
                    A.append(np.prod(s)*tensor(u,arr));b.append(-y)
    coeff,_,rank,sv=np.linalg.lstsq(A,b,rcond=None)
    assert rank==24 and max(abs(A@coeff-b))<1.e-10
    return coeff,sv


def predict(u,t,coeff):
    a=axis(np.array(t)).T
    p=1+.625*S@(a@u)
    for i,j in [(0,1),(1,2),(2,0)]:
        p+=.5*S[:,i]*S[:,j]*(a[i]@a[j])
    return (p+np.prod(S,axis=1)*(tensor(u,a)@coeff))/8


def escape(t):
    # Product over the four sign classes up to overall reversal.
    d=(abs(S[:4]@np.exp(1j*t))**2-4)**2/25
    return np.prod(d)*np.prod(np.cos(t))/16


def main():
    coeff,sv=contact()
    save("trineforce-coeff",[dict(slot=i,coefficient=v,singular_value=sv[i])
                             for i,v in enumerate(coeff)])
    rng=np.random.default_rng(5009)
    data=[]
    for i in range(513):
        t,u=(rng.uniform(-pi,pi,3),rng.uniform(-pi,pi)) if i else (np.zeros(3),pi)
        p=predict(axis(u),t,coeff)
        qp=quantum(out(maps()["pair"],u),t)
        err=max(abs(qp-p))
        y=p+np.prod(S,axis=1)*escape(t)/8
        assert err<1.e-10 and min(y)>-1.e-10
        assert max(abs(S.T@(p-y)))<1.e-10 and max(abs(S.T@((p-y)[:,None]*S)).ravel())<1.e-10
        data.append(dict(phase=u,a=t[0],b=t[1],c=t[2],error=err,minimum=p.min(),
                         changed_min=y.min(),change=max(abs(p-y))))
    save("trineforce-data",data)
    assert data[0]["change"]>1.e-6
    rows=[]
    for d in np.linspace(-.36,.36,241):
        t=np.array([0.,pi/3+d,-pi/3])
        p=predict(axis(pi),t,coeff)
        T=tensor(axis(pi),axis(t).T)@coeff
        rows.append(dict(shift=d,rate=p[0],below=p[0]-.15*T/8,above=p[0]+.15*T/8))
    assert min(r["below"] for r in rows)<0 and min(r["above"] for r in rows)<0
    save("trineforce-zero",rows)
    print(sv[-1],max(v["error"] for v in data),data[0])


if __name__=="__main__":
    main()
