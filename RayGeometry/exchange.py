"""A single extra level in a two-mode lowering model. All energies in one step."""
from math import factorial,pi,exp,sin,sqrt,ceil,log
import numpy as np
from scipy.linalg import expm,eigh
from scipy.integrate import solve_ivp
from scipy.stats import poisson
from common import save


def basis(N):
    return [(a,n-a,0) for n in range(N+1) for a in range(n+1)]+([(1,1,1)] if N>=2 else [])


def lowering(B,lam):
    ops=np.zeros((2,len(B),len(B)))
    index={s:j for j,s in enumerate(B)}
    for j,(a,b,h) in enumerate(B):
        if a:
            ops[0,index[0,b,0] if h else index[a-1,b,0],j]=lam if h else sqrt(a)
        if b:
            ops[1,index[a,0,0] if h else index[a,b-1,0],j]=-lam if h else sqrt(b)
    return ops


def source_checks():
    data=[]
    for n in (2,4,8,12,16,20):
        B=basis(n)
        D=np.array([a+b for a,b,h in B],float)
        H=np.diag(D)
        for lam in (0.,.4,1.,1.1):
            U,V=lowering(B,lam)
            L=H-U.T@U-V.T@V
            lo=eigh(L,eigvals_only=True)[0]
            cov=max(np.max(abs(H@W-W@H+W)) for W in (U,V))
            if lam<=1:
                assert lo>=-1e-10 and cov<1e-10
            for x,y in ((0.,0.),(.5,.5j),(1.,1.)):
                cost=abs(x)**2+abs(y)**2
                wave=np.array([x**a*y**b/sqrt(factorial(a)*factorial(b)) if h==0 else 0.
                               for a,b,h in B],complex)
                wave/=np.linalg.norm(wave)
                F=x*U.T+y*V.T
                drive=H-F-F.conj().T
                E,Z=eigh(drive,subset_by_index=[0,1])
                data.append(dict(cut=n,lam=lam,x=abs(x),y=abs(y),budget_min=lo,cov=cov,
                         ground=E[0],gap=E[1]-E[0],error=abs(E[0]+cost),
                         hidden=abs(Z[-1,0])**2,match=abs(np.vdot(wave,Z[:,0]))**2,
                         comm=np.linalg.norm(U@V-V@U)))
                if n>=20 and lam<=1:
                    assert abs(E[0]+cost)<1e-9
    save("exchange-static",data)


def five(a,b,lam):
    # Starting from one in each source mode, parity separates 3 and 2 states.
    L=np.array([[a,a*lam,b],[b,-b*lam,a]])
    H=np.zeros((5,5))
    H[3:,:3]=L
    H[:3,3:]=L.T
    return H


def counts(z):
    p=abs(z)**2
    return dict(zero=p[0]+p[1],one=p[3]+p[4],two=p[2],hidden=p[1],
                stored=p[3]+p[4]+2*p[2],remaining=2*(p[0]+p[1])+p[3]+p[4])


def prediction(a,b,lam):
    if lam==0.:
        x,y=sin(a)**2,sin(b)**2
        return np.array([(1-x)*(1-y),x+y-2*x*y,x*y])
    if lam==1.:
        r=a*a+b*b
        if r==0:
            return np.array([1.,0.,0.])
        p=4*a*a*b*b/r**2*sin(sqrt(r/2))**4
        q=sin(sqrt(2*r))**2/2
        return np.array([1-p-q,q,p])


def comparison():
    rows=[]
    curve=[]
    refine=[]
    for a,b in [(pi/2,3*pi/2),(pi/2,pi/2),(pi/2,0.),(pi/2,pi),(pi/4,pi/4),
                (.99*pi/2,2.97*pi/2),(pi/2,1.03*pi/2)]:
        for lam in (0.,.25,.5,.75,1.):
            H=five(a,b,lam)
            z=expm(-1j*H)[:,0]
            r=counts(z)
            assert abs(r["stored"]+r["remaining"]-2)<1e-10
            if lam in (0.,1.):
                assert np.max(abs(prediction(a,b,lam)-list(r.values())[:3]))<1e-10
            rows.append(dict(a_pi=a/pi,b_pi=b/pi,lam=lam,**r))
    for t in np.linspace(0,pi,361):
        for lam in (0.,.5,1.):
            curve.append(dict(a_pi=t/pi,b_pi=3*t/pi,lam=lam,**counts(expm(-1j*five(t,3*t,lam))[:,0])))
    # Independent evolution on the entire product, using truncated raising/lowering.
    B=basis(2)
    N=len(B)
    mem=lowering(B,0.)[:,:-1,:-1]
    free=np.array([a+b for a,b,h in B])
    total=(free[:,None]+free[None,:-1]).flatten()
    for lam in (0.,.5,1.):
        for a,b in ((pi/2,3*pi/2),(pi/4,pi/4)):
            U,V=lowering(B,lam)
            E=a*np.kron(U,mem[0].T)+b*np.kron(V,mem[1].T)
            H=E+E.T
            assert np.max(abs(H*(total[:,None]-total)))<1e-12
            ref=counts(expm(-1j*five(a,b,lam))[:,0])
            init=np.zeros(N*(N-1),complex)
            init[B.index((1,1,0))*(N-1)]=1.
            for tol in (1e-4,1e-7,1e-10,1e-13):
                sol=solve_ivp(lambda t,z:-1j*(H@z),(0.,1.),init,method="DOP853",
                              rtol=tol,atol=tol*.01)
                z=sol.y[:,-1]
                p=(abs(z)**2).reshape((N,N-1))
                vals=np.array([p[:,free[:-1]==j].sum() for j in range(3)])
                err=np.max(abs(vals-list(ref.values())[:3]))
                if tol<1e-12:
                    assert err<1e-9
                refine.append(dict(lam=lam,a_pi=a/pi,b_pi=b/pi,tol=tol,steps=len(sol.t)-1,
                                     error=err,norm_error=abs(1-p.sum()),energy_error=abs(2-abs(z)**2@total)))
    save("exchange-data",rows)
    save("exchange-curve",curve)
    save("exchange-solver",refine)
    alt=rows[4]["two"]
    m=(1-alt)/2-.01
    n=ceil(log(100)/(2*m*m))
    save("exchange-test",[dict(ordinary=1.,extended=alt,bias=.01,cut=(1+alt)/2,n=n,
                           risk=exp(-2*n*m*m),coherent_failure_floor=exp(-2)*(1-alt))])


def sector(i,j,a,b,lam):
    # Independent assembly from the two conserved mode totals, in the memory basis.
    N=(i+1)*(j+1)
    extra=int(i*j>0)
    H=np.zeros((N+extra,N+extra))
    occ=[]
    for k in range(i+1):
        for l in range(j+1):
            pos=k*(j+1)+l
            occ.append(k+l)
            if k<i:
                H[pos+j+1,pos]=a*sqrt((k+1)*(i-k))
            if l<j:
                H[pos+1,pos]=b*sqrt((l+1)*(j-l))
    if extra:
        H[i*(j+1)+j-1,-1]=lam*a*sqrt(i)
        H[(i-1)*(j+1)+j,-1]=-lam*b*sqrt(j)
        occ.append(i+j-2)
    values,vectors=eigh(H+H.T,driver="evd")
    z=vectors@(np.exp(-1j*values)*vectors[0])
    assert np.max(abs(z-expm(-1j*(H+H.T))[:,0]))<1e-9
    p=abs(z)**2
    assert abs(sum(p)-1)<1e-10,(i,j,a,b,lam,sum(p),np.linalg.norm(vectors.T@vectors-np.eye(len(vectors))))
    return float(p[N-1]),float(p@occ),float(p[-1]) if extra else 0.,float(p[0]+(p[-1] if i==j==1 else 0.))


def coherent():
    data=[]
    for r in (1,3):
        for lam in (0.,1.):
            out=np.zeros(4)
            for n in range(18):
                for i in range(n+1):
                    j=n-i
                    p=exp(-2)/(factorial(i)*factorial(j))
                    v=sector(i,j,pi/2,r*pi/2,lam)
                    if r==1 or lam==0.:
                        assert abs(v[0]-1)<1e-10
                    if (i,j)==(1,1):
                        assert abs(v[0]-prediction(pi/2,r*pi/2,lam)[2])<1e-10
                    out+=p*np.array(v)
                if n in (2,4,8,12,15,17):
                    tail=poisson.sf(n,2)
                    data.append(dict(ratio=r,lam=lam,cut=n,vacuum=out[0],stored=out[1],hidden=out[2],
                            empty_memory=out[3],tail=tail,energy_tail=2*poisson.sf(n-1,2)))
    save("exchange-coherent",data)


def weak():
    rows=[]
    for b in (0.,1.,3.):
        for lam in (.25,1.):
            for u in (.5,.25,.125,.0625,.03125,.015625,.0078125):
                empty=counts(expm(-1j*five(u,u*b,lam))[:,0])["zero"]
                base=prediction(u,u*b,0.)[0]
                rows.append(dict(ratio=b,lam=lam,angle=u,empty=empty,ordinary=base,
                        ratio4=(empty-base)/u**4,limit=lam**2*(1-b*b)**2/3))
    save("exchange-weak",rows)


if __name__=="__main__":
    source_checks()
    comparison()
    coherent()
    weak()
