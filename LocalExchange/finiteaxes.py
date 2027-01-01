"""Finite passive splitters, intensity ordering and guard bands."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom

name='finiteaxes'
rng=np.random.default_rng(77017)
s,b,h=.96,.98,.50
rho=.982
a=(1-rho)/2
n=k=256
da=.0008
df=.0001
def controls(n,k):
    pol=np.pi*(np.arange(n)+.5)/n
    az=np.pi*(np.arange(2*n)+.5)/n
    w=-np.diff(np.cos(np.linspace(0,np.pi,n+1)))/2
    u=(np.arange(k)+.5)/k
    return pol,az,w,np.clip((u-a)/rho,0,1)
def certificate(n,k):
    rad=np.pi/(2*n)+da/2
    budget=rad+.5/k+rho*df
    tail=2*(np.sqrt(rho*df)+rad)**2
    return budget,tail
def score(r):
    return .5+(r[...,0]+r[...,1]-r[...,2]-r[...,3])/4
def reader(t,r,case):
    L=t*r
    R=t*(1-r)
    if case==0: return (np.maximum(L,R)>=.85)
    if case==1: return ((L>=.255)&(R>=.110))|((L>=.7)&(R>=.02))
    if case==2: return (L>=.0001)
    if case==3: return (L+.2*R>=.52)
    return -np.expm1(-np.maximum(L,2*R))
def direct(n,k,x,y,phase,tag):
    # Actual field propagation over every combined analyzer.
    th,ph,w,q=controls(n,k)
    A=np.cos(th[:,None]/2)
    B=np.sin(th[:,None]/2)*np.exp(1j*(phase-ph[None,:]))
    p=abs(A*np.sqrt(x)+B*np.sqrt(y))**2/(x+y)
    t=np.array([np.mean(reader(s*x,q,tag)),np.mean(reader(s*y,q,tag)),
                w@reader(b*(x+y),p,tag).mean(1),w@reader(h*(x+y),p,tag).mean(1)])
    return t
rows=[]
for tag in range(5):
    for x,y,phase in [(1,1,.17),(1,0,.25),(.8,.55,2.6),(.55,1.7,1.1),(1,.999,np.pi/4)]:
        rates=direct(n,k,x,y,phase,tag)
        assert score(rates)<.50000001
        rows.append(dict(meter=tag,x=x,y=y,phase=phase,L=rates[0],R=rates[1],B=rates[2],H=rates[3],success=score(rates)))
save(name+'-data',rows)
grid=[]
for m in [4,8,16,32,64,128,192,224,256,320]:
    eps,tail=certificate(m,m)
    r=direct(m,m,.8,.55,2.6,1)
    grid.append(dict(bands=m,total_axes=2*m*m,fractions=m,error_budget=eps,certified=eps<=a,
                     bad_probability_ceiling=tail,diagnostic_score=score(r)))
assert certificate(n,k)[0]<a
save(name+'-grid',grid)

# Generate a uniform direction, quantize the rotation and compare both
# components sample by sample. The receiver sees only one marginal.
checks=[]
for count in [4096,65536,524288]:
    polar=np.arccos(rng.uniform(-1,1,count))
    angle=rng.uniform(0,2*np.pi,count)
    pulse=rng.uniform(-1,1,count)
    phase=rng.uniform(0,2*np.pi,count)
    def fraction(t,f):
        return (1+pulse*np.cos(t)+np.sqrt(1-pulse**2)*np.sin(t)*np.cos(phase-f))/2
    u=fraction(polar,angle)
    j=np.minimum(k-1,(k*u).astype(int))
    q=controls(n,k)[3][j]
    pc=np.pi/n*(np.floor(n*polar/np.pi)+.5)
    ac=np.pi/n*(np.floor(n*angle/np.pi)+.5)
    p=fraction(pc,ac)
    slack=np.minimum(p-rho*q,1-p-rho*(1-q))
    assert min(slack)>-1e-12
    # Push the total axis towards the weaker component and the single split against it.
    def worst(v,z):
        pmin=np.sin(np.maximum(0,np.arcsin(np.sqrt(v))-da/2))**2
        return pmin-rho*np.minimum(1,z+df)
    bad=np.minimum(worst(p,q),worst(1-p,1-q))<0
    checks.append(dict(n=count,min_ideal_slack=min(slack),bad_rate=bad.mean(),
                       ceiling=certificate(n,k)[1],max_fraction_error=max(abs(u-p))))
save(name+'-checks',checks)

# For equal transmissions the unstretched midpoint rule for singles can
# fail on an input entirely in the first arm.
def broken(n,k):
    th,ph,w,q=controls(n,k)
    T=(1-np.cos(th[0]))/2
    cut=(T+.5/k)/2
    naive=(np.arange(k)+.5)/k
    return dict(n=n,smallest_total=T,threshold=cut,naive=np.mean(naive>=cut),
                guarded=np.mean(q>=cut),total=w@(((1+np.cos(th))/2)>=cut),
                naive_excess=np.mean(naive>=cut)-w@(((1+np.cos(th))/2)>=cut))
neg=[broken(j,j) for j in [4,8,16,32,64,128,256]]
assert min(z['naive_excess'] for z in neg)>0
save(name+'-controls',neg)
# Full finite bosonic quadrature and an independent polar moment identity.
th,ph,w,q=controls(n,k)
eta=np.array([.98,.94])
t=np.cos(th/2)**2
M=w@np.cos(th)**2
z=np.pi/(2*n)
Mclosed=(1+np.sin(z)/np.sin(3*z))/4
assert abs(M-Mclosed)<1e-10
r=[.96*np.mean(q*eta[0]+(1-q)*eta[1])]*2
for tr in [b,h]:
    x,y=1-tr*eta
    val=w@(2*t*(1-t)*(x*x+y*y)+(2*t-1)**2*x*y)
    alt=(1-Mclosed)*(x*x+y*y)/2+Mclosed*x*y
    assert abs(alt-val)<1e-9
    r.append(1-val)
nominal=.01+.99*np.array(r)
p1=.99*score(nominal)-.004
p0=.504
N=30000
cut=int(binom.isf(.001,N,p0))+1
trials=[]
for label,p0i in [('conditional ceiling',p0),('nominal',score(nominal)),('controlled floor',p1)]:
    v=rng.binomial(N,p0i,50000)
    trials.append(dict(case=label,polar_second=M,n=N,p=p0i,cut=cut,reject=binom.sf(cut-1,N,p0i),
                       miss=binom.cdf(cut-1,N,p0i),sim_reject=np.mean(v>=cut)))
save(name+'-trials',trials)
fig,(ax,bx)=figure(name,'A finite comparison for a detector that sees two intensities',(11.3,4.16))
u=np.linspace(0,.065,500)
qplot=controls(n,k)[3][(k*u).astype(int)]
ax.fill_between(u,np.maximum(0,u-np.pi/(2*n)),np.minimum(1,u+np.pi/(2*n)),color=blue,alpha=.18,label='Range after rounding total')
ax.step(u,rho*qplot,where='post',color=orange,label='Single after safety margin')
ax.set(xlabel='Ideal fraction in first output',ylabel='Fraction on common scale',title='Near a dark output',ylim=(-.002,.098))
ax.legend(loc='upper left',fontsize=8)
m=np.arange(128,331)
bx.plot(m,[certificate(j,j)[0] for j in m],color=blue,label='Worst fraction error')
bx.axhline(a,color=orange,ls='--',label='Available margin')
bx.scatter([256],[certificate(256,256)[0]],s=32,color=green,zorder=3,label='Tested setting')
bx.set(xlabel='Polar bands and single split choices',ylabel='Absolute fraction',title='Enough resolution to preserve order',ylim=(.005,.020))
bx.legend(fontsize=8,loc='upper right')
finish(fig,name)
