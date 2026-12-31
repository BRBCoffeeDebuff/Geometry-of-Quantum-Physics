"""What the first few bits report when the remaining cost falls like inverse distance squared."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import eigh_tridiagonal
from scipy.sparse import diags
from scipy.sparse.linalg import expm_multiply
from scipy.special import jv
from fractions import Fraction
def form(M,c):
    diagonal=2-c*(np.arange(1,M+1,dtype=float)**(-2)-(M+1.)**(-2))
    diagonal[-1]-=1
    if M==1:return diagonal[0]
    return eigh_tridiagonal(diagonal,-np.ones(M-1),select='i',select_range=(0,0),
                             eigvals_only=True,tol=2.e-16)[0]
def bad(M,c,exact=False):
    # Zero-energy solution normalized to start with positive unit slope.
    if exact:
        slope=x=Fraction(1)
        c=Fraction(c)
    else: slope=x=np.longdouble(1)
    for i in range(1,M+1):
        if exact: v=Fraction(1,i*i)-Fraction(1,(M+1)**2)
        else: v=1./(i*i)-1./(M+1)**2
        slope-=c*v*x
        if slope<0:return True
        x+=slope
    return False
def first(c):
    hi=1
    while hi<=65536 and not bad(hi,c):hi*=2
    if hi>65536:return ''
    lo=0
    while hi-lo>1:
        mid=(hi+lo)//2
        if bad(mid,c): hi=mid
        else:lo=mid
    assert bad(hi,c,True) and not bad(hi-1,c,True)
    return hi
records,limits=[],[]
for k in range(2,17):
    M=2**k
    lo,hi=0.,4.
    for _ in range(36):
        c=(lo+hi)/2.
        if bad(M,c):hi=c
        else:lo=c
    limits.append(dict(length=M,critical=(lo+hi)/2,excess=lo-.25))
for c in [.25,.5,1.,2.]:
    fail=first(c)
    for M in sorted(set([2**k for k in range(2,17)]+([fail,max(1,fail-1)] if fail else []))):
        mn=form(M,c)
        flag=bad(M,c)
        assert flag==(mn<0)
        records.append(dict(c=c,M=M,least=mn,negative=int(flag),first_failure=fail))
print([(r['c'],r['first_failure']) for r in records if r['M']==4])
save("prefix-steps",records)
save("prefix-limit",limits)
def potential(n,M,c):
    i=np.arange(1,n+1,dtype=float)
    if M: i=np.minimum(i,M+1.)
    return c*(1.-1./i**2)
def calc(n,M,c,t):
    q=potential(n,M,c)
    e,V=eigh_tridiagonal(q,np.ones(n-1))
    a=(V[:8]*V[0])@np.exp(-1j*np.outer(e,t))
    return np.sum(abs(a)**2,axis=0)
rows,controls=[],[]
times=np.arange(0,80.5,.5)
for c in [0.,.25,.5,1.,2.]:
    n=384
    curve=calc(n,0,c,times)
    H=diags([np.ones(n-1),potential(n,0,c),np.ones(n-1)],[-1,0,1])
    v=expm_multiply(-60j*H,np.eye(n)[0])
    assert abs(sum(abs(v[:8])**2)-curve[120])<1.e-8
    if c==0:
        j=np.arange(8)[:,None]
        assert max(abs(curve-np.sum((jv(j,2*times)+jv(j+2,2*times))**2,axis=0)))<1.e-8
    for size in [64,128,256,384]:
        for bits in [8,16,64,128,0]:
            if bits>=size: continue
            prob=calc(size,bits,c,[60.])[0]
            controls.append(dict(c=c,sites=size,charged=bits or 'all',miss60=prob,delta=abs(prob-curve[120])))
    assert abs(calc(256,0,c,[60.])[0]-curve[120])<1.e-8
    rows.extend(dict(c=c,time=t,miss_first8=p) for t,p in zip(times,curve))
save('prefix-data',rows)
save('prefix-checks',controls)
fig,(a,b)=figure('prefix','The order of the two limits matters',size=(10.4,3.8))
a.semilogx([r['length'] for r in limits],[r['critical'] for r in limits],color=blue,marker='.')
a.axhline(.25,color=gray,ls='--',label='Infinite threshold 0.25')
a.set(title='Stop charging after a finite prefix',xlabel='Number of charged bits',ylabel='Critical coefficient')
a.legend(fontsize=8)
for c,col in zip([.25,.5,1.,2.],[blue,orange,green,gray]):
    b.semilogy(times,[r['miss_first8'] for r in rows if r['c']==c],label=f'c = {c:g}',color=col)
b.set(title='Read just the first eight bits',xlabel='Time in inverse hopping units',ylabel='Probability of any missing mark')
b.legend(fontsize=8,ncol=2,loc='lower left')
finish(fig,'prefix')
