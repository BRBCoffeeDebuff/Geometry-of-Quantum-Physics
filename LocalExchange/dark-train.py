"""Two-sided response intervals for equally spaced pulses, with full-order checks."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import brentq
from itertools import product
rng=np.random.default_rng(613301)
data,controls,checks=[],[],[]
w=.25
def score(n,p,d,x,extra):
    # Equivalent polynomials, avoiding the singularities of an inverse.
    b=(n*p-x)/(n-1)
    if extra:
        return n*x*x*b**n-d**(n+1)*(b+(n-1)*x)
    return x*b**(n-1)-d**n
def limits(n,p,d,extra=True):
    if d==0: return 0,n*p
    if d>p+1.e-12: return np.nan,np.nan
    if d>=p-1.e-12: return p,p
    # Scale the trace before root finding.
    f=lambda x:score(n,1,d/p,x,extra)
    return p*brentq(f,0,1),p*brentq(f,1,n)
def ordered_gap(A):
    gaps=[]
    for lag in range(1,len(A)):
        M=A.copy()
        M[lag:,lag:]-=w*A[:-lag,:-lag]
        gaps.append(np.linalg.eigvalsh(M)[0])
    return min(gaps)

for n in [2,3,4,8]:
    for r in np.linspace(0,1,101):
        lo,hi=limits(n,1,r)
        oldlo,oldhi=limits(n,1,r,False)
        assert oldlo-1.e-8<=lo<=hi<=oldhi+1.e-8
        data.append(dict(N=n,ratio=r,lower=lo,upper=hi,prefix_low=oldlo,prefix_high=oldhi))
    # Equal-pivot solution on the smaller space. Its excess trace of the inverse
    # rules out any extension with full equal-step order, even with cross terms.
    beta=.10
    top=.18
    d=(top*beta**(n-1))**(1/n)
    cs=((d/beta)**np.arange(n+1)-1)/(top/beta-1)
    a=np.sqrt(np.diff(cs))
    G=beta*np.eye(n)+(top-beta)*np.outer(a,a)
    assert np.allclose([np.linalg.det(G[:k,:k]) for k in range(1,n+1)],
                       d**np.arange(1,n+1),rtol=1.e-8,atol=1.e-15)
    ratio=d**(n+1)*np.trace(np.linalg.inv(G))/(n*np.linalg.det(G))
    assert ratio>1+1.e-6
    checks.append(dict(n=n,model="equal pivots",inverse_ratio=ratio,min_gap=""))
    # A geometric train of translated seeds has all the required integer orders.
    # Mix with a diagonal response near the saturation boundary.
    extremal=0.
    for _ in range(240):
        seed=rng.normal(size=n+1)+1j*rng.normal(size=n+1)
        seed/=np.linalg.norm(seed)
        seed[0]+=1
        seed/=np.linalg.norm(seed)
        V=np.zeros((n+1,n+1),complex)
        for j in range(n+1): V[j:,j]=seed[:n+1-j]
        weights=np.ones(n+1)*(1-w)/n
        weights[-1]*=w
        z=rng.uniform(.02,.98)
        A=z*(V*weights)@V.conj().T+(1-z)*np.diag([.5]+[.125]*n)
        gap=ordered_gap(A)
        assert gap>=-1.e-9
        G=A[1:,1:]
        d=w*A[0,0].real
        eig=np.linalg.eigvalsh(G)
        lo,hi=limits(n,np.mean(eig),d)
        assert lo<=eig[0]+1.e-8 and hi>=eig[-1]-1.e-8
        ratio=d**(n+1)*np.trace(np.linalg.inv(G)).real/(n*np.linalg.det(G).real)
        assert ratio<=1.+1.e-8
        if ratio>extremal: extremal,worst=ratio,gap
        # Project each column onto all remaining ones and measure the residual.
        R=np.linalg.cholesky(A).conj().T
        inv=np.linalg.inv(A)
        for j in range(n+1):
            V=np.delete(R,j,axis=1)
            residual=R[:,j]-V@np.linalg.lstsq(V,R[:,j],rcond=None)[0]
            a=np.linalg.norm(residual)**2
            assert abs(a*inv[j,j]-1)<1.e-8
            if not j: ref=a
            else: assert a>=w*ref-1.e-9
    checks.append(dict(n=n,model="ordered maximum observed ratio",inverse_ratio=extremal,min_gap=worst))

def power(F,P,H):
    f,p,h=rng.binomial(40000,[F,P,H],size=(20000,3)).T/40000
    p+=.012
    d=w*np.maximum(0.,f-.012)
    # Nearest point of the measured H interval to the peak at p.
    x=np.clip(p,np.maximum(0,h-.012),h+.012)
    return np.mean((x>4*p)|(d>p)|(score(4,p,d,x,True)<0))

n=4
for name,phase in [('aligned',[1]*4),('alternating',[1,-1,1,-1]),('quarter turns',[1,1j,-1,-1j]),
                   ('hidden',[1,1,1,-1]),('power',[1]*4)]:
    amp=np.r_[1,np.array(phase)*.5]/np.sqrt(2.)
    A=np.outer(amp,amp.conj())
    if name=='power': A=np.diag(A.diagonal())
    G=A[1:,1:]
    F=A[0,0].real
    X=np.array(list(product([-1,1],repeat=4)))/2
    P=np.mean(np.diag(X@G@X.T).real)
    H=(G.sum()/4).real
    lo,hi=limits(n,P+.012,w*(F-.012))
    low,high=limits(n,P+.012,w*(F-.012),False)
    print(name,H,lo,hi,"old",low,high)
    hit=power(F,P,H)
    L=ordered_gap(A)
    assert (L>=-1.e-8)==(name=="power")
    controls.append(dict(model=name,F=F,P=P,H=H,lower=lo,upper=hi,det_low=low,det_high=high,
                         rejection=hit,min_shift_gap=L))
# No reference sensitivity, rank-one response at the oldest allowed bin.
A=np.diag([0.,0.,0.,0.,1.])
assert ordered_gap(A)==0 and limits(4,.25,0)==(0,1)
save('dark-train-data',data)
save('dark-train-tests',checks)
save('dark-train-probes',controls)
fig,(a,b)=figure("dark-train","An ordered response has a floor as well as a ceiling",size=(10,3.95))
group=[r for r in data if r['N']==4]
q=np.array([r['ratio'] for r in group])
for fields,tag,col in [(('prefix_low','prefix_high'),'Volume alone',orange),(('lower','upper'),'Equal steps',blue)]:
    bot,top=[np.array([r[k] for r in group]) for k in fields]
    a.fill_between(q,bot,top,color=col,alpha=.17)
    a.plot(q,bot,color=col,lw=1.8,label=tag)
    a.plot(q,top,color=col,lw=1.8)
a.set(xlabel="Delayed reference / random-sign mean",ylabel="Response / random-sign mean",title="Allowed interval, four pulses")
a.legend(loc="center left",fontsize=8)
b.axhspan(lo,hi,color=green,alpha=.2,label="Allowed with calibration error")
b.errorbar(np.arange(5),[v['H'] for v in controls],yerr=.012,marker="o",ls="none",capsize=4,color=blue)
b.set(xticks=np.arange(5),xticklabels=["Aligned","Alternating","Quarter\nturns","One sign\nchanged","Powers"],
      ylabel="All-positive pulse reading",title="One changed sign can still hide coherence",ylim=(-.043,.58))
b.tick_params(axis="x",labelsize=8)
b.legend(loc='upper right',fontsize=8)
finish(fig,"dark-train")
