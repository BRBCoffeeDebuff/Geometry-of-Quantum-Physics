"""Mixed optical inputs with preassigned thresholds. No files from other studies are read."""
from common import np,save,blue,green,orange,gray,figure,finish
from math import exp,sqrt
from scipy.integrate import quad
name='capwindow'
rng=np.random.default_rng(79018)
a=.15
def pos(x):return np.maximum(0.,x)
def rhs(g,n,s,a):return g/(3*a*a)+2*(n+s)
# Integral over the original share q. A fresh diversion transmits sqrt(uniform).
integration=[]
for i in range(80):
    r=rng.uniform(.00001,1)
    u=rng.uniform(-1,1)
    b=rng.uniform(0,1)
    top=(1+r)/2
    t=top-r*b
    v,err=quad(lambda q:1-(t/q)**2,t,top,epsabs=1.e-13,epsrel=1.e-13)
    H=v/r
    g=6*((1-u)*b*(1-b)+(1-r)/(1+r)*b*b)
    exact=b-(g+6*u*b*(1-b))/6
    assert abs(H-exact)<1e-8
    integration.append(dict(r=r,u=u,b=b,threshold=t,H=H,formula=exact,discrepancy=H-exact,quad_error=err/r))
save(name+'-integration',integration)
# Screen the pointwise inequality. Boost the number of near-endpoint cuts.
scan=[]
for scale in [.0001,.005,.04,.15,.33,.5]:
    n=200000
    u=rng.uniform(-1,1,n)
    r=rng.beta(.45,.45,n)
    b=rng.beta(.35,.35,n)
    g=6*((1-u)*b*(1-b)+(1-r)/(1+r)*b*b)
    d=1-r*u
    tight=rhs(g,pos(1-b/scale),pos(1-(1-b)/scale**2),scale)
    omitted=rhs(g,pos(1-b/scale),0,scale)
    assert (tight-d).min()>=-2e-11
    scan.append(dict(a=scale,n=n,min_slack=(tight-d).min(),bad_south_omitted=int((omitted<d-1e-10).sum()),
                     worst_omission=(omitted-d).min()))
save(name+'-scan',scan)
# Pulses and decisions at independent settings. Resolve each pulsed field into
# two orthogonal, incoherent eigenmodes and mix both by the same row.
N=560000
def launch(case,setting):
    if setting=='two':z=rng.uniform(-1,1,N)
    if setting=='extra':
        row=rng.normal(size=(N,3))+1j*rng.normal(size=(N,3))
        weights=abs(row)**2
        weights/=weights.sum(axis=1,keepdims=True)
        total=weights[:,0]+weights[:,1]
        z=(weights[:,0]-weights[:,1])/total
    if setting=='north':z=1-2*a*rng.random(N)
    if setting=='south':z=2*a*a*rng.random(N)-1
    if setting in ('poleN','poleS'): z=np.full(N,1. if setting=='poleN' else -1.)
    r=np.ones(N)
    u=np.ones(N)
    b=rng.random(N)
    if case=='endpoint':
        r[b<.25]=.04
        b=np.where(b<.25,0.,2/3)
    if case.startswith('patch'):
        r[b<float(case.split()[1])]=.2
    if case=='unpolarized':r[:]=0
    if case=='tilted':
        u[:]=.5;r[:]=.6;b[:]=.4
    if case=='reversed':u[b<1/6]=-1.
    dot=u*z+np.sqrt((1-u*u)*(1-z*z))*np.cos(rng.uniform(0,2*np.pi,N))
    h=(1+r)/2
    q=h*(1+dot)/2+(1-h)*(1-dot)/2
    if setting=='extra':q*=total
    yes=q>=h-r*b
    if case=='reversed':
        t=2*q-1
        p3=t*(5*t*t-3)/2
        g=np.where(u<0,-p3,(6*t-p3)/5)
        yes=2*rng.random(N)<1+g
    if case=='affine':yes=rng.random(N)<.005+.99*q
    return z,yes.astype(float)
def rates(case):
    # mean axial projection, B,H,L,C, error north, error south
    if case=='endpoint':return .76,.5,1/3,1,1,.25,0.
    if case=='unpolarized':return 0,1,0,0,0,0,1
    if case=='tilted':
        # At a given latitude integrate over uniform azimuth independently.
        def yes(z):
            w=(.2-.5*z)/sqrt(.75*(1-z*z))
            return np.arccos(np.clip(w,-1,1))/np.pi
        # Tangencies of the cut to circles of constant z.
        pts=[.1-sqrt(.72),.1+sqrt(.72)]
        north=1-quad(yes,1-2*a,1,points=pts,epsabs=1e-11)[0]/(2*a)
        south=quad(yes,-1,-1+2*a*a,points=pts,epsabs=1e-11)[0]/(2*a*a)
        return .3,.4,.12,.72,1,north,south
    if case=='affine':return 1,.5,.005+.99/3,.99,.99,.005+.99*a/2,.005+.99*a*a/2
    if case=='reversed':return 2/3,.5,1/3,1,1,a/2,a*a/2
    w=float(case.split()[1])
    return 1-.8*w,.5,1/3-(2/9)*w**3,1,1,a/2,a*a/2
result=[];trials=[]
for case in ['endpoint','unpolarized','tilted','patch 0.0','patch 0.03','patch 0.15','patch 0.45','affine','reversed']:
    A,B,H,L,C,EN,ES=rates(case)
    delta=6*(B-H)-L
    bound=rhs(delta,EN,ES,a)
    if case=='reversed':assert bound<1-A
    else:assert bound>=1-A-1.e-12
    result.append(dict(case=case,A=A,B=B,H=H,L=L,C=C,gap=delta,north=EN,south=ES,bound=bound,deficit=1-A))
    z,x=launch(case,'two')
    h=launch(case,'extra')[1]
    n=1-launch(case,'north')[1]
    s=launch(case,'south')[1]
    poles=launch(case,'poleN')[1]-launch(case,'poleS')[1]
    l=3*z*(2*x-1)
    rg=6*(x-h)-l
    score=rhs(rg,n,s,a)
    assert max(abs(x.mean()-B),abs(h.mean()-H),abs(n.mean()-EN),abs(s.mean()-ES),
               abs(poles.mean()-C))<.005,case
    assert abs(l.mean()-L)<.017
    trials.append(dict(case=case,n=N,B=x.mean(),H=h.mean(),L=l.mean(),C=poles.mean(),gap=rg.mean(),
                 gap_se=rg.std(ddof=1)/sqrt(N),north=n.mean(),south=s.mean(),
                 score=score.mean(),score_se=score.std(ddof=1)/sqrt(N)))
save(name+'-data',result)
save(name+'-trials',trials)
# Analytic family. A length .2 pulse is used at the narrowest cuts.
curve=[]
for w in np.geomspace(.001,.5,130):
    gap=(4/3)*w**3
    opt=(gap*2/3)**(1/3)
    curve.append(dict(width=w,gap=gap,deficit=.8*w,a=opt,bound=rhs(gap,opt/2,opt**2/2,opt)))
save(name+'-curve',curve)
c=1/(3*a*a)
n=15000000;nc=200000
var=21*c*c+2*n/nc
m=max(18*c,2*n/nc)
def tail(x):return exp(-n*x*x/(2*(var+m*x/3)))
size=tail(1/3-.26-.009)
value=.02+.99*(a+a*a)
miss=tail(.26-.009-value)
assert size<.01 and miss<.01
save(name+'-test',[dict(n=n,nc=nc,variance=var,centered=m,largest_target=value,size=size,miss=miss)])
fig,(p,q)=figure(name,'A single direction can conceal a partially polarized pulse',(11.8,4.25))
z=np.linspace(-1,1,601)
p.plot(z,(1+z)/2,color=blue,label='Ideal projection',lw=2.4)
p.step([-1,-1/3,1],[0,.75,.75],where='post',color=orange,label='Passes both poles and moments',lw=2.2)
p.scatter([1],[1],s=46,color=orange,zorder=3)
p.scatter([1],[.75],s=35,facecolors='white',edgecolors=orange,zorder=3)
p.axvspan(1-2*a,1,color=green,alpha=.12,label='North neighborhood')
p.axvspan(-1,-1+2*a*a,color=green,alpha=.12)
p.set(xlabel='Analyzer height',ylabel='Yes probability',title='Look just below the endpoint')
p.legend(fontsize=8,loc='upper left')
gap=np.array([d['gap'] for d in curve])
for key,col,lab in [('bound',blue,'Guaranteed upper bound'),('deficit',orange,'Example with ideal ordinary angles')]:
    q.loglog(gap,[d[key] for d in curve],color=col,label=lab,lw=2.2)
q.set(xlabel='Difference K − L',ylabel='Mean axial deficit',title='Cube-root sensitivity is unavoidable')
q.legend(fontsize=8)
finish(fig,name)
