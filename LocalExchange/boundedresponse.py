"""Bounds from both endpoints. Independent assignment, affine examples, smooth flow."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linear_sum_assignment
from scipy.special import roots_legendre
from scipy.integrate import solve_ivp
from scipy.stats import binom

name='boundedresponse'
rng=np.random.default_rng(76023)
def ceiling(K):
    return (1-1/K)**2/3

def fold(u,K):
    return np.interp(u,[0,1/K,1-1/K,1],[0,1,0,1])

def affine(K):
    x,w=roots_legendre(10)
    moments=np.zeros(6)
    knots=[0,1/K,1-1/K,1]
    for a,b in zip(knots,knots[1:]):
        u=a+(b-a)*(x+1)/2
        z=fold(u,K)
        moments+=np.array([np.ones_like(u),u,z,u*u,z*z,(z-u)**2])@(w*(b-a)/2)
    assert max(abs(moments-[1,.5,.5,1/3,1/3,ceiling(K)]))<1e-9
    return moments[-1]

data=[]
for K in [1,1.25,1.5,1.8,2,2.5,3,4,8,16]:
    for n in [32,64,128,256,512]:
        u=(np.arange(n)+.5)/n
        v=u[:,None]
        z=u[None,:]
        # Include every pair of grid cells intersecting both endpoint constraints.
        eps=(1+1/K)/(2*n)
        allowed=(z/K<=v+eps+1e-13)&(v<=1-(1-z)/K+eps+1e-13)
        c=(v-z)**2
        i,j=linear_sum_assignment(np.where(allowed,-c,np.inf))
        opt=c[i,j].mean()
        # Upper bound on the continuous optimum by rounding any coupling
        upper=opt+2/n
        exact=affine(K) if K>2 else None
        if K>=2:
            assert upper>=ceiling(K)-1e-9
        data.append(dict(K=K,resolution=n,assignment=opt,rounded_upper=upper,
                         formula=ceiling(K),fold=exact if exact is not None else '',
                         fold_slope=max(K,K/(K-2)) if K>2 else ''))
save(name+'-data',data)

# One actual smooth Hamiltonian on the normalized section (u,phase in turns).
# Integrate coordinates and tangent response to u with the initial phase fixed.
def flow(scale,n):
    grid=(np.arange(n)+.5)/n
    u,p=np.meshgrid(grid,grid)
    u=u.ravel()
    def rhs(_,v):
        x,t,a,b=v.reshape(4,-1)
        f,g=np.sin(np.pi*x)**2,np.sin(2*np.pi*x)
        h,k=np.sin(2*np.pi*t),np.cos(2*np.pi*t)
        return scale*np.array([f*h,.5*g*k,np.pi*(g*h*a+2*f*k*b),
                    np.pi*(np.cos(2*np.pi*x)*k*a-g*h*b)]).ravel()
    y=np.array([u,p.ravel(),np.ones_like(u),np.zeros_like(u)]).ravel()
    ret=solve_ivp(rhs,[0,1],y,method='DOP853',rtol=2e-11,atol=1e-12)
    assert ret.success
    z,t,a,b=ret.y[:,-1].reshape(4,-1)
    K=np.exp(np.sqrt(7)*np.pi*scale)
    assert np.max(abs(a))<=K+1e-9 and z.max()<=1 and z.min()>=0
    assert np.mean((z-u)**2)<=ceiling(K)+1e-9
    return dict(scale=scale,n=n,certified_gain=K,sampled_gain=np.max(abs(a)),
                mse=np.mean((z-u)**2),bound=ceiling(K),out_second=np.mean(z*z))
flowdata=[flow(a,n) for a in (0,.04,.08,.13) for n in (16,32,64)]
save(name+'-flow',flowdata)

# Deliberately broken controls on a section
u,w=roots_legendre(8)
u=(u+1)/2
w=w/2
ctrl=[]
for tag,z in [('identity',u),('no pins',1-u),('saturation',np.minimum(3*u,1))]:
    if tag=='saturation':
        # integrate both smooth pieces separately
        v=np.r_[u/3,1/3+2*u/3]
        weights=np.r_[w/3,2*w/3]
        err=weights@((np.minimum(3*v,1)-v)**2)
    else:
        err=w@((z-u)**2)
    ctrl.append(dict(case=tag,error=err,claimed_K=3,ceiling=ceiling(3)))
assert ctrl[1]['error']>ceiling(3) and abs(ctrl[2]['error']-ceiling(3))<1e-9
knots=np.array([0,.25,.375,.625,.75,1])
err=0
for a,b in zip(knots,knots[1:]):
    v=a+u*(b-a)
    err+=(b-a)*(w@((np.interp(v,knots,[0,1,1,0,0,1])-v)**2))
assert err>ceiling(4)+1e-9
ctrl.append(dict(case='uneven mass',error=err,claimed_K=4,ceiling=ceiling(4)))
save(name+'-controls',ctrl)

N=4000
null=ceiling(3)/2+.005
cut=int(binom.isf(.001,N,null))+1
trials=[]
for p in (null,.145,.15,1/6):
    counts=rng.binomial(N,p,20000)
    trials.append(dict(N=N,probability=p,reject_at=cut,risk_or_power=binom.sf(cut-1,N,p),
                       miss=binom.cdf(cut-1,N,p),simulated=np.mean(counts>=cut)))
assert trials[0]['risk_or_power']<=.001 and trials[1]['risk_or_power']>=.95
save(name+'-trials',trials)
fig,(a,b)=figure(name,'A limited response constrains hidden motion',(10.4,4))
u=np.linspace(0,1,601)
a.fill_between(u,np.maximum(0,3*u-2),np.minimum(1,3*u),color='#d9ebf1')
a.plot(u,fold(u,3),color=blue,lw=2,label='Three branches')
a.plot(u,1-u,ls=':',color=orange,lw=2,label='Full reversal')
a.set(xlabel='Incident fraction of allowed interval',ylabel='Stored fraction',title='What a gain of three allows')
a.legend(fontsize=8,loc='upper center',bbox_to_anchor=(.5,-.16),ncol=2)
x=np.linspace(1,18,500)
b.plot(x,ceiling(x)/2,color=blue,label='Analytic upper bound')
b.axhline(1/6,color=gray,ls=':',label='Unlimited response')
dots=[r for r in data if r['resolution']==512]
b.scatter([r['K'] for r in dots],[r['assignment']/2 for r in dots],
          color=orange,s=20,label='Grid with endpoint constraints')
b.set(xlabel='Maximum response gain',ylabel='Mean square in bin units',
      title='Limits for one interior pair of bins',ylim=(-.005,.182))
b.legend(loc='lower right',fontsize=9)
finish(fig,name)
