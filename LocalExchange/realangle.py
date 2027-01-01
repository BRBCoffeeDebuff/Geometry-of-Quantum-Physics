"""Real modular-angle calculation. Distinguish cutting K from compressing sech(pi K)."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import gamma,erf,comb
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import quad,quad_vec
name='realangle'
def sech(t):
    return 2*np.exp(-abs(t))/(1+np.exp(-2*abs(t)))
def density(x,h):
    return 2**(2*h-1)/(np.pi*gamma(2*h))*abs(gamma(h+1j*x))**2
def off(h,n):
    j=np.arange(n-1)
    return .5*np.sqrt((j+1)*(j+2*h))
def compress(h,n):
    a=off(h,n)
    def integrand(x):
        v=np.zeros(n)
        v[0]=1
        for k,u in enumerate(a):
            v[k+1]=(x*v[k]-(a[k-1]*v[k-1] if k else 0))/u
        out=np.outer(v,v)
        out[1::2,::2]=0
        out[::2,1::2]=0
        return out*2*density(x,h)*sech(np.pi*x)
    C,err=quad_vec(integrand,0,80,epsabs=1e-12,epsrel=1e-12)
    assert err<1e-9
    return C
rows=[]
cuts=[]
for h in (1,2,3,4):
    exact=comb(2*h,h)/4**h
    boost=quad(lambda t:sech(t/2)**(2*h+1)/np.pi,0,80,epsabs=1e-12)[0]
    spectral=quad(lambda t:2*density(t,h)*sech(np.pi*t),0,80,epsabs=1e-12)[0]
    assert max(abs(exact-boost),abs(exact-spectral))<1e-9
    rows.append(dict(weight=h,exact=exact,boost=boost,spectral=spectral,complex_bound=1))
    for n in (8,9,32,33,128,129,512,513):
        vals,vec=eigh_tridiagonal(np.zeros(n),off(h,n))
        result=np.sum(vec[0,:]**2*sech(np.pi*vals))
        cuts.append(dict(weight=h,levels=n,approximation=result,error=result-exact))
save(name+'-data',rows)
save(name+'-cutoffs',cuts)
fig,(a,b)=figure(name,"Real field measurements lose part of the complex amplitude bound",(11,4))
for odd,col in [(0,blue),(1,orange)]:
    z=[r for r in cuts if r['weight']==2 and r['levels']%2==odd]
    a.semilogx([r['levels'] for r in z],[r['approximation'] for r in z],'o-',color=col,label='odd' if odd else 'even')
a.axhline(3/8,ls=':',color=gray,label='exact')
a.set(xlabel='Size of truncated boost generator',ylabel='Bottom-level weight',title='Premature truncation is misleading')
a.legend()
M=compress(2,20)
assert abs(M[0,0]-.375)<1e-10
def ratio(q,n):
    f=q**(np.arange(n)/2)
    return np.linalg.eigvalsh(M[:n,:n]*np.outer(f,f))[-1]
bound=lambda q:np.maximum(q,.375+.625*q*q)
Q=np.linspace(.0001,.8,200)
b.plot(Q,bound(Q),label='upper bound',color=blue)
b.plot(Q,[ratio(t,20) for t in Q],label='20-level lower bound',color=orange)
b.axhline(3/8,ls=':',color=gray,label='far limit')
b.axhline(1,ls='--',color=green,label='complex bound')
b.set(xlabel='Conformal radius ratio q',ylabel='Overlap divided by q²',title='Two equal regions')
b.legend(fontsize=8)
P=np.diff(erf(np.array([0,.035,.4,np.inf])[None,:]/
              np.sqrt(2*np.array([.0001,.02,2.9799])[:,None])),axis=1)
s3=np.linalg.svd(P.T@P/3,compute_uv=False)[-1]
rows=[]
for d in [2.5,2.8,3.,3.3,4.,6.]:
    q=np.exp(-2*np.arccosh(d/2))
    lo=[ratio(q,n) for n in [2,6,12,20]]
    assert min(np.diff(lo))>=-1e-13 and lo[-1]<=bound(q)+1e-10
    error=bound(q)*q*q/2+.003
    risk=lambda gap:min(1,18*np.exp(-2*30000*max(0,gap-error)**2/9))
    rows.append(dict(d=d,q=q,n2=lo[0],n6=lo[1],n12=lo[2],n20=lo[3],bound=bound(q),
                     total_bias=error,certified=int(error<.01),null=risk(.06),design=risk(s3-.06)))
save(name+'-trials',rows)
finish(fig,name)
