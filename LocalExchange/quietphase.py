"""Can a switch-time flag be independent of all remote orientations?"""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linprog
from scipy.integrate import quad

name='quietphase'
pi=np.pi
rng=np.random.default_rng(74024)
N=140000
ecrit=(np.sqrt(2)-1)/2


def optimum(e):
    e=np.minimum(np.asarray(e),ecrit)
    a=angle(e)
    L=pi/4
    b=L-np.arcsin((.5+e)*np.sin(L-a))
    return 4/pi*np.where(3*a<=L,.5*a+e*(L-3*a),b-L/2)


def ceiling(e,n=None):
    e=np.asarray(e)
    if n is not None:
        d=pi/n
        e=(e+d*d/16)/(1-d*d/8)
    return optimum(e)


def angle(e):
    return np.arccos(1/(1+2*e))


def floor(e):
    a=angle(e)
    return 2*a/pi-(1-4*a/pi)*e


def sensor(t,e):
    # Report early with the indicated probability.
    d=np.minimum(t%(pi/2),pi/2-t%(pi/2))
    p=np.where(d<angle(e),1.,.5-e)
    return np.where(t<pi/2,p,1-p)


def rates(e,b):
    t=angle(e)
    return quad(lambda u:float(sensor(u,e))*.5*abs(np.sin(u-b)),0.,pi,
                points=[0,t,pi/2-t,pi/2,pi/2+t,pi-t,b],epsabs=1.e-11)[0]


def kernel(n,m,offset=0.):
    # Integral of |sin|/2 over a cell. Periodic antiderivative with drift.
    x=pi*(np.arange(m+1)[None,:]/m-(np.arange(n)[:,None]+offset)/n)
    c=np.floor(x/pi)+(1-np.cos(x%pi))/2
    return np.diff(c,axis=1)


def optimize(n,m,e):
    k=kernel(n,m)
    # Average with the complemented half-period shift. If x=q-.5
    # on the first half, q-.5 on the second is -x. This centers
    # the constraints at zero and preserves the timing score.
    assert n%2==m%2==0
    r=m//2
    mat=k[:n//2,:r]-k[:n//2,r:]
    c=-np.ones(r)/r
    opts={'primal_feasibility_tolerance':1.e-9,'dual_feasibility_tolerance':1.e-9}
    if e==0:
        result=linprog(c,A_eq=mat,b_eq=np.zeros(n//2),bounds=(-.5,.5),
                       method='highs-ipm',options=opts)
    else:
        result=linprog(c,A_ub=np.vstack([mat,-mat]),b_ub=np.full(n,e),bounds=(-.5,.5),
                       method='highs-ipm',options=opts)
    assert result.success and -result.fun<=ceiling(e,n)+1.e-7,(e,n,m,result.message,result.fun,ceiling(e,n))
    assert np.max(abs(k@np.r_[result.x,-result.x]))<e+1.e-7
    return -result.fun


data=[]
for e in [0.,.0001,.001,.01,.04,.1,ecrit]:
    vals=np.array([rates(e,b) for b in pi*np.arange(40)/40])
    assert abs(np.ptp(vals)/2-e)<1.e-8
    # Generation at random remote angles. Use a pole-relative switch phase.
    b=rng.uniform(0.,pi,N)
    u=(b+np.arccos(1-2*rng.random(N)))%pi
    flag=rng.random(N)<sensor(u,e)
    accuracy=np.mean(flag==(u<pi/2))
    assert abs(accuracy-.5-floor(e))<.007
    for m in [64,256,512]:
        opt=optimize(m,m,e)
        data.append(dict(epsilon=e,cells=m,simple=floor(e),sharp=ceiling(e),
                         mesh_upper=ceiling(e,m),lp_grid=opt,mc_n=N,
                         mc_accuracy=accuracy,half_span=np.ptp(vals)/2))
save(name+'-data',data)
# Exploration after the first LP sweep. Verify the piecewise sharp solution
# by convolution of the exact bin responses (independent of the ODE proof).
sharp=[]
for e in [1.e-7,.0001,.001,.01,.5/np.cos(pi/12)-.5,.02,.04,.10,.18,ecrit]:
    L=pi/4
    a=angle(e)
    b=2*a if 3*a<=L else L-np.arcsin((.5+e)*np.sin(L-a))
    c=min(3*a,L)
    edges=np.unique([0.,b,c,L,2*L-c,2*L-b,2*L])
    mids=(edges[1:]+edges[:-1])/2
    d=np.minimum(mids,2*L-mids)
    z=np.where(d<b,1.,np.where(d<c,0.,.5+e))
    weights=np.r_[z,1-z]
    score=np.dot(z,np.diff(edges))*2/pi
    assert abs(score-.5-optimum(e))<1.e-9
    knots=np.r_[edges,edges[1:]+2*L]
    angles=np.r_[np.linspace(0,pi,513),a,b,c]
    x=(knots[None,:]-angles[:,None])/pi
    tab=np.floor(x)+(1-np.cos(pi*(x%1)))/2
    p=np.diff(tab,axis=1)@weights
    assert abs(np.max(abs(p-.5))-e)<1.e-9
    sharp.append(dict(half_range=e,dip=a,change=b,stop=c,accuracy=score,
                      error=max(abs(p-.5))-e,analytic=.5+optimum(e)))
save(name+'-sharp',sharp)

grid=[]
for n in [6,10,18,34,66,130]:
    q=np.arange(n)%2==0
    x=kernel(n,n)@q
    y=kernel(n,n,.5)@q
    assert np.ptp(x)<1.e-10
    b=pi*(np.arange(n)+.5)/n
    for cells in [n,4*n]:
        opt=optimize(n,cells,0.)
        grid.append(dict(angles=n,cells=cells,grid_spread=np.ptp(x),shift_spread=np.ptp(y),
                         advantage=np.mean(q==(np.arange(n)<n//2))-.5,
                         upper=ceiling(0,n),lp_grid=opt))
save(name+'-grid',grid)

checks=[]
for b in [0.,.317,.25*pi,.75*pi]:
    u=(b+np.arccos(1-2*rng.random(N)))%pi
    fair=rng.random(N)<.5
    target=u<pi/2
    for typ,flag,expected in [
        ('direct',target,kernel(1,2,b/pi)[0,0]),
        ('sign',fair,.5),('constant',np.ones(N,dtype=bool),1.),
        ('setting dependent',(u-b)%pi<pi/2,.5),
        ('boundary',rng.random(N)<sensor(u,.01),rates(.01,b))]:
        assert abs(flag.mean()-expected)<.007
        checks.append(dict(reader=typ,remote=b,n=N,rate=flag.mean(),
                           theory=expected,accuracy=np.mean(flag==target)))
save(name+'-checks',checks)

trials=[]
n=32
for num in [2048,32768]:
    tol=.002+np.sqrt(np.log(2*n/.001)/(2*num))
    for label,p in [('unchanged',np.full(n,.5)),('reads time',kernel(n,2)[:,0]),
                    ('boundary',np.array([rates(.01,b) for b in np.arange(n)*pi/n]))]:
        obs=rng.binomial(num,p,size=(20000,n))/num
        spans=np.ptp(obs,axis=1)/2
        limits=.5+ceiling(spans+tol,n)
        trials.append(dict(case=label,n=num,angles=n,tolerance=tol,
                           mean_half_span=spans.mean(),median_accuracy_cap=np.median(limits),
                           q95_cap=np.quantile(limits,.95),reject_flat=(spans>tol).sum(),
                           simultaneous_failures=(np.max(abs(obs-p),axis=1)>tol).sum(),
                           repeats=len(limits)))
save(name+'-trials',trials)

fig,(a,b)=figure(name,'A hidden change of arm leaves a signature in a timing guess',(11.4,4.15))
x=np.linspace(0,1,800)
e=.01
a.plot(x,sensor(pi*x,e),lw=1.9,color=blue,label='Sensor given switch phase')
y=np.array([rates(e,t) for t in np.linspace(0,pi,160)])
a.plot(np.linspace(0,1,len(y)),y,lw=2.2,color=orange,label='Visible rate given remote angle')
a.axvline(.5,ls=':',color=gray)
a.set(xlabel='Phase or remote angle in units of a half turn',ylabel='Probability of an early answer',
      ylim=(-.06,1.16),xlim=(0,1),title='A small variation can conceal useful timing')
a.legend(fontsize=8,loc='upper right')
es=np.geomspace(.00001,.1,180)
b.fill_between(es,100*floor(es),100*ceiling(es),alpha=.12,color=blue)
b.plot(es,100*ceiling(es),lw=2.1,color=blue,label='Sharp continuum limit')
b.plot(es,100*floor(es),lw=2.1,color=green,label='Simpler reader')
sel=[r for r in data if r['cells']==512 and 0<r['epsilon']<=.1]
b.scatter([r['epsilon'] for r in sel],[100*r['lp_grid'] for r in sel],
          edgecolor=orange,color='white',zorder=4,s=33,label='512-cell optimization')
b.set(xscale='log',yscale='log',xlabel='Half-range across remote settings',
      ylabel='Advantage over chance in percentage points',title='Small visible changes matter')
b.legend(fontsize=8)
finish(fig,name)
