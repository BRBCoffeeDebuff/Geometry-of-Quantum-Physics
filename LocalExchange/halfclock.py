"""64U. Optimize over free clock probabilities, separately integrate a circular bound."""
from common import np, save, figure, finish, blue, orange, green, gray
from scipy.optimize import brentq, linprog
from scipy.integrate import quad
from scipy.sparse import coo_matrix

pi=np.pi
l=pi/2


def free(cells,q):
    # Every pair, no smoothness or functional form for the unknown bin masses.
    i,j=np.triu_indices(cells,1)
    t=np.arange(len(i))
    a=coo_matrix((-np.ones(2*len(i)),(np.r_[t,t],np.r_[i,j])),
                 shape=(len(i),cells)).tocsr()
    arcs=2*pi/cells
    b=-q*(1-np.cos(arcs*(i-j)))/cells
    cost=-np.array(np.arange(cells)<cells//2,dtype=float)
    # At perfect labels begin with antipodes and their nearest neighbors.
    # If a discarded constraint fails, restore it and solve again.
    use=abs(i-j+cells//2)<=1 if q==1 else np.ones_like(b,dtype=bool)
    while True:
        out=linprog(cost,A_ub=a[use],b_ub=b[use],A_eq=np.ones((1,cells)),b_eq=[1.],
                    method='highs',options={'primal_feasibility_tolerance':1.e-10,
                                             'dual_feasibility_tolerance':1.e-10})
        assert out.success
        bad=a@out.x-b>1.e-9
        if not bad.any():
            break
        assert (~use&bad).any()
        use|=bad
    return -out.fun, out.x


def sinc(x):
    return np.sinc(x/pi)


def mean(d):
    return 1+(-(pi-d)*(1-sinc(d))+(l-d)*(1-np.cos(d))+.5*d*d*np.sin(d))/pi


def clock(x,d,q):
    if not d:
        return np.ones_like(x)*q
    z=abs((x+pi)%(2*pi)-pi)
    c=(1-np.cos(d))/d
    drop=(pi-d)*c+d*np.sin(d)
    bright=l/d*(1-np.cos(z*d/l))
    middle=l*c+(z-l)*np.sin(d)
    dark=drop-(l-d)/d*(1-np.cos((pi-z)*d/(l-d)))
    return q*(1+.5*drop-np.where(z<=l,bright,np.where(z<=l+d,middle,dark)))


def candidate(e):
    q=1-e
    d=brentq(lambda d:q*mean(d)-1,0,pi/4)
    s=d/(pi-d)
    # Independent integrations and bound from the paired angles.
    mass=quad(lambda y:clock(y,d,q)/pi,0,pi,points=[l,l+d])[0]
    h=quad(lambda y:clock(y,d,q)/pi,0,l)[0]
    k=(1+(1-s)*sinc(d)+s*np.cos(d))/2
    upper=(1+(1-q*k)/s)/2 if s else .5
    assert abs(mass-1)<1.e-10 and abs(h-upper)<1.e-10
    return d,s,h


rows, checks=[],[]
for e in [0.,.001,.01,.03,.1]:
    q=1-e
    cert= q*mean(pi/4)>1
    target=2*np.sqrt(e*q)
    if cert:
        d,s,h=candidate(e)
    for cells in [24,48,96,192,384]+([768,1536] if e==0. else []):
        score,z=free(cells,q)
        if cert:
            assert score>=h-1.e-8
            if cells==(1536 if e==0. else 384):
                assert score-h<.001
        if e==.01 and cells==384:
            example=z.copy()
        rows.append(dict(error=e,cells=cells,grid_max=score,
                         proved=h if cert else '',filter=.5+target/pi,
                         bend=d if cert else '',tilt=s if cert else ''))
    if cert:
        x=2*pi*np.arange(1024)/1024
        f=clock(x,d,q)
        gap=f[:,None]+f[None,:]-q*(1-np.cos(x[:,None]-x[None,:]))
        assert gap.min()>-1.e-10
        checks.append(dict(error=e,min_density=f.min(),min_pair_slack=gap.min(),
                           third_moment=np.mean(f*np.cos(3*x)),
                           second_moment=np.mean(f*np.cos(2*x))))
save('halfclock-data',rows)
save('halfclock-check',checks)

d,s,h=candidate(.01)
rng=np.random.default_rng(64021)
trials=[]
for name,p in [('filter',.5+2*np.sqrt(.0099)/pi),('extreme',h),('independent',.5+1/pi)]:
    n=rng.binomial(100000,p)
    trials.append(dict(clock=name,probability=p,observed=n,reject=int(n/1.e5>.576)))
save('halfclock-trials',trials)

fig,(a,b)=figure('halfclock','Even every pair of phases leaves room for an irregular clock')
t=np.linspace(-.25,.75,1501)
a.plot(t,1+2*np.sqrt(.0099)*np.cos(2*pi*t),lw=2,color=green,label='Joint filter')
a.plot(t,clock(2*pi*t,d,.99),color=blue,lw=2,label='Extremal clock')
a.scatter((np.arange(len(example))+.5)[::10]/len(example)-.25,
          len(example)*example[::10],s=12,color=orange,label='Free bin optimum',zorder=4)
a.axvspan(-.25,.25,color=gray,alpha=.08)
a.set(xlabel='Fraction of a beat',ylabel='Density per beat',ylim=(.57,1.4),xlim=(-.25,.75))
a.legend(fontsize=8,loc='lower left')
es=np.linspace(.0,.04,101)
b.plot(100*es,[candidate(e)[2] for e in es],color=blue,lw=2,label="All phase pairs")
b.plot(100*es,.5+2*np.sqrt(es*(1-es))/pi,color=green,lw=2,label="Joint filter")
b.plot(100*es,np.minimum(1,.5+7.5*(1-(1-es)*np.cos(pi/30)**2)),color=gray,
       ls='--',lw=2,label="15-phase bound")
b.scatter([1],[h],color=blue)
b.set(xlabel='Color error (%)',ylabel='Probability in bright half',ylim=(.495,.75))
b.legend(fontsize=8,loc='lower right')
finish(fig,'halfclock')
