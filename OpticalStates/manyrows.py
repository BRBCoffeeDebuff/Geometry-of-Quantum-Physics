"""42H. A triple dark for every repeated one-pole setting, with full count laws."""
from itertools import combinations,product
from math import comb,pi,sqrt,ceil,exp,log
import numpy as np
from numpy.polynomial import Polynomial as Poly
from numpy.polynomial.legendre import legvander
from scipy.integrate import solve_ivp
from scipy.special import spherical_jn
from scipy.optimize import minimize
from spread import gl
from common import save

N=19
L=np.arange(N)
EFF=np.array([.7,.6,.65])
DARK=.001


def quad(n):
    x,w=gl(n)
    return x,legvander(x,N-1)*(w[:,None]*np.sqrt(L+.5))


def build(q,n):
    x,V=quad(n)
    h=Poly([1,0,-1])**8
    d=[h.deriv(i)(x) for i in range(2*q+1)]
    # Direct tensor quadrature from the three separate derivative differences.
    P=np.zeros((n,n,n))
    for i,j,k in product(range(q+1),repeat=3):
        c=(-1)**(i+j+k)*comb(q,i)*comb(q,j)*comb(q,k)
        P+=c*np.einsum('i,j,k->ijk',d[2*q-i-j],d[i+q-k],d[j+k])
    X=x[:,None,None]
    Y=x[None,:,None]
    Z=x[None,None,:]
    P*=(X-Y)*(X-Z)*(Y-Z)
    A=np.einsum('ia,jb,kc,ijk->abc',V,V,V,P,optimize=True)
    A/=np.linalg.norm(A)
    assert max(np.linalg.norm(A-A.swapaxes(0,k)) for k in [1,2])<1.e-10
    return A


def rows(t,a,b,n):
    x,V=quad(n)
    t,a,b=np.broadcast_arrays(t,a,b)
    return (1j*np.sqrt(b[...,None]/pi)*np.exp(-1j*t[...,None]*x)/
            (x-a[...,None]+1j*b[...,None]))@V


def time_rows(t,a,b,tol):
    def rhs(u,y):
        pulse=spherical_jn(L,abs(u))*np.where(u<0,(-1.)**L,1.)*(-1j)**L*np.sqrt((2*L+1)/pi)
        return -(b+1j*a)*y+sqrt(2*b)*pulse
    sol=solve_ivp(rhs,(t-26/b,t),np.zeros(N,complex),method="DOP853",rtol=tol,atol=.01*tol)
    assert sol.success
    return sol.y[:,-1]


def amp(A,r,s):
    if r.ndim==1:
        return (A@r)@r@s
    m=(r@A.reshape(N,-1)).reshape(-1,N,N)
    return np.einsum('ijk,ij,ik->i',m,r,s)


def value(A,p,n):
    t,a,b,c,d=p
    r=rows(t,a,b,n)
    s=rows(t,c,d,n)
    return abs(amp(A,r,s))**2


def search(A,B):
    rng=np.random.default_rng(4207)
    table=[]
    starts=[]
    for m in (256,1024,4096):
        p=rng.uniform([-10,-1.4,.12,-1.4,.12],[12,1.4,1.5,1.4,1.5],size=(m,5))
        t,a,b,c,d=p.T
        r=rows(t,a,b,144)
        s=rows(t,c,d,144)
        same=abs(amp(A,r,r))
        control=abs(amp(B,r,r))
        along=abs(amp(A,r,s))**2
        starts.extend(p[np.argsort(along)[-3:]])
        table.append(dict(n=m,common_amplitude=same.max(),control_probability=max(control)**2,
                          two_rows=max(along)))
    assert max(same)<1.e-7 and max(control)>.001
    save("manyrows-scan",table)
    best=0
    for start in starts:
        result=minimize(lambda p:-value(A,p,144),start,method="L-BFGS-B",
                        bounds=[(-10,12),(-1.4,1.4),(.12,1.5),(-1.4,1.4),(.12,1.5)],
                        options=dict(ftol=1.e-13,gtol=1.e-10))
        if -result.fun>best:
            best=-result.fun
            picked=result.x
    return np.round(picked,3)


def audit(A,B,p):
    t,a,b,c,d=p
    r=rows(t,a,b,320)
    s=rows(t,c,d,320)
    checks=[]
    for m,n,tol in [(16,16,1.e-6),(24,48,1.e-8),(32,192,1.e-11)]:
        u,v=rows(t,a,b,n),rows(t,c,d,n)
        y,z=time_rows(t,a,b,tol),time_rows(t,c,d,tol)
        x=build(3,m)
        checks.append(dict(shape=m,nodes=n,tolerance=tol,shape_error=np.linalg.norm(A-x),
                     common=abs(amp(x,u,u)),two_rows=abs(amp(x,u,v))**2,
                     time_error=max(np.linalg.norm(r-y),np.linalg.norm(s-z)),
                     probability_error=abs(abs(amp(A,y,z))**2-abs(amp(A,r,s))**2)))
    assert max(checks[-1][k] for k in ("shape_error","common","time_error","probability_error"))<1.e-7
    save("manyrows-grid",checks)
    grid=[]
    for nt,na in [(21,61),(61,61),(61,161),(181,161)]:
        ts=np.linspace(-10,12,nt)
        aa=np.linspace(-1.4,1.4,na)
        peak=0.
        for u in ts:
            h=rows(u,a,b,144)
            z=rows(u,aa,d,144)
            peak=max(peak,max(abs(z@((A@h)@h))**2))
        grid.append(dict(nt=nt,na=na,peak=peak))
    save("manyrows-refine",grid)
    save("manyrows-setting",[dict(t=t,offset1=a,decay1=b,offset2=c,decay2=d,common=abs(amp(A,r,r)),
                                  mixed=abs(amp(A,r,s))**2,broken=abs(amp(B,r,r))**2)])
    T=np.linspace(-10,12,221)
    Y,Z=rows(T,a,b,144),rows(T,c,d,144)
    save("manyrows-data",[dict(t=u,same=abs(amp(A,y,y))**2,different=abs(amp(A,y,z))**2,
                               broken=abs(amp(B,y,y))**2) for u,y,z in zip(T,Y,Z)])
    return r,s


def counts():
    # Enumerate all partitions into row multiplicities, and all allowable
    # anchor choices up to permutation within a group. Test the degree bound
    # on every usable derivative direction of the uncancelled polynomial.
    def partitions(n,m):
        if n==0:
            yield ()
        for k in range(1,min(n,m)+1):
            for rest in partitions(n-k,k):
                yield (k,)+rest
    rows=[]
    for n in range(2,13):
        groups=list(partitions(n,n))
        for common in (True,False):
            available=[]
            trials=0
            for pattern in groups:
                start=np.cumsum([0]+list(pattern[:-1]))
                labels=np.repeat(np.arange(len(pattern)),pattern)
                unused=[i for i in range(n) if i not in start]
                directions=[(i,j) for i,j in combinations(unused,2) if common or labels[i]==labels[j]]
                if not directions:
                    available.append(len(pattern))
                else:
                    remaining=[(a,b) for a,b in combinations(range(n),2)
                               if not (a in start and labels[a]==labels[b])]
                    for i,j in directions:
                        degree=sum(bool({i,j}&{a,b}) for a,b in remaining)
                        assert degree==2*n-5 and degree<2*n-3
                        trials+=1
            least=min(available)
            assert least==(n-1 if common else (n+1)//2)
            rows.append(dict(n=n,clock="common" if common else "separate",patterns=len(groups),
                             tested_directions=trials,first_not_excluded=least))
    save("manyrows-counts",rows)


def spectrum(A,E):
    # Effect E repeated in 1, 2 or 3 slots of the same triple.
    vec=A.astype(complex)
    vals=[1.]
    for k in range(3):
        vec=np.moveaxis(np.tensordot(E,vec,axes=(1,k)),0,k)
        vals.append(np.vdot(A,vec).real)
    return vals


def sectors(A,E):
    x=spectrum(A,E)
    ans=[]
    for k in range(4):
        p=np.zeros(4)
        for j in range(k+1):
            for i in range(j+1):
                p[i]+=x[j]*comb(k,j)*comb(j,i)*(-1)**(j-i)
        ans.append(p)
    return np.array(ans)


def clicks(A,r,s):
    codes=np.arange(8)
    weights=np.array([[1,0,3,0],[0,3,0,1]])/4
    F=np.eye(N)
    one=np.outer(r.conj(),r)
    other=np.outer(s.conj(),s)
    data=[]
    tests=[]
    occup=[]
    for label,arms in [("direct",[F,F,F]),("same",[one,one,one]),("different",[one,one,other])]:
        probs=weights@sectors(A,sum(arms)/3)
        assert min(probs.ravel())>-1.e-10 and max(abs(probs.sum(axis=1)-1))<1.e-10
        for j,name in enumerate(["even","odd"]):
            occup.append(dict(receiver=label,source=name,**{"p"+str(i):v for i,v in enumerate(probs[j])}))
        silent=np.zeros((8,2))
        for code in codes:
            bits=np.array(list(map(int,f"{code:03b}")))
            E=sum(x*e*H for x,e,H in zip(bits,EFF,arms))/3
            silent[code]=(weights@sectors(A,E)[:,0])*(1-DARK)**sum(bits)
        totals=[]
        for j,name in enumerate(["even","odd"]):
            score=0.
            mass=0.
            out={}
            for code in codes:
                b=f"{code:03b}"
                p=sum((-1)**int(k).bit_count()*silent[(7-code)|k,j] for k in codes if k&code==k)
                assert p>-1.e-10
                out["p"+b]=p
                score+=p*np.prod([int(x)-DARK for x in b])
                mass+=p
            assert abs(mass-1.)<1.e-10
            data.append(dict(receiver=label,source=name,**out,score=score))
            totals.append(score)
        mu=(1-DARK)**3*np.prod(EFF)/18*(
             1 if label=="direct" else abs(amp(A,r,r if label=="same" else s))**2)
        assert max(abs(np.array(totals)-[0,mu]))<1.e-10
        span=(1-DARK)**2
        def kl(u,v):
            x=DARK+u/span
            y=DARK+v/span
            return x*log(x/y)+(1-x)*log((1-x)/(1-y))
        e=min(kl(mu/2,1.e-5),kl(mu/2,mu-1.e-5)) if mu>2.e-5 else 0
        n=ceil(log(100)/e) if e else 0
        tests.append(dict(receiver=label,gap=mu,midpoint=mu/2,n=n if n else "",risk=exp(-n*e) if n else ""))
    save("manyrows-clicks",data)
    save("manyrows-occupancy",occup)
    save("manyrows-test",tests)


if __name__=="__main__":
    counts()
    A=build(3,40)
    B=build(1,40)
    p=search(A,B)
    clicks(A,*audit(A,B,p))
