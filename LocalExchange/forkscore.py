"""Continuous score, exhaustive support via integer ranges, independent LP and trials."""
from fractions import Fraction as F
from decimal import Decimal as Dec, localcontext
from scipy.optimize import linprog,minimize_scalar
from common import np,save,figure,finish,blue,orange,green,gray
name='forkscore'
rng=np.random.default_rng(73022)
eps=1e-9
def H(x):
    return x*max(1-x,0)**2
def target(x):
    if x<=1:
        return H(x)
    if x>=2:
        return x*0
    return min(1,2*(x-1))*(x-1)*(2-x)**2/4
def factor(x):
    if x<=1:
        return x-1
    if x>=2:
        return x*0
    return min(1,2*(x-1))*(2-x)**2/(4*x)
def raw(a):
    u,v,w,z=a.T
    t=u+v
    b=w+z
    x=t+b
    first=t-(u-v)**2
    second=b-(w-z)**2
    old=(t<1)*first+(b<1)*second
    child=np.maximum(1-t,0)*first+np.maximum(1-b,0)*second
    mult=np.where(x<=1,x-1,np.minimum(1,2*(x-1))*np.maximum(2-x,0)**2/(4*np.maximum(x,1)))
    score=child+mult*((t-b)**2-x)
    assert min(score)>=-eps and max(score)<=.75+eps
    return score,child,old
check=[]
for den in (4,7,10,61):
    counter=0
    for j in range(3*den+1):
        x=F(j,den)
        for i in range(j//2+1):
            y,z=F(i,den),F(j-i,den)
            r=(y-z)**2-x
            lo=H(y)+H(z)+factor(x)*r
            hi=y*max(0,1-y)+z*max(0,1-z)+factor(x)*r
            assert target(x)<=lo<=hi<=F(3,4)
            if 1<x<2:
                assert H(y)+H(z)>=(2-x)**2*y*z/x
            counter+=1
    check.append(dict(denominator=den,pairs=counter,through=3))
data=[]
# Optimize the conditional mean over split probabilities, with extreme sub-splits
# minimizing the two last scores. No analytic moment multipliers in this LP.
for x in np.linspace(1,2,81):
    y=np.linspace(0,x/2,201)
    z=x-y
    values=y*np.maximum(1-y,0)**2+z*np.maximum(1-z,0)**2
    result=linprog(values,A_eq=np.stack((np.ones_like(y),(y-z)**2)),b_eq=[1,x],
                   method='highs',options={'primal_feasibility_tolerance':1e-10,'dual_feasibility_tolerance':1e-10})
    assert result.success
    sharp=(x-1)*(2-x)**2/4
    assert abs(result.fun-sharp)<eps
    # Continuous minimization on both sides of the cell boundary z=1.
    def value(y):
        return H(y)+H(x-y)+factor(x)*((2*y-x)**2-x)
    cuts=[0,x-1,x/2]
    opt=[value(a) for a in cuts]
    for a,b in zip(cuts,cuts[1:]):
        if b>a:
            opt.append(minimize_scalar(value,bounds=(a,b),method='bounded').fun)
    assert min(opt)>=target(x)-eps
    data.append(dict(x=x,sharp_child=sharp,lp=result.fun,continuous_weight=factor(x),
                     certified=target(x),min_score=min(opt)))
# Direct feasibility from all pairs versus a residual penalty on the same grid.
depths=[]
probe=[]
with localcontext() as ctx:
    ctx.prec=55
    for den in (4,10,20):
        n=16*den+1
        xs=[Dec(i)/den for i in range(n)]
        support=[True]*n
        V=[Dec(0)]*n
        for d in range(1,7):
            row=[]
            fresh=[]
            for j,x in enumerate(xs):
                residual=[(j-2*i)**2-j*den for i in range(j//2+1)]
                hits=[r for i,r in enumerate(residual) if support[i] and support[j-i]]
                fresh.append(bool(hits and min(hits)<=0<=max(hits)))
                if d==1 or x<=1:
                    val=H(x)
                elif d==2:
                    val=target(x)
                else:
                    m=min(V[i]+V[j-i]+Dec(max(0,r))/(den**2) for i,r in enumerate(residual))
                    val=m*m/(1+x+m)
                row.append(val)
            assert all(a==(b==0) for a,b in zip(fresh,row))
            support,V=fresh,row
            depths.append(dict(denominator=den,depth=d,grid=n,possible=sum(fresh),
                               zeros=row.count(0),smallest_positive=str(min(t for t in row if t>0))))
            for amount in ['1.5','2.5','3.5','4.5','7.5','12.5','13.5','13.9','14.1']:
                k=Dec(amount)*den
                if k==int(k):
                    probe.append(dict(denominator=den,depth=d,amount=amount,
                                      possible=int(support[int(k)]),penalty=str(V[int(k)])))
# Piecewise continuous readings, including exact and nearly unit readings.
rounding=[]
for u in [-.02,-.001,-1e-6,0.,1e-6,.001,.02]:
    a=np.array([[(1+u)/2,(1+u)/2,1,0]])
    sc,low,old=raw(a)
    assert sc[0]<=6*abs(u)+eps
    rounding.append(dict(shift=u,continuous=sc[0],child=low[0],old=old[0]))
# Stress test total l1 error propagation at the breakpoints with random patterns.
a=rng.dirichlet(np.ones(4),size=30000)*rng.choice([0,.5,1,1.5,2,4,100],(30000,1))
b=np.maximum(0,a+rng.uniform(-.001,.001,a.shape))
assert np.all(abs(raw(a)[0]-raw(b)[0])<=6*np.sum(abs(a-b),1)+eps)
def cutoff(n):
    return .002+.75*np.sqrt(np.log(1000)/(2*n))
records=[]
for n in (500,12000):
    # Two independently routed unit inputs.
    good=np.zeros((n,4))
    for _ in range(2):
        good[np.arange(n),rng.integers(4,size=n)]+=1
    bad=np.zeros((n,4))
    idx=np.arange(n)
    split=rng.random(n)<1/3
    start=2*rng.integers(2,size=n)
    bad[idx,start+rng.integers(2,size=n)]=np.where(split,.75,1.5)
    bad[idx,2-start+rng.integers(2,size=n)]=.75*split
    wrong=np.zeros((n,4))
    wrong[:,0]=2
    wave=np.full((n,4),.375)
    mix=np.where(rng.random((n,1))<.5,good,bad)
    for label,readings,expect in [('ordinary',good,0),('fraction',bad,1/32),
             ('all_left',wrong,0),('wave',wave,.3125),('half',mix,1/64)]:
        sc,low,old=raw(readings)
        err=1/64/np.sqrt(n) if label=='half' else 0
        assert abs(sc.mean()-expect)<=5*err+.0001
        t=readings[:,:2].sum(1)
        b=readings[:,2:].sum(1)
        records.append(dict(case=label,n=n,root_miss=np.mean((t-b)**2-t-b),
                       child=low.mean(),score=sc.mean(),expect=expect,threshold=cutoff(n),
                       reject=int(sc.mean()>cutoff(n)),root_fraction=np.mean(t+b==1.5)))
power=[]
for n in (500,4000,8000,12000,50000,65000):
    power.append(dict(n=n,threshold=cutoff(n),gap_for_999_power=2*cutoff(n),
                      full=int(2*cutoff(n)<1/32),half=int(2*cutoff(n)<1/64)))
for tag,rows in zip(('data','checks','depths','probes','rounding','trials','power'),
                    (data,check,depths,probe,rounding,records,power)):
    save(name+'-'+tag,rows)
fig,(ax,bx)=figure(name,'Two divisions give a continuous test for fractional totals',(10.4,4.2))
xx=[r['x'] for r in data]
ax.plot(xx,[r['sharp_child'] for r in data],lw=2,color=blue,label='Best possible if first fork passes')
ax.scatter(xx[::5],[r['lp'] for r in data[::5]],color=orange,zorder=4,s=17,label='Optimized split probabilities')
ax.plot(xx,[r['certified'] for r in data],ls='--',color=green,lw=2,label='Guaranteed on each trial')
ax.set(xlabel='Total in candidate units',ylabel='Lower bound on score',ylim=(-.001,.055))
ax.legend(fontsize=8.7)
u=np.linspace(-.02,.02,601)
a=np.array([[(1+r)/2,(1+r)/2,1,0] for r in u])
sc,low,old=raw(a)
bx.plot(1+u,old,color=orange,drawstyle='steps-post',lw=2,label='Previous sharp cutoff')
bx.plot(1+u,sc,color=green,lw=2,label='Continuous score')
bx.set(xlabel='Left total in a nearly balanced example',ylabel='Score',ylim=(-.035,1.09))
bx.legend(loc='center left',fontsize=9)
finish(fig,name)
