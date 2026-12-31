"""45R. Project three local probes away from the vacuum and test the dark-rate error."""
from math import exp, sqrt, log, pi
import numpy as np
from scipy.optimize import brentq
from scipy.special import rel_entr
from scipy.stats import poisson
from halfway import floor,ceiling,DIST
from common import save


def geom(mu):
    x,y=exp(-mu/2),exp(-mu/4)
    A,H=1-x*x,1-y*y
    s=exp(-mu*DIST)
    z=(sqrt(s)-x*y)**2/(A*H)
    return x,y,A,H,s,z


def lower(r,d,X=.151,Y=.389,A=.9785,H=.849):
    z=max(0,sqrt(r)-X*sqrt(d))**2/A
    root=H*sqrt(max(0,2*z-1.393347)/2.4)
    return max(0,root-2*Y*sqrt(d))**2


def photons(mu,n):
    f,h=[np.sqrt(poisson.pmf(np.arange(1,n+1),m)) for m in (mu,mu/2)]
    return (f@h)**2/(f@f)/(h@h)


def limits():
    boundary=brentq(lambda mu:geom(mu)[-1]-.75,3,5)
    out=[]
    grid=[]
    for mu in (1.,2.,3.,-log(.75)/DIST,3.6,3.79,3.8,3.81,boundary,4.,10.):
        x,y,A,H,s,z=geom(mu)
        for n in (8,16,32,64):
            z0=photons(mu,n)
            grid.append(dict(mu=mu,n=n,tail=poisson.sf(n,mu),reduced=z0,error=abs(z-z0)))
        assert abs(z0-z)<1.e-10
        out.append(dict(mu=mu,x=x,y=y,A=A,H=H,s=s,reduced=z,
                        raw_classical=floor(1.6,s),
                        dark_classical=H*H*floor(1.6/A,z) if A>=.8 else "",
                        zero_ceiling=A*(2-z),
                        line=lower(.8,0,x,y,A,H) if A>=.8 and z>=.75-1.e-12 else ""))
    save("vacuumtest-data",out)
    save("vacuumtest-expansion",grid)
    s=geom(3.8)[4]
    S=ceiling(.61,s)+ceiling(.115,s)
    assert S>1.601 and .61*.115<lower(.8,0)
    # Synthetic triple. Realize equality using rank-one effects in the complement.
    x,y=.1,.45
    A,H=1-x*x,1-y*y
    f=np.array([x,sqrt(.75*A),sqrt(.25*A)])
    h=np.array([y,sqrt(H),0])
    V=np.array([1,0,0])
    c=floor(1.6,.75)
    from halfway import point
    p,q,_=point(c,.75)
    l,r=[np.array([0,sqrt(t),sqrt(1-t)]) for t in (p,q)]
    assert abs((l@f)**2+(r@f)**2-A*1.6)<1.e-9
    assert abs((l@h)**2*(r@h)**2-H*H*c)<1.e-9
    assert l@V==r@V==0
    save("vacuumtest-controls",[
        dict(case="raw_no_dark_constraint",r=S/2,c=.61*.115),
        dict(case="thin_to_target",r=.8,c=.61*.115*1.6/S),
        dict(case="synthetic_exact",r=A*.8,c=H*H*c),
        dict(case="setting_label",r=1.,c=0.)])


def check():
    rng=np.random.default_rng(4518)
    out=[]
    for n,m in ((1,1),(2,3),(5,4)):
        for eps in (0.,.017,.18):
            w=-1
            gap=0
            for _ in range(90):
                def complex_matrix(a,b):
                    return rng.normal(size=(a,b))+1j*rng.normal(size=(a,b))
                def detector(M):
                    W=complex_matrix(3*M,M)
                    W[:M,:]*=eps
                    return np.linalg.qr(W)[0].conj().T
                L,R=detector(n),detector(m)
                psi=complex_matrix(n,m)
                psi/=np.linalg.norm(psi)
                s=rng.uniform(.75,1)
                x,y=rng.uniform(0,.8,size=2)
                A,H=1-x*x,1-y*y
                phase=np.exp(2j*pi*rng.random(3))
                V=np.array([1.,0.,0.])
                h0=np.array([0.,1.,0.])
                f0=np.array([0.,sqrt(s),phase[0]*sqrt(1-s)])
                f,h=phase[1]*x*V+sqrt(A)*f0,phase[2]*y*V+sqrt(H)*h0
                # Joint amplitude matrix on a pure bipartite memory.
                def col(M,u):
                    return M@np.kron(u[:,None],np.eye(len(M)))
                def prob(u,v):
                    return np.linalg.norm(col(L,u)@psi@col(R,v).T)**2
                def avg(u):
                    return (np.linalg.norm(col(L,u)@psi)**2+np.linalg.norm(psi@col(R,u).T)**2)/2
                d,t,z=avg(V),avg(f),prob(h,h)
                if not eps:
                    gap=max(gap,abs(t-A*avg(f0)),abs(z-H*H*prob(h0,h0)))
                w=max(w,lower(t,d,x,y,A,H)-z)
            assert gap<1.e-10 and w<1.e-9
            out.append(dict(left=n,right=m,eps=eps,draws=90,max_lower_minus_actual=w,
                            projection_error=gap if not eps else ""))
    save("vacuumtest-matrices",out)
    rows=[]
    for d in (0.,1.e-8,1.e-6,.0002,.001,.002,.005,.0083,.01,.02,.04):
        z=np.array([sqrt(d),sqrt(1-d)])
        p=(z@np.array([1.,1.])/sqrt(2))**2
        assert abs(p-.5-sqrt(d*(1-d)))<1.e-12
        rows.append(dict(dark=d,single=p,excess=p-.5,floor=lower(.8,d)))
    save("vacuumtest-dark",rows)


def trial():
    def kl(p,q):
        return rel_entr(p,q)+rel_entr(1-p,1-q)
    out=[]
    assert lower(.769,.0083)>.01596
    for n in (2500,5000,5200,5500):
        size=[exp(-2*n*kl(.784,.771)),exp(-2*n*kl(.004,.0063)),
              exp(-n*kl(.0093,.01396))]
        miss=[exp(-2*n*kl(.784,.79804)),exp(-2*n*kl(.004,.0022)),
              exp(-n*kl(.0093,.00536))]
        out.append(dict(n=n,total=3*n,bright=size[0],dark=size[1],both=size[2],risk=max(size),
                        miss_bright=miss[0],miss_dark=miss[1],miss_both=miss[2],miss=sum(miss)))
    assert out[-2]["risk"]<.01 and out[-2]["miss"]<.01
    save("vacuumtest-test",out)


if __name__=="__main__":
    limits()
    check()
    trial()
