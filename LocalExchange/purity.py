"""Trace-normalized shifted windows compared with a continuum overlap integral."""
from common import np,save,figure,finish,blue,orange,green
from scipy.integrate import quad
from scipy.linalg import eigvalsh
from math import sqrt
data,tests,broken=[],[],[]
def shape(w):
    a=sqrt(w)/(1+sqrt(w))
    return a,(1-w)/(a+w*(1-a))

def continuum(w,e):
    a,C=shape(w)
    assert e<=a
    density2=C*C*(a+w*w*(1-a))/(1-w*w)
    exact=2*e*density2/3-e*e*C*C/(6*(1+w))
    def corr(t):
        # Integrate k(s)k(s+t) over one period, then sum the geometric repeats.
        def f(s):
            def k(x):
                return C*w**(np.floor(x)+(x%1>=a))
            return k(s)*k(s+t)
        return quad(f,0,1,points=[a-t,a,1-t],epsabs=1.e-13)[0]/(1-w*w)
    p=2*quad(lambda t:corr(t)*(1-t/e)**2,0,e,epsabs=1.e-13)[0]
    assert abs(p-exact)<1.e-11
    return exact

def density(w,M):
    a,C=shape(w)
    return C*np.where((np.arange(M)+.5)/M<a,1.,w)

def grid(w,M,width):
    # Infinite train of discretized coherent windows starting at each cell.
    # No truncation. Difference fewer than M samples gives the nonzero terms.
    x=density(w,M)
    x*=(1-w)/x.sum()
    z=np.r_[x,w*x]
    def corr(j): return np.dot(x,z[j:j+M])/(1-w*w)
    return corr(0)+2*sum(corr(j)*(1-j/width)**2 for j in range(1,width))

def finite(w,M,L,width):
    # Finite compression includes partial windows at its upper edge.
    n=L*M
    mass=np.kron(w**np.arange(L),density(w,M))
    V=np.zeros((n,n))
    for j in range(width):
        V[j:,:n-j]+=np.eye(n-j)/np.sqrt(width)
    Q=(V*mass)@V.T
    Q/=np.trace(Q)
    ev=eigvalsh(Q)
    assert ev[0]>-1.e-9
    worst=0.
    for j in range(1,M+1):
        A=Q.copy()
        A[j:,j:]-=w*Q[:-j,:-j]
        worst=min(worst,eigvalsh(A,subset_by_index=[0,0])[0])
    assert worst>-1.e-9
    p=ev@ev
    assert abs(p-(Q*Q).sum())<1.e-9
    tests.append(dict(w=w,M=M,periods=L,window=width/M,purity=p,
                      grid_limit=grid(w,M,width),max_response=ev[-1],worst=worst))
for w in [.25,.81]:
    for N in [6,12,24,48,96]:
        e=1/N
        exact=continuum(w,e)
        for M in [96,192,384,768,1536]:
            approx=grid(w,M,M//N)
            data.append(dict(w=w,width=e,grid=M,mean=sqrt(w)/(1-w)+e/2,
                             continuum=exact,effective=1/exact,discrete=approx,
                             absolute_error=abs(approx-exact)))
        assert abs(approx-exact)<1.e-4
    # Compare small direct matrices, refining the truncation and window separately.
    for L in [2,4,8,16]:
        for width in [1,2]:
            finite(w,12,L,width)
    for M in [6,12,24]:
        finite(w,M,6,M//6)
# One fixed translation by one whole unit, with a coherent shape per period.
for w in [.25,.81]:
    for L in [4,8,12]:
        g=np.ones(6)/np.sqrt(6)
        Q=np.kron(np.diag((1-w)*w**np.arange(L)),np.outer(g,g))
        for j in [1,6]:
            A=Q.copy()
            A[j:,j:]-=w*Q[:-j,:-j]
            smallest=eigvalsh(A)[0]
            assert (smallest>=-1.e-9)==(j==6)
            broken.append(dict(w=w,periods=L,shift=j/6,min_gap=smallest,purity=np.sum(Q**2)))
        assert abs(np.sum(Q**2)-(1-w)*(1-w**(2*L))/(1+w))<1.e-9
save("purity-data",data)
save("purity-tests",tests)
save("purity-controls",broken)
fig,(a,b)=figure("purity","Shorter protected response spreads sensitivity over more modes",size=(9.9,3.85))
for w,col in [(.25,blue),(.81,orange)]:
    group=[r for r in data if r["grid"]==1536 and r["w"]==w]
    a.loglog([r['width']/2 for r in group],[r['effective'] for r in group],color=col,
             marker='o',lw=1.8,label=f"Transmission {w:.0%}")
    for width,style in [(1/6,"-"),(1/12,"--")]:
        group=[r for r in tests if r["M"]==12 and r['periods']!=6 and r["w"]==w and r["window"]==width]
        b.plot([r['periods'] for r in group],[r['max_response'] for r in group],color=col,
               marker='o',lw=1.6,ls=style,label=f"{w:.0%}, width 1/{round(1/width)}")
a.set(xlabel="Excess mean lag / maximum delay",ylabel="Effective number of modes",title="Continuous family of shifted windows")
a.legend(fontsize=8)
b.set(xlabel="Number of delay intervals retained",ylabel="Largest response / trace",title="Finite compression at 12 bins per delay",xticks=[2,4,8,16])
b.set_ylim(0,.33)
b.legend(fontsize=8,ncol=2,loc="upper center")
finish(fig,"purity")
