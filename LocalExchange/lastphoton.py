"""Two possible endings and an exact three-level register for a finite reference."""
from math import sqrt,exp,log,comb
from scipy.stats import poisson,binom
from scipy.linalg import null_space
from common import np,save,figure,finish,blue,orange,green,gray

name="lastphoton"
seed=82022
rng=np.random.default_rng(seed)
w=np.exp(2j*np.pi/3)
ix=np.arange(3)
D=w**np.outer(ix,ix)
U=np.diag([1.,-1.,-1.])@D/sqrt(3)
dag=lambda A:A.conj().T
peak=lambda A:np.max(abs(A))
cut=(1-sqrt(1-4*(1-2**(-2/3))/3))/2


def tensor(n,p):
    origin=np.ones(1)
    for _ in range(n):
        origin=np.kron(origin,[sqrt(1-p),sqrt(p)])
    residue=np.array([int(x).bit_count()%3 for x in range(len(origin))])
    V=origin[:,None]*(residue[:,None]==ix)
    length=np.linalg.norm(V,axis=0)
    return V/np.where(length>0,length,1),length


def maps(p):
    R,a=tensor(2,p)
    S,b=tensor(3,p)
    V=dag(np.kron(R,np.eye(2)))@S
    T=np.zeros((6,3))
    T[[0,5],0]=np.array([(1-p)**1.5,p**1.5])/sqrt((1-p)**3+p**3)
    T[[2,1],1]=np.sqrt([2/3,1/3])
    T[[4,3],2]=np.sqrt([1/3,2/3])
    assert peak(T-V)<1.e-9
    assert peak(V@(b[:,None]*D)-np.stack([np.kron(a*D[:,j],[sqrt(1-p),sqrt(p)*w**j])
                                          for j in ix],axis=1))<1.e-9
    return V,a,b


def traceless(d):
    B=[]
    for i in range(1,d):
        B.append(np.diag([1.]*i+[-i]+[0.]*(d-i-1))/sqrt(i*(i+1)))
        for j in range(i):
            A=np.zeros((d,d),complex)
            A[j,i]=1/sqrt(2)
            B.extend([A+dag(A),1j*(A-dag(A))])
    return np.array(B)


def off(A):
    Z=dag(U)@A@U
    Z=Z-np.diag(np.diag(Z))
    return np.r_[Z.real.ravel(),Z.imag.ravel()]


def sensitivity(p):
    V,a,b=maps(p)
    B=traceless(3)
    Z=np.array([np.r_[off(H),off(dag(V)@np.kron(H,np.eye(2))@V)] for H in B]).T
    S=np.linalg.svd(Z,compute_uv=False)
    kappa=min((s[0]-s[1]-s[2])*min(s[1:]) for s in [a,b])
    return S[-1]**2,Z,kappa


grid,checks=[],[]
for p in np.linspace(.0001,cut,121):
    s,Z,k=sensitivity(p)
    grid.append(dict(p=p,sigma2=s,diagnostic_floor=s/48,phase_excess=max(0.,k)*s/48))
save(name+"-data",grid)
for p in [.5/256.5,.5/64.5,.01,.05,.1,cut,.25,.5]:
    V,a,b=maps(p)
    s,Z,k=sensitivity(p)
    for r in [1,2]:
        N=12000
        A=rng.normal(size=(N,r,3))+1j*rng.normal(size=(N,r,3))
        H=A.conj().transpose(0,2,1)@A
        H*=3/np.trace(H,axis1=1,axis2=2)[:,None,None]
        x=np.einsum("nij,kji->nk",H,traceless(3)).real
        norms=np.sum((x@Z.T)**2,axis=1)
        assert norms.min()>1.5*s-1.e-9
        checks.append(dict(p=p,rank=r,draws=N,minimum=norms.min(),required=1.5*s,
                          gap2=a[0]-sum(a[1:]),gap3=b[0]-sum(b[1:]),sigma2=s))
save(name+"-checks",checks)

# A charge-carrying two-level register may support two early numbers.
# Check the full fixed-total compressions by explicitly distributing
# every photon in time. Operators are expressed on residue spaces.
def isometry(p,N,k):
    B,_=tensor(N,p)
    A,_=tensor(k,p)
    C,_=tensor(N-k,p)
    return dag(np.kron(A,C))@B


def form(z,t=1):
    A=np.eye(3,dtype=complex)*t
    A[ix,(ix+1)%3]=[-z,z,-z]
    A[(ix+1)%3,ix]=np.conj(A[ix,(ix+1)%3])
    return A


charge=[]
for p in [.001,.05,.1,cut]:
    V,a,b=maps(p)
    alpha,beta=V[[0,5],0]
    h=(sqrt(2)*alpha+beta)/sqrt(3)
    l=(alpha-sqrt(2)*beta)/sqrt(3)
    assert h>l>0
    for f in [.1,.35,.5,.9]:
        best=[np.inf,np.inf]
        for phase in [1,w,w*w]:
            z=phase
            W=isometry(p,3,2)
            R=dag(W)@np.kron(form(z),np.eye(3))@W
            assert peak(R[ix,(ix+1)%3]-np.array([-h*z,0.,-l*z]))<1.e-9
            W1=isometry(p,2,1)
            X=np.array([[1,z,0],[z.conjugate(),1,0],[0,0,0]])
            B=dag(W1)@np.kron(X,np.eye(3))@W1
            assert peak(B[ix,(ix+1)%3]-np.array([z,z,0])/sqrt(2))<1.e-9
            # Can a rank-one second charge sector absorb the obstruction?
            # For a desired equal magnitude, the two incompatible required
            # real parts are separated by the displayed amount.
            alpha21=2*f*(1-f)/sqrt(2)
            alpha32=3*f*f*(1-f)
            best[0]=min(best[0],alpha21)
            best[1]=min(best[1],alpha32*(h-l)/2)
        charge.append(dict(p=p,first_share=f,h=h,l=l,one_to_two=best[0],
                           difference_three=best[1],gap3=b[0]-sum(b[1:])))
save(name+"-charge",charge)


def probabilities(x,p):
    n=np.arange(int(poisson.isf(1.e-14,x))+1)
    a=poisson.pmf(n,x)
    # A single photon updates the stored three residue populations.
    q=np.zeros((len(n),3))
    q[0,0]=1
    for j in n[1:]:
        q[j]=(1-p)*q[j-1]+p*np.roll(q[j-1],1)
    return a,q,poisson.sf(n[-1],x)


def direct_cost(x,p):
    n=np.arange(int(poisson.isf(1.e-14,x))+1)
    g=(1+p*(w-1))**n
    q=(1+2*np.real(g[:,None]*w**(-ix)))/3
    q[0]=[1,0,0]
    q[1]=[1-p,p,0]
    a,b,c=np.sqrt(np.maximum(0,np.sort(q,axis=1)[:,::-1])).T
    return poisson.pmf(n,x)@np.maximum(a-b-c,0)**2/3


def joint(t,p,f):
    P,A,x=probabilities(t*f,p)
    Q,B,y=probabilities(t*(1-f),p)
    owners=np.arange(len(P))[:,None]+np.arange(len(Q))[None,:]
    # Merge the two compressed vectors by pairing residues modulo three.
    C=np.stack([A@B[:,(i-ix)%3].T for i in ix],axis=2)
    _,allq,_=probabilities(t,p)
    valid=owners<len(allq)
    delta=peak(C[valid]-allq[owners[valid]])
    assert delta<1.e-9
    a,b,c=np.sqrt(np.maximum(0.,np.sort(C,axis=2)[:,:,::-1])).transpose(2,0,1)
    e=P@(np.maximum(a-b-c,0.)**2/3)@Q
    exact=direct_cost(t,p)
    assert abs(e-exact)<1.e-9
    return e,exact,delta,x+y


data=[]
for mu,R in [(.5,64.),(.5,256.),(1.,10.),(.1,1.),(1.,1.),(1.,.1),(.5,0.)]:
    t=mu+R
    for f in [.1,.5,.9]:
        e,y,delta,bound=joint(t,mu/t,f)
        rare=poisson.pmf(2,t)+poisson.pmf(3,t)
        data.append(dict(mu=mu,ref=R,p=mu/t,share=f,memory=3,early_late_error=e,
                         joint_error=y,residue_error=delta,discarded=bound,
                         totals_two_or_three=rare))
save(name+"-register",data)

# Test the actual orthogonal calibration inputs. The last meter sees
# either the qutrit or its tensor product with the optional photon.
p=.1
V,a,b=maps(p)
s,Z,k=sensitivity(p)
records=[]
for n,W in [(2,np.eye(3)),(3,V)]:
    states=W@U
    measure=np.vstack([dag(states),dag(null_space(dag(states)))])
    for dephase in (0,1):
        R=np.zeros((3,3))
        for j in range(3):
            psi=states[:,j]
            rho=np.outer(psi,psi.conj())
            if dephase:
                rho*=np.kron(np.eye(3),np.ones((n-1,n-1)))
            pr=np.diag(measure@rho@dag(measure)).real
            assert pr.min()>-1.e-12
            pr=np.maximum(pr,0)
            R[:,j]=pr[:3]
            R[0,j]+=pr[3:].sum()
        assert peak(R.sum(axis=0)-1)<1.e-9
        if not dephase:
            assert peak(R-np.eye(3))<1.e-9
        for j in range(3):
            records.append(dict(N=n,dephased=dephase,label=j,p0=R[0,j],p1=R[1,j],p2=R[2,j]))
save(name+"-records",records)
# Conservative analytic certificate for the fixed p=1/10 diagnostic.
# Rational interval arithmetic. All square roots are taken on rationals.
from fractions import Fraction as Rat
from math import isqrt
from itertools import permutations
class Box:
    def __init__(self,x,y=None):
        self.x,self.y=Rat(x),Rat(x if y is None else y)
    def __add__(self,r):
        return Box(self.x+r.x,self.y+r.y)
    def __neg__(self):
        return Box(-self.y,-self.x)
    def __sub__(self,r):
        return self+(-r)
    def __mul__(self,r):
        q=[u*v for u in (self.x,self.y) for v in (r.x,r.y)]
        return Box(min(q),max(q))


def root(i):
    mult=10**18
    v=isqrt(i*mult**2)
    return Box(Rat(v,mult),Rat(v+1,mult))


def mm(A,B):
    return [[sum((x*y for x,y in zip(row,col)),Box(0)) for col in zip(*B)] for row in A]


def det(A):
    out=Box(0)
    for p in permutations(range(len(A))):
        v=Box((-1)**sum(j<i and p[j]>p[i] for i in range(len(p)) for j in range(len(p))))
        for i,j in enumerate(p):
            v=v*A[i][j]
        out=out+v
    return out


zero=Box(0)
v=[-1,1,-1]
Q=[[Box(int(i==j)-Rat(v[i]*v[j],3)) for j in range(3)] for i in range(3)]
a=root(4380)*Box(Rat(1,2190))
b=root(2190)*Box(Rat(1,2190))
c=root(2)*Box(Rat(1,3))
L=[[Box(27)*a,zero,b],[c,c,zero],[zero,a,Box(27)*b]]
G=mm(list(zip(*L)),mm(Q,L))
cert=Rat(66317,10**6)
J=[[Q[i][j]+G[i][j]-Box(cert if i==j else 0) for j in range(3)] for i in range(3)]
certs=[]
for k0 in range(1,4):
    u=det([row[:k0] for row in J[:k0]])
    assert u.x>0
    certs.append(dict(size=k0,shift=float(cert),lower_numerator=u.x.numerator,
                      lower_denominator=u.x.denominator,approx=float(u.x)))
save(name+"-certificate",certs)
delta=.000020
floor=float(cert)/48
N=1
while binom.cdf(1,N,floor-delta)>=.01:
    N+=1
trials=[]
for model,rate in [("two-level lower",floor-delta),("three-level",delta)]:
    reps=30000
    trials.append(dict(model=model,p=p,seed=seed,kappa=k,sigma2=s,phase_excess=k*floor,
                       lower=floor,bias=delta,N=N,adverse_rate=rate,repeats=reps,
                       exact=binom.cdf(1,N,rate),simulated=np.mean(rng.binomial(N,rate,size=reps)<=1)))
save(name+"-trials",trials)
fig,(a,b)=figure(name,"The same memory must handle two possible endings",(11.6,4.35))
X=np.array([z["p"] for z in grid])
for ax,key,scale,title,ylabel,color in [
    (a,"diagnostic_floor",1.e2,"Orthogonal calibration states","Error floor (%)",blue),
    (b,"phase_excess",1.e6,"Phase inputs, two possible endings","Excess errors per million",orange)]:
    Y=np.array([z[key] for z in grid])*scale
    ax.plot(X,Y,color=color,lw=2)
    ax.scatter([p],[scale*floor*(1 if ax==a else k)],color=color)
    ax.axvline(p,color=gray,ls=":",lw=1)
    ax.set(xlabel="Signal fraction of each photon",ylabel=ylabel,xlim=(0,cut),
           ylim=(0,1.16*max(Y)),title=title)
finish(fig,name)
