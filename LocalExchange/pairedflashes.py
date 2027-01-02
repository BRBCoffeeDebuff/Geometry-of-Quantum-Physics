"""91L. A finite peak correction and four phase programs."""
from common import np, save, figure, finish, blue, orange, green, gray
from scipy.optimize import brentq,linprog
from scipy.integrate import quad
from scipy.linalg import hadamard
from scipy.stats import binom
from fractions import Fraction as F
from math import factorial
name='pairedflashes'
rng=np.random.default_rng(91012)


def loss(r):
    return r/2+np.sin(2*np.pi*r)/(4*np.pi)+np.sin(np.pi*r)**2/4


def area(r):
    return r*r/4+(1-np.cos(2*np.pi*r))/(8*np.pi**2)+r/8-np.sin(2*np.pi*r)/(16*np.pi)


def lower(m,A):
    r=.25 if A/m>=loss(.25) else brentq(lambda x:loss(x)-A/m,0,.25)
    assert abs(quad(loss,0,r)[0]-area(r))<1.e-9
    return r,max(A,(m-1)/2+2*r-2*m*area(r)/A)


def pair(m,A):
    g=m//2
    d=A/m
    assert d<=.5
    outer=hadamard(g)
    code=np.zeros(g)
    clock=0.
    alpha=0.
    gram=np.zeros((m,m),complex)
    rate=0.
    for j in range(g):
        for start in [0,.5]:
            def wave(x):
                return np.kron(np.exp(2j*np.pi*code),
                               np.exp(2j*np.pi*np.array([0,alpha+start+x])))
            # Integrate the phase ramp on each lit segment by Gauss quadrature.
            nodes,wt=np.polynomial.legendre.leggauss(18)
            for t,w in zip(d*(1+nodes)/2,wt*d/2):
                q=wave(t)
                gram+=w*np.outer(q,q.conj())/A
        rate=max(rate,np.ptp(np.tile([0.,1.],g)))
        alpha+=.5+d
        clock+=.5+d
        if j<g-1:
            switch=outer[j]!=outer[j+1]
            code+=switch*.5
            rate=max(rate,np.ptp(np.repeat(switch.astype(float),2)))
            clock+=.5
    err=np.max(abs(gram-np.eye(m)))
    assert err<1e-8 and rate<=1 and abs(clock-((m-1)/2+A/2))<1e-9
    return clock,err,rate


rows=[]
for m in [4,8,16]:
    for A in [.05,.25,.6,.9,1,1.5]:
        r,v=lower(m,A)
        T,e,f=pair(m,A)
        assert v<=T+1.e-9
        rows.append(dict(m=m,A=A,r=r,lower=v,upper=T,signs=(m-1)/2+A,
                         harmonic=max(A,((m-1)**2+A)/m),maximum_speed=f,
                         gram_error=e,overlap_speed_if_parallel=2))
save(name+'-data',rows)


def cap(t):
    return np.cos(np.pi*np.minimum(abs(t),.5))**2


def rational_kernel(u):
    # 3.14159 < pi < 355/113. Use a lower Taylor sum on [0,pi].
    x=2*F(355,113)*u
    if x>=F(314159,100000):
        return 0
    y=sum((-1)**k*x**(2*k)/factorial(2*k) for k in range(10))
    return max(0,int((1+y)*10**9/2))


def validate(T,n,weights):
    # Completely integer/rational lower estimate after the sampling law
    # is chosen. K has Lipschitz derivative at most 2*pi^2.
    D=F(str(T))/n
    K=[rational_kernel(j*D) for j in range(n+1)]
    values=[sum(q*K[abs(i-j)] for j,q in enumerate(weights)) for i in range(n+1)]
    remaining=F(1)
    v=0
    for i in sorted(range(n+1),key=values.__getitem__):
        mass=min(remaining,D/F(3,5)/(2 if i in (0,n) else 1))
        v+=mass*values[i]
        remaining-=mass
    assert remaining==0
    return v/(10**9*sum(weights))-F(355,113)**2*D*D/4


grid=[]
proof=[]
for n in [40,80,160]:
    for T in [1.5,1.6,1.65,1.66,1.67,1.68,1.7,1.75,1.8]:
        t=np.linspace(0,T,n+1)
        h=T/n
        maxima=np.full(n+1,h/.6)
        maxima[[0,-1]]*=.5
        kernel=cap(t[:,None]-t[None,:])
        sol=linprog(np.r_[np.zeros(n+1),1.],A_ub=np.c_[kernel,-np.ones(n+1)],
                    b_ub=np.zeros(n+1),A_eq=np.r_[np.ones(n+1),0][None,:],b_eq=[1],
                    bounds=[(0,e) for e in maxima]+[(0,None)],
                    options={'primal_feasibility_tolerance':1e-10,'dual_feasibility_tolerance':1e-10})
        assert sol.success and max(kernel@sol.x[:-1])-sol.fun<1.e-8
        w=[max(0,int(round(-1.e9*x))) for x in sol.ineqlin.marginals]
        cert=validate(T,n,w)
        assert cert<=sol.fun+1.e-8
        grid.append(dict(n=n,duration=T,primal=sol.fun,validated=float(cert),
                         excludes=int(cert>F(1,4)),numerator=cert.numerator,denominator=cert.denominator))
        if n==160:
            proof.extend(dict(duration=T,node=i,weight=v) for i,v in enumerate(w) if v)
save(name+'-mesh',grid)
save(name+'-weights',proof)

T=1.5
r=.125
A=.60
floor=(.5-2*area(r)/A)/(T-2*r+.5)
N=100000
limit=floor-.005-np.sqrt(np.log(200)/(2*N))
crit=int(np.ceil(limit*N))-1
power=[]
for mode,p in [('reset',.25),('floor',floor)]:
    for eta in [1,.999,.995,.99,.98]:
        prob=1-eta*(1-p)
        hits=rng.binomial(N,prob,size=30000)<=crit
        power.append(dict(mode=mode,eta=eta,ideal=p,observed=prob,limit=limit,
                          min_return=floor,critical_count=crit,power=binom.cdf(crit,N,prob),
                          mc=hits.mean(),se=hits.std()/np.sqrt(len(hits))))
save(name+'-power',power)
fig,(ax,bx)=figure(name,'Let the phase move while the light is on',(11,4.1))
t=np.array([0,.65,1.15,1.8])
ax.plot(t,[0,.65,.65,1.30],label='Inner phase',color=blue)
ax.plot(t,[0,0,.5,.5],label='Outer phase',color=orange)
for a in [0,.5,1.15,1.65]:
    ax.axvspan(a,a+.15,color=green,alpha=.16)
ax.set(xlabel='Time in cycles at maximum relative speed',ylabel='Phase in cycles',xlim=(0,1.8))
ax.legend(fontsize=8,loc='upper left')
a=np.linspace(.01,1,180)
bx.fill_between(a,[lower(4,z)[1] for z in a],1.5+.5*a,color=gray,alpha=.1)
bx.plot(a,1.5+.5*a,color=blue,label='Paired flashes')
bx.plot(a,[lower(4,z)[1] for z in a],color=green,label='Shifted reference bound')
bx.plot(a,1.5+a,color=orange,ls='--',label='Stationary flashes')
verified=max(u['duration'] for u in grid if u['excludes'])
bx.scatter([.6],[verified],color=gray,marker='^',s=60,label='Verified exclusion')
bx.set(xlabel='Minimum on-time',ylabel='Duration for four signals')
bx.legend(fontsize=8)
finish(fig,name)

# Exploratory three-point certificate at T=1.65. Exact formulas are in
# the note. Independently check sign regions and a quadrature with knots.
d=.15
T=1.5+d
theta=np.arctan2(2*np.cos(np.pi*d),1-np.sin(np.pi*d))
r=.5*d+theta/(2*np.pi)
beta=np.sin(theta)
refs=np.array([r,T/2,T-r])
w=np.array([1,beta,1])/(2+beta)


def witness(x):
    return w@cap(refs-x)


critical=witness(d)
segments=[]
for j in range(7):
    left=j//2*.5+(d if j%2 else 0)
    right=(j+1)//2*.5+(d if j%2==0 else 0)
    y=np.linspace(left,right,1001)
    z=w@cap(refs[:,None]-y)
    if j%2:
        assert z.min()>=critical-1e-10
    else:
        assert z.max()<=critical+1e-10
    integral=quad(witness,left,right,points=np.r_[refs-.5,refs+.5],epsabs=1.e-12)[0]
    segments.append(dict(r=r,beta=beta,left=left,right=right,lit=1-j%2,
                         minimum=min(z),maximum=max(z),cut=critical,integral=integral))
assert abs(sum(k['integral'] for k in segments if k['lit'])/.6-.25)<1e-9
save(name+'-boundary',segments)
# Maximal phase speed on two equal groups. It passes all adjacent
# equalities but its four-wave Gram matrix has rank two.
grams=[]
for t in [0,.15,.4,.65,.82,1.2,1.5,1.65]:
    def response(s):
        return abs(np.vdot(np.exp(2j*np.pi*t*np.array([0,0,1,1])),
                           np.exp(2j*np.pi*s*np.array([0,0,1,1])))/4)**2
    def averaged(fun):
        return sum(quad(fun,j/2,j/2+d,points=[t-.5,t+.5])[0] for j in range(4))/.6
    grams.append(dict(reference=t,kernel=averaged(lambda s:cap(t-s)),actual=averaged(response)))
assert max(abs(g['actual']-.5) for g in grams)<1.e-8
save(name+'-rank',grams)
