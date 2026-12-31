"""46K. Two return intensities on a plane inside a larger capture device."""
from math import pi,sqrt,cos,sin
import numpy as np
from scipy.linalg import expm
from scipy.stats import beta,binom,wasserstein_distance
from common import save


def limits(e,d):
    L=2*(sqrt(e)+sqrt(d))
    if e+L**2>=1:
        return L,1.
    slack=(1-sqrt(1-e-L**2))/2
    return L,min(1.,slack+L*sqrt(.25+pi**-2)+sqrt(e)/2)


def plane(V,x):
    # Full retrieval including directions outside the incident two-plane.
    h=V.conj().T@np.diag(x)@V
    U=expm(1j*pi*h)
    z=U[:2,:2]
    e=max(0.,1-abs(z[0,0])**2)
    d=abs(z.sum()/2)**2
    return U,e,d,int(z[0,0].real<0)


def inspect(V,x,N):
    U,e,d,swap=plane(V,x)
    L,bound=limits(e,d)
    most=mass=avg=int_error=0.
    for k in range(N+1):
        for phi in np.arange(2*N)*pi/N:
            w=np.array([sqrt(1-k/N),sqrt(k/N)*np.exp(1j*phi)])
            probs=abs(V[:,:2]@w)**2
            target=abs(w[1-swap])**2
            echo=abs(np.vdot(w,U[:2,:2]@w))**2
            int_error=max(int_error,abs(echo-abs(probs@np.exp(1j*pi*x))**2))
            most=max(most,wasserstein_distance(x,[0.,1.],probs,[1-target,target]))
            mass=max(mass,probs@((x>=.25)&(x<=.75)))
            avg=max(avg,abs(probs@x-target))
    assert int_error<1.e-9 and most<=bound+1.e-9 and avg<=most+1.e-9
    assert mass<=L/sin(pi/4)+1.e-9
    return dict(bright_miss=e,dark_return=d,swap=swap,law_limit=bound,worst_law=most,
                worst_mean=avg,interior=mass,interior_limit=min(1.,L/sin(pi/4)),error=int_error)


def sweep():
    rows=[]
    for q in np.geomspace(.0002,.24,91):
        for kind in ('short','rotate'):
            if kind=='short':
                V=np.eye(2)
                x=np.array([0.,1-q])
                exact=q
            else:
                V=np.array([[cos(q),1j*sin(q)],[1j*sin(q),cos(q)]])
                x=np.array([0.,1.])
                exact=sin(q)
            _,e,d,_=plane(V,x)
            worst=np.linalg.norm(V.conj().T@np.diag(x)@V-np.diag([0.,1.]),ord=2)
            assert abs(worst-exact)<1.e-10
            rows.append(dict(model=kind,q=q,bad=max(e,d),exact_error=exact,
                             numeric=worst,limit=limits(e,d)[1]))
    save("twoecho-data",rows)


def trials():
    gen=np.random.default_rng(4611)
    rows=[]
    for size in (2,3,5,17):
        X=np.linspace(0.,1.,size)
        X[[1,-1]]=X[[-1,1]]
        K=gen.normal(size=(size,size))+1j*gen.normal(size=(size,size))
        K=(K-K.conj().T)/np.linalg.norm(K-K.conj().T,ord=2)
        for q in (0.,.009,.045,.12):
            V=expm(q*K)
            for swap in (0,1):
                if swap:
                    V=V[:,[1,0]+list(range(2,size))]
                for N in (4,10,20):
                    rows.append(dict(dim=size,perturb=q,grid=N,**inspect(V,X,N)))
    save("twoecho-grid",rows)


def controls():
    rows=[]
    a=np.eye(2)
    plus=np.ones(2)/sqrt(2)
    # Balanced input has support only at the two endpoints, while the
    # orthogonal balanced input puts everything at the middle level.
    hidden=np.array([[1/sqrt(2),-1/sqrt(2),0.],
                     [.5,.5,1/sqrt(2)],[.5,.5,-1/sqrt(2)]])
    S=np.diag([1.,-1.])
    for key,x,V,D in [
        ('matched',[0.,1.],a,a),
        ('reverse',[1.,0.],a,a),
        ('no_cap',[.5,1.5],a,a),
        ('bad_retrieval',[.5,.5],a,S),
        ('no_dark',[.5,.5],a,a),
        ('no_bright',[0.,1.],np.array([[1.,1j],[1j,1.]])/sqrt(2),a),
        ('dark_only_hidden',[.5,0.,1.],hidden,np.eye(3))]:
        x=np.array(x)
        W=V.conj().T@np.diag(np.exp(1j*pi*x))@V
        assert np.linalg.norm(V.conj().T@V-np.eye(len(x)))<1.e-10
        U=(D@W)[:2,:2]
        bright=abs(U[0,0])**2
        dark=abs(plus@U@plus)**2
        if key in ('matched','reverse','no_cap','bad_retrieval'):
            assert abs(bright-1)+dark<1.e-10
        if key.startswith('dark_only') or key=='no_bright':
            assert dark<1.e-10
        rows.append(dict(control=key,bright=bright,dark=dark,
                         mean_A=x@abs(V[:,0])**2,mean_B=x@abs(V[:,1])**2,
                         partial_A=((x>0)&(x<1))@abs(V[:,0])**2))
    save("twoecho-control",rows)


def decision():
    n=10000
    u=beta.ppf(.995,3,n-2)
    L,bound=limits(u+.0004,u+.0004)
    save("twoecho-test",[dict(n=n,cut=2,observed_limit=u,true_limit=u+.0004,
               law_error=bound,interior=L/sin(pi/4),true_bad_rate=r,
               both_pass=binom.cdf(2,n,r)**2) for r in [0.,.00005,.0001,.0004,.001]])


if __name__=="__main__":
    sweep()
    controls()
    trials()
    decision()
