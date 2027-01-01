"""Three readings, two moment problems, no assumptions on the shape of the noise."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import sqrt,pi,exp
from scipy.optimize import linprog,brentq
from scipy.special import roots_legendre
name='thirdgap'
rng=np.random.default_rng(79013)
left=sqrt(.6);right=5/6
def F(x):return x*(5*x*x-3)/2
def G(b):return 7*b*(4-5*b)/8
def floor(A,L=1):
    b=2*L/(3*A)
    return max(F(A),0)*max(-G(b),0)
rows=[]
for A in np.unique(np.r_[np.linspace(.75,.85,401),left,right,.8]):
    gap=floor(A)
    f=lambda e:floor(A,1-3*e)-4.55*e
    uniform=brentq(f,0,.05)
    rows.append(dict(A=A,b=2/(3*A),source=F(A),meter=G(2/(3*A)),
                     min_abs_D=gap,if_slope_exact=gap/4.55,uniform_gap=uniform))
save(name+'-data',rows)
# Independent marginal LPs with all negative source heights included.
lp=[]
for n in [19,57,151,503]:
    u=np.linspace(-1,1,n+1)
    t=np.linspace(0,1,n+1)
    b=1-t*t
    for A in [left,.788,.8,.814,.81931,right]:
        for L in [.995,1.]:
            m=2*L/(3*A)
            C=linprog(F(u),A_eq=np.vstack((np.ones_like(u),u)),b_eq=[1.,A])
            D=linprog(-G(b),A_eq=np.vstack((np.ones_like(b),b)),b_eq=[1.,m])
            assert C.success and D.success
            val=max(C.fun,0)*max(D.fun,0)
            if n>500:assert max(abs(C.fun-F(A)),abs(D.fun+G(m)),abs(val-floor(A,L)))<.0002
            lp.append(dict(cells=n,A=A,L=L,source=C.fun,source_exact=F(A),
                 minus_meter=D.fun,minus_meter_exact=-G(m),lower_grid=val,lower=floor(A,L)))
save(name+'-linear',lp)
# Exact azimuthal average without harmonic input. Single ring and symmetric two-point thresholds.
def ring(z,A,b):
    t=np.sqrt(1-b)
    r=np.sqrt((1-A*A)*(1-z*z))
    def signed(T):
        return 2*np.arccos(np.clip((T-A*z)/r,-1,1))/pi-1
    return (signed(-t)+signed(t))/2
curves=[];angular=[]
for n in [40,144,672,2100]:
    z,w=roots_legendre(n)
    for A in [left,.8,.8251,right]:
        b=2/(3*A)
        y=ring(z,A,b)
        D=3.5*w@(F(z)*y)
        L=1.5*w@(z*y)
        if n==2100:assert max(abs(L-1),abs(D-F(A)*G(b)))<.001
        angular.append(dict(order=n,A=A,L=L,D=D,predicted=F(A)*G(b),max_rate_err=max(abs(z-y))/2))
for z in np.linspace(-.999999,.999999,601):
    curves.append(dict(z=z,target=(1+z)/2,rate=(1+ring(z,.8,5/6))/2))
save(name+'-angular',angular)
save(name+'-curves',curves)
# Independent full-vector launches, with one non-axisymmetric source.
def polar(u,p):
    s=np.sqrt(np.maximum(0,1-u*u))
    return np.column_stack((s*np.cos(p),s*np.sin(p),u))
n=460000
trials=[]
for model in ['ring','one azimuth','skew','two endpoints','correlated flag','depolarized','projective']:
    z=rng.uniform(-1,1,n)
    analyzer=polar(z,rng.uniform(-pi,pi,n))
    phi=rng.uniform(-pi,pi,n)
    u=np.full(n,.8);rho=1.
    coin=rng.uniform(-1,1,n)
    T=np.sqrt(1/6)*rng.choice([-1,1],n)
    theory=F(.8)*G(5/6)
    if model=='one azimuth':phi[:]=.2
    if model=='skew':
        u=rng.choice([.64,.96],n)
        T=rng.choice([0.,sqrt(1/3)],n)*rng.choice([-1.,1.],n)
        theory=(F(.64)+F(.96))*(G(1.)+G(2/3))/4
    if model=='two endpoints':
        u=rng.choice([-1.,1.],n,p=[.1,.9])
        T=rng.choice([-1.,0.,1.],n,p=[1/12,5/6,1/12])
        theory=.8*5/6*G(1.)
    if model=='correlated flag':
        flag=rng.random(n)<.6
        u=np.where(flag,np.sqrt(rng.random(n)),1.)
        T=np.where(flag,0.,coin)
        theory=0.
    if model=='depolarized':
        u[:]=1.;rho=.8
        T=rho*coin;theory=0.
    if model=='projective':u[:]=1.;theory=0.
    t=rho*np.sum(analyzer*polar(u,phi),axis=1)
    y=2*((t>T) if model!='projective' else (z>coin)).astype(float)-1
    l=3*z*y;d=7*F(z)*y
    assert abs(l.mean()-1)<.025 and abs(d.mean()-theory)<.025
    trials.append(dict(model=model,n=n,incident_mean=(rho*u).mean() if model!='projective' else '',
                       L=l.mean(),D=d.mean(),se_L=l.std(ddof=1)/sqrt(n),se_D=d.std(ddof=1)/sqrt(n),
                       D_exact=theory,impurity=1-rho))
save(name+'-trials',trials)
# Fixed composite rejection event. Concentration is for ideal scores, with bias charged separately.
A0=.798;A1=.802;L0=.995
assert -F(A0)*G(2*L0/(3*A1))>.007
def bern(n,r,b):return exp(-n*r*r/(2*(b+2*b*r/3)))
a=2*exp(-25000000*.0008**2/2)
l=bern(20000000,.0015,3.)
d=bern(20000000,.0023,7.)
assert a+l+d<.01
save(name+'-test',[dict(n_A=25000000,n_counts=20000000,A_radius=.0008,L_radius=.0015,D_radius=.0023,
          A_bias=.00015,L_bias=.00035,D_bias=.00075,alpha_A=a,alpha_L=l,alpha_D=d,alpha=a+l+d,
          least_abs_D=-F(A0)*G(2*L0/(3*A1)))])
fig,(ax,bx)=figure(name,'Two angular averages leave a forbidden range',(11.75,4.32))
a=np.array([r['A'] for r in rows])
g=np.array([r['min_abs_D'] for r in rows])
ax.fill_between(a,0,g,color=orange,alpha=.19)
ax.plot(a,g,color=orange,lw=2.3)
ax.scatter([.8],[floor(.8)],color=blue,zorder=5)
ax.annotate('At 80% alignment',(.8,floor(.8)),xytext=(-49,14),textcoords='offset points',fontsize=9)
ax.set(xlabel='Mean forward polarization of the source',ylabel='Required magnitude of third coefficient',
       title='With the linear coefficient fixed to one',ylim=(-.00045,.0128))
for p0 in [left,right]:ax.axvline(p0,color=gray,lw=.85,ls=':')
ax.text(.802,.0036,'Exact target\nexcluded',ha='center',fontsize=10,color=orange)
z=[r['z'] for r in curves]
bx.plot(z,[r['rate'] for r in curves],lw=2.4,color=blue,label='Sharp example at 80%')
bx.plot([-1,1],[0,1],color=gray,ls='--',label='Projection law')
bx.set(xlabel='Height of the analyzer setting',ylabel='Plus probability',
       title='Matching one moment can miss much more',xlim=(-1,1),ylim=(-.035,1.035))
bx.legend(loc='upper left',fontsize=8.5)
finish(fig,name)
