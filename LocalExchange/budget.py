"""Three integrated sensitivities versus the largest eigenvalue of a shifted-mode response."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import eigvalsh,eig_banded
from math import sqrt,ceil,log
rng=np.random.default_rng(613713)
tests,data=[],[]
def mass_bound(w,N,b,p,m,err=0.):
    extra=1-(m-err)/(1-w)
    slack=(p+err)-N*w*(b-err)
    assert min(extra,slack)>-1.e-9
    s=max(0.,slack)
    return min(1.,max(0.,extra)+(1+1/w)/(1-w)*(sqrt(w*(b+err)+s)+sqrt(s))**2)

def lag_bound(w,N,d):
    a=sqrt(w)/(1+sqrt(w))
    ell=.5/N
    if ell>=a: return 1.
    s=max(1/(.5-a),N*w/(a-ell),N*w)*d
    return min(1.,d+(1+1/w)*(sqrt(1/N+s)+sqrt(s))**2)

# Mixture of integer translates of a short coherent pulse.
# Lower banded representation of the exact compression including partial windows.
def response(w,M,L,v):
    k=np.arange(L*M)
    r=round(M*sqrt(w)/(1+sqrt(w)))
    base=np.where(k%M<r,1.,w)*w**(k//M)
    base=base*((1-w)/sum(base[:M]))
    n=len(k)
    bands=np.zeros((len(v),n),complex)
    for j in range(len(v)):
        bands[j]=np.convolve(base,v[j:]*v[:len(v)-j].conj())[:n]
    q=bands[0].real
    ev=eig_banded(bands,lower=True,eigvals_only=True,select='i',select_range=(n-1,n-1))[0]
    if L==2 and M==48:
        V=np.zeros((n,n),complex)
        for i in range(n):
            V[i:i+len(v),i]=v[:n-i]
        Q=(V*base)@V.conj().T
        assert abs(eigvalsh(Q)[-1]-ev)<1.e-9
        worst=0.
        for j in range(1,M+1):
            Delta=Q.copy()
            Delta[j:,j:]-=w*Q[:-j,:-j]
            worst=min(worst,eigvalsh(Delta,subset_by_index=[0,0])[0])
        assert worst>-1.e-9
        # Keep precisely the same sensitivity in every bin and replace the
        # phases by a coherent superposition. The shifted order then fails.
        amp=np.sqrt(q)
        bad=np.outer(amp,amp)
        bad[M:,M:]-=w*np.outer(amp[:-M],amp[:-M])
        broken=eigvalsh(bad)[0]
        assert broken<0
        tests.append(dict(w=w,width=len(v),worst=worst,bad=broken))
    return q,ev

for w in [.25,.81]:
    for M in [48,96]:
        for W in [1,2,4]:
            for random in [False,True]:
                v=np.ones(W,complex)/sqrt(W)
                if random: v*=np.exp(1j*rng.uniform(-np.pi,np.pi,W))
                prev=0
                for L in [2,4,8,16,32]:
                    q,ev=response(w,M,L,v)
                    assert ev>=prev-1.e-9
                    prev=ev
                    for N in [2,4,6,12,24]:
                        b,p,m=sum(q[:M//(2*N)]),sum(q[M//2:M]),sum(q[:M])
                        bound=mass_bound(w,N,b,p,m)
                        assert ev<=bound+1.e-9
                        data.append(dict(w=w,bins=M,width=W,phases=int(random),periods=L,N=N,
                                 first=b,later=p,unit=m,observed=ev,tail=1-sum(q),
                                 upper=min(1.,ev+max(0.,1-sum(q))),certified=bound))
save("budget-data",data)
save("budget-tests",tests)
print("worked example",mass_bound(.25,12,.0625,.1875,.75),mass_bound(.25,12,.0625,.1875,.75,.001))
print("sample sizes",ceil(log(800)/(2*.0008**2)),ceil(log(800)/(2*.02**2)))
lag=[]
for w in [.25,.81]:
    for d in np.logspace(-12,-3,46):
        N=ceil(d**(-.5))
        val=lag_bound(w,N,d)
        lag.append(dict(w=w,excess=d,groups=N,bound=val))
        if abs(np.log10(d)%2)<1.e-5: print(w,d,val)
save("budget-lag",lag)
fig,(a,b)=figure("budget","Bounding the response of an unknown pulse",size=(9.9,3.9))
for width,col in [(1,blue),(2,orange)]:
    group=[z for z in data if z["bins"]==96 and z["periods"]==32 and z["width"]==width
           and z["w"]==.25 and z["phases"]==0]
    a.plot([s['N'] for s in group],[s['certified'] for s in group],color=col,marker='o',
           label=f"Bound, width {width}")
    a.axhline(group[0]['observed'],color=col,ls="--",lw=1.5,label=f"Direct, width {width}")
a.set(xlabel="Number of groups in later half",ylabel="Largest response / trace",title="Three measured masses, 25% transmission")
a.legend(fontsize=8)
for w,col in [(.25,blue),(.81,orange)]:
    group=[r for r in lag if r["w"]==w]
    b.loglog([s['excess'] for s in group],[s['bound'] for s in group],color=col,lw=2,label=f"Transmission {w:.0%}")
b.set(xlabel="Excess mean lag / maximum delay",ylabel="Upper bound on largest fraction",title="Mean lag alone, all delays")
b.legend(fontsize=8)
finish(fig,"budget")
