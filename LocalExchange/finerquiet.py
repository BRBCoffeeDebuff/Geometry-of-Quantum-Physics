"""Independent switch checks and atomic limits, with sampling separate from mesh."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
from math import comb

name='finerquiet'
rng=np.random.default_rng(8401)
def probabilities(e,x,p,a=1.,delta=.25):
    idx=np.array(list(product((0,1),repeat=len(e))))
    # one means rejected
    w=np.where(idx,1-p,p).prod(axis=1)
    lost=idx@e
    return np.array([w[lost==0].sum(),w[lost<=delta].sum()])
def terms(e,x,p,a=1.,delta=.25):
    H=sum(e)
    cost=e@(e/x-a)**2
    L=-np.log(min(p))
    theory=np.exp((e/x)@np.log(p)/a)
    bound=4*cost/(a*a*delta)+4*L*cost/a**3+2*L*np.sqrt(cost*H)/a**2
    return cost,theory,bound

traces=[]
for mass in (0,.00001,.001,.05,.26,.75):
    for n in (1,2,4,8,16,32,64):
        e=np.r_[1.,np.full(n,mass/n)]
        gap,target,bound=terms(e,np.ones(n+1),np.full(n+1,.5))
        exact=.5 if not mass else .5**(n+1)
        quiet=.5*sum(comb(n,j) for j in range(n+1) if mass*j/n<=.25)/2**n
        if n<=8:
            check=probabilities(e,np.ones(n+1),np.full(n+1,.5))
            assert max(abs(check-[exact,quiet]))<1e-10
        assert abs(quiet-target)<=bound+1e-12
        traces.append(dict(mass=mass,n=n,gap=gap/max(1,sum(e))**3,exact=exact,
                           tolerant=quiet,power=target,bound=bound))
save(name+'-data',traces)
stress=[]
for label in ('near','dust','diffuse','double'):
    largest=0
    for _ in range(1000):
        n=rng.integers(1,9)
        x=rng.uniform(1,3,n)
        a=rng.uniform(.4,1.7)
        d=a*rng.uniform(.04,.49)
        p=rng.uniform(.08,.99,n)
        if label=='near':
            e=a*x*(1+rng.normal(0,10**rng.uniform(-6,-1),n))
            e=np.maximum(e,1e-7)
        elif label=='dust':
            e=a*x
            e[0]*=10**rng.uniform(-9,-1)
        elif label=='double':
            e=a*x
            e[0]*=2
        else:
            e=rng.random(n)
        gap,target,bound=terms(e,x,p,a,d)
        exact,quiet=probabilities(e,x,p,a,d)
        assert abs(quiet-target)<=bound+1e-10
        rel=abs(quiet-target)/max(bound,1e-10)
        if rel>=largest:
            largest=rel
            record=dict(case=label,checks=1000,n=n,delta=d,a=a,ratio=rel,gap=gap,
                        exact=exact,tolerant=quiet,power=target,bound=bound)
    stress.append(record)
save(name+'-bound',stress)

# Unit-energy atom at x=1 and a double-frequency one with energy two.
# At each of two colors the diffuse component is uniform on a path interval.
mesh=[]
for label,masses,dust in [('unit',[1.,2.],0.),('mixed',[1.,1.7],.2),('continuous',[0.,0.],1.5)]:
    for m in 2**np.arange(0,15):
        e=np.full((2,m),dust/m)
        e[0,int(.371*m)]+=masses[0]
        e[1,int(.892*m)]+=masses[1]
        x=np.array([1.,2.])
        h=sum(masses)+2*dust
        d=(e*(e/x[:,None]-1)**2).sum()/h**3
        limit=(2*dust+sum(t*(t/f-1)**2 for t,f in zip(masses,x)))/h**3
        s2=sum(t*t+2*t*dust/m+dust**2/m for t in masses)
        expanded=(h-2*sum((t*t+2*t*dust/m+dust**2/m)/f for t,f in zip(masses,x))+
            sum((t**3+3*t*t*dust/m+3*t*dust**2/m**2+dust**3/m**2)/f**2
                for t,f in zip(masses,x)))/h**3
        assert abs(d-expanded)<1e-10
        mesh.append(dict(test=label,cells_each=m,score=d,limit=limit,
                         error=abs(d-limit),square_sum=s2))
save(name+'-mesh',mesh)
tests=[]
for label,x,e in [('unit',[1],[1]),('merged',[1],[2]),('separate',[1,1],[1,1]),
                   ('halves',[1,1],[.5,.5]),('colors',[1,2],[1,2])]:
    e,x=np.array(e),np.array(x)
    p=.5**x
    g,t,b=terms(e,x,p)
    q0,qd=probabilities(e,x,p)
    tests.append(dict(test=label,power=t,gap=g,quiet=q0,tolerant=qd,bound=b))
save(name+'-checks',tests)
trials=[]
for model,mass in [('unit',0),('traces',.001)]:
    for n in (200,2000,20000):
        lost=rng.binomial(1,.5,n)+rng.binomial(16,.5,n)*mass/16
        window=(lost>1e-5)&(lost<=.25)
        true=.5*(1-2**-16) if mass else 0.
        se=np.sqrt(true*(1-true)/n)
        assert abs(window.mean()-true)<=6*se+1e-12
        trials.append(dict(source=model,trials=n,ideal=true,observed=window.mean(),
                           se=se,tolerant=(lost<=.25).mean(),strict=(lost<=1e-5).mean()))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'Small energy can make exact silence rare',(10.55,4.05))
sel=[v for v in traces if v['mass']==.001]
for key,color,style,label in [('tolerant',blue,'-','Rejects at most 0.25'),('power',orange,'--','Power prediction'),('exact',green,'o-','Exactly zero rejected')]:
    a.plot([v['n'] for v in sel],[v[key] for v in sel],style,color=color,label=label)
a.set(xlabel='Cells sharing 0.001 of extra energy',ylabel='Probability',title='One main cell plus traces',xscale='log',ylim=(-.03,.55))
a.set_xticks([1,2,4,8,16,32,64],labels=[1,2,4,8,16,32,64])
a.legend(fontsize=9,loc='center right')
for key,color,label in [('unit',blue,'Whole amounts'),('mixed',green,'Atoms and diffuse energy'),('continuous',orange,'Only diffuse energy')]:
    sel=[v for v in mesh if v['test']==key]
    b.plot([v['cells_each'] for v in sel],[v['score'] for v in sel],'-o',ms=3.5,color=color,label=label)
b.set(xlabel='Path cells at each color',ylabel='Mean four-meter score',title='Three refinement limits',xscale='log',ylim=(-.009,.126))
b.legend(fontsize=8.5,loc='center right')
finish(fig,name)
print(stress[0],trials[3])
