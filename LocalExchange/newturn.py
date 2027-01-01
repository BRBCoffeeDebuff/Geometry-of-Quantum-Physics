"""A comparison of local windows in a hidden marker process."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linprog
from scipy.stats import binom
from scipy.integrate import quad
from itertools import product
from math import comb

name='newturn'
rng=np.random.default_rng(74025)
pi=np.pi
N=120000


def rates(b):
    # b in [0,pi]. Calculate the two windows by integrating single-time flux.
    s,c=np.sin(b),np.cos(b)
    whole=np.where(b<pi/2,1-(s+c)/2,(s-c)/2)
    return whole-np.where(b<pi/2,(1-s)*(1-c)/4,0.),whole


def draw(b,rho,m,n):
    # Each interval has a fresh rate threshold. One global flag switches
    # to a single common threshold for a fraction rho of histories.
    same=rng.random((n,1))<rho
    poles=np.arange(-1,2*m+2)
    depth=rng.exponential(size=(n,len(poles)))
    depth=np.where(same,depth[:,[0]],depth)
    t=b+pi*poles+2*np.arccos(np.exp(-depth/2))
    y=rng.choice([-1,1],n)
    def arm(angle):
        return y*(2*((t<=angle).sum(axis=1)%2)-1)
    count=[]
    for a in 2*pi*np.arange(m):
        count.append(((t>=a)&(t<a+pi/2)).sum(axis=1))
    return np.array(count).T,arm,y


def exposed(bits):
    # The reporter receives only an ordered Boolean array.
    a,b=bits[:,0],bits[:,1]
    return np.where(a==b,rng.random(len(a))<.5,a)


def quantum(t,b):
    def axis(x):
        return np.array([[np.cos(x),np.sin(x)],[np.sin(x),-np.cos(x)]])
    v=np.array([1,0,0,1])/np.sqrt(2)
    return np.array([np.linalg.norm(np.kron(np.eye(2)+i*axis(t),np.eye(2)+j*axis(b))@v)**2/16
                     for i,j in product([-1,1],repeat=2)])


data=[]
for b in [0.,.217,pi/4,pi/2,2.33,3*pi/4]:
    for rho in [0.,.5,1.]:
        counts,arm,y=draw(b,rho,4,N)
        x=counts>0
        answer=exposed(x)
        again=exposed(x[:,2:])
        ok=x[:,0]==answer
        p,r=rates(b)
        late=4*pi+.357
        err=joint=0.
        for t in [0.,.29,pi/2,2.1,pi,2*pi+.007,late]:
            a=arm(t)
            pos=2*(a>0)+(y>0)
            ref=quantum(t,b)
            err=max(err,max(abs(np.bincount(pos,minlength=4)/N-ref)))
            if t==late:
                joint=max(abs(np.bincount(pos+4*answer,minlength=8)/N-np.tile(ref/2,2)))
        tie=(x[:,0]==x[:,1]).mean()
        repeat=np.bincount(2*answer+again,minlength=4)/N
        pred=.5+(1-rho)*p*(1-p)
        assert max(err,joint,max(abs(repeat-.25)),abs(ok.mean()-pred),
                   abs(answer.mean()-.5),abs(tie-(2-2*pred)),abs(x[:,0].mean()-((1-rho)*p+rho*r)))<.007
        data.append(dict(b=b,rho=rho,n=N,any_early=x[:,0].mean(),
                         two_early=(counts[:,0]==2).mean(),flag=answer.mean(),
                         flag_correct=ok.mean(),exact=pred,tie_exposed=tie,
                         arm_error=err,later_joint_error=joint,two_flags_error=max(abs(repeat-.25))))
save(name+'-data',data)


def channel(m,mesh):
    p=rates((np.arange(mesh)+.5)*pi/mesh)[0]
    a=np.arange(m+1)/m
    mass=binom.pmf(np.arange(m+1)[:,None],m,p).mean(axis=1)
    c=a[np.searchsorted(np.cumsum(mass),.5)]
    return c,1-np.dot(mass,abs(a-c)),mass


def direct_lp(m,weights):
    # Independent optimization over all 2^m observed words. The constraints
    # are unconditional rates at m+1 different b, without conditioning on J.
    words=np.array(list(product([0,1],repeat=m)))
    target=words[:,0]
    p=rates(np.linspace(pi/2,3*pi/4,m+1))[0]
    prob=np.prod(np.where(words[:,:,None],p,1-p),axis=1)
    mass=np.array([weights[k]/comb(m,k) for k in words.sum(axis=1)])
    res=linprog(mass*(1-2*target),A_eq=(prob[:,1:]-prob[:,[0]]).T,
                b_eq=np.zeros(m),bounds=(0,1),method='highs',
                options={'primal_feasibility_tolerance':1.e-10})
    assert res.success
    return mass@(1-target)-res.fun


def optimal(bits,c):
    a=bits.mean(axis=1)
    q=np.minimum(a,c)/np.where(a>0,a,1)
    r=np.maximum(c-a,0)/np.where(a<1,1-a,1)
    return rng.random(len(a))<np.where(bits[:,0],q,r)


seq=[]
for m in [1,2,4,6,8,16,32,64]:
    for mesh in [128,2048]:
        c,score,weights=channel(m,mesh)
        lp=direct_lp(m,weights) if m<=6 else None
        if lp is not None:
            assert abs(lp-score)<2.e-6,(m,mesh,lp,score)
        actual=report=None
        if mesh==2048 and m in [2,4,8]:
            b=rng.random(N)*pi
            # Vary the physical setting for each independently generated history.
            counts,arm,y=draw(b[:,None],0.,m,N)
            flag=optimal(counts>0,c)
            actual=np.mean(flag==(counts[:,0]>0))
            report=flag.mean()
            assert max(abs(actual-score),abs(report-c))<.007
        seq.append(dict(windows=m,mesh=mesh,answer_rate=c,accuracy=score,
                        word_lp=lp,mc_correct=actual,mc_rate=report))
save(name+'-windows',seq)

# Normal axis, a silent minimum path. Include report times and sequential readout.
controls=[]
for b in [0.,pi/4,pi/2,3*pi/4,None]:
    normal=b is None
    if normal:
        g=exposed(np.zeros((N,2),dtype=bool))
        p=0.
        initial=rng.random(N)<.5
        last=initial
    else:
        p=rates(b)[0]
        count,arm,_=draw(b,0.,2,N)
        g=exposed(count>0)
        initial,last=arm(0)>0,arm(pi/2)>0
    # Projective readings at the actual endpoints, without postselection.
    P=[np.diag([1.,0.]),np.diag([0.,1.])]
    Q=[np.array([[1.,s],[s,1.]])/2 for s in [1,-1]]
    change=sum(np.trace(Q[1-i]@P[i]@(.5*np.eye(2))@P[i]).real for i in range(2))
    controls.append(dict(remote='perpendicular' if normal else b,answer=g.mean(),
                         hidden_endpoint_change=(initial!=last).mean(),
                         measured_change=change,tie_rate=p*p+(1-p)**2,
                         raw_early_probability=p))
save(name+'-controls',controls)

def fresh(b):
    p=rates(b)[0]
    return .5+p*(1-p)


hit=quad(fresh,0,pi,points=[pi/2])[0]/pi
trials=[]
for n in [128,2048]:
    cut=.505+np.sqrt(np.log(1000)/(2*n))
    for law,p in [('repeat',.505),('fresh',hit-.005),('half fresh',(.5+hit)/2-.005)]:
        z=rng.binomial(n,p,20000)/n
        trials.append(dict(law=law,n=n,cutoff=cut,probability=p,
                           mean=z.mean(),rejects=(z>cut).sum(),repeats=len(z)))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'A fair answer can still know something about an earlier switch',(11.1,4.1))
s=np.linspace(0,pi,401)
p,old=rates(s)
a.plot(s/pi,p,color=blue,label='Any early switch')
a.plot(s/pi,p*p+(1-p)**2,color=orange,label='Tie flag if exposed')
a.axhline(.5,color=green,label='Released answer',lw=2.5)
a.set(xlim=(0,1),ylim=(.19,.88),xlabel='Remote axis in half turns',ylabel='Probability of yes',
      title='What the local reader releases')
a.legend(fontsize=8,ncol=2)
sub=[r for r in seq if r['mesh']==2048]
b.plot([r['windows'] for r in sub],[r['accuracy'] for r in sub],'o-',color=blue,
       label='Independent crossings',lw=2)
b.axhline(11/8-13/(8*pi),color=green,ls=':',label='Limit with many windows')
b.axhline(.5,color=orange,label='Repeating phase, fair answer')
b.set(xscale='log',xticks=[1,2,4,8,16,32,64],xticklabels=[1,2,4,8,16,32,64],
      ylim=(.46,.93),xlabel='Number of hidden windows used',ylabel='Probability of guessing first bit',
      title='Best accuracy with a constant answer rate')
b.legend(fontsize=8,loc='lower right')
finish(fig,name)
