"""46Q. Storage with arbitrary common motion during the controlled perturbation."""
from math import pi,sin,cos,sqrt
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.linalg import expm
from scipy.stats import binom
from common import save
from arcaddress import arc,bits

phi=pi/2
CP=(6*(2*phi+4*phi**2/3)+8*phi**2/3)/(2*phi**2)


def rot(d,a,i=0,j=1,beta=0.):
    S=np.eye(d,dtype=complex)
    S[i,i]=S[j,j]=cos(a)
    S[j,i]=sin(a)*np.exp(1j*beta)
    S[i,j]=-np.conj(S[j,i])
    return S


def miss(U,c):
    return 1-abs(np.trace(np.diag(np.exp(-1j*phi*c))@U)/len(c))**2


def bound(d,e,kind):
    t=sqrt(2*d*max(e,0.))
    eps=(1+sqrt(2))*t  # perfect baseline for the simulated unitaries
    if kind=='arc':
        cap=2*CP*eps/(1-cos(phi/(d-1)))
    else:
        cap=len(bits(d))*eps/(phi*(1-phi/2))
    return min(1.,cap)


def step(segments,c):
    # Split-step laboratory evolution including all common changes of basis.
    d=len(c)
    base=np.eye(d,dtype=complex)
    lab=base.copy()
    pic=base.copy()
    integ=np.zeros_like(base)
    for h,R in segments:
        lab=np.diag(np.exp(1j*phi*h*c))@R@base.conj().T@lab
        base=R
        Y=R.conj().T@np.diag(c)@R
        pic=expm(1j*phi*h*Y)@pic
        integ+=h*Y
    lab=base.conj().T@lab
    assert np.linalg.norm(lab-pic)<1.e-9
    return lab,expm(1j*phi*integ)


def sequences():
    rows=[]
    for d in (2,3,4,5):
        start=np.eye(d)
        end=rot(d,.71,beta=1.2)
        transit=rot(d,.34,0,d-1,-.4)
        path=[(.2,start),(.5,transit),(.3,end)]
        rev=path[::-1]
        for kind,profile in [('arc',arc(d)),('bits',bits(d))]:
            for name,seq in [('stationary',[(1.,start)]),('direct',path),('reverse',rev),
                             ('switch',[(.9,start),(.1,rot(d,pi/2))])]:
                wrong=max(sum(h*(1-abs(np.diag(R))**2) for h,R in seq))
                errors=[]
                for r,c in enumerate(profile):
                    U,A=step(seq,c)
                    B,_=step(seq[::-1],c)
                    err=np.linalg.norm(U-A)
                    if name in ('stationary','switch'):
                        assert err<1.e-9
                    f=miss(U,c)
                    errors.append(f)
                    rows.append(dict(d=d,kind=kind,order=name,row=r,wrong=wrong,miss=f,
                                     average_prediction=miss(A,c),ordering_norm=err,
                                     reversal_norm=np.linalg.norm(U-B),reversal_miss=miss(B,c)))
                assert wrong<=bound(d,max(errors),kind)+1.e-9
    save('during-order',rows)


def motion(d,t):
    return rot(d,.64*sin(pi*t)**2,beta=2*pi*t)@rot(d,.31*sin(2*pi*t),0,d-1,-.72)


def smooth():
    rows=[]
    for d in (2,3,4,5):
        wrong=max(quad(lambda t:1-abs(motion(d,t)[j,j])**2,0.,1.,epsabs=1.e-12)[0]
                  for j in range(d))
        for kind,profile in [('arc',arc(d)),('bits',bits(d))]:
            fail=[]
            for r,c in enumerate(profile):
                def deriv(t,Z):
                    R=motion(d,t)
                    return (1j*phi*R.conj().T@(c[:,None]*(R@Z.reshape(d,d)))).ravel()
                sol=solve_ivp(deriv,(0.,1.),np.eye(d,dtype=complex).ravel(),
                              method='DOP853',atol=1.e-14,rtol=1.e-12)
                assert sol.success
                U=sol.y[:,-1].reshape(d,d)
                fail.append(miss(U,c))
                errors=[]
                for n in (32,64,128,256):
                    X=np.eye(d,dtype=complex)
                    for k in range(n):
                        R=motion(d,(k+.5)/n)
                        X=R.conj().T@(np.exp(1j*phi*c/n)[:,None]*(R@X))
                    errors.append(np.linalg.norm(X-U))
                    if n==256:
                        ext=(4*X-last)/3
                    last=X
                ex=np.linalg.norm(ext-U)
                assert ex<1.e-7 and np.linalg.norm(U.conj().T@U-np.eye(d))<1.e-9
                rows.append(dict(d=d,kind=kind,row=r,wrong=wrong,miss=fail[-1],
                                 n32=errors[0],n64=errors[1],n128=errors[2],
                                 n256=errors[3],extrapolated=ex))
            assert wrong<=bound(d,max(fail),kind)+1.e-9
    save('during-smooth',rows)


def visits():
    rows=[]
    I=np.eye(2)
    X=rot(2,pi/2)
    c=arc(2)[0]
    for h in (.0001,.0003,.001,.003,.01,.03,.1,.2,.4,.5):
        U,_=step([(h,X),(1-h,I)],c)
        V,_=step([(1-h,I),(h,X)],c)
        const=np.array([[1-h,h],[h,1-h]])
        avg=np.diag(np.exp(1j*phi*(c@const)))
        assert max(np.linalg.norm(U-V),np.linalg.norm(U-avg))<1.e-9
        f=sin(phi*h)**2
        assert abs(miss(U,c)-f)<1.e-9
        rows.append(dict(duty=h,peak=1.,peak_constant=h,miss=f,direct=miss(U,c),
                         shifted=miss(V,c),constant=miss(avg,c),unprobed=miss(np.diag(
                            np.exp(1j*phi*c)),c),guarantee=bound(2,f,'bits')))
    save('during-data',rows)
    f=sin(phi*.1)**2
    a=.0002
    for n in range(1,50000):
        k=int(binom.ppf(.99,n,a))+1
        x=binom.sf(k-1,n,a)
        y=binom.cdf(k-1,n,f-a)
        if max(x,y)<=.01:
            break
    else:
        raise ArithmeticError
    save('during-test',[dict(failure=f,bias=a,trials=n,cut=k,alpha=x,beta=y)])


if __name__=="__main__":
    sequences()
    smooth()
    visits()
