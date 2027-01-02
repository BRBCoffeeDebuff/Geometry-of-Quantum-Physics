"""Two unequal orthogonality gaps for a binary visible arm."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.linalg import expm
from scipy.optimize import linprog
from scipy.stats import binom

name='threeflags'
rng=np.random.default_rng(75019)
pi=np.pi
r=5/4
z=2*pi/(1+r)
q=1/(1-np.cos(z))
K=q*z*z
B=(2*z/np.sin(z)-K)/(1+r)
A=K+B
assert 9.49<A<9.50 and 5.47<B<5.48
assert 0<A-r*r*B<2 and np.sqrt(2*A)<2*pi/r
pmin=((K-1.8**2)/(2*(A+B)))**2
assert pmin>.00068


def gap(x):
    return x*x-A*(1-np.cos(x))+B*(1-np.cos(r*x))


def slope(x):
    return 2*x-A*np.sin(x)+r*B*np.sin(r*x)


assert max(abs(gap(z)),abs(slope(z)))<1.e-11
grid=np.unique(np.r_[np.linspace(0,5,601),z])
assert min(gap(grid))>-1.e-11
save(name+'-curve',[dict(x=x,slack=gap(x),derivative=slope(x)) for x in grid])
# Construct the static extremizer by an isometry into two arms and two partner labels.
E=np.array([0.,z,-z])
v=np.sqrt([1-q,q/2,q/2])
v1=v*np.exp(-1j*E)
v2=v*np.exp(-1j*E*(1+r))
assert np.linalg.norm(v2-v)<1.e-9
w=np.cross(v,v1).conj()
w/=np.linalg.norm(w)
U=np.zeros((4,3),complex)
U[0],U[1],U[2]=v.conj(),w.conj(),v1.conj()
assert np.linalg.norm(U.conj().T@U-np.eye(3))<1.e-9
G=(U*E)@U.conj().T
p=np.eye(4)[:,0]
variance=np.linalg.norm(G@p)**2-abs(np.vdot(p,G@p))**2
assert abs(variance-K)<1.e-9
save(name+'-generator',[dict(row=i,col=j,real=G[i,j].real,imag=G[i,j].imag)
                         for i in range(4) for j in range(4)])


def static(t):
    V=expm(-1j*G*t)@p
    assert np.linalg.norm(V-U@(v*np.exp(-1j*E*t)))<1.e-8
    return np.linalg.norm(V[:2])**2


def switched(t):
    Y=np.array([[0.,-1j],[1j,0.]])
    state=expm(-1j*Y*pi*min(t,1.)/2)[:,0]
    if t>1:
        state=expm(-1j*Y*pi*(t-1)/(2*r))@state
    assert abs(abs(state[0])**2-np.cos(pi/2*(min(t,1.)+max(t-1,0.)/r))**2)<1.e-10
    return abs(state[0])**2


times=np.array([0.,1.,1+r])
traces=[]
for t in np.unique(np.r_[times,np.linspace(0,1+r,301)]):
    traces.append(dict(t=t,steady=static(t),programmed=switched(t),
                       uniform=np.cos(pi*t/2)**2))
for fn in [static,switched]:
    assert max(abs(np.array([fn(t) for t in times])-[1.,0.,1.]))<1.e-9
assert abs(static(1)-static(0)+1)<1.e-9
save(name+'-data',traces)
# Separate spectral minimization on fixed grids without the optimizing support.
# The grid is a feasible restriction. A finite grid cannot prove a lower bound.
fits=[]
for tau in [1.,1.25,1.5]:
    for n in [64,128,256,512,1024,2048]:
        f=np.linspace(0,3*pi,n+1)
        C=np.vstack((np.ones_like(f),np.cos(f),np.cos(tau*f)))
        res=linprog(f*f,A_eq=C,b_eq=[1,0,0],method='highs',
                    options={'primal_feasibility_tolerance':1.e-10,
                             'dual_feasibility_tolerance':1.e-10})
        assert res.success
        fits.append(dict(ratio=tau,steps=n,spread=np.sqrt(res.fun),
                  nodes=sum(res.x>1.e-9),residual=max(abs(C@res.x-[1,0,0]))))
        if tau==1.25:
            assert res.fun>=K-1.e-8
            if n==2048:
                assert res.fun<K+1.e-4
save(name+'-fits',fits)
# Removing a time always allows an elementary constant two-mode drive.
controls=[]
for label,x,y,target in [('omit last',0,1,1),('omit first',1,1+r,1),
                         ('omit middle',0,1+r,0)]:
    energy=pi/(2*(y-x)) if target else 0.
    assert abs(np.sin((y-x)*energy)**2-target)<1.e-10
    controls.append(dict(control=label,gap=y-x,spread=energy,wrong=0.))
controls.extend([dict(control='equal intervals',gap=1.,spread=pi/2,wrong=0.),
                 dict(control='same speed on unequal intervals',gap=r,spread=pi/2,
                      wrong=1-np.cos(pi*(1+r)/2)**2)])
save(name+'-controls',controls)
N=65536
limit=20
mu=N*.00065
assert np.exp(-mu+limit+limit*np.log(mu/limit))<.00057
tests=[]
for law,prob in [('relaxed null',[.00065,0,0]),('ideal switched',[0.]*3),
                 ('one ppm',[.000001]*3),('small loss',[.0001]*3),
                 ('two hundred ppm',[.0002]*3),('four hundred ppm',[.0004]*3),
                 ('over budget',[0.]*3),('misses',[.002]*3),
                 ('unchanged drive',[0.,0.,controls[-1]['wrong']])]:
    draws=rng.binomial(N,prob,size=(20000,3))
    tests.append(dict(law=law,n=N,per_time_limit=limit,maximum_error=max(prob),
              theory=np.prod(binom.cdf(limit,N,prob)),
              reject=np.sum(draws.max(axis=1)<=limit),repeats=len(draws)))
save(name+'-trials',tests)
fig,(l,u)=figure(name,'An extra quarter of an interval changes what one steady drive can do',(11.9,4.3))
for field,lab,col,style in [('programmed','Switch speed at 1',orange,'-'),
                             ('steady','Best exact steady drive',blue,'-'),
                             ('uniform','Unchanged two-mode speed',gray,'--')]:
    l.plot([z0['t'] for z0 in traces],[z0[field] for z0 in traces],
           label=lab,color=col,lw=2,ls=style)
l.scatter(times,[1,0,1],color=green,s=55,zorder=6,edgecolor='white')
l.set(ylim=(-.08,1.37),xlabel='Time in units of the first interval',ylabel='Initial arm fraction',
      title='Same three targets, different costs',xticks=[0,.5,1.,1.5,2.,2.25])
l.legend(loc='upper center',fontsize=8)
ppm=np.linspace(0,510,401)
u.plot(ppm,binom.cdf(limit,N,ppm*1.e-6)**3,lw=2.4,color=blue,label='Three stops, 196,608 launches')
u.plot(ppm,(1-ppm*1.e-6)**8_000_000,lw=2.4,color=orange,label='Four stops, 8 million launches')
u.scatter([100,200,400],[tests[j]['reject']/20000 for j in [3,4,5]],s=25,zorder=4,
          color=green,label='Simulation, three stops')
u.set(xlabel='Errors per million launches at each time',ylabel='Probability of rejecting the budget',
      title='Both target the same spread limit of 1.8',ylim=(-.05,1.08))
u.legend(fontsize=8,loc='lower left',bbox_to_anchor=(.04,.12))
finish(fig,name)
