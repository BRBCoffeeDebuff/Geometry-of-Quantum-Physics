"""Near-perfect polarization. All actions are fractions. No fitted external inputs."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.special import roots_legendre, j1
from scipy.interpolate import PchipInterpolator
from scipy.integrate import quad
from scipy.optimize import brentq
from math import pi,sqrt,asin,comb,exp
name='almostaligned'
rng=np.random.default_rng(79008)
M=pi/8
V=pi*pi/64-4/45
B=(17*pi*pi/768-128/945)/(8*V)
def H(z):return (np.arcsin(z)+z*np.sqrt((1-z)*(1+z)))/4
def nodes(n):
    x,w=roots_legendre(n)
    return (x+1)/2,w/2
# One-coordinate calculation of E[R^2 (1-Z^2)]. Integrate in the reverse order too.
def inner(z):return quad(H,z,1,epsabs=1e-13,epsrel=1e-13)[0]
def integrand(z):
    s=1-z*z
    return s*(H(z)**2+sqrt(s)*inner(z)/2)
qB=quad(integrand,0,1,epsabs=1e-12)[0]/(8*V)
qV=quad(lambda z:H(z)**2,0,1,epsabs=1e-12)[0]
assert abs(B-qB)<1e-10 and abs(V-qV)<1e-10
# D(theta) = M^2 - H(cos(theta))^2. Avoid cancellation at the rim.
def D(a):
    t=a*a
    s=np.where(a<.02,a*t*(1/6-t/30+t*t/315-t*t*t/5670),(a-np.sin(a)*np.cos(a))/4)
    return s*(2*M-s)
def profile(a):return np.sqrt(D(a))/np.sin(a)
def sample(z,u):
    # Invert the decreasing profile as a function of squared projection
    a=np.arccos(z)
    target=u*profile(a)
    lo=np.zeros_like(target);hi=np.broadcast_to(a,lo.shape).copy()
    for _ in range(52):
        mid=(lo+hi)/2
        test=profile(mid)<target
        lo=np.where(test,mid,lo);hi=np.where(test,hi,mid)
    return M*np.sqrt(np.maximum(0,1-D((lo+hi)/2)/D(a)))
def loss(c,r):
    t=(c*r)**2
    return t/(1+np.sqrt(1-t))
def brackets(eta):
    A=1-eta
    low=1/3-eta/4-sqrt(V*eta*(1-eta/2))
    old=.5-(2*A/3+sqrt(eta*(2-eta)*5/9))/4
    high=1/3+eta/4-sqrt(eta*V*(1-M*M*eta/(4*V)))
    return low,old,high
# Refine the independent radial integral. Interpolate one inverse only for the angular average.
grid=np.sin(np.linspace(0,pi/2,30001))
inv=PchipInterpolator(H(grid),grid)
refinement=[];moments=[];rows=[]
for N in (36,96,240):
    x,w=nodes(N)
    r=sample(x[:,None],x[None,:]).ravel()
    weight=np.outer(w,w).ravel()
    ang,wa=nodes(N//3)
    G=np.zeros_like(r)
    for theta,v in zip(ang*pi/2,wa):
        G+=v*(1-inv(r*np.cos(theta))**2)/4
    radialB=weight@(r*r*G)/(2*V)
    refinement.append(dict(n=N,angles=len(ang),V=V,projected_V=qV,radial_V=(weight@(r*r))/2,
                     B=B,projected_B=qB,radial_B=radialB))
    if N==240:assert abs(radialB-B)<.001
    for j in range(1,8):
        factor=comb(2*j,j)/4**j
        true=quad(lambda z:(H(z)/M)**(2*j),0,1,epsabs=2e-12,epsrel=2e-12)[0]/factor
        value=weight@((r/M)**(2*j))
        if N==240:assert abs(value-true)<1e-7,(j,value,true)
        moments.append(dict(n=N,power=2*j,normalized_radius=value,from_projection=true,
                            error=abs(value-true)))
    # Correct the tiny quadrature defect in the leading term for stable second-order comparisons.
    for eta in [1e-6,1e-5,.0001,.001,.01,.025,.1]:
        c=brentq(lambda a:weight@loss(a,r)-eta,0,1/M,xtol=1e-15)
        low,old,high=brackets(eta)
        vertical=weight@(loss(c,r)*G)
        feasible=1/3-c*V+vertical
        # sqrt(V*eta)-cV = sqrt(V)*(eta-c^2 V)/(sqrt(eta)+c*sqrt(V)).
        # Use d^2=2d-c^2 R^2 under the radius integral to avoid a cancellation.
        coef=(vertical+sqrt(V)*(weight@loss(c,r)**2)/(2*(sqrt(eta)+c*sqrt(V))))/eta
        ring=1/3+eta/6-sqrt(eta*(2-eta))*j1(pi/2)/pi
        assert max(low,old,.25)<feasible+1e-7 and feasible<high+1e-7
        rows.append(dict(order=N,defect=eta,scale=c,new_lower=low,moment_lower=old,explicit_upper=high,
                    construction=feasible,ring=ring,two_terms=1/3-sqrt(V*eta)+B*eta,
                    residual_coefficient=coef))
save(name+'-data',rows)
save(name+'-refine',refinement)
save(name+'-moments',moments)
# Compare sign decisions to the target and directly compute how much has to change pads.
n=320000
R=sample(rng.random(n),rng.random(n))
phi=rng.uniform(0,2*pi,n)
tests=[]
for z in [-1.,-.985,-.7123,-.34,-.041,0.,.18,.4392,.791,.96,.999,1.]:
    e=rng.uniform(0,2*pi)
    X=R*np.cos(phi-e)
    good=np.mean(X>-H(z))
    bad=np.mean(M*np.cos(phi-e)>-H(z))
    ring=np.mean(np.cos(phi-e)>-np.sin(z*pi/2))
    p=(1+z)/2
    assert max(abs(good-p),abs(ring-p))<.006
    tests.append(dict(height=z,azimuth=e,n=n,target=p,projection=good,ring=ring,
                  wrong_radius=bad,wrong_gap=abs(bad-p)))
# The initial debug expectation of a gap over .05 was too high.
# Compare to the independent arcsine law instead; keep the registered rate tolerance.
for row in tests:
    expected=.5+asin(min(1.,max(-1.,H(row['height'])/M)))/pi
    row['wrong_prediction']=expected
    assert abs(row['wrong_radius']-expected)<.006
assert max(row['wrong_gap'] for row in tests)>.006
save(name+'-fixed',tests)
z=rng.uniform(-1,1,n)
e=rng.uniform(0,2*pi,n)
s=np.sqrt(1-z*z)
X=R*np.cos(phi-e)
yes=(X>-H(z)).astype(float)
trials=[]
for eta in [0.,1e-6,.0001,.001,.01,.1]:
    row=next((row for row in rows if row['order']==240 and row['defect']==eta),None)
    c=row['scale'] if row else 0.
    pred=row['construction'] if row else 1/3
    d=loss(c,R)
    raw=(1+z*(1-d)+s*c*X)/2
    motion=abs(yes-raw)
    control=abs(yes-(1+z)/2)
    diff=control-motion
    assert abs(motion.mean()-pred)<.006 and abs(d.mean()-eta)<.006
    if eta:assert abs(diff.mean()/sqrt(eta)-(1/3-pred)/sqrt(eta))<.006
    trials.append(dict(eta=eta,n=n,alignment=1-d.mean(),direct=motion.mean(),
               se=motion.std(ddof=1)/sqrt(n),pred=pred,matched_saving=diff.mean(),
               matched_se=diff.std(ddof=1)/sqrt(n),scaled=diff.mean()/sqrt(eta) if eta else ''))
save(name+'-trials',trials)
# Sample size and tolerances for a single combined endpoint. No counts discarded.
eta=.0001;c=sqrt(eta*(1-eta/2)/V)
bound=.5-eta/4-eta*(2-eta)/(4*c)-c*M*M/2
pterm=1/6-c*(M*M-V)/2
assert abs(bound-pterm-brackets(eta)[0])<1e-13
save(name+'-design',[dict(eta=eta,c=c,readings_A=2000000,readings_score=30000000,
          alignment_allowance=.00001,score_allowance=.00025,threshold_score=bound-.00125,
          bound=bound,label_term=pterm,alpha_alignment=exp(-8),alpha_score=exp(-2*3e7*.001**2/9))])
fig,(a,b)=figure(name,'How much can a small tilt save?',(11.7,4.45))
xs=np.linspace(-1,1,1001)
a.plot(H(xs)/M,(1+xs)/2,color=blue,lw=2.5,label='Required projection')
a.plot(xs,.5+np.arcsin(xs)/pi,color=orange,ls='--',label='A single ring')
a.scatter([-H(t['height'])/M for t in tests],[1-t['projection'] for t in tests],
          color=green,s=17,zorder=4,label='Sampled waves')
a.set(title='The tilt seen along any horizontal axis',xlabel='Projection divided by its largest value',
      ylabel='Cumulative fraction',xlim=(-1.035,1.035),ylim=(-.025,1.025))
a.legend(fontsize=8,loc='upper left')
eps=np.geomspace(1e-6,.003,401)
lo,old,hi=np.array([brackets(t) for t in eps]).T
b.fill_between(eps,(1/3-hi)/np.sqrt(eps),(1/3-np.maximum(lo,old))/np.sqrt(eps),color=green,
               alpha=.17,label='Allowed by the bounds')
b.plot(eps,(1/3-old)/np.sqrt(eps),color=orange,ls='--',label='Earlier one-moment ceiling')
b.plot(eps,sqrt(V)-B*np.sqrt(eps),color=blue,lw=2.1,label='Two-term limit')
rs=[v for v in rows if v['order']==240 and v['defect']<.003]
b.scatter([v['defect'] for v in rs],[(1/3-v['construction'])/sqrt(v['defect']) for v in rs],
           color=green,s=25,zorder=4,label='Constructed receiver')
b.set(title='The leading saving has a sharp coefficient',xscale='log',xlabel='Defect in mean polarization',
      ylabel='Saving divided by square root of defect',ylim=(.232,.267))
b.legend(fontsize=8,loc='lower left',ncol=1)
finish(fig,name)
