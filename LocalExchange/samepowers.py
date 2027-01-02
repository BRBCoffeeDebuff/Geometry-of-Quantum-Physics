"""Moment-indeterminate squared gains and a bounded detector."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import quad
rng=np.random.default_rng(70024)
name='samepowers'

def pdf(z,h):
    return np.exp(-z*z/2)*(1+h*np.sin(np.pi*z/2))/np.sqrt(2*np.pi)

def L(s,h):
    return quad(lambda z: pdf(z,h)*np.exp(-s*np.exp(2*z-2)),-12,12,epsabs=1e-12,epsrel=1e-12)[0]

def sample(h,n):
    chosen=[]
    while n>0:
        z=rng.normal(size=2*n+32)
        z=z[2*rng.random(len(z))<1+h*np.sin(np.pi*z/2)][:n]
        chosen.append(z)
        n-=len(z)
    z=np.concatenate(chosen)
    return np.exp(z-1)*rng.normal(size=len(z))

rows=[]
tests=[]
powers=[]
fig,(a,b)=figure(name,"Identical moments can hide different bounded detector readings",(10.8,3.85))
z=np.linspace(-4,4,2001)
t=np.geomspace(.01,200,250)
for h,col in [(1,orange),(-1,blue)]:
    a.plot(2*z-2,pdf(z,h)/2,label="plus" if h>0 else "minus",color=col)
    b.semilogx(t,[L(s,h) for s in t],color=col)
    for k in range(9):
        ratio=quad(lambda y: np.exp(-y*y/2)*(1+h*np.sin(np.pi*(y+2*k)/2))/np.sqrt(2*np.pi),-12,12)[0]
        assert abs(ratio-1)<1e-9
        powers.append(dict(sign=h,power=k,log_moment=2*k*k-2*k,relative=ratio))
    for s in (np.exp(2),1):
        mu=L(s,h)
        b.plot(s,mu,'o',color=col)
        for n in [1024,4096]:
            y=np.linspace(-12,12,n+1)
            num=np.trapezoid(pdf(y,h)*np.exp(-s*np.exp(2*y-2)),y)
            assert abs(num-mu)<1e-9
            rows.append(dict(sign=h,s=s,subintervals=n,adaptive=mu,trapezoid=num,difference=abs(num-mu)))
        gap=h*(.45-mu)-.01
        risk=np.exp(-6000*max(0,gap)**2/2)
        if s>1:
            assert risk<.001
        for n in [30000,300000]:
            C=np.cos(np.sqrt(2*s)*sample(h,n))
            se=C.std(ddof=1)/np.sqrt(n)
            assert abs(C.mean()-mu)<5*se
            tests.append(dict(sign=h,s=s,n=n,mean=C.mean(),se=se,exact=mu,risk6000=risk if s>1 else 'exploratory'))
a.set(title="Two distributions of squared gain",xlabel="Log squared gain",ylabel="Density")
a.legend()
b.axvline(np.exp(2),ls=':',color=gray)
b.set(title="A cosine average can separate them",xlabel="s  (frequency squared / 2)",ylabel="Mean cosine")
save(name+'-data',rows)
save(name+'-trials',tests)
save(name+'-moments',powers)
save(name+'-tails',[dict(M=M,rare=M**-1.5,ordinary=(1-M**-.5)/(1-M**-1.5),
    gap=(1-M**-1.5)*np.exp(-(1-M**-.5)/(1-M**-1.5))+M**-1.5*np.exp(-M)-np.exp(-1.),
    fourth=3*((1-M**-.5)**2/(1-M**-1.5)+M**.5)) for M in (10.,100.,1e4,1e6,1e8,1e10)])
finish(fig,name)
