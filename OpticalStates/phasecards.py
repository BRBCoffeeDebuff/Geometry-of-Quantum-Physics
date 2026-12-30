"""48Y. Independent angles reproduce totals and fail a timing correlation."""
import numpy as np
from math import pi,ceil,log
from itertools import product
from common import save


def compare():
    rng=np.random.default_rng(4825)
    rows=[]
    for m in [2,4,7]:
        z=rng.normal(size=(m,m))+1j*rng.normal(size=(m,m))
        z=z+z.T
        z/=np.linalg.norm(z)
        for d in [1,2,4,8]:
            for phi in [.0,.27,1.53]:
                for rho in [.37,1.]:
                    A=np.eye(m+d,m)/2
                    B=np.vstack([np.zeros((d,m)),np.eye(m)])/2*np.exp(1j*phi)
                    R=np.vstack([A+rho*B,np.sqrt(1-rho*rho)*B])
                    S=np.vstack([A-rho*B,-np.sqrt(1-rho*rho)*B])
                    law=np.array([np.linalg.norm(S@z@S.T)**2,2*np.linalg.norm(R@z@S.T)**2,
                                  np.linalg.norm(R@z@R.T)**2])
                    for N in [m+d,2*(m+d)+1]:
                        angle=np.arange(N)*2*pi/N
                        F=np.exp(1j*np.outer(angle,np.arange(m)))/np.sqrt(N)
                        p=abs(F@z@F.T)**2
                        a=(1+rho*np.cos(phi+d*angle))/2
                        alt=np.array([(1-a)@p@(1-a),2*a@p@(1-a),a@p@a])
                        err=max(abs(law-alt))
                        assert err<1.e-8
                        rows.append(dict(m=m,d=d,phi=phi,rho=rho,points=N,pp=law[2],
                                         pm=law[1],mm=law[0],error=err))
    save("phasecards-total",rows)


def parent():
    rows=[]
    for rho in [0.,.4,.5,.51,.9]:
        m=4
        for d in [1,2,4]:
            for phi in [0.,.37,1.44]:
                norm=np.zeros((m,m),complex)
                err=0.
                low=1.
                for t in range(m+d):
                    e=np.eye(m)[t] if t<m else np.zeros(m)
                    f=np.eye(m)[t-d] if t>=d else np.zeros(m)
                    obs=np.zeros((2,m,m),complex)
                    for theta in np.arange(5)*2*pi/5:
                        v=e+np.exp(-1j*theta)*f
                        H=np.outer(v,v.conj())/10
                        norm+=H
                        for j,s in enumerate([1,-1]):
                            p=(1+s*2*rho*np.cos(phi-theta))/2
                            obs[j]+=p*H
                            low=min(low,p)
                    for j,s in enumerate([1,-1]):
                        # pull back a count at this time from both marker channels
                        r=np.vstack([e+s*np.exp(1j*phi)*rho*f,
                                     s*np.exp(1j*phi)*np.sqrt(1-rho**2)*f])/2
                        err=max(err,abs(obs[j]-r.conj().T@r).max())
                assert err<1.e-8 and abs(norm-np.eye(m)).max()<1.e-8
                rows.append(dict(rho=rho,d=d,phase=phi,min_probability=low,error=err))
    save("phasecards-parent",rows)


def pulse(n,rho,phi):
    a=np.array([1.,np.exp(0j)*0])
    b=np.array([rho,np.sqrt(1-rho*rho)])*np.exp(1j*phi)
    prob=moment=0.
    for signs in product([1,-1],repeat=n):
        # The two alternatives have different temporal inputs.
        same=1.+0j
        cross=1.+0j
        for s in signs:
            same*=np.vdot(a,a)/4
            cross*=np.vdot(a,s*b)/4
        p=(same+cross).real
        prob+=p
        moment+=np.prod(signs)*p
    return prob,moment


def timing():
    rows=[]
    for n in range(1,8):
        for r in [.5,.55,.65,.75,.9,1.]:
            pts=np.array([pulse(n,r,j*pi/n) for j in range(2*n)])
            amp=np.mean(pts[:,1]*(-1)**np.arange(2*n))
            prob=np.mean(pts[:,0])
            bound=2.**(1-n)
            assert abs(amp-2**(-n)*r**n)<1.e-8 and abs(prob-2**(-n))<1.e-8
            rows.append(dict(n=n,rho=r,threshold=2**(1/n-1),mass=prob,moment=amp,
                             limit=prob*bound,score=.9**n*(amp-prob*bound)))
    save("phasecards-data",rows)
    rows=[]
    for phi in np.linspace(0,pi,65):
        p,v=pulse(2,.9,phi)
        # Uniform relative angles and a common sum equal to zero saturate the bound.
        independent=np.mean([np.cos(phi+t)*np.cos(phi-t) for t in np.arange(5)*2*pi/5])
        shared=sum(s*t*(1+s*t*.81*np.cos(2*phi))/4 for s,t in product([1,-1],repeat=2))
        assert abs(v-p*shared)<1.e-9 and abs(independent-.5*np.cos(2*phi))<1.e-9
        rows.append(dict(phi=phi,coherent=.81*v,independent=.81*p*independent,
                         shared=.81*p*shared,mixed=0.))
    save("phasecards-test",rows)
    q=.9**2/4*(.9**2-.5)
    N=ceil(2*log(100)/(q/2-.001)**2)
    save("phasecards-sample",[dict(signal=q,cut=q/2,N=N,
                                    risk=np.exp(-N*(q/2-.001)**2/2))])


if __name__=="__main__":
    compare()
    parent()
    timing()
