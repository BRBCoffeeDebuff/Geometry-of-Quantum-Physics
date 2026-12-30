"""46W. Poisson averaging for positive local generators and observable Choi tests."""
from math import pi,exp,sqrt,atan
import numpy as np
from scipy.linalg import expm
from scipy.integrate import quad
from common import save
from averageclock import choose
from shortmask import C,d,device,optical
from arcaddress import arc

s=.01


def moving():
    rng=np.random.default_rng(4623)
    rows=[]
    for n in (2,3,5):
        Y=arc(n)
        for kind in ('whole','projectors','fractional'):
            for t in (0.,.001,s,.03,.1,.11,.3,1.,2.,5.,10.):
                v=np.eye(n,dtype=complex)[:,0]
                h=np.array([.27,.32,.41])
                steps=[]
                for k in range(3):
                    W=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
                    X=np.eye(n) if kind!='fractional' else rng.dirichlet(
                        np.ones(n+1),size=n).T[:-1]
                    if kind=='whole':
                        W=np.eye(n,dtype=complex)
                    steps.append((W,X))
                x=sum(dt*X@abs(W.conj().T@v)**2 for dt,(W,X) in zip(h,steps))
                overlaps=[]
                rev=[]
                exp_errors=[]
                average=[]
                for c in Y:
                    a=v.copy()
                    B=np.zeros((n,n),complex)
                    paths=[(0.,v.copy())]
                    for dt,(W,X) in zip(h,steps):
                        values=c@X
                        H=(W*values)@W.conj().T
                        a=expm(-t*dt*H)@a
                        B+=dt*H
                        # Exact finite spectral expansion of the ordered response.
                        paths=[(f+dt*t*values[i],W[:,i]*np.vdot(W[:,i],z))
                               for f,z in paths for i in range(n)]
                    y=sum(np.exp(-f)*z for f,z in paths)
                    exp_errors.append(np.linalg.norm(a-y))
                    overlaps.append(a[0])
                    average.append((expm(-t*B)@v)[0])
                    a1=v.copy()
                    for dt,(W,X) in reversed(list(zip(h,steps))):
                        a1=W@(np.exp(-t*dt*(c@X))*(W.conj().T@a1))
                    rev.append(a1[0])
                overlaps=np.array(overlaps)
                assert max(exp_errors)<1.e-9 and np.max(abs(overlaps-np.conj(rev)))<1.e-9
                for j,c in enumerate(Y.T):
                    F=c@(1-np.exp(s*c)*overlaps.real)
                    L=1-c@(Y@x)
                    gap=t-s-F
                    needed=(.1*(t-s)**2+.4*t*L) if t<=.1 else .02*t
                    assert gap>=needed-1.e-9
                    rows.append(dict(d=n,case=kind,t=t,label=j,cost=F,slack=gap,
                                     guaranteed=needed,order_effect=max(abs(overlaps-average)),
                                     error=max(exp_errors)))
    save('randomstrength-moving',rows)


def fault():
    X,v,W,_=device(pi/2)
    # Residual frequency and vector for every eigencomponent after
    # removing the expected optical phase in each tagged block.
    freq=(X@C[0]-C[0,:,None]).ravel()
    vectors=(W*v[:,None,:]).transpose(0,2,1).reshape(-1,2)/d
    gram=vectors.conj()@vectors.T
    direct=lambda z:optical(X,v,W,z,C[0])[0]
    def calc(z):
        amp=np.exp(1j*z*freq)@vectors
        return 1-np.linalg.norm(amp)**2
    for z in (-11.,-.001,0.,pi/4,pi/2,1.e3):
        assert abs(calc(z)-direct(z))<1.e-9
    data=[]
    quadr=[]
    tests=[]
    for scale in (.001,.01,.10,.5,1.):
        full=(1-(np.exp(-scale*abs(freq[:,None]-freq[None,:]))*gram).sum()).real
        wrong=1-np.linalg.norm(np.exp(-scale*abs(freq))@vectors)**2
        def part(cut):
            g=atan(cut/scale)
            f=lambda t:calc(scale*np.tan(t))/pi
            answer,error=quad(f,-g,g,epsabs=2.e-13,epsrel=2.e-12,limit=2000,
                              points=np.linspace(-g,g,33))
            # On an out-of-range draw run the perfect baseline, retaining the trial.
            return answer,error,2*atan(scale/cut)/pi
        for cutoff in (1.,3.,10.,30.,100.,300.):
            f,err,tail=part(cutoff)
            assert f<=full+1.e-9 and full<=f+tail+1.e-9
            quadr.append(dict(scale=scale,cut=cutoff,miss=f,reported_error=err,
                              remainder=full-f,tail=tail))
            if cutoff==10.:
                data.append(dict(scale=scale,full=full,cut=10.,bounded=f,
                                 incorrect=wrong,tail=tail))
                if scale==s:
                    for bias in (.0002,.00001):
                        tests.append(dict(scale=scale,max_phase=cutoff,bias=bias,miss=f,
                                          separation_boundary=f/2,**choose(f,bias)))
    save('randomstrength-data',data)
    save('randomstrength-cuts',quadr)
    save('randomstrength-test',tests)


def envelope():
    # One-variable upper bound versus the available phase budget.
    rows=[]
    for t in np.geomspace(.001,.35,101):
        for c in (1.,1/sqrt(2)):
            a=t-s
            baseline=(1-exp(-a*c))/c
            loss=exp(s)*t/(1+t/(2*sqrt(2)))-s
            rows.append(dict(t=t,balance=c,ideal_motion=baseline,large=loss,
                             gap=a-baseline,promised=.1*a*a if t<=.1 else .02*t))
    save('randomstrength-envelope',rows)


if __name__=="__main__":
    moving()
    fault()
    envelope()
