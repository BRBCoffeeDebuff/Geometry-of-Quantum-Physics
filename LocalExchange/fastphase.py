"""91I. Time in cycles of the largest permitted relative frequency."""
from common import np, save, figure, finish, blue, orange, green, gray
from scipy.integrate import quad
from scipy.optimize import linprog
from scipy.stats import binom
name='fastphase'
rng=np.random.default_rng(91009)


def duration(A):
    return max(A,(1+A)/2)


def bound(A,t):
    return max(0.,np.sinc(A/2)*np.cos(np.pi*(t-A/2))) if t<duration(A) else 0.


def integral(A,t,case):
    # Angles in cycles for a centered time coordinate.
    def angle(x):
        if case=='reset':
            return .25*np.sign(x)
        if case=='reverse':
            return abs(x)
        if case=='slow':
            return x/t
        return x

    start=0 if case=='flat' else (t-A)/2
    norm=t if case=='flat' else A
    def term(f):
        return sum(quad(lambda x:f(2*np.pi*angle(x))/norm,l,h,
                        epsabs=1e-12)[0] for l,h in [(-t/2,-start),(start,t/2)])
    return np.hypot(term(np.cos),term(np.sin))


cases=[]
mesh=[]
random=[]
for A in [.1,.5,.73,1.,1.4]:
    for t in np.unique(np.linspace(A,duration(A),5)):
        b=bound(A,t)
        fast=integral(A,t,'slow' if A>1 else 'edges')
        assert abs(fast-b)<1.e-8
        cases.append(dict(on_time=A,duration=t,minimum=b,computed=fast,deadline=duration(A),
                          flat=integral(A,t,'flat'),reverse=integral(A,t,'reverse'),
                          reset=integral(A,t,'reset'),answer=1-b,coincidence=(1-b*b)/2))
        if A>=1:
            continue
        for n in [20,80,320,1280]:
            x=t*((np.arange(n)+.5)/n-.5)
            cost=np.cos(2*np.pi*x)
            # Minimize the real overlap. Reflection removes the imaginary part.
            opt=linprog(cost,A_eq=np.ones((1,n)),b_eq=[1],bounds=(0,t/n/A))
            assert opt.success
            w=(opt.x+opt.x[::-1])/2
            z=w@np.exp(2j*np.pi*x)
            q=np.arange(n)
            greedy=np.clip(1-q*t/n/A,0,t/n/A)@np.sort(cost)
            assert abs(z-opt.fun)<1e-8 and abs(opt.fun-greedy)<1e-8
            assert abs(opt.fun-b)<=np.pi*t/n+1.e-8
            mesh.append(dict(on_time=A,duration=t,n=n,linear=opt.fun,exact=b,
                             gap=opt.fun-b,limit=np.pi*t/n))
        # Slopes on each side of the center are independent random signs.
        n=100
        scores=[]
        for _ in range(60):
            step=rng.choice([-1.,1.],size=n)*rng.uniform(.6,1,n)
            edges=np.r_[0,np.cumsum(step)]*t/n
            phase=np.pi*(edges[:-1]+edges[1:]-2*edges[n//2])
            mat=np.vstack([np.cos(phase),np.sin(phase)])
            # Exact midpoint-cell averages for the perturbed phase.
            mat*=np.sinc(step*t/n)
            result=linprog(mat[0],A_eq=np.ones((1,n)),b_eq=[1],bounds=(0,t/n/A))
            assert result.success and result.fun>=b-1e-8
            scores.append(np.linalg.norm(mat@result.x))
        random.append(dict(on_time=A,duration=t,paths=len(scores),best=min(scores),
                           minimum=b,margin=min(scores)-b))
save(name+'-data',cases)
save(name+'-mesh',mesh)
save(name+'-random',random)

N=20000
m=bound(.5,.625)
p=(1-m*m)/2
limit=p+.02+np.sqrt(np.log(200)/(2*N))
cut=int(np.floor(N*limit))+1
power=[]
for case,overlap in [('optimal',m),('flat',np.sinc(.625)),('reset',0.)]:
    for eta in [1,.99,.98,.95]:
        coin=(1-overlap**2)/2
        # Two input photons. Threshold detectors in each output.
        d=.0001
        empty=(1-d)**2*(1-eta)**2
        quiet=(1-d)*(coin*(1-eta)+(1-coin)*(1+(1-eta)**2)/2)
        both=1-2*quiet+empty
        singles=2*(quiet-empty)
        assert min(empty,singles,both)>-1.e-10
        sims=rng.binomial(N,both,20000)>=cut
        power.append(dict(case=case,overlap=overlap,ideal=coin,eta=eta,none=empty,
                          one=singles,both=both,threshold=limit,count=cut,
                          probability=binom.sf(cut-1,N,both),mc=sims.mean(),
                          se=sims.std()/np.sqrt(len(sims))))
save(name+'-power',power)

fig,(ax,bx)=figure(name,'Two short flashes can finish before a steady train',(10.9,4))
x=np.linspace(0,1.3,600)
ax.plot(x,np.maximum(x,(1+x)/2),color=blue,label='Earliest possible finish')
ax.plot(x,x,ls='--',color=gray,label='Time to deliver the input')
ax.scatter([.5],[.75],color=orange,zorder=3)
ax.set(xlabel='Minimum light-on time (cycles)',ylabel='Total time (cycles)',xlim=(0,1.3),ylim=(0,1.4))
ax.legend(fontsize=8)
x=np.linspace(0,1.,1001)
for label,segments,c in [('Two flashes',[(0,.25),(.5,.75)],blue),('Steady train',[(0,1)],orange),
                        ('Front-loaded',[(0,.5)],green)]:
    A=sum(b-a for a,b in segments)
    z=sum((np.exp(2j*np.pi*np.clip(x,a,b))-np.exp(2j*np.pi*a))/(2j*np.pi*A) for a,b in segments)
    p=sum(np.clip(x-a,0,b-a) for a,b in segments)/A
    bx.plot(x,p-abs(z),label=label,color=c)
bx.set(xlabel='Time since launch (cycles)',ylabel='Earliest correct fraction without error')
bx.legend(fontsize=8)
finish(fig,name)
