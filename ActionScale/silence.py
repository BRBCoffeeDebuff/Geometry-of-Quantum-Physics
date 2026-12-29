"""Partial smoothing orbit, first tangent and unconditional heralded interference."""
from math import pi,sqrt,exp,ceil,log
import numpy as np
from scipy.stats import poisson
from scipy.linalg import expm
from common import save


def orbit():
    # Joint spectral sectors have excess multiplicity and non-product phases.
    p=np.array([1.4,.6])
    rows=[]
    trows=[]
    points=[np.array(z) for z in [(1.,.5j),(-.2j,.3),(.75,-.34+.1j)]]
    for m in (2,3,4,6,8,12,16,24,32):
        n=np.arange(m)
        i,j=np.meshgrid(n,n,indexing="ij")
        w=np.sqrt(poisson.pmf(i,p[0])*poisson.pmf(j,p[1]))
        angle=.37*i+.19*j
        d=np.stack([np.cos(angle),np.sin(angle)*np.exp(1j*i*j)],axis=2)
        v=w[:,:,None]*d
        def ket(z):
            f=(z[0]/sqrt(p[0]))**i*(z[1]/sqrt(p[1]))**j
            b=f[:,:,None]*v
            return b/np.linalg.norm(b)
        worst=0.
        for x in points:
            for y in points:
                val=np.vdot(ket(x),ket(y))
                ref=np.exp(-.5*np.sum(abs(x)**2+abs(y)**2)+np.vdot(x,y))
                worst=max(worst,abs(val-ref))
        rows.append(dict(m=m,worst=worst,missing=1.-np.linalg.norm(v)**2))
    assert worst<1e-8
    save("silence-cutoff",rows)
    direction=np.array([sqrt(.7),1j*sqrt(.3)])
    tangent=np.zeros_like(v,dtype=complex)
    tangent[1,0]=direction[0]*d[1,0]
    tangent[0,1]=direction[1]*d[0,1]
    zero=ket(np.zeros(2))
    for k in range(15):
        h=2.**(-k)
        plus=ket(h*direction)
        minus=ket(-h*direction)
        one=(plus-zero)/h
        sym=(plus-minus)/(2*h)
        odd=(plus-minus)/np.linalg.norm(plus-minus)
        trows.append(dict(h=h,one_sided=np.linalg.norm(one-tangent),
                     centered=np.linalg.norm(sym-tangent),odd=np.linalg.norm(odd-tangent),
                     overlap=abs(np.vdot(tangent,odd))**2,
                     theory=h*h/np.sinh(h*h),energy=np.sum((i+j)*np.sum(abs(odd)**2,axis=2))))
    assert trows[-1]["centered"]<1e-8
    save("silence-tangent",trows)


def herald():
    rows=[]
    k=np.arange(80)
    for m in (1.e-5,.0001,.001,.003,.01,.02,.03,.05,.1,.15,.2,.3,.4,.5,.7,1.,1.5,2.,3.,5.):
        p=poisson.pmf(k,m)
        odd=-np.expm1(-2*m)/2
        exact=m*exp(-m)
        flag=.95*odd+.001*(1-odd)
        cond=.95*exact/flag
        assert max(abs(odd-p[1::2].sum()),abs(flag-(.95*p[1::2].sum()+.001*p[::2].sum())))<1e-10
        rows.append(dict(mean=m,plain=exact,odd=odd,odd_fidelity=m/np.sinh(m),
                         imperfect=flag,imp_fidelity=cond,imp_true=.95*exact,imp_vac=.001*p[0]/flag,
                         imp_multi=1-cond-.001*p[0]/flag,exact_flag=exact))
    save("silence-data",rows)


def records():
    eta=.8
    d=1e-5
    h=exp(-1.)
    rows=[]
    # Hamiltonian implementation of a 50/50 rotation in the one-unit subspace.
    R=expm(pi/4*np.array([[0.,1.],[-1.,0.]]))
    for t in (0.,pi/2,pi):
        ket=np.array([sqrt(.7),sqrt(.3)*np.exp(1j*t)])
        for decohere in (False,True):
            P=np.outer(ket,ket.conj())
            if decohere:
                P=np.diag(np.diag(P))
            r=(R@P@R.T)[0,0].real
            assert abs(r-(.5+(not decohere)*sqrt(.21)*np.cos(t)))<1e-10
            off=(1-eta)*(1-d)**2
            pos=(1-eta*(1-r))*(1-d)-off
            neg=(1-eta*r)*(1-d)-off
            both=1.-off-pos-neg
            rows.append(dict(t=t,mixed=int(decohere),positive=r,unflagged=1-h,
                       neither=h*off,plus=h*pos,minus=h*neg,both=h*both,
                       score=h*(pos-neg)))
    save("silence-record",rows)
    gap=rows[0]["score"]-rows[1]["score"]
    tol=gap/2-.005
    n=ceil(2*log(100)/tol**2)
    save("silence-test",[dict(gap=gap,cut=gap/2,bias=.005,tol=tol,n=n,risk=exp(-n*tol**2/2))])


if __name__=="__main__":
    orbit()
    herald()
    records()
