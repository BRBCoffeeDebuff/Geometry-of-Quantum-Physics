"""Finite expanding-boundary comparison. Only spatial shell radii set the times."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import sqrt,pi
from scipy.stats import binom
rng=np.random.default_rng(70011)
def exact(x,y,p,s):
    q=p/x
    q=q/sum(q)
    a,b=y-x,y+x
    def W(x,y):
        D=(x[:,None]-y).ravel()
        return (abs(np.exp(1j*np.outer(D,s)).mean(axis=1))**2).reshape(len(x),len(y))
    P=W(a,a)+W(b,b)
    bound=1+(x[:,None]==x)
    assert np.max(P-bound)<1e-9
    C=W(a,b)
    J=q@(P-C-C.T)@q
    assert J<=q@bound@q+1e-9
    return J,q@bound@q
def delays(s):
    t=abs(s[:,None]-s).ravel()
    return t,t**2/sum(t**2),np.mean(t**2)
def spatial(x,y,p,t,n=0):
    if n:
        h,g=np.polynomial.legendre.leggauss(n)
        F=sum(w*np.exp(1j*np.outer(t,h*r-u))@(g/2) for r,u,w in zip(x,y,p))
    else:
        F=(np.sinc(np.outer(t,x)/pi)*np.exp(-1j*np.outer(t,y)))@p
    return abs(F)**2
v=pi/4
u=v/sqrt(2)
base=v*np.arange(4)
s=np.r_[base,base+u]
x=np.array([1.,2.,3.])
p=x/6
t,h,e=delays(s)
assert abs(e-2.75*v**2)<1e-9
ts,idx=np.unique(np.round(t,12),return_inverse=True)
g=np.bincount(idx,weights=h)
save('shelltimes-delays',[dict(delay=r,probability=w) for r,w in zip(ts,g) if w>0])
data=[]
grid=[]
for key,y in [('straight',x),('reverse',8-x),('cancel',np.array([1.,4.,1.])),
              ('split offset',x+[0,0,.001]),('one alias',x+[0,0,8]),('flat',0*x)]:
    J,Z=exact(x,y,p,s)
    K=spatial(x,y,p,t)
    assert abs(J-4*e*(h@K)/sum(p/x)**2)<1e-9
    for n in (4,8,16,32,64):
        ang=spatial(x,y,p,t,n)
        grid.append(dict(case=key,n=n,mean=h@ang,max_error=max(abs(K-ang))))
    assert grid[-1]['max_error']<1e-9
    coarse=exact(x,y,p,base)[0]
    data.append(dict(case=key,score=J,bound=Z,deficit=Z-J,mean_match=h@K,without_offset=coarse))
save('shelltimes-data',data)
save('shelltimes-grid',grid)
assert abs(data[4]['without_offset']-4/3)<1e-9 and data[4]['deficit']>.1
# Generic finite construction. Allow repeats by splitting a shell.
def make_times(r):
    modes=np.r_[0.,np.unique(r)]
    D=abs(modes[:,None]-modes)
    times=np.zeros(1)
    for d in np.unique(D[D>0]):
        times=np.r_[times,times+pi/(2*d)]
    a=1/max(r)
    for w in (a,a,sqrt(2)*a,sqrt(2)*a):
        times=np.r_[times,times+w]
    return times
tests=[]
for i in range(180):
    r=rng.uniform(.5,3.5,size=rng.integers(1,4))
    r=np.r_[r,r[0]]
    w=rng.dirichlet(np.ones(len(r)))
    dates=make_times(r)
    y=rng.choice([-1,1])*r+1.731 if i%2 else rng.normal(size=len(r))
    J,Z=exact(r,y,w,dates)
    assert (abs(J-Z)<1e-9)==(i%2==1)
    # Avoid materializing all pairs. Check the time average by direct integration on small designs.
    if len(dates)<=128:
        U,H,E=delays(dates)
        assert abs(J-4*E*(H@spatial(r,y,w,U))/sum(w/r)**2)<1e-9
    tests.append(dict(index=i,shells=len(r)-1,times=len(dates),span=max(dates),score=J,bound=Z))
save('shelltimes-random',tests)
# Pell approximants to 1/sqrt(2), and the aliases created by clock ticks.
rows=[]
a,b=1,1
for j in range(11):
    y=x+[0,0,8*b]
    J,Z=exact(x,y,p,s)
    rate=h@spatial(x,y,p,t)
    q=1e-3
    rounded=np.rint(t/q)*q
    shift=abs(rate-h@spatial(x,y,p,rounded))
    lips=(np.ptp(y)+2*max(x))*q/2
    assert shift<=lips+1e-9
    alias=x+[0,0,2*pi/q]
    assert max(abs(spatial(x,alias,p,rounded)-spatial(x,x,p,rounded)))<1e-9
    rows.append(dict(index=j,harmonic=b,phase_error=abs(b/sqrt(2)-a),deficit=Z-J,
                     match=rate,tick_error=shift,guarantee=min(1.,lips)))
    a,b=a+b,2*a+b
assert 0<rows[-1]['deficit']<1e-6
save('shelltimes-alias',rows)
trials=[]
for row,err,y in [(data[0],-.0006,x),(data[2],.0006,np.array([1.,4.,1.]))]:
    rate=.8*row['mean_match']+err
    N=3000
    risk=binom.cdf(71,N,rate) if err<0 else binom.sf(71,N,rate)
    assert risk<.001
    for m in (20000,200000):
        U=rng.choice(t,size=m,p=h)
        z=spatial(x,y,p,U)
        se=z.std(ddof=1)/sqrt(m)
        assert abs(z.mean()-row['mean_match'])<5*se
        trials.append(dict(case=row['case'],N=N,cut=72,worst_rate=rate,risk=risk,delays=m,
                           mean_match=z.mean(),se=se))
save('shelltimes-trials',trials)
fig,(a,b)=figure('shelltimes','A finite choice of delays tests an entire dispersion law',(11.2,4.15))
a.vlines(ts,g*0,g,color=blue,lw=2)
a.scatter(ts,g,color=blue)
a.set(xlabel='delay at separation equal to delay',ylabel='probability',title='Programmed scan for three shells')
b.loglog([r['harmonic']*8 for r in rows],[r['deficit'] for r in rows],'o-',color=orange)
b.set(xlabel='outer frequency shift',ylabel='shortfall from maximum',title='Distant lines can nearly pass')
finish(fig,'shelltimes')
