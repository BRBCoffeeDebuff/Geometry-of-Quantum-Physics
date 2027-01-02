"""66P. Rational bounds for the response to coherent light at the blocked link."""
from common import np,save,figure,finish,blue,orange,green,gray
from fractions import Fraction as F
from math import factorial,prod,exp
from itertools import combinations_with_replacement
from collections import Counter
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply

rng=np.random.default_rng(66016)
t=F(4,5)
U,V=-100,-101


def moves(j,L):
    if j in (U,V):
        return [(j,222 if j==U else 622),(0,50)]
    out=[(i,-500) for i in (j-1,j+1) if abs(i)<=L]
    return out+([(U,50),(V,50)] if j==0 else [])


def cert(n,L,D):
    if n==0:
        return F(1),F(0),F(0)
    # Monomial vectors, common denominator 625**D * D!
    keys=[(0,)*n]
    positions={keys[0]:0}
    graph=[]
    for key in keys:
        dest=[]
        for j,m in Counter(key).items():
            old=list(key)
            old.remove(j)
            for k,w in moves(j,L):
                if k>0 and old and old[-1]>0:
                    continue
                new=tuple(sorted(old+[k]))
                if new not in positions:
                    positions[new]=len(keys)
                    keys.append(new)
                dest.append((positions[new],m*w))
        graph.append(dest)
    a=[1]+[0]*(len(keys)-1)
    re=[0]*len(keys)
    im=re.copy()
    den=625**D*factorial(D)
    weight=den
    for d in range(D+1):
        v=im if d%2 else re
        mult=(-1)**((d+1)//2)*weight
        b=[0]*len(keys)
        for i,c in enumerate(a):
            if c:
                v[i]+=c*mult
                for j,w in graph[i]:
                    b[j]+=c*w
        if d<D:
            weight//=625*(d+1)
        a=b
    num=sum((r*r+h*h)*prod(factorial(z) for z in Counter(key).values())
            for key,r,h in zip(keys,re,im) if key[-1]<=0)
    error=(F(11,5)*n*t)**(D+1)/factorial(D+1)
    # 2*sqrt(2*n) <= 8 for all n here, including both cuts.
    return F(num,den**2*factorial(n)),error*(2+error),8*t**(L+1)/factorial(L+1)


def sparse(n,L):
    # Normalized occupation vectors and undirected physical bonds.
    D=2*L+3
    end=L+3
    sites=range(end)
    def part(k):
        for occupied in combinations_with_replacement(sites,k):
            yield tuple(np.bincount(occupied,minlength=D))
    basis=list(part(n))
    blank=len(basis)
    for u in part(n-1):
        for j in range(end,D):
            basis.append(u[:j]+(1,)+u[j+1:])
    index={q:i for i,q in enumerate(basis)}
    links=[(i,i+1,-1) for i in range(2,D-1)]+[(0,end-1,.1),(1,end-1,.1)]
    row,col,data=[],[],[]
    for i,q in enumerate(basis):
        row.append(i); col.append(i); data.append(.444*q[0]+1.244*q[1])
        for a,b,w in links:
            if not q[a]:
                continue
            r=list(q); r[a]-=1; r[b]+=1
            j=index.get(tuple(r))
            if j is not None:
                row.extend([i,j]); col.extend([j,i]); data.extend([w*np.sqrt(q[a]*r[b])]*2)
    H=coo_matrix((data,(row,col)),shape=(len(basis),)*2).tocsr()
    initial=np.zeros(len(basis))
    initial[index[tuple(n if k==end-1 else 0 for k in range(D))]]=1
    v=expm_multiply(-.8j*H,initial)
    assert abs(np.linalg.norm(v)-1)<1e-10
    return np.linalg.norm(v[:blank])**2


vals=[]
rows=[]
for n in range(7):
    q,err,box=cert(n,7,52)
    y=sparse(n,7) if n else 1
    assert abs(y-float(q))<1e-9 and err<F(1,10**10)
    if n==2:
        assert abs(y-.3361265183313)<float(box)+1e-12
    vals.append((q,err+box))
    rows.append(dict(n=n,blank=float(q),taylor=float(err),boundary=float(box),sparse=y,
                     abs_diff=abs(y-float(q))))
save('blankcurve-sectors',rows)
checks=[]
for L in (3,5,7,10):
    for n in (1,2,3):
        y,e,b=cert(n,L,44)
        checks.append(dict(radius=L,n=n,blank=float(y),taylor=float(e),boundary=float(b)))
save('blankcurve-check',checks)


def bounds(x):
    a=sum((-x)**k/factorial(k) for k in range(21))
    lo=a-x**21/factorial(21)
    left=right=mass=F(0)
    for k,(q,r) in enumerate(vals):
        factor=x**k/factorial(k)
        left+=max(F(0),q-r)*factor
        right+=min(F(1),q+r)*factor
        mass+=factor
    return lo*left,min(F(1),a*right+1-lo*mass),1-lo*mass


data=[]
for i in range(51):
    x=F(i,100)
    l,h,_=bounds(x)
    u,v,tail=bounds(2*x)
    dark=F(99,100)
    low,high=dark**2*(u-h*h),dark**2*(v-l*l)
    assert high-low<F(5,10000)
    def mixed(w):
        return .99*(exp(-.2*w)+exp(-.6*w))/2
    # A response whose efficiency increases with mean, independent within a shot.
    def drifting(w):
        return .99*exp(-(.35+.05*w)*w)
    def contrast(f):
        return f(0)*f(2*x)-f(x)**2
    data.append(dict(mean=float(x),one_lo=float(l*dark),one_hi=float(h*dark),
                     both_lo=float(u*dark),both_hi=float(v*dark),
                     max_tail=float(tail),low=float(low),high=float(high),
                     random=contrast(mixed),display=0.,dose_dependent=contrast(drifting)))
save('blankcurve-data',data)
# Simulation uses independent interval midpoints, not an inferred full detector law.
trials=[]
for arm,p in [('vacuum and double',dark**2*(u+v)/2),('two singles',(dark*(l+h)/2)**2)]:
    y=rng.binomial(15000000,float(p))
    trials.append(dict(block=arm,mid_probability=float(p),success=y,other=15000000-y,
                       mean=y/15000000))
save('blankcurve-trials',trials)
fig,(a,b)=figure('blankcurve','How does the chance of a blank change with pulse strength?')
a.plot(range(7),[float(y) for y,_ in vals],'o-',c=blue,label='One-step link')
a.plot(range(7),float(vals[1][0])**np.arange(7),'s--',c=orange,label='Independent')
a.set(xlabel='Photons at the junction',ylabel='Blank before dark events',ylim=(0,1.05))
a.legend(fontsize=8)
x=[r['mean'] for r in data]
for k,name,c in [('random','Random efficiency',green),('display','Fixed efficiency',gray),
                 ('dose_dependent','Dose-dependent',orange),('high','Link upper bound',blue)]:
    b.plot(x,[r[k]*1000 for r in data],label=name,c=c)
b.set(xlabel='Mean photons in the weaker pulse',ylabel='Difference per thousand blocks')
b.legend(fontsize=8)
finish(fig,'blankcurve')
