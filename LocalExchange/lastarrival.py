"""Bounded mean of the sum of photon times, all times relative to launch."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import beta,binom
from scipy.optimize import linprog
from scipy.sparse import eye,hstack,csr_matrix,vstack
name='lastarrival'
rng=np.random.default_rng(73008)
scan,steps,checks,rare,trial,power=[],[],[],[],[],[]
alpha=.001/3
def game(L,m):
    if L==0:
        return 0.
    return L/(2*m) if L<m else 1-m/(2*L)
for L in [.05,.1,.25,.5,.8,1.,1.25,1.5,2.,3.,4.]:
    for m in (0.,.5,1.,2.):
        R=max(L,m)
        value=game(L,m)
        assert abs(value-L/R*(1-m/(2*R)))<1e-9
        scan.append(dict(mean_budget=L,mean_arrival=m,use=L/R,last=2*R,
                         guaranteed=value,fixed=max(0,1-m/L)))
# Maximize worst weighted coverage over all piecewise-constant schedules.
# Left edges are adversarial, with an unwatched tail beyond the grid.
# Dual of inner minimization: w(t)+b*t >= z+b*m, b>=0.
for m in (.5,1.,2.):
    L=1.
    for n in (32,128,512,2048):
        end=6.
        h=end/n
        t=h*np.arange(n)
        a=hstack([-eye(n),csr_matrix(np.c_[m-t,np.ones(n)])])
        budget=np.r_[np.ones(n)*h,0.,0.]
        last=np.r_[np.zeros(n),m-end,1.]
        A=vstack([a,csr_matrix(budget),csr_matrix(last)]).tocsr()
        result=linprog(np.r_[np.zeros(n+1),-1.],A_ub=A,b_ub=np.r_[np.zeros(n),L,0.],
                       bounds=[(0,1)]*n+[(0,None)]*2,method='highs')
        assert result.success
        w=result.x[:n]
        # Independent adversary against the optimized schedule.
        y=linprog(np.r_[w,0.],A_ub=[np.r_[t,end]],b_ub=[m],
                  A_eq=[np.ones(n+1)],b_eq=[1.],method='highs')
        assert y.success
        discrepancy=abs(y.fun+result.fun)
        exact=game(L,m)
        assert discrepancy<1e-9 and y.fun<=exact+1e-9
        assert y.fun>=game(L,m+h)-1e-9
        steps.append(dict(mu=m,n=n,width=h,value=y.fun,answer=exact,
                         shortfall=exact-y.fun,duality_error=discrepancy,
                         used=h*w.sum(),bound=game(L,m+h)))
# Direct integration of the nested time gate against deterministic records.
# One random gate applies to all photons together.
for tag,arrivals in [('vacuum',[]),('early',[0.]),('middle',[1.]),('late',[2.1]),
                     ('two',[.15,1.4]),('together',[.5,.5]),('many',[.05,.06,.5,2.6])]:
    t=np.array(arrivals)
    edges=np.unique(np.r_[0.,t[t<2.],2.])
    click=sum((b-a)*.25*(1-.2**sum(t<(a+b)/2)) for a,b in zip(edges,edges[1:]))
    fixed=1-.2**sum(t<.5)
    bound=.4*max(0.,int(len(t)>0)-sum(t)/2)
    assert click>=bound-1e-9
    checks.append(dict(case=tag,n=len(t),moment=t.sum(),click=click,fixed=fixed,
                       required=bound,valid=1))
# Per nonempty launch. Leak the stopping time and put the photon .01 later.
# In the second control arrival is fixed but the counter misses this polarization.
for tag,t in [('informed',.5+.01),('missed',.1)]:
    checks.append(dict(case=tag,n=1,moment=t,click=0.,fixed=0.,
                       required=.4*(1-t/2),valid=0))
# Rare admixture in place of a vacuum launch: confidence of absence and added cost.
for n in (5000,100000):
    for prob in (1e-4,1e-6,1e-9):
        for t in (10.,1e6,1e12):
            rare.append(dict(n=n,prob=prob,time=t,no_rare=np.exp(n*np.log1p(-prob)),
                             extra_mean=prob*t,extra_click=0.))
def lo(k,n):
    return beta.ppf(alpha,k,n+1-k) if k else 0.
def hi(k,n):
    return beta.ppf(1-alpha,k+1,n-k) if k<n else 1.
def predict(c,k,n):
    # Preregistered R=1, B=.1, L=.5 even if observed c differs.
    q=min(1.,.05+2*(hi(c,n)+.0005)/.78)
    return q,(1-q)*max(0.,lo(k,n)-.002-q)
for n in (5000,100000):
    times=rng.uniform(0.,2.,n)
    launched=rng.random(n)<.1
    use=rng.random(n)<.5
    deadline=rng.uniform(0.,2.,n)*use
    hit=rng.random(n)<.8
    c=np.count_nonzero(launched&(times<deadline)&hit)
    fixed=np.count_nonzero(launched&(times<.5)&hit)
    k=rng.binomial(n,.93)
    q,b=predict(c,k,n)
    assert abs(deadline.mean()-.5)<5*np.sqrt((2/3-.25)/n)
    assert abs(np.mean(launched*times)-.1)<5*np.sqrt((.4/3-.01)/n)
    for tag,v in [('intact',.747),('copy',.3735)]:
        j=rng.binomial(n,v)
        for x,f in [(k,.93),(j,v),(c,.02),(fixed,.02)]:
            assert abs(x/n-f)<5*np.sqrt(f*(1-f)/n)+.0001
        top=min(1.,hi(j,n)+.003)
        trial.append(dict(case=tag,n=n,listen=deadline.mean(),true_cost_sample=np.mean(launched*times),
                          click=c,fixed=fixed,accept=k,nonvacuum_max=q,
                          floor=b,joint=j,upper=top,reject=int(top<b)))
for n in (500,1000,2000,5000,10000,100000):
    c=int(binom.ppf(.9995,n,.0205))
    k=int(binom.ppf(.0005,n,.928))
    q,b=predict(c,k,n)
    j=int(binom.ppf(alpha,n,b-.003))-1
    assert hi(j,n)+.003<b
    power.append(dict(n=n,click_max=c,accept_min=k,nonvacuum_max=q,floor=b,
                      joint_max=j,power=.999*binom.cdf(j,n,.3765)))
for tag,data in [('data',scan),('steps',steps),('cases',checks),
                 ('tail',rare),('trials',trial),('power',power)]:
    save(name+'-'+tag,data)
fig,(ax,bx)=figure(name,'When the last arrival is unknown',(10.1,4.05))
t=np.linspace(0,2.5,501)
ax.plot(t,np.maximum(0.,.5-.25*t),color=blue,lw=2,label='Random stop or skip')
ax.step(t,(t<.5).astype(float),where='post',color=orange,label='Fixed stop')
ax.set(xlabel='Arrival time',ylabel='Probability the gate is open',ylim=(-.04,1.11))
ax.legend(loc='upper right')
L=np.linspace(.03,3,500)
bx.plot(L,[game(v,1.) for v in L],color=blue,lw=2,label='Best randomized gate')
bx.plot(L,np.maximum(0,1-1/L),color=orange,label='Fixed stop')
for r in steps:
    if r['n']==2048:
        bx.scatter(1/r['mu'],r['value'],color=green,s=26,zorder=5,
                   label='Optimized grid' if r['mu']==1 else None)
bx.set(xlabel='Mean listening time / mean delay limit',
       ylabel='Guaranteed coverage if nonempty',ylim=(-.04,1.03))
bx.legend(loc='upper left',fontsize=9)
finish(fig,name)
