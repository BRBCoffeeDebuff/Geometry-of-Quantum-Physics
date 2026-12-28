"""Free charged fields projected to two spatial modes, explicit four-mode Fock check."""
from functools import lru_cache
from itertools import product
from math import ceil, log
import numpy as np
from scipy.linalg import expm
from regions import space, fourier, MASS, SPACING, save

TOL=1e-11


@lru_cache(None)
def annihilators(fermi):
    # Initial vacuum, at most four particles visited by two neutral quadratics.
    states=[v for v in product(range(2 if fermi else 5), repeat=4) if sum(v)<=4]
    index={v:i for i,v in enumerate(states)}
    ops=np.zeros((4,len(states),len(states)))
    for col,v in enumerate(states):
        for j,n in enumerate(v):
            if n:
                dest=v[:j]+(n-1,)+v[j+1:]
                amp=(-1)**sum(v[:j]) if fermi else np.sqrt(n)
                ops[j,index[dest],col]=amp
    charge=np.array([a+b-c-d for a,b,c,d in states])
    return ops,charge


def gram(diag,cross):
    return np.array([[diag,cross],[cross,diag]])


def measure(U,V,fermi):
    ops,charge=annihilators(fermi)
    a=np.einsum("ij,jkl->ikl",np.linalg.cholesky(U),ops[:2])
    b=np.einsum("ij,jkl->ikl",np.linalg.cholesky(V),ops[2:])
    F,G=a+b.transpose(0,2,1)
    A,B=F.T@F,G.T@G
    for obs in (A,B):
        assert np.max(abs(obs*(charge[:,None]-charge)))<TOL
    vac=np.eye(len(A))[0]
    vec=A@(B@vac)-B@(A@vac)
    assert abs(vec[0])<TOL and np.linalg.norm(charge*vec)<TOL
    return np.linalg.norm(vec),A,B,vec,vac


def kick(A,B,s,vac,pair):
    """Fermionic scalar only. No boson cutoff in these exponentials."""
    a,b=A/s,B/s
    assert max(np.linalg.norm(obs@obs-obs) for obs in [a,b])<TOL
    plus=expm(-.5j*np.pi*a)
    minus=plus.T.conj()
    def score(state,U):
        final=U@state
        return np.vdot(final,b@final).real
    state=(vac+1j*pair)/np.sqrt(2)
    yp,ym=score(state,plus),score(state,minus)
    cp,cm=score(vac,plus),score(vac,minus)
    assert abs(cp-cm)<TOL
    return yp,ym,cp,cm


def study():
    records,changes,variants=[],[],[]
    for mu,d in product(MASS,SPACING):
        s,r,h=space(mu,d,160)
        I=gram(1.,h)
        M=gram(s,r)
        scores={}
        for field,U,V in [("scalar",M/2,M/2),("upper",(I+M)/2,(I-M)/2),
                          ("mixed",I/2,I/2)]:
            for fermi in (False,True):
                N,A,B,vec,vac=measure(U,V,fermi)
                k=(U[0,1]+V[0,1]) if fermi else (U[0,1]-V[0,1])
                expected=abs(k)*np.sqrt(2*(U[0,0]*V[0,0]-U[0,1]*V[0,1]))
                assert abs(expected-N)<TOL
                if field=="scalar" and fermi and d>2:
                    yp,ym,cp,cm=kick(A,B,s,vac,vec/N)
                    target=2*expected/s**2
                    assert abs(yp-ym-target)<TOL
                    radius=target/2-.004
                    n=ceil(2*log(160)/radius**2) if radius>0 else ""
                    changes.append(dict(mR=mu,D_over_R=d,plus=yp,minus=ym,contrast=yp-ym,
                                        predicted=target,vac_plus=cp,vac_minus=cm,
                                        launches_per_setting=n))
                scores[field,fermi]=N
                records.append(dict(mR=mu,D_over_R=d,field=field,rule="Fermi" if fermi else "Bose",
                                    s=s,r=r,overlap=h,bracket=k,norm=N,analytic=expected,
                                    vacuum_mean=vec[0],error=abs(expected-N)))
        total=scores["scalar",True]**2+scores["upper",False]**2
        alt=scores["scalar",True]**2+scores["mixed",False]**2
        other_mu=4. if mu==1 else 1.
        s2,r2,_=space(other_mu,d,160)
        other=gram(s2,r2)
        spin2=measure((I+other)/2,(I-other)/2,False)[0]
        if d>2:
            assert abs(total-r*r/2)<TOL
            assert max(scores["upper",True],scores["scalar",False])<TOL
        variants.append(dict(mR=mu,D_over_R=d,sum_squares=total,target=r*r/2,
                             mixed_component=alt,other_mR=other_mu,
                             unmatched_sum=scores["scalar",True]**2+spin2**2))
    save("brackets",records)
    save("pulses",changes)
    save("variants",variants)
    print("max operator error",max(r["error"] for r in records))
    for r in changes:
        if (r["mR"],r["D_over_R"])==(1.,2.25):
            print("primary",r)
    # Apparent nonlocality of the correct Dirac anticommutator under a cutoff.
    controls=[]
    for d in [2.05,2.25,3.,5.]:
        for limit in [1,2,3,6,12,24,48,96,256]:
            s,r,h,n=fourier(1.,d,limit,32)
            I,M=gram(n,h),gram(s,r)
            norm=measure((I+M)/2,(I-M)/2,True)[0]
            controls.append(dict(D_over_R=d,cutoff_pi=limit,overlap=h,dirac_fermi_norm=norm))
    assert controls[9]["dirac_fermi_norm"]>1e-4
    save("cutoff",controls)


if __name__=="__main__":
    study()
