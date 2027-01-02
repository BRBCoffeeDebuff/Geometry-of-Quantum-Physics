"""A single fixed-deadline bit. The certificate uses only rational arithmetic."""
from fractions import Fraction as F
from math import factorial
from functools import lru_cache
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import solve_ivp
name='latebit'
eta=F(1,10)
T=np.log(100001.)
degree=18
tail=F(21,10)**(degree+1)/factorial(degree+1)/(1-F(21,10)/(degree+2))
assert tail<F(1,10**10)
def pitch(x,p):
    return x/(x+p),(1-x)/(2-p-x)
@lru_cache(None)
def power(x,p):
    d,e=pitch(x,p)
    # Coordinates (center, sqrt(2)*leaf1, sqrt(2)*leaf2).
    # Successive real Taylor coefficients, phase factors (-i)^n.
    c,u,v=F(1),F(0),F(0)
    a=[F(0),F(0)]
    b=[F(0),F(0)]
    for n in range(1,degree+1):
        r=F(3,2*n)
        c,u,v=r*(-c+u+v)/5,r*(F(2,5)*c+d*u),r*(F(2,5)*c+e*v)
        sign=(-1)**(n//2)
        a[n%2]+=sign*u
        b[n%2]+=sign*v
    return tuple((s*s+t*t)/2 for s,t in (a,b))
@lru_cache(None)
def J(r):
    # integral_eta^r (1-u)^2/u^2 du. Bound log(r/eta) by atanh.
    z=(r-eta)/(r+eta)
    n=42
    log=2*sum(z**(2*k+1)/(2*k+1) for k in range(n))
    extra=2*z**(2*n+1)/((2*n+1)*(1-z*z))
    upper=r-1/r-eta+1/eta-2*log
    return max(F(0),upper-2*extra),upper
def exceeds(M,m,cut,lower):
    # True if the selected bound exceeds cut. Infinity on exact positive tie.
    if M<=0: return not lower
    if M<=m: return True
    if m<=eta*M: return False
    l,h=J(F(m,M))
    val=l if lower else h
    return M*m*val>cut*(M-m)**3
def cover(p,lo,hi,depth):
    scale=10**8
    def outward(v,e):
        return max(0,(v-e)*scale//1),min(scale,-(-(v+e)*scale//1))
    stack=[(F(0),F(1),0)]
    yes=no=F(0)
    cells=0
    while stack:
        left,right,k=stack.pop()
        mid=(left+right)/2
        cells+=1
        e=2*tail+3*max(abs(d-r) for x in (left,right)
                           for d,r in zip(pitch(x,p),pitch(mid,p)))
        low,high=sorted(power(mid,p))
        m1,m2=outward(low,e)
        M1,M2=outward(high,e)
        if exceeds(M2,m1,F(hi,scale),True):
            yes+=right-left
        elif not exceeds(M1,m2,F(lo,scale),False):
            no+=right-left
        elif k<depth:
            stack.extend([(left,mid,k+1),(mid,right,k+1)])
    return yes,1-no,cells
def waves(p,x):
    A=np.zeros((len(x),3,3))
    A[:,0,0]=-.2
    A[:,1,1],A[:,2,2]=pitch(x,p)
    A[:,0,1:]=A[:,1:,0]=.4/np.sqrt(2)
    e,U=np.linalg.eigh(A)
    return abs((U@(U[:,0,:]*np.exp(-1.5j*e))[:,:,None])[:,1:,0])**2
def times(q):
    m,M=np.sort(q,axis=1).T
    r=m/M
    assert r.min()>.1
    j=r-1/r+9.9-2*np.log(10*r)
    return np.log1p(M*m*j/(M-m)**3)
def independent(p,x,phase):
    d,e=pitch(x,p)
    a=.4/np.sqrt(2)*np.exp(1j*np.array(phase))
    H=np.diag([-.2,d,e]).astype(complex)
    H[1:,0],H[0,1:]=a,a.conj()
    y=solve_ivp(lambda t,v:-1j*H@v,(0,1.5),[1.+0j,0j,0j],rtol=2e-13,atol=2e-15)
    w=abs(y.y[1:,-1])**2
    def event(t,u): return min(u)-.1*max(u)
    event.terminal=True
    s=solve_ivp(lambda t,u:u*(1-u-2*u[::-1]),(0,150),w,events=event,rtol=2e-12,atol=1e-14)
    assert y.success and s.status==1
    return s.t[-1]
bounds=[]
for p in (F(1,2),F(1,10)):
    for lo,hi,depth in ((100000,100000,10),(100000,100000,17),(95000,95000,15),
                        (105000,105000,15)):
        a,c,n=cover(p,lo,hi,depth)
        print('cover',p,lo,depth,float(a),float(c),n,flush=True)
        bounds.append(dict(p=float(p),cut=lo,depth=depth,cells=n,low=float(a),high=float(c),
                         lo_exact=str(a),hi_exact=str(c)))
save(name+'-bounds',bounds)
data=[]
rng=np.random.default_rng(8422)
fig,(ax,bx)=figure(name,'Can a clock tell two identical mixtures apart?',(11.,4.1))
for p,col in ((.5,blue),(.1,orange)):
    N=2**18
    u=rng.uniform(size=N)
    x=np.where(rng.integers(2,size=N)==1,u,1-u)
    q=waves(p,x)
    ts=times(q)
    r=x[:16]
    brute=np.array([independent(p,z,rng.uniform(-np.pi,np.pi,2)) for z in r])
    err=max(abs(ts[:len(r)]-brute))
    assert err<1e-6
    # Conditional minimum a and a clock that reflects it on some entire rays.
    t1,t2=x/p,(1-x)/(1-p)
    a=np.minimum(t1,t2)
    other=np.maximum(t1,t2)
    flip=(other-1)>2*(1-a)
    alt=np.where(flip,1-a,a)
    for w in (95000,100000,105000):
        B=[z for z in bounds if z['p']==p and z['cut']==w and z['depth']>10][0]
        t=np.log1p(w)
        y=np.mean(ts>t)
        assert B['low']-6*np.sqrt(y*(1-y)/N)<y<B['high']+6*np.sqrt(y*(1-y)/N)
        data.append(dict(p=p,cut=w,observed=y,N=N,lo=B['low'],hi=B['high'],
                     direct_err=err,late_and_1=np.mean((ts>t)&(x<p)),late_and_2=np.mean((ts>t)&(x>p)),
                     min_late=np.mean(a>.6),folded_late=np.mean(alt>.6),equal_inhibition=np.mean(q.min(axis=1)>.1*q.max(axis=1))))
    grid=(np.arange(24000)+.5)/24000
    dt=times(waves(p,grid))
    ax.plot(grid,dt,color=col,label=f'{p:.0%} / {1-p:.0%}')
    t=np.linspace(7,23,221)
    bx.plot(t,1-np.searchsorted(np.sort(dt),t)/len(dt),color=col,label=f'{p:.0%} / {1-p:.0%}')
    bx.plot(T,np.mean(dt>T),'o',color=col)
ax.set(xlabel='Hidden share of port 1',ylabel='Time × growth rate',ylim=(5,25),title='A close finish takes longer')
ax.axhline(T,color=gray,ls=':',label='Fixed deadline')
ax.legend(fontsize=9)
bx.set(xlabel='Deadline × growth rate',ylabel='Unresolved fraction',ylim=(-.02,1.02),title='The local late bit changes frequency')
bx.axvline(T,color=gray,ls=':')
bx.legend(fontsize=9)
finish(fig,name)
save(name+'-data',data)
l=next(z['low'] for z in bounds if z['p']==.5 and z['cut']==105000)
u=next(z['high'] for z in bounds if z['p']==.1 and z['cut']==95000)
gap=l-u-.04
assert gap>0
# Independent Bernoulli samples at worst-case probabilities and null.
# Use a simple conservative cut and Hoeffding bound for paired differences.
n=int(np.ceil(8*np.log(1000)/gap**2))
rows=[]
for tag,v1,v2 in [('worst',l-.02,u+.02),('quantum',.5,.5),('synchronized',.4,.4)]:
    z=rng.binomial(n,v1,20000)-rng.binomial(n,v2,20000)
    rows.append(dict(case=tag,p1=v1,p2=v2,N_per=n,cut=gap/2,lower_gap=gap,
              tests=len(z),above=sum(z>n*gap/2)))
save(name+'-trials',rows)
