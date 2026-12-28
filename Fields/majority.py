"""Collective-spin sign receiver: support kernels, trace balance and three adverse controls."""
from math import sqrt,comb,prod,log,exp,ceil,pi
from functools import lru_cache
from fractions import Fraction as Q
from itertools import product as strings
from square_certificate import candidate as squared_height
import numpy as np
from scipy.stats import binom
from regions import save
from square import TSTAR
from verify import spin, basis

H=sqrt(TSTAR)
SEED=262300
TOL=1e-10
PHASE=(1,1j,-1,-1j)


def quartet(h):
    c,s=sqrt((1+h)/2),sqrt((1-h)/2)
    return [(np.array([c,s*z]),np.array([2*c*s*z.real,2*c*s*z.imag,h])) for z in PHASE]


@lru_cache(None)
def operators(n):
    coef=.5*np.sqrt(np.arange(1,n+1)*np.arange(n,0,-1))
    raising=np.diag(coef,1)
    return np.array([raising+raising.T,1j*(raising.T-raising),np.diag(.5*n-np.arange(n+1))])


def test(n,v):
    J=np.einsum("i,ijk->jk",v,operators(n))
    return np.linalg.eigh(J)[1][:,(n+1)//2:].conj().T


def power(u,n):
    out=u
    for _ in range(1,n):
        out=np.kron(out,u)
    return out


def raw(n,v):
    flag=[k.bit_count()<=n//2 for k in range(2**n)]
    return power(basis(v),n)[flag,:]


def dicke(n):
    weights=np.array([k.bit_count() for k in range(2**n)])
    return np.array([(weights==j)/sqrt(comb(n,j)) for j in range(n+1)]).T


def kernel(n,h,full=False):
    # Vectorize K by stacking the input columns. Average the four failure norms.
    blocks=[]
    for state,v in quartet(h):
        fail=raw(n,-v) if full else test(n,-v)
        blocks.append(np.kron(state,fail)/2)
    return np.vstack(blocks)


def candidate(n,h):
    assert n%4==1
    c,s=sqrt((1+h)/2),sqrt((1-h)/2)
    K=np.zeros((n+1,2))
    zeros=[i for i in range(n+1) if i%4>=2]
    for k in range(n+1):
        if k%4>=2:
            continue
        K[k,k%4]=sqrt(comb(n,k))*c**(n-k)*s**k*prod(k-i for i in zeros)/(c if k%4==0 else s)
    return K/np.linalg.norm(K)


def sectors():
    results=[]
    for h in (H,.71,0.,1.):
        for n in (1,3,5,7,9,11,13):
            L=kernel(n,h)
            _,sv,W=np.linalg.svd(L)
            dim=sum(sv<TOL)
            expected=(3*(n+1)//2 if h==1. else int(n%4==1))
            assert dim==expected,(h,n,sv)
            defect,overlap='',''
            if dim==1:
                v=W[-1].conj()
                K=v.reshape(2,n+1).T
                defect=np.diff(np.diag(K.conj().T@K).real)[0]*(-1)
                a=candidate(n,h)
                overlap=abs(np.vdot(a,K))
                assert abs(overlap-1)<TOL and np.linalg.norm(L@a.T.ravel())<TOL
                if n==1 or h==0.:
                    assert abs(defect)<TOL
                else:
                    assert defect>0
            results.append(dict(h=h,sector=n,dimension=dim,smallest=sv[-1],
                   gap=sv[-1-dim]**2,trace_imbalance=defect,agreement=overlap))
    save("majority-sectors",results)
    return results


def full_check():
    out=[]
    for n in (1,3,5,7):
        for h in (H,0.,.71):
            L=kernel(n,h,True)
            sv=np.linalg.svd(L,compute_uv=False)
            pred=[]
            for i in range(n//2+1):
                mult=comb(n,i)-(comb(n,i-1) if i else 0)
                pred.extend(list(np.linalg.svd(kernel(n-2*i,h),compute_uv=False))*mult)
            error=max(abs(sv-np.sort(pred)[::-1]))
            assert error<TOL
            null=sum(sv<TOL)
            out.append(dict(n=n,h=h,nullity=null,smallest_positive=sv[-null-1],
                            spectral_error=error))
    save("majority-full",out)


def normalized(n,h):
    K=candidate(n,h)
    return K/np.linalg.norm(K,axis=0)


def five(angles):
    # h=0. Encode Bob's half once. Alice's bras are X and negative Y.
    V=normalized(5,0.)
    B=dicke(5)@V
    psi=B.T.reshape(64)/sqrt(2)
    results=[]
    tilt=[]
    for x in angles:
        totals=[]
        for plane,v in (("equator",np.array([x,sqrt(1-x*x),0.])),
                        ("meridian",np.array([x,0.,sqrt(1-x*x)]))):
            A=raw(5,v)
            calc=test(5,v)@V
            assert np.max(abs(calc.conj().T@calc-B.conj().T@A.conj().T@A@B))<TOL
            both=[]
            for j in range(2):
                tag=np.array([[1,PHASE[j]],[1,-PHASE[j]]])/sqrt(2)
                P=power(basis(v),5)
                amps=np.kron(tag,P)@psi
                rawprob=abs(amps.reshape(2,32))**2
                assert max(abs(rawprob.sum(1)-.5))<TOL
                cells=rawprob[:,[k.bit_count()<=2 for k in range(32)]].sum(1)
                both.append(rawprob.sum(0))
                q=np.stack((cells,.5-cells),axis=1)
                assert abs(q[0,0]-.5*np.linalg.norm(calc@quartet(0.)[j][0])**2)<TOL
                if abs(x-.5)<1.e-12:
                    results.append((plane,j,q))
                if j==0:
                    totals.append(2*cells[0])
            assert max(abs(both[0]-both[1]))<TOL
        tilt.append(dict(cosine=x,equator=totals[0],meridian=totals[1],
                         single=.5*(1+x),gap=totals[0]-totals[1]))
    assert len(results)==4
    for state,v in quartet(0.):
        assert np.linalg.norm(raw(5,-v)@B@state)<TOL
    save("majority-five",tilt)
    return results


def counts(results):
    rng=np.random.default_rng(SEED)
    rows=[]
    n=20000
    for plane,j,q in results:
        assert q.min()>=-TOL
        hits=rng.multinomial(n,q.ravel())
        rows.append(dict(plane=plane,basis=j+1,n=n,seed=SEED,
                      plus_A=hits[0],plus_B=hits[1],minus_A=hits[2],minus_B=hits[3],
                      left_plus=hits[0]+hits[1],right_A=hits[0]+hits[2],
                      ideal_plus_A=q[0,0],ideal_minus_A=q[1,0]))
    save("majority-counts",rows)
    d=rows[0]['ideal_plus_A']-rows[2]['ideal_plus_A']
    b=sqrt(log(3200)/(2*n))+.001
    out=dict(prediction=d,observed=(rows[0]['plus_A']-rows[2]['plus_A'])/n,
             joint_radius=2*b,marginal_radius=4*b,
             max_left=max(abs(rows[j]['left_plus']-rows[j+2]['left_plus']) for j in [0,1])/n,
             max_right=max(abs(rows[j]['right_A']-rows[j+1]['right_A']) for j in [0,2])/n,
             sufficient=ceil(log(3200)/(2*(d/4-.001)**2)))
    save("majority-test",[out])
    print("count comparison",out)


def exact_gap():
    # At a rational latitude factor all powers of sqrt(a*b) out of off-diagonals.
    h=Q(485635,10**6)
    lo,hi=squared_height()
    assert h*h<lo<hi<(h+Q(1,10**6))**2
    a,b=(1+h)/2,(1-h)/2
    basis=list(strings((0,1),repeat=3))
    def entry(k,l):
        # Unnormalized sum over weight-k and weight-l strings. Omit one sqrt(ab)
        # for opposite parities. The sign is negative for the failure spinor.
        ans=Q(0)
        for i in basis:
            if sum(i)!=k: continue
            for j in basis:
                if sum(j)!=l: continue
                for outcomes in basis:
                    if sum(outcomes)<2: continue
                    power=sum(x!=y for x,y in zip(i,j))
                    term=(a*b)**(power//2)
                    for x,y,o in zip(i,j,outcomes):
                        if x!=y: term*=(-1 if o else 1)
                        else: term*=a if x==o else b
                    ans+=term
        return ans
    cert=[]
    shift=Q(31,10000)
    assert min(2*a*b,a*a,b*b)>shift
    for i in range(4):
        j=(i+1)%4
        x=a*entry(i,i)/comb(3,i)
        y=b*entry(j,j)/comb(3,j)
        z2=(a*b)**2*entry(i,j)**2/(comb(3,i)*comb(3,j))
        det=(x-shift)*(y-shift)-z2
        assert x>shift and y>shift and det>0
        assert abs(float(det)-np.linalg.det((kernel(3,float(h)).conj().T@kernel(3,float(h)))[np.ix_([i,4+j],[i,4+j])]-float(shift)*np.eye(2)))<TOL
        cert.append(dict(shift_index=i,diag0=str(x),diag1=str(y),offdiag_squared=str(z2),
                         det_exact=str(det),det=float(det)))
    save("majority-gap",cert)


def control():
    # Coherent z rotation of the input before appending a singlet pair.
    rows=[]
    gap=.003  # certified lower bound from exact_gap and a rotation estimate
    r=sqrt(1-H*H)
    for theta in (.1,.03,.01,.003,.001,.0003):
        rot=np.diag([np.exp(-.5j*theta),np.exp(.5j*theta)])
        V=np.kron(rot,(np.array([0.,1.,-1.,0.])/sqrt(2))[:,None])
        mean=np.linalg.norm(kernel(3,H,True)@V.T.ravel())**2
        assert abs(mean-r*r*np.sin(.5*theta)**2)<TOL
        perps=[np.linalg.norm(raw(3,np.array([0.,sign,0.]))@V@quartet(H)[0][0])**2
               for sign in [1,-1]]
        contrast=perps[0]-perps[1]
        assert abs(contrast-r*np.sin(theta))<TOL
        assert abs(contrast)<=2*sqrt(mean/gap)+TOL
        rows.append(dict(theta=theta,mean_failure=mean,perp_difference=contrast,
                       ratio=contrast/sqrt(mean),gap=gap,
                       pair_bound=min(1.,2*sqrt(mean/gap))))
    save("majority-small",rows)


def product():
    rows=[]
    r=sqrt(1-H*H)
    for n in range(1,202,2):
        a=.5*(1+H)
        b=.5*(1+r)
        qa=binom.cdf(n//2,n,a)
        qb=binom.cdf(n//2,n,b)
        tail=sum(comb(n,k)*a**k*(1-a)**(n-k) for k in range(n//2+1))
        assert abs(qa/tail-1)<TOL and qa<exp(-n*H*H/2)
        if n in [1,3,5,7]:
            state=np.zeros(2**n)
            state[0]=1
            v=np.array([-H,0.,r])
            assert abs(np.linalg.norm(raw(n,-v)@state)**2-qb)<TOL
        rows.append(dict(n=n,matched_share=a,mean_failure=qa,
                        upper=exp(-n*H*H/2),perp_tail=qb,perp_difference=1-2*qb))
    save("majority-size",rows)
    print("first matched error under one ppm",next(row for row in rows if row["mean_failure"]<1.e-6))


if __name__=="__main__":
    sectors()
    full_check()
    counts(five(np.linspace(-1.,1.,121)))
    exact_gap()
    control()
    product()
