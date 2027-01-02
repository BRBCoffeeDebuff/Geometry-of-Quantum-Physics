"""91S. Two amounts, an early estimate and a late correction."""
from common import np, save, figure, finish, blue, green, orange, gray
from scipy.linalg import polar
from scipy.optimize import minimize_scalar
from scipy.stats import binom
name='firstamount'
rng=np.random.default_rng(91019)


def opt(a,g):
    def risk(t):
        w=np.array([[np.cos(t),np.sin(t)],[-np.sin(t),np.cos(t)]])
        h,l=(abs(w@a)**2).T
        val=h+g*l
        p=h/np.maximum(val,1e-20)
        return (h@(1-p)**2+g*l@p**2)/2

    ts=np.arange(64)*np.pi/128
    z=ts[np.argmin([risk(t) for t in ts])]
    return minimize_scalar(risk,bounds=(z-.05,z+.05),method="bounded",
                           options={'xatol':1e-14}).fun


def circuit(A,D,c,kind):
    P=np.vdot(A[:,0],A[:,0]).real
    # Rephase each input and map the early pair to three outputs.
    t=c**2 if kind=='one_sided' else c
    b=1 if kind=='one_sided' else c
    target=np.sqrt(P)*np.array([[np.sqrt(1-t),0],[0,np.sqrt(1-b)],
                                 [np.sqrt(t),np.sqrt(b)]])
    left=np.vstack([A,np.zeros(2)])
    U=polar(target@left.conj().T)[0]
    light=U@left
    assert np.max(abs(light-target))<1.e-8
    # Leave vacuum and the third output in the same record.
    rest=np.vstack([light[2],D])
    assert abs(np.vdot(rest[:,0],rest[:,1]))<1.e-8
    p=abs(light[:2])**2
    s=(abs(rest)**2).sum(axis=0)
    assert np.max(abs(p.sum(axis=0)+s-1))<1.e-8
    a=0 if kind=='one_sided' else .5
    return (s[0]*(1-a)**2+s[1]*a**2+p[0,1]+p[1,0])/2


rows=[]
rot=[]
for P in [.1,.25,.5,.6,.75,.9]:
    for c in np.linspace(0,min(1,(1-P)/P),13):
        r=1-P
        S=r+P*c*c
        A=np.sqrt(P)*np.array([[1,c],[0,np.sqrt(max(0,1-c*c))]])
        g=P*c/r
        D=np.sqrt(r)*np.array([[1,-g],[0,np.sqrt(max(0,1-g*g))]])
        for gamma in [1.,2.,4.,10.]:
            val=opt(A,gamma)+r*gamma/(2*(1+gamma))
            answer=S*gamma/(2*(1+gamma))
            assert abs(val-answer)<1e-8
            rot.append(dict(P=P,c=c,gamma=gamma,search=val,relaxed=answer))
        X=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
        one=circuit(X@A,D,c,'one_sided')
        balanced=circuit(X@A,D,c,'balanced')
        assert abs(one-S/2)<1e-8 and abs(balanced-(r+P*c)/4)<1e-8
        rows.append(dict(P=P,c=c,estimate=S/4,keep_label=balanced,final_exact=one,
                         relaxed_score=.4*S))
save(name+'-data',rows)
save(name+'-rotations',rot)

u=np.exp(1j*np.pi/3)
waves=np.array([[1,1,1,1],[u,u.conjugate(),-u,-u.conjugate()]]).T/2
assert np.max(abs(waves.conj().T@waves-np.eye(2)))<1e-8
for kind,expected in [('one_sided',.3125),('balanced',.1875)]:
    assert abs(circuit(waves[:2],waves[2:],.5,kind)-expected)<1e-8
N=50000
floor=.25
limit=floor-.004-4*np.sqrt(np.log(200)/(2*N))
power=[]
# Each conclusive output has zero error. Otherwise balanced reversible
# correction costs .25, and the exact one-sided strategy costs 1 on high.
for lab,prob,cost in [('refund',.75,.25),('one_sided',.3125,1),('hidden_label',0,1)]:
    for loss in [0,.002,.005,.01,.02]:
        counts=rng.multinomial(N,[(1-loss)*prob,(1-loss)*(1-prob),loss],size=20000)
        values=(cost*counts[:,0]+4*counts[:,2])/N
        fail=values<limit
        if loss==0:
            exact=binom.cdf(int(np.ceil(N*limit/cost))-1,N,prob)
            assert abs(exact-fail.mean())<.01
        power.append(dict(mode=lab,unlogged=loss,n=N,mean_score=(1-loss)*prob*cost+4*loss,
                          crit=limit,power=fail.mean(),se=fail.std()/np.sqrt(len(fail))))
save(name+'-power',power)

fig,(ax,bx)=figure(name,'An amount can be easier to estimate than to commit',(10.9,4))
t=np.linspace(0,1,301)
for y,c,lab in [((1+t*t)/8,blue,'Estimate only'),((1+t)/8,green,'Keep exact label'),
                ((1+t*t)/4,orange,'Exact final deposit')]:
    ax.plot(t,y,color=c,label=lab)
ax.set(xlabel='Overlap of the two arrived modes',ylabel='Early mean squared error',
       title='Half the signal has arrived',ylim=(.1,.54))
ax.legend(fontsize=8)
S=.625
f=np.linspace(0,S/8,300)
curve=((np.sqrt(S)-np.sqrt(2*f))**2+2*f)/2
bx.fill_between(f,0,curve,color=gray,alpha=.14,label='Excluded by monotonicity')
bx.plot(f,curve,color=blue,label='Relaxed lower bound')
bx.scatter([0],[S/2],color=orange,label='Exact final deposit',s=42)
bx.scatter([0],[.1875],color=green,label='Refund allowed',marker='x',s=56)
bx.set(xlabel='Final mean squared error',ylabel='Early mean squared error',
       title='Halfway, with mode overlap 0.5',ylim=(.12,.345),xlim=(-.004,.08))
bx.legend(fontsize=8,loc='upper right')
finish(fig,name)
