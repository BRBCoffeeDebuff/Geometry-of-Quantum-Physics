"""Two-mode and continuous inputs for the energy budget test."""
from math import ceil, exp, log, pi, sqrt
import numpy as np
from scipy.integrate import quad,solve_ivp
from common import save
from tones import system,ground
from ladder import matrices


def modes():
    rows=[]
    x=(.5,.5)
    for k in (3,5,7,9,12,16):
        s=system(k,2.,"ordinary")
        levels,B,C=s[:3]
        gx=ground(s,*x,2.)[2]
        for y in ((.5,-.5),(.5,.5j),(.17-.43j,.2+.68j)):
            gy=ground(s,*y,2.)[2]
            for u in (0.,.7,4.):
                w=np.exp(-u*levels)*gy
                M=np.vdot(gx,w)
                P=np.vdot(gx,levels*w)
                Q=np.vdot(B.T@gx,B.T@w)+2*np.vdot(C.T@gx,C.T@w)
                cross=sum(a.conjugate()*b*np.exp(-j*u) for j,(a,b)
                          in enumerate(zip(x,y),1))
                Cuv=sum(j*a.conjugate()*b*np.exp(-j*u) for j,(a,b)
                          in enumerate(zip(x,y),1))
                ref=np.exp(cross-.5*sum(abs(b)**2+abs(a)**2 for a,b in zip(x,y)))
                err=max(abs(P-Q),abs(P-Cuv*M),abs(M-ref))
                if k==16:
                    assert err<1e-8
                rows.append(dict(k=k,y1=y[0],y2=y[1],u=u,real=M.real,imag=M.imag,
                              energy_identity=abs(P-Q),derivative_err=abs(P-Cuv*M),
                              overlap_err=abs(M-ref)))
    save("budget-modes",rows)


def tests():
    rows=[]
    for case in ("usual","weak","fold"):
        N,B=matrices("fold" if case=="fold" else "usual",30)
        if case=="weak":
            B*=.8
        defect=np.diag(N)-B@B.T
        floor=np.linalg.eigvalsh(defect)[0]
        for r in (0.,.5,1.):
            d,V=np.linalg.eigh(np.diag(N)-r*(B+B.T))
            g=V[:,0]
            energy=np.vdot(g,N*g).real
            weight=np.linalg.norm(B.T@g)**2
            residual=np.linalg.norm(B.T@g-r*g)**2
            slack=energy-weight
            assert abs(d[0]+r*r-slack-residual)<1e-10
            rows.append(dict(case=case,r=r,e=d[0],cost_err=d[0]+r*r,energy=energy,
                        W2=weight,slack=slack,residual=residual,least_slack=floor))
            if r==.5:
                if case=="weak":
                    assert floor>-1e-10 and d[0]+r*r>.05
                if case=="fold":
                    assert slack<-.03 and floor<-.1 and abs(d[0]+r*r)<1e-9
    save("budget-controls",rows)


def pulse():
    # Lebesgue measure d omega, omega positive. Cross quadrature first,
    # followed by the real free-energy ODE integrated independently.
    rows=[]
    for scale in ("range","spacing"):
        for j in range(7):
            step=2**(-8-j) if scale=="spacing" else 2**-14
            L=24 if scale=="spacing" else (2,4,6,8,12,16,24)[j]
            w=(np.arange(round(L/step))+.5)*step
            p=4*w*np.exp(-2*w)*step
            A=np.sum(p)
            E=np.sum(p*w)
            for t,u in ((0.,0.),(1.,0.),(1.,.7),(.33,3.)):
                K=np.exp(-A+np.sum(p*np.exp(-(u+1j*t)*w)))
                ref=np.exp(-1+4/(2+u+1j*t)**2)
                rows.append(dict(axis=scale,L=L,step=step,t=t,u=u,action=A,energy=E,
                            prob=abs(K)**2,analytic=abs(ref)**2,error=abs(K-ref)))
                if j==6:
                    assert max(abs(E-1),abs(A-1),abs(K-ref))<1e-8
    save("budget-band",rows)
    rows=[]
    for t in (0.,.33,1.,2.):
        C=lambda u:8/(2+u+1j*t)**3
        for U in (4.,12.,48.,512.,32768.):
            # Vacuum at infinite depth. Start instead at U, preserving the error.
            sol=solve_ivp(lambda u,M:-C(u)*M,(U,0.),[complex(exp(-1))],
                          method="DOP853",atol=2e-14,rtol=2e-12)
            assert sol.success
            K=sol.y[0,-1]
            ref=np.exp(-1+4/(2+1j*t)**2)
            rows.append(dict(t=t,U=U,real=K.real,imag=K.imag,analytic_real=ref.real,
                         analytic_imag=ref.imag,error=abs(K-ref),prob=abs(K)**2))
        assert abs(K-ref)<1e-8
    save("budget-depth",rows)
    # Independent time-axis consistency for the real wave.
    v=lambda t:2/sqrt(pi)*(1-t*t)/(1+t*t)**2
    integral=lambda f:quad(f,-np.inf,np.inf,epsabs=1e-12,epsrel=1e-12)[0]
    energy=integral(lambda t:v(t)**2)
    area=integral(v)
    assert abs(energy-1)<1e-10 and abs(area)<1e-10
    rows=[]
    for t in (0.,.33,1.,2.):
        check=integral(lambda s:v(s)*v(s+t))
        assert abs(check-(8/(2+1j*t)**3).real)<1e-10
        K=np.exp(-1+4/(2+1j*t)**2)
        rows.append(dict(t=t,area=area,energy=energy,correlation=check,
                    action_distance2=2*(1-(4/(2+1j*t)**2).real),
                    real=K.real,imag=K.imag,probability=abs(K)**2))
    save("budget-data",rows)


def soft():
    rows=[]
    for w in (1.,.1,.01,.001,1e-6,1e-9):
        rows.append(dict(omega=w,action=1.,force=sqrt(w),energy=w,
                    vacuum_cost_error=w,vacuum_prob=1.,expected=exp(-1)))
    save("budget-soft",rows)
    alpha=.01
    bias=.005
    allowance=.02
    n=ceil(log(2/alpha)/(2*(allowance-bias)**2))
    save("budget-test",[dict(t=1.,p=exp(-1.04),bias=bias,allowance=allowance,n=n,
           risk=2*exp(-2*n*(allowance-bias)**2))])


if __name__=="__main__":
    modes()
    tests()
    pulse()
    soft()
