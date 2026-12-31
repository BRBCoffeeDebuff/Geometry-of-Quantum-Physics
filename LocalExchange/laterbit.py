"""65Y. Simultaneous late predictions at fixed stationary binary triples."""
from common import np, save, figure, finish, blue, orange,green,gray
from scipy.linalg import expm
from scipy.optimize import linprog
rng=np.random.default_rng(65025)
primary=(.5,.125,5/64,1/32)


def bounds(table,t):
    q,e,z,w=table
    V=q*(1-q)
    if e==0:
        return 0.,0.
    a=1-e/V
    b=1-(2*e-z-w)/V
    c=1-(z+w)/e
    return 2*e*(1-c**t)/(1-c),2*V*(1-a*(b/a)**(t-1))


def generator(table,fraction):
    q,e,z,w=table
    n=np.array([q,1-q])
    if e==0:
        return n,np.zeros((2,2)),np.arange(2),0.
    V=q*(1-q)
    # Linear interpolation in reset probability up to the positivity boundary.
    eta=fraction*(e-z-w)/(V-e)
    f=(e-eta*V)/(1-eta)
    H=(np.array([z,w])-2*eta*e*n[::-1]+eta**2*n*n[::-1]**2)/(f*(1-eta)**2)
    assert 0<H.sum()<1
    active=f/H
    extra=n-active
    assert min(extra)>-1.e-10
    use=np.flatnonzero(extra>1.e-11)
    p=np.r_[active,extra[use]]
    p=p/p.sum()
    y=np.r_[0,1,use].astype(int)
    L=-np.log1p(-eta)*(p[None,:]-np.eye(len(p)))
    rate=-np.log1p(-H.sum())
    L[:2,:2]+=rate/H.sum()*np.array([[-H[0],H[0]],[H[1],-H[1]]])
    assert abs(p[:,None]*L-(p[:,None]*L).T).max()<1.e-9
    return p,L,y,eta


def law(p,L,y):
    P=expm(L)
    result=np.zeros(8)
    for i,j,k in np.ndindex((len(y),)*3):
        result[4*y[i]+2*y[j]+y[k]]+=p[i]*P[i,j]*P[j,k]
    return result


def observe(p,L,y,t):
    T=expm(t*L)
    return 2*(p*(1-y))@T@y


def check(table,fractions,times):
    q,e,z,w=table
    wanted=np.array([q-2*e+z,e-z,w,e-w,e-z,z,e-w,1-q-2*e+w])
    results=[]
    for f in fractions:
        p,L,y,eta=generator(table,f)
        discrepancy=abs(law(p,L,y)-wanted).max()
        assert discrepancy<1.e-9
        for t in times:
            lo,hi=bounds(table,t)
            D=observe(p,L,y,t)
            assert lo-1.e-9<=D<=hi+1.e-9
            if f==0:
                assert abs(D-lo)<1.e-9
            if e>0:
                V=q*(1-q)
                a=1-e/V
                b=1-(2*e-z-w)/V
                d=1-eta
                x=(a*d-b)/(d-a)
                if abs(b-a*a)<1.e-13:
                    pred=2*V*(1-a**t)
                else:
                    pred=2*V*(1-((a-x)*d**t+(d-a)*max(x,0.)**t)/(d-x))
                assert abs(D-pred)<1.e-9
            results.append(dict(q=q,e=e,z=z,w=w,reset_fraction=f,reset=eta,states=len(p),delay=t,
                                triple_error=discrepancy,minimum=lo,actual=D,supremum=hi))
    return results


rows=check(primary,[0.,.01,.4,.8,.99,.99999999],np.arange(2.,15.01,.25))
save('laterbit-data',rows)
ctrl=[]
for x in [(.4,.12,.05,.04),(.5,.2,.08,.08),(.7,.1,.03,.06),(.5,0.,0.,0.)]:
    ctrl+=check(x,[0.,.2,.8,.99,.999],[2.01,3.,4.5,12.,100.])
save('laterbit-check',ctrl)
# Optimize probability weights on a spectral grid. This calculation sees
# a and b only and does not use the reconstructed generators.
grid=[]
for count in (31,101,401,1601,6401):
    x=np.linspace(0.,1.,count)
    def lp(s):
        r=linprog(s*x**12,A_eq=np.array([1+x*0,x,x*x]),b_eq=[1,.5,.4375],
                  options={'dual_feasibility_tolerance':1.e-10,'primal_feasibility_tolerance':1.e-10})
        assert r.success
        return .5*(1-s*r.fun)
    lo,hi=bounds(primary,12.)
    grid.append(dict(mesh=count,lower=lp(-1),upper=lp(1),min_error=lp(-1)-lo,max_error=lp(1)-hi))
save('laterbit-grid',grid)
assert max(abs(grid[-1][k]) for k in ('min_error','max_error'))<1.e-7

N=100000
u=.125
beta=sum(k*u**(k-1) for k in range(1,12))
alpha=sum(u**k for k in range(12))-(1+u)*beta
trials=[]
for label,frac in [('isolated',0.),('connected',.8),('near upper',.99999999),('restore at 12',.8)]:
    p,L,y,eta=generator(primary,frac)
    D=np.array([observe(p,L,y,k) for k in [1,2,12]])
    if label=='restore at 12':
        D[-1]=0.
    obs=rng.binomial(N,D)/N
    score=obs@np.array([alpha,beta,-1])
    trials.append(dict(case=label,true12=D[-1],first=obs[0],second=obs[1],late=obs[2],
                       statistic=score,reject=int(score>.035)))
assert [x['reject'] for x in trials]==[0,0,0,1]
save('laterbit-trials',trials)
fig,(a,b)=figure('laterbit','Three early readings set a sharp range for later endpoint changes')
r=[x for x in rows if x['reset_fraction']==0.]
ts=[x['delay'] for x in r]
a.fill_between(ts,[x['minimum'] for x in r],[x['supremum'] for x in r],color=green,alpha=.15)
for f,clr,label in [(0.,blue,'Isolated state'),(.8,orange,'Connected'),(.99999999,green,'Near upper limit')]:
    a.plot(ts,[x['actual'] for x in rows if x['reset_fraction']==f],c=clr,label=label,lw=2)
a.axvline(12,c=gray,ls=':')
a.set(xlabel='Delay in sampling intervals',ylabel='Different endpoints',ylim=(.24,.57))
a.legend(fontsize=8,loc='upper left')
fs=np.linspace(0,.9999999,121)
vals=[observe(*generator(primary,f)[:3],12.) for f in fs]
assert min(np.diff(vals))>=-1.e-10
b.plot(fs,vals,c=blue,lw=2)
b.axhline(hi,c=green,ls='--')
b.axhline(lo,c=gray,ls=':')
b.set(xlabel='Reset probability as fraction of its limit',ylabel='Different endpoints at twelve intervals')
finish(fig,'laterbit')
