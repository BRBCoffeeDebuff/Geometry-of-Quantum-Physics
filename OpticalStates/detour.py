"""41O. Compare closest and fastest starts for a three-fermion W wave."""
from itertools import combinations
from math import acos,asin,sqrt,cos,sin,pi,log,ceil,exp
import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq,differential_evolution
from common import save

triples=list(combinations(range(6),3))
R=np.eye(20)[0]
U=acos(1/sqrt(3))
d0=acos(2/3)
B=sqrt(2)/3


def wedge(V):
    return np.linalg.det(V[np.array(triples)])


def hop(i,j):
    out=np.zeros((20,20))
    for k,t in enumerate(triples):
        if j not in t:
            continue
        rest=list(t)
        sign=(-1)**rest.index(j)
        rest.remove(j)
        if i in rest:
            continue
        dest=sorted(rest+[i])
        out[triples.index(tuple(dest)),k]=sign*(-1)**dest.index(i)
    return out


def ray(v,w):
    return acos(min(1.,abs(np.vdot(v,w))))


def penalty(t):
    if abs(t)<.01:
        return 3/t**2/(1-t*t/5+2*t**4/105-t**6/945)
    return t/(t/2-sin(2*t)/4)


def bound(t,d=d0,b=B):
    # Necessary angle from a reached state back to the target.
    if t==0.:
        return d
    def residual(angle):
        return max(0.,d-angle)**2+penalty(t)*sin(max(0.,asin(b)-angle))**2-t*t
    if residual(0.)<=0:
        return 0.
    return brentq(residual,0.,max(d,asin(b)),xtol=1.e-14)


def lower(d,b):
    if b<1.e-12:
        return d
    f=lambda t:t*t-d*d-penalty(t)*b*b
    if f(pi/2)<=0:
        return pi/2
    return brentq(f,1.e-5,pi/2)


def rk(H,start,T,N):
    y=start.astype(complex)
    G=-1j*T/N*H
    for _ in range(N):
        a=G@y
        b=G@(y+a/2)
        c=G@(y+b/2)
        d=G@(y+c)
        y+=(a+2*b+2*c+d)/6
    return y


def normalize(H):
    e=np.linalg.eigvalsh(H)[[0,-1]]
    return (H-np.eye(len(H))*e.mean())/((e[1]-e[0])/2)


def setup():
    E=[hop(i+3,i) for i in range(3)]
    D=E[0]@R
    V=(E[1]+E[2])@R/sqrt(2)
    W=(E[0]+E[1]+E[2])@R/sqrt(3)
    M=(E[1]+E[2])@E[0].T/sqrt(2)
    G=1j*(M-M.T)
    assert np.linalg.norm(G-normalize(G))<1.e-12
    I=np.eye(3)
    A=wedge(np.vstack((sqrt(2/3)*I,I/sqrt(3))))
    C=wedge(np.vstack((-I/sqrt(3),sqrt(2/3)*I)))
    perp=(W-2*A/3)/sin(d0)
    shortcut=1j*(np.outer(perp,A)-np.outer(A,perp))
    assert np.linalg.norm(shortcut-normalize(shortcut))<1.e-12
    assert abs(abs(C@W)-B)<1.e-11
    return D,V,W,G,A,C,perp,shortcut


def exploratory():
    def f(t):
        c,s=np.cos(t[:3]),np.sin(t[:3])
        u=s*np.roll(c,1)*np.roll(c,2)
        v=c*np.roll(s,1)*np.roll(s,2)
        z=np.exp(1j*np.r_[0,t[3:5]])
        return abs(u@z)**2-abs(v@z)**2
    out=[]
    for q in (0,1):
        res=differential_evolution(lambda t:-f(t),[(0,pi/2)]*3+[(-pi*q,pi*q)]*2,
                                    seed=4117,tol=1.e-10)
        out.append(dict(phases=q,maximum=-res.fun,n=res.nfev,
                         **{f"x{i}":x for i,x in enumerate(res.x)}))
    save("detour-search",out)


def cases():
    D,V,W,G,A,C,perp,shortcut=setup()
    rows=[]
    tests=[]
    for T in np.unique(np.r_[np.linspace(0,1.24,125),U,d0,lower(d0,B)]):
        y=expm(-1j*T*G)@D
        z=expm(-1j*min(T,d0)*shortcut)@A
        err=max(np.linalg.norm(y-D*cos(T)-V*sin(T)),
                np.linalg.norm(z-A*cos(min(T,d0))-perp*sin(min(T,d0))))
        assert err<1.e-9
        rows.append(dict(cost=T,swap=abs(W@y)**2,unrestricted=abs(W@z)**2,
                closest_cap=cos(bound(T))**2,cap_angle=bound(T),error=err))
    save("detour-data",rows)
    for name,H,start,O,t in [("exchange",G,D,np.eye(20)[::-1]@D,U),
                              ("shortcut",shortcut,A,C,d0)]:
        exact=expm(-1j*t*H)@start
        e=np.linalg.eigvalsh(H)
        for sub in [1,2,4,8,16,32,64,128]:
            result=rk(H,start,t,sub)
            err=np.linalg.norm(result-exact)
            tests.append(dict(case=name,n=sub,minimum=e[0],maximum=e[-1],
                             forbidden=abs(O@H@start),cost=t,error=err,norm=np.linalg.norm(result),
                             exact_fidelity=abs(W@exact)**2))
        assert err<1.e-8 and np.linalg.norm(exact-W)<1.e-9
    save("detour-grid",tests)
    starts=[]
    I=np.eye(3)
    for x in sorted(set([0.,1/3,1.]+list(np.linspace(.01,.99,99)))):
        v=wedge(np.vstack((sqrt(1-x)*I,sqrt(x)*I)))
        w=wedge(np.vstack((-sqrt(x)*I,sqrt(1-x)*I)))
        a,b=abs(v@W),abs(w@W)
        starts.append(dict(promotion=x,fidelity=a*a,complement=b*b,angle=acos(a),
                           minimum_bound=lower(acos(a),b),cap_at_swap=cos(bound(U,acos(a),b))**2))
    save("detour-starts",starts)
    eta=bound(U)
    gap=sin(eta)**2
    n=ceil(log(100)/(2*(.4*gap)**2))
    cut=1-gap/2
    save("detour-test",[dict(unrestricted=d0,swap=U,closest_bound=lower(d0,B),
        extra=lower(d0,B)/U-1,coefficient=penalty(U),angle=eta,cap=1-gap,gap=gap,
        midpoint=cut,bias=gap/10,n=n,cut=int(n*cut)+1,risk=exp(-2*n*(.4*gap)**2),
        previous=exp(-2*(n-1)*(.4*gap)**2))])


def random_checks():
    rng=np.random.default_rng(4118)
    W=setup()[2]
    def complex_sample(m,n):
        return rng.normal(size=(m,n))+1j*rng.normal(size=(m,n))
    def random_h():
        p=list(combinations(range(6),2))
        # Construct pair annihilation maps from three occupied modes to one.
        L=np.zeros((15,6,20))
        for u,(i,j) in enumerate(p):
            for k,t in enumerate(triples):
                if i in t and j in t:
                    m=(set(t)-{i,j}).pop()
                    L[u,m,k]=(-1)**(t.index(i)+t.index(j)-1)
        Z=complex_sample(15,15)
        Y=complex_sample(6,6)
        raw=np.einsum("ump,uv,vmq->pq",L,Z,L,optimize=True)
        raw+=sum(Y[i,j]*hop(i,j) for i in range(6) for j in range(6))
        return normalize(raw+raw.conj().T)
    controls=[random_h() for _ in range(27)]
    rows=[]
    for run in range(225):
        Q=np.linalg.qr(complex_sample(6,6))[0]
        v,w=wedge(Q[:,:3]),wedge(Q[:,3:])
        a,b=abs(v.conj()@W),abs(w.conj()@W)
        X,Y=Q[:3,:3],Q[3:,:3]
        Z=np.linalg.solve(X.T,Y.T).T
        e=(np.trace(Z)**2-np.trace(Z@Z))/2
        g=abs(np.linalg.det(X))/sqrt(3)
        algebra=max(abs(a-abs(np.trace(Z))*g),abs(b-abs(e)*g),a*a-b*b-1/3)
        assert algebra<1.e-9
        total=rng.uniform(.06,1.55)
        times=rng.dirichlet(np.ones(4))*total
        y=v.copy()
        z=v.copy()
        gap=defect=0.
        for idx,t in zip(rng.choice(len(controls),size=4,replace=False),times):
            H=controls[idx]
            gap=max(gap,abs(np.vdot(w,H@v)))
            y=expm(-1j*t*H)@y
            z=rk(H,z,t,64)
        defect=np.linalg.norm(y-z)
        d=ray(y,v)
        last=abs(np.vdot(w,y))
        slack=total**2-d*d-penalty(total)*last**2
        assert max(-slack,gap)<1.e-9 and defect<1.e-8
        rows.append(dict(run=run,A=a,B=b,slater_slack=1/3-a*a+b*b,algebra=algebra,
             T=total,angle=d,complement=last,speed_slack=slack,forbidden=gap,step_error=defect))
    save("detour-controls",rows)


if __name__=="__main__":
    exploratory()
    cases()
    random_checks()
