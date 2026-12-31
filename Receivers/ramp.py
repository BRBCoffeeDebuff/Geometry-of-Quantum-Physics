"""Partial collection before a single-number herald, with uncertainty on all harmonics."""
from collections import Counter
from fractions import Fraction as F
from math import comb, factorial, prod, sqrt
from itertools import product
import numpy as np
from common import save
from ratepurity import bound
from ripples import partitions


def law(t,zero):
    a,b=[zero+1],[zero]
    for n in range(1,len(t)+1):
        a.append(sum((1-t[j-1])*a[n-j] for j in range(1,n+1))/n)
        b.append(sum((1-t[j-1])*b[n-j]+t[j-1]*a[n-j] for j in range(1,n+1))/n)
    return a,b


def profile(n):
    return [F(min(8,max(0,j-60)),8) for j in range(1,n+1)]


def conservative(table,D):
    out=[]
    left=F(1)
    for n,b,c in table:
        ceiling=min(1,b+D)
        entry=c+D*F(62,61)
        room=min(left,entry/(b-D)) if b>D else left
        out.append((n,ceiling,entry,room))
        left-=room
        if not left:
            break
    assert left==0 and b>F(4*67,385)
    return out


def split_matrix(t,psi):
    # Binomial transformation for every input partition, retaining all unobserved modes.
    n=len(t)
    columns={}
    for grade in range(1,n+1):
        for part in partitions(grade):
            occ=Counter(part)
            c=psi[grade]/sqrt(prod(k**v*factorial(v) for k,v in occ.items()))
            modes=list(occ)
            for ns in product(*(range(occ[k]+1) for k in modes)):
                if sum(ns)!=1:
                    continue
                out=modes[ns.index(1)]
                residual=tuple(sorted(k for k,l in zip(modes,ns) for _ in range(occ[k]-l)))
                coefficient=prod(comb(occ[k],l)*t[k-1]**l*(1-t[k-1])**(occ[k]-l)
                                 for k,l in zip(modes,ns))
                vec=columns.setdefault(residual,np.zeros(n,complex))
                vec[out-1]+=c*sqrt(coefficient)
    return np.column_stack(list(columns.values()))


def state(t,psi):
    n=len(t)
    a,b=law(t,0.)
    j=np.arange(1,n+1)[:,None]
    r=np.arange(n)
    mat=np.r_[psi,np.zeros(n)][j+r]*np.sqrt(t[:,None]*np.array(a)[:n]/j)
    return mat,np.array(b)


def checks():
    check=[]
    n=11
    m=np.arange(1,n+1)
    for name,t in [("small",np.clip((m-2)/4,0.,1.)),("gray",np.full(n,.4)),
                   ("irregular",np.array([.45,.15,.3,0.,1.,.4,.5,.9,.8,0.,1.]))]:
        for j,psi in [("fixed",np.eye(n+1)[n]),("packet",np.exp(-.07*np.arange(n+1))),
                     ("shift",np.exp((-.07+.55j)*np.arange(n+1)))]:
            psi=psi/np.linalg.norm(psi)
            raw=split_matrix(t,psi)
            h,b=state(t,psi)
            reduced=raw@raw.conj().T
            gap=np.max(abs(reduced-h@h.conj().T))
            assert gap<1e-9 and abs(reduced.trace()-b@abs(psi)**2)<1e-9
            p=reduced.trace().real
            check.append(dict(profile=name,case=j,p=p,purity=np.linalg.norm(reduced/p)**2,error=gap))
    save("ramp-check",check)


def main():
    checks()
    N=384
    d=profile(N)
    a,b=law(d,F(0))
    table=sorted([(n,b[n],max(d[j-1]*a[n-j]/j for j in range(61,n+1))) for n in range(61,N+1)],
                 key=lambda row:-row[1])
    assert table[0][1]>F(4*67,385)
    scans=[]
    curves=[]
    p0=F(82,100)
    for num in (0,1,3,10):
        D=F(num,1000)
        rows=conservative(table,D)
        i,h,u=bound(rows,p0,True)
        rate=(1-u)*(p0*F(9,10))**2/2
        scans.append(dict(D=float(D),bmax=float(rows[0][1]),used=len(rows),lowest=float(rows[-1][1]),
                          t_exponent=i,H=float(h),U=float(u),floor=float(rate)))
        if num==1:
            cert=F(int(100000*rate),100000)
            assert rate>=cert>0
        approx=[(n,float(y),float(c),float(z)) for n,y,c,z in rows]
        for p in np.linspace(.79,.828,77):
            if p>approx[0][1]:
                continue  # impossible count rate under the certified response budget
            i,h,u=bound(approx,p)
            curves.append(dict(D=float(D),p=p,largest=h,purity=u,coincidence=.81*p*p*(1-u)/2))
    save("ramp-data",curves)
    save("ramp-certificate",scans)
    n=table[0][0]
    t=np.array(d,dtype=float)
    irregular=t.copy()
    irregular[39]=.02
    irregular[99]=.95
    j=np.arange(1,N+1)
    details=[]
    for tag,v in [("nominal",t),("irregular",irregular)]:
        err=(abs(v-t)/j).sum()
        assert err<=.0010000001
        for model,width,phase in (("fixed",0.,0),("packet",5.,0),("shift",5.,.8),("dephased",5.,0)):
            k=np.arange(N+1)
            psi=(k==n).astype(complex) if width==0 else np.exp(-.25*((k-n)/width)**2+1j*phase*k)
            psi/=np.linalg.norm(psi)
            h,prob=state(v,psi)
            assert np.max(abs(prob-np.array(b,float)))<=err+1e-10
            ev=np.sum(abs(h)**2,axis=1) if model=="dephased" else np.linalg.svd(h,compute_uv=False)**2
            p=ev.sum()
            purity=(ev@ev)/p**2
            pair=.81*p**2*(1-purity)/2
            if p>=.82:
                assert pair>=float(cert)-1e-10
            details.append(dict(profile=tag,model=model,error=err,center=n,p=p,purity=purity,pair=pair))
    save("ramp-state",details)
    rnd=np.random.default_rng(3225000)
    t=524288
    rows=[]
    for label,coinc in (("fixed",details[0]["pair"]),("direct",0.)):
        p=details[0]["p"]
        single=rnd.binomial(t,p)
        passed=rnd.binomial(t,p*p)
        opposite=rnd.binomial(passed,coinc/(p*p))
        q=float(cert)-.004
        rows.append(dict(source=label,n=t,p=p,floor=float(cert),test_below=q,observed=single,
                         pair_pass=passed,coincidence=opposite,reject=single/t>.824 and opposite/t<q,
                         null_risk=np.exp(-2*t*.003**2),miss_direct=min(1.,np.exp(-2*t*max(0,p-.825)**2)
                                             +np.exp(-2*t*max(0,q-.001)**2))))
    save("ramp-test",rows)


if __name__=="__main__":
    main()
