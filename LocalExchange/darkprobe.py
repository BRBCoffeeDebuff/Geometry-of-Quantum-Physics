"""Orthogonal projection onto a dark splitter port and an independent classical bound."""
from common import np,save,figure,finish,blue,green,orange,gray
from math import comb,sqrt,isqrt
from fractions import Fraction as F
from scipy.stats import binom
from scipy.linalg import expm
name="darkprobe"


def arrays(x,p,M,N):
    # r groups the two vacuum events separately. Omit reference levels > M.
    n=np.arange(N+1)
    col=binom.pmf(np.arange(M+1)[:,None],n[None,:],x/(1+x))
    v=np.vstack([col[0]*(n==1),col[0]*(n!=1),col[1:]])
    r=(1-x)*np.r_[p,1-p,x**np.arange(1,M+1)]
    return r,v


def fit(x,p,M,N,steps):
    r,v=arrays(x,p,M,N)
    n=np.arange(N+1)
    t=((1+x)/2)**n
    t/=t.sum()
    for _ in range(steps):
        g=np.sqrt(r/(v@t))
        t*=v.T@g
        t/=t.sum()
    y=v@t
    g=np.sqrt(r/y)
    return t,g



from scipy.optimize import minimize


def dual(x,p,M,N):
    r,v=arrays(x,p,M,N)
    gt=.1
    limit=1-gt*(1-v.sum(axis=0))
    def obj(g):
        return np.sum(r/g),-r/g**2
    sol=minimize(obj,np.ones(len(r)),jac=True,method="SLSQP",bounds=[(.02,6)]*len(r),
                 constraints=[dict(type="ineq",fun=lambda g:limit-g@v,jac=lambda g:-v.T)],
                 options=dict(ftol=1e-13,maxiter=3000))
    return sol


def rational_certificate(x,p,M,N,t,g,record=False):
    # Convert floating candidate witnesses to rationals. No optimality assumption
    # or floating-point inequality is used in either endpoint.
    r=[(1-x)*p,(1-x)*(1-p)]+[(1-x)*x**i for i in range(1,M+1)]
    a=x/(1+x)
    prec=10**13
    tt=[max(1,round(float(v)*prec)) for v in t]
    weights=[F(round(float(v)*prec),prec) for v in g]
    gt=F(1,10)
    y=[F(0)]*len(r)
    sup=F(0)
    for n in range(N+2):
        num=[comb(n,i)*a.numerator**i*(a.denominator-a.numerator)**(n-i)
             for i in range(min(M,n)+1)]
        den=a.denominator**n
        if n==N+1:
            tail=gt+max(weights)*F(sum(num),den)
            break
        v=[num[0] if n==1 else 0,0 if n==1 else num[0]]+num[1:]
        for i,w in enumerate(v):
            y[i]+=F(w*tt[n],den*sum(tt))
        val=sum(w*b for w,b in zip(v,weights))
        sup=max(sup,(val+(den-sum(v))*gt)/den)
    factor=max(sup,tail)
    upper=factor*(sum(v/b for v,b in zip(r,weights))+x**(M+1)/gt)
    scale=10**15
    low=F(0)
    for v,w in zip(r,y):
        u=v*w
        low+=F(isqrt((u.numerator*scale**2)//u.denominator),scale)
    lower=low**2
    assert lower<=upper and all(w>0 for w in weights)
    if p>F(1,4):
        assert weights[0]>=weights[1]
    if p<F(1,4):
        assert weights[0]<=weights[1]
    if record:
        for n,z in enumerate(tt):
            witness.append(dict(x=float(x),p=float(p),index=n,mixture_numerator=z,
                                dual_times_1e13=int(weights[n]*prec) if n<len(weights) else ""))
    counts=10**11
    return dict(lower_dark=(lower*counts).__floor__()/counts,
                upper_dark=min(1,(upper*counts).__ceil__()/counts),
                sup_finite=float(sup),tail_cap=float(tail))


def optimum(x,p,M,N,steps,record=False):
    q,y=float(x),float(p)
    t,_=fit(q,y,M,N,steps)
    s=dual(q,y,M,N)
    assert len(s.x)==M+2
    r,v=arrays(q,y,M,N)
    pred=(np.sqrt(r)@np.sqrt(v@t))**2
    result=rational_certificate(x,p,M,N,t,s.x,record)
    data.append(dict(x=q,p=y,M=M,N=N,steps=steps,solver_success=int(s.success),
                     **result,raw_affinity=pred))
    return t,r,v


def darkcolumn(x,n):
    # Direct two-mode splitter evolution on the entire n-photon sector.
    i=np.arange(n)
    gen=np.diag(np.sqrt((i+1)*(n-i)),-1)
    return expm(np.arctan(np.sqrt(x))*(gen-gen.T))[:,0]


def testangle(x,p,M,N,t,r,v):
    # Build physical joint probability amplitudes of the lower witness,
    # then use the generator, not the binomial expression, at readout.
    w=np.sqrt((r/(v@t))[:,None]*v*t)
    w=np.vstack([w[0]+w[1],w[2:]])
    lit=vanish=0.
    for n in range(N+1):
        d=darkcolumn(x,n)
        z=w[:n+1,n]
        vanish+=float(d[:len(z)]@z)**2
        lit+=float((d[:len(z)]**2)@(z**2))
    return dict(x=x,p=p,M=M,N=N,direct_dark=vanish,
                dephased_dark=lit,affinity_bound=(np.sqrt(r)@np.sqrt(v@t))**2,
                omitted_trace=x**(M+1),p_observed=w[0,1]**2/(1-x))


def benchmark(x,m):
    # Exact Gaussian device from coherent-state preparation:
    # condition on joint total and use the beam-splitter amplitudes.
    z=(1+x)/2
    ideal=broken=err=0.
    for n in range(m+1):
        k=np.arange(n+1)
        d=darkcolumn(x,n)
        v=np.array([sqrt(comb(n,i)*x**i/(1+x)**n) for i in k])
        err=max(err,np.max(abs(d-v)))
        ideal+=(1-z)*z**n*(d@v)**2
        broken+=(1-z)*z**n*((d*d)@(v*v))
    return dict(x=x,last=m,ideal=ideal,randomized_reference=broken,
                truncated=z**(m+1),matrix_error=err)


data,witness,checks=[],[],[]
for x in (F(1,2),F(1,4)):
    for p in (F(98,100),F(1,2),F(1,4),F(1,20)):
        for M,N,k in [(8,70,2000),(20,170,8000)]:
            t,r,v=optimum(x,p,M,N,k,M==20)
            if M==8:
                row=testangle(float(x),float(p),M,N,t,r,v)
                assert row["direct_dark"]+1e-10>=row['affinity_bound']
                assert abs(row["p_observed"]-float(p))<1e-10
                checks.append(row)
        if p==F(98,100):
            assert data[-1]['upper_dark']-data[-1]['lower_dark']<.001
save(name+'-data',data)
save(name+'-witness',witness)
save(name+'-check',checks)
controls=[benchmark(x,m) for x in (0.,.25,.5) for m in (8,24,48,96)]
assert max(r['matrix_error'] for r in controls)<1.e-10
save(name+'-controls',controls)

# Evaluate the specific H=99 construction directly, summing amplitudes
# at fixed environmental flag. Dropping high reference levels in a coherent
# calculation costs at most the pure-state trace distance sqrt(x**(J+1)).
def earlier(x,J):
    # Same columns as 83J with separate labels for initial and extra branches.
    p={0:2/101,1:.98,101:1/5050}
    d=[{(k,k):sqrt(v) for k,v in p.items()},
       {(0,1):sqrt(.98),(100,101):sqrt(.02)}, {(99,101):1.},
       {(98,101):sqrt(3/99),(16,-3):sqrt(1-3/99)}]
    for n in range(3,J):
        a=.5/d[n][(4*(n+1),-n)]
        d.append({(4*n+3,-n):a,(4*n+8,-n-1):sqrt(1-a*a)})
    amplitudes={}
    for i,entries in enumerate(d):
        for (k,e),val in entries.items():
            c=sqrt(comb(i+k,i)*x**i/(1+x)**(i+k))
            key=(k+i,e)
            amplitudes[key]=amplitudes.get(key,0)+sqrt((1-x)*x**i)*val*c
    return dict(x=x,last=J,dark=sum(v*v for v in amplitudes.values()),
                norm_bound=2*x**((J+1)/2))


save(name+'-earlier',[earlier(x,m) for x in (.25,.5) for m in (10,32,80)])
trials=[]
for n in (512,1024,2048,4096):
    low=.8*(1-.99295)-.0002
    trials.append(dict(n=n,reject_if_at_most=2,click_floor=low,
                       false_reject=binom.cdf(2,n,low),power_at_ideal=binom.cdf(2,n,.0002)))
save(name+'-trials',trials)
fig,(ax,ay)=figure(name,"How much can a quiet port tell us?",(10.85,4.25))
for ax0,q in [(ax,.5),(ay,.25)]:
    rows=[r for r in data if r['x']==q and r['M']==20 and r['p']!=.25]
    for j,r in enumerate(rows):
        y1=1-r['upper_dark']
        y2=1-r['lower_dark']
        ax0.plot([j,j],[y1,y2],lw=5,c=blue)
        ax0.scatter(j,y1,c=blue,s=40,label="Guaranteed minimum" if j==0 else None)
        ax0.scatter(j,y2,facecolors='none',s=80,edgecolors=orange,
                    label="Achievable upper bound" if j==0 else None)
    ax0.set(yscale='log',xticks=[0,1,2],xticklabels=["98%","50%","5%"],
            xlabel="One photon on a blocked input",ylabel="Smallest nonempty-port probability",
            title=f"Pair probability ratio {q:g}",ylim=(5e-7,2e-2))
    ax0.grid(alpha=.16)
ax.legend(loc="lower left",fontsize=9)
finish(fig,name)
