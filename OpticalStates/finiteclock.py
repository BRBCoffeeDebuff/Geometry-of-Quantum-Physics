"""46Y. Can a finite menu absorb its own interpolation error?"""
from math import atan,pi,exp,sqrt
import numpy as np
from scipy.linalg import expm
from common import save
from shortmask import device,optical,C,d
from arcaddress import arc
from windowclock import power

s=.01
theta=atan(10)/pi


def factor(n):
    return 4*58**(1-theta)*(1275/n)**theta


def counts():
    results=[]
    sizes={}
    for m in (2,3,49):
        for a in range(1,17):
            n=10**a
            b=2*exp(s)*factor(n)
            results.append(dict(paths=m,n=n,weight=b*(m+1),absorbs=b*(m+1)<1,
                                noise=b*(n+5)/1275))
            if b*(m+1)<.5 and m not in sizes:
                sizes[m]=n
    save("finiteclock-data",results)
    return sizes


def check():
    rng=np.random.default_rng(4625)
    data=[]
    angles=np.linspace(0,10,2001)
    for m in (2,4):
        Y=arc(m)
        v=np.eye(m,dtype=complex)[:,0]
        for lam,turn in ((1.,0.),(1.00002,0.),(1.,.00001),(1.,.32),
                         (0.,.6),(10.,.5),(10.001,.5),(6300.,.85)):
            t=lam*s
            # Two positive steps, the second in a rotated eigenbasis.
            A=rng.normal(size=(m,m))+1j*rng.normal(size=(m,m))
            W=expm(turn*(A-A.conj().T))
            G=rng.normal(size=(m,m))+1j*rng.normal(size=(m,m))
            U=expm(turn*(G-G.conj().T))
            for j in range(m):
                v=np.eye(m,dtype=complex)[:,j]
                col=Y[:,j]
                Z=[]
                derivatives=[]
                x=.4*abs(W.conj().T@v)**2+.6*abs(U.conj().T@v)**2
                errs=[]
                damp=[]
                for c in Y:
                    w=(v.conj()@U)[:,None]*(U.conj().T@W)*(W.conj().T@v)[None,:]
                    f=t*(.6*c[:,None]+.4*c[None,:])
                    rate=(f-s*c[j]).ravel()
                    z=np.exp(1j*angles[:,None]*rate)@w.ravel()
                    Z.append(z)
                    derivatives.append(np.exp(1j*angles[:,None]*rate)@(1j*rate*w.ravel()))
                    damp.append((np.exp(-f)*w).sum())
                    for y,k in ((1.,200),(7.115,1423),(10.,2000)):
                        p=expm(.4j*t*y*((W*c)@W.conj().T))
                        q=expm(.6j*t*y*((U*c)@U.conj().T))
                        errs.append(abs((q@p)[j,j]*np.exp(-1j*y*s*c[j])-z[k]))
                D=t-s-col@(1-np.exp(s*col)*np.real(damp))
                ell=(t*Y@x-s*col) if t<=.1 else np.zeros(2)
                R=np.array(Z)-1-1j*ell[:,None]*angles
                deriv=max(abs(np.array(derivatives)-1j*ell[:,None]).ravel())
                assert max(errs)<1.e-9 and deriv<=200*D+1.e-9
                assert np.max(abs(R)-(5*angles**2+50*angles)*D)<1.e-9
                for n in (10,50,200):
                    k=np.rint(np.arange(len(angles))*n/2000).astype(int)*(2000//n)
                    err=abs(R-R[:,k]).max()
                    assert err<=1000*D/n+1.e-9
                    data.append(dict(paths=m,label=j,lam=lam,turn=turn,n=n,gap=D,
                                     max_error=max(errs),deriv=deriv,interpolation=err,
                                     guarantee=1000*D/n))
    save("finiteclock-interpolation",data)


def substitute(nfine):
    data=[]
    tests=[]
    for q in (.1,pi/2):
        X,v,W,_=device(q)
        f=(X@C[0]-C[0,:,None]).ravel()
        a=(W*v[:,None,:]).transpose(0,2,1).reshape(-1,2)/d
        nu=f[None,:]-f[:,None]
        gram=a.conj()@a.T
        for n in (1,10,64,1000,nfine):
            # Discrete characteristic function on the right endpoints.
            y=.1*nu
            phi=np.exp(.5j*y*(1+1/n))*np.sinc(y/(2*pi))/np.sinc(y/(2*pi*n))
            fail=1-(phi*gram).sum().real
            limit=1-(np.exp(.5j*y)*np.sinc(y/(2*pi))*gram).sum().real
            if n<=1000:
                other=np.mean([optical(X,v,W,.1*i/n,C[0])[0] for i in range(1,n+1)])
                assert abs(other-fail)<1.e-9
            data.append(dict(q=q,n=n,miss=fail,limit=limit,error=fail-limit))
            if q==pi/2 and n in (64,nfine):
                for bias in (.0002,1.e-6):
                    tests.append(dict(nsettings=n,miss=fail,limit=fail/2,bias=bias,
                                      **power(fail,bias)))
    save("finiteclock-fault",data)
    save("finiteclock-test",tests)


if __name__=="__main__":
    sizes=counts()
    print(sizes)
    check()
    substitute(sizes[49])
