"""64T. Try to pack as much probability as possible into half a clock."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linprog


def phasepair(k,step,e=.01):
    return (1-e)*abs(1-np.exp(2j*np.pi*step/k))**2/4


def solve(k,step,e,cells):
    # One incident clock translated by a set number of cells. Origin at -pi/2.
    n=k*cells
    h=np.arange(n)<n//2
    mat=.5*(np.eye(n)+np.roll(np.eye(n),step*cells,axis=0))
    a=phasepair(k,step,e)
    result=linprog(-h.astype(float),A_ub=-mat,b_ub=np.full(n,-a/n),
                   A_eq=np.ones((1,n)),b_eq=[1.],method='highs')
    assert result.success
    u=result.x
    assert (mat@u-a/n).min()>-1.e-9 and abs(u.sum()-1)<1.e-10
    return -result.fun,u


def free(k,step,e):
    # Allow an unrelated response at every phase. Only the two half gates count.
    mat=.5*(np.eye(k)+np.roll(np.eye(k),1,axis=0))
    a=phasepair(k,step,e)
    result=linprog(-np.eye(k)[0],A_ub=np.vstack([mat,-mat]),
                   b_ub=np.repeat([1-a/2,-a/2],k),bounds=(0,1),method='highs')
    assert result.success
    return -result.fun


grid=[]
for k,step in [(3,1),(7,3),(11,5),(15,7),(17,8),(31,15),(16,7),(2,1)]:
    for e in [0.,.01,.1]:
        a=phasepair(k,step,e)
        bound=min(1.,.5+.5*k*(1-a)) if k%2 else 1.
        f=free(k,step,e)
        assert abs(f-bound)<1.e-8
        for cells in [2,6]:
            value,u=solve(k,step,e,cells)
            assert value<=bound+1.e-8
            if k%2 and (1-a)<=1/(2*k+1):
                assert abs(value-bound)<1.e-8
            if k==15 and e==.01 and cells==6:
                worst=u.copy()
                limit=bound
            grid.append(dict(length=k,step=step,error=e,cells=k*cells,
                             lower_mass=a,upper=bound,free=f,covariant=value))
save('oddclock-data',grid)

trials=[]
rng=np.random.default_rng(64020)
for model,v in [('filter',2*np.sqrt(.99*.01)),('separate',1.),('extreme',0.)]:
    p=limit if model=='extreme' else .5+v/np.pi
    n=rng.binomial(100000,p)
    trials.append(dict(model=model,reference=p,counts=n,threshold=limit+.025,
                       reject=int(n/100000>limit+.025)))
assert [row['reject'] for row in trials]==[0,1,0]
save('oddclock-trials',trials)

fig,(a,b)=figure('oddclock','An odd number of nearly opposite clock readings')
x=np.arange(3,74,2)
for e,c in [(0.,blue),(.01,orange),(.03,green)]:
    a.plot(x,np.minimum(1,.5+.5*x*(1-(1-e)*np.cos(np.pi/(2*x))**2)),
           lw=2,label=f'{e:.0%} color error',color=c)
a.scatter([15],[limit],color=orange,zorder=4)
a.axhline(.5+1/np.pi,color=gray,ls='--',label='Independent draws')
a.set(xlabel="Number of phases in the loop",ylabel="Upper limit in half a cycle",ylim=(.47,1.03))
a.legend(fontsize=8,loc='lower right')
t=np.linspace(-.25,.75,1001)
b.stairs(worst*len(worst),np.linspace(-.25,.75,len(worst)+1),color=blue,
         label="Worst clock for 15 phases",lw=2)
b.plot(t,1+2*np.sqrt(.99*.01)*np.cos(2*np.pi*t),color=green,label="Filter",lw=2)
b.plot(t,1+np.cos(2*np.pi*t),color=orange,label="Independent draws",lw=2)
b.axvspan(-.25,.25,color=gray,alpha=.09)
b.set(xlabel="Fraction of a beat",ylabel="Density per beat",xlim=(-.25,.75),ylim=(0,2.45))
b.legend(fontsize=8,loc='upper right')
finish(fig,'oddclock')
