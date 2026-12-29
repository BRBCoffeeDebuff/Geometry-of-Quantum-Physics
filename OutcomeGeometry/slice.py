"""Reference, signal and unavailable mode. No conditioning on a favorable outcome."""
from math import sqrt, exp, pi, log, ceil
import numpy as np
from scipy.stats import binom,poisson
from common import save
from silence import limits,phase_rows


def sector(A,L,f):
    p = A/L
    q = f*(1-p)+p
    r = p/q
    V = (sqrt(f*q)+(1-f)*sqrt(1-p))**L
    # At large L use stable sums on a finite interval and check the tail.
    lo = max(0,int(binom.ppf(1e-14,L,q)))
    hi = min(L,int(binom.ppf(1-1e-14,L,q)))
    n = np.arange(lo,hi+1)
    w = binom.pmf(n,L,q)
    assert abs(w.sum()-1)<1e-10
    H = .5+.5*w@np.sqrt(np.maximum(0,1-(1-3*r*(1-r))**n))
    a = (1-p)**(L/2)
    exponent = (L*np.log1p(-f)+2*log((1-a)/2))/log(10) if f<1 else None
    return dict(A=A,L=L,f=f,R=L*f,visibility=V,plus=(1+V)/2,guess=H,
                forced_minus=(1-f)**L*(1-a)**2/4 if f==1 or exponent>-300 else "",
                log10_forced_minus=exponent if f<1 else "-inf")


def branches(v,L):
    # Occupations indexed by (reference, signal). Missing number is fixed by conservation.
    psi = np.ones((1,1),complex)
    for n in range(1,L+1):
        out = np.zeros((n+1,n+1),complex)
        j = np.arange(n)
        out[1:,:n] += psi*v[0]*np.sqrt((j+1)/n)[:,None]
        out[:n,1:] += psi*v[1]*np.sqrt((j+1)/n)
        out[:n,:n] += psi*v[2]*np.sqrt(np.maximum(0,n-j[:,None]-j)/n)
        psi = out
    assert abs(np.linalg.norm(psi)-1)<1e-11
    return psi


def audit(A,L,f):
    p = A/L
    m = np.array([sqrt(f),0,sqrt(1-f)])
    a = np.array([sqrt(f*(1-p)),sqrt(p),sqrt((1-f)*(1-p))])
    b = a*np.array([1,np.exp(2j*pi/3),1])
    # The two accessible modes interfere in a basis giving no new real-direction information.
    U = np.array([[1,1j,0],[1,-1j,0],[0,0,sqrt(2)]])/sqrt(2)
    v,w = branches(U@m,L),branches(U@a,L)
    direct = np.sum(abs(v*w))
    # The phases measured by this splitter are corrected path by path.
    feed = ((U@a)[0]/abs((U@a)[0]))**(np.arange(L+1)[None,:]-np.arange(L+1)[:,None])
    plus = np.linalg.norm(v+feed*w)**2/4
    raw = np.linalg.norm(v+w)**2/4
    z,r = branches(a,L),branches(b,L)
    reverse = branches(b.conj(),L)
    assert np.max(abs(reverse-r.conj()))<1e-10
    hel = .5
    for j in range(L+1):
        i = np.arange(j+1)
        x,y = z[i,j-i],r[i,j-i]
        diff = np.outer(x,x.conj())-np.outer(y,y.conj())
        hel += .25*np.sum(abs(np.linalg.eigvalsh(diff)))
    ref = sector(A,L,f)
    err = max(abs(direct-ref['visibility']),abs(plus-ref['plus']),abs(hel-ref['guess']),
              abs(raw-(1+(1-p)**(L/2))/2))
    assert err<1e-9
    return dict(A=A,L=L,f=f,plus_unread=raw,feedback_plus=plus,guess=hel,max_error=err)


def full(A,L):
    p = A/L
    a = (1-p)**(L/2)
    b = (1-p+p*np.exp(2j*pi/3))**L
    c = limits(a,b.real,b.imag)[2]
    assert abs(b.imag)<=sqrt(3)*(a-b.real)
    z = np.exp(2j*pi*np.arange(3)/3)
    vv = np.stack([np.r_[1,sqrt(1-p)*np.ones(3)],np.r_[0,z*sqrt(p)]])
    gram = (vv.conj().T@vv)**L
    rows = phase_rows(a,b.real,b.imag,c)
    err = np.max(abs(rows.conj().T@rows-gram-(c-1)*np.eye(4)))
    assert err<1e-9
    return dict(A=A,L=L,required_silent=c,possible=int(c<=1),
                best_report=1-c if c<=1 else "",max_error=err)


def limits_R(A,R):
    q = A+R
    r = A/q
    n = np.arange(int(poisson.ppf(1-1e-14,q))+1)
    guess = .5+.5*poisson.pmf(n,q)@np.sqrt(1-(1-3*r*(1-r))**n)
    return dict(A=A,R=R,visibility=exp(-.5*(sqrt(A+R)-sqrt(R))**2),guess=guess,
                full_guess=.5+.5*sqrt(1-exp(-3*A)))


def main():
    ls = (2,4,16,64,256,1024,4096,16384)
    save("slice-data",[sector(A,L,f) for A in (.25,.6,1.) for L in ls
                       for f in sorted({0.,1/L,1/sqrt(L),.1,.5,.95,.999,1.})])
    save("slice-direct",[audit(A,L,f) for A in (.25,.6,1.) for L in (2,4,16,64)
                         for f in (0.,1/L,.5,.95,.999,1.)])
    save("slice-full",[full(A,L) for A in (.25,.6,1.) for L in ls])
    save("slice-curve",[sector(1.,64,float(r/64)) for r in np.r_[0.,np.geomspace(.0001,64,201)]])
    save("slice-asymptotic",[limits_R(A,R) for A in (.25,.6,1.) for R in (0.,.1,1.,4.,16.,64.,256.)])
    gap = sector(1.,64,1/64)['plus']-sector(1.,64,0.)['plus']
    save("slice-test",[dict(contrast=gap,threshold=gap/2,bias=.01,risk=.01,
                            per_arm=ceil(log(100)/(gap/2-.01)**2))])


if __name__=="__main__":
    main()
