"""One physical input, random complex analyzers of two sizes, one monitored channel."""
from common import np,blue,orange,green,gray,save,figure,finish
from math import sqrt,exp
from scipy.special import roots_legendre
name='spareinput'
rng=np.random.default_rng(79016)
N=420000
def haar(m):
    v=rng.normal(size=(N,m))+1j*rng.normal(size=(N,m))
    return v/np.sqrt((abs(v)**2).sum(axis=1))[:,None]
def betaL(n,edge):
    if edge:return .5
    x=rng.beta(1.25,1.25,n)
    return np.minimum(x,1-x)
def tilted(edge,source,n):
    k=3*n
    if source:
        t=np.sqrt(1-betaL(k,edge)*rng.beta(1,.25,k))
        acc=1/(sqrt(2)*t)
    else:
        t=np.sqrt(betaL(k,edge)*rng.beta(.5,.75,k))
        acc=.5/(1-t*t)
        t*=rng.choice([-1,1],k)
    ok=t[rng.random(k)<acc]
    assert len(ok)>=n
    return ok[:n]
def run(kind,dim,divert=False):
    row=haar(2 if divert else dim)
    z=2*abs(row[:,0])**2-1
    u=np.ones(N)
    if kind.startswith('edge') or kind=='swap': u=tilted(kind!='edge meter',True,N)
    if kind=='random ring': u[:]=sqrt(.6)
    if kind in ('linear tilt','step','constant','affine'): u[:]=.8
    if kind=='partial': u[:]=.8
    if kind=='flag':
        f=rng.random(N)<.6
        u[f]=np.sqrt(rng.random(f.sum()))
    # Direct action of a complex row on the Jones vector. For a mixed
    # pulse the polarized components add in power, not amplitude.
    x=row[:,0]*np.sqrt(.5+.5*u)
    y=row[:,1]*np.sqrt(.5-.5*u)*np.exp(2j*np.pi*rng.random(N))
    q=abs(x+y)**2 if kind!='partial' else abs(x)**2+abs(y)**2
    if divert: q*=np.sqrt(rng.random(N))
    coin=rng.random(N)
    if kind.startswith('edge') or kind=='swap':
        click=2*q-1>tilted(kind=='edge meter',False,N)
        if kind=='swap' and dim==3:click=coin<q
    elif kind=='step':click=q>.7
    elif kind=='random ring':
        t=(2*q-1)/sqrt(.6)
        click=coin<.5+(3*t-t**3)/4
    elif kind=='partial':click=coin<(q-.1)/.8
    elif kind=='flag':click=np.where(f,q>.5,coin<q)
    elif kind=='constant':click=coin<.32
    elif kind=='affine':click=coin<.02+.94*q
    else:click=coin<q
    return u,q,z,click.astype(float)
def se(y):return y.std(ddof=1)/sqrt(y.size)
rows=[];trials=[]
for kind in ['aligned','linear tilt','step','constant','affine','random ring','edge source',
             'edge meter','flag','partial','swap']:
    u,q,z,x=run(kind,2)
    h=run(kind,3)[3]
    alt=run(kind,3,True)[3]
    A=u.mean();B=x.mean();H=h.mean()
    W=abs(x-q)
    L=3*z*(2*x-1)
    cost=.5-B+H
    slope=6*A*(B-H)
    a=.88
    score=(z-a)*(2*x-1)+a*(2*h-1)
    rows.append(dict(case=kind,A=A,B=B,H=H,H_diversion=alt.mean(),direct=W.mean(),via_clicks=cost,
        cost_residual=W.mean()-cost,L=L.mean(),predicted_common=slope,slope_residual=L.mean()-slope,
        score=score.mean()))
    trials.append(dict(case=kind,n_per_setting=N,se_A=se(u),se_B=se(x),se_H=se(h),se_alt=se(alt),
        se_direct=se(W),se_cost_residual=se(W+x-h),se_L=se(L),se_score=se(score),
        first_100k=score[:100000].mean(),slope_third=(L[:100000]/3).mean()))
    assert abs(H-alt.mean())<.005
    if kind not in ['swap','partial']:
        assert abs(W.mean()-cost)<.005
        if kind!='flag':assert abs(L.mean()-slope)<.017
    else:assert abs(W.mean()-cost)>.02
    if kind=='flag':assert abs(L.mean()-slope)>.018
    if kind in ['aligned','edge source','edge meter','random ring','flag']:
        assert abs(B-.5)<.005 and abs(L.mean()-1)<.017
    if kind in ('edge source','edge meter'):
        ref=.281495203809 if kind=='edge source' else .309310059125
        assert abs(H-ref)<.005 and abs(W.mean()-ref)<.005
save(name+'-data',rows)
save(name+'-trials',trials)
# A second check in real coordinates with no simulated detector marks.
checks=[]
for n in [8,32,128,512]:
    v,w=roots_legendre(n)
    w=w/2
    for kind,A in [('linear tilt',.8),('affine',.8),('constant',.8),('random ring',sqrt(.6))]:
        def det(q):
            if kind=='affine':return .02+.94*q
            if kind=='constant':return 0*q+.32
            if kind=='random ring':
                t=(2*q-1)/sqrt(.6)
                return .5+(3*t-t**3)/4
            return q
        phi=np.pi*(1+v)
        t=A*v[:,None]+sqrt(1-A*A)*np.sqrt(1-v*v)[:,None]*np.cos(phi)
        q=(1+t)/2
        x=det(q)
        B=w@x@w
        L=3*(v*w)@(2*x-1)@w
        W=w@(x*(1-q)+(1-x)*q)@w
        c=(1+v)/2
        H=(2*c*w)@det(c[:,None]*c)@w
        checks.append(dict(case=kind,n=n,B=B,H=H,L=L,W=W,
                         slope_error=L-6*A*(B-H),cost_error=W-.5+B-H))
        if n>=32:assert max(abs(L-6*A*(B-H)),abs(W-.5+B-H))<1e-8
save(name+'-integration',checks)
def tail(n,v,m,t):return exp(-n*t*t/(2*(v+m*t/3)))
a=.88;n=100000;v=1/3+2*a*a;m=2+4*a
size=tail(n,v,m,.015)
miss=tail(n,v,m,.96*(1-a)/3-.019-.004)
s0=tail(n,1/3,2,.096);s1=tail(n,1/3,2,.96/3-.104)
assert max(size,s0)<.01 and miss+s1<.01
save(name+'-test',[dict(n=n,a=a,v=v,m=m,size_pos=size,size_nonpos=s0,miss_score=miss,miss_slope=s1)])
fig,(a,b)=figure(name,'A spare input changes what one detector sees',(11.5,4.35))
q=np.linspace(0,1,101)
a.plot(q,0*q+1,lw=2.5,color=blue,label='Two inputs')
a.plot(q,2*(1-q),lw=2.5,color=orange,label='Three, one empty')
a.fill_between(q,1,2*(1-q),color=gray,alpha=.08)
a.set(title='Same wave, different random mixers',xlabel='Share arriving at the monitored output',ylabel='Probability density')
a.legend()
for j,key in enumerate(['step','edge source','random ring','edge meter','aligned']):
    d=next(t for t in rows if t['case']==key)
    label=['Cutoff at .7','Edge source','Nonmonotone ring','Edge meter','Aligned linear'][j]
    b.scatter([d['direct']],[j+.09],s=55,marker='o',color=blue,label='From both initial shares' if not j else None)
    b.scatter([d['via_clicks']],[j-.09],s=48,marker='D',color=orange,label='From two yes rates' if not j else None)
b.set(yticks=range(5),yticklabels=['Cutoff at .7','Edge source','Nonmonotone ring','Edge meter','Aligned linear'],
      title='How much must change sides?',xlabel='Mean fraction of the original action',ylim=(-.6,5.4),xlim=(.268,.349))
b.legend(loc='upper left',fontsize=8)
finish(fig,name)
