"""Sharp visibility-only limits for a bounded receipt and a mixed-label echo."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import quad
rng=np.random.default_rng(619908)
curves,tests,trials=[],[],[]
# M is measured in Delta. Interval [-2,2] after subtracting 2. a is half the phase span.
def limits(v,a):
    assert 0<a<=np.pi and max(0.,np.cos(a))-1.e-10<=v<=1+1.e-10
    v=np.clip(v,0.,1.)
    small=(2*np.arccos(v)/a)**2
    if a==np.pi or v<=-np.cos(a):
        big=4*(1+v)/(1-np.cos(a))
    else:
        big=4*(1-v**2)/np.sin(a)**2
    return small,big
def actual(x,q,a):
    # Use the actual spectral probability and a second calculation from pairs.
    x=np.array(x)
    q=np.array(q)
    v=abs(q@np.exp(1j*x*a/2))
    var=q@(x-q@x)**2
    dx=x[:,None]-x[None,:]
    assert abs(v**2-q@np.cos(dx*a/2)@q)<1.e-10
    return v,var
def check(x,q,a):
    v,var=actual(x,q,a)
    lo,hi=limits(v,a)
    assert lo<=var+1.e-9 and var<=hi+1.e-9
    return v,var
def attain(v,a,t):
    # First widen a two-level distribution, then use a middle point.
    b=(1-t)*np.arccos(v)+t*a
    if v<=-np.cos(b)+1.e-14 and b>1.e-7:
        w=(1+v)/(1-np.cos(b))
        x=[-2*b/a,0.,2*b/a]
        q=[w/2,1.-w,w/2]
    elif abs(b)<1.e-10:
        x,q=[0.],[1.]
    else:
        w=(1-np.sqrt(max(0,1-(1-v**2)/np.sin(b)**2)))/2
        x,q=[-2*b/a,2*b/a],[w,1-w]
    assert min(q)>=-1.e-9
    result,var=check(x,q,a)
    assert abs(result-v)<1.e-9
    return var
for scale in [.13,.25,.5,.75,.90,1.]:
    a=scale*np.pi
    err=0.
    for v in np.linspace(max(0.,np.cos(a)),1,101):
        low,high=limits(v,a)
        sample=np.array([attain(v,a,t) for t in np.linspace(0,1,17)])
        # At exactly a=pi, v=1, use arbitrary mixtures at the aliased endpoints.
        if scale==1 and v==1:
            sample=np.array([check([-2.,2.],[t,1-t],a)[1] for t in np.linspace(0,.5,17)])
        err=max(err,abs(sample[0]-low),abs(sample[-1]-high))
        assert np.min(np.diff(sample))>-1.e-9
        curves.append(dict(turns=scale,visibility=v,low_variance=low,high_variance=high))
    assert err<1.e-9
    for i in range(300):
        n=rng.integers(2,16)
        check(rng.uniform(-2.,2.,n),rng.dirichlet(np.ones(n)),a)
    uniform=quad(lambda x:np.cos(a*x/2)/4,-2,2,epsabs=1.e-12)[0]
    lo,hi=limits(abs(uniform),a)
    assert lo<=4/3+1.e-9 and hi>=4/3-1.e-9
    tests.append(dict(turns=scale,uniform_visibility=uniform,endpoint_error=err,random_cases=300))
def phase_test(z,theta,bad=False,single=False,endpoints=False):
    # Joint state after success as columns labelled by a spectator. Read the control qubit only.
    T=np.vstack([np.diag(np.sqrt([1+z,1-z])/2),np.diag(np.sqrt([1-z,1+z])/2)])
    M=np.array([1.,1.,3.,3.])
    if single: M[:]=2.
    if endpoints:
        w=(1+1/np.sqrt(2))/2
        T=np.vstack([np.sqrt(w/2)*np.eye(2),np.sqrt((1-w)/2)*np.eye(2)])
        M=np.array([0.,0.,4.,4.])
        v,var=check(M-2,np.sum(T*T,axis=1),2*theta)
        assert abs(v-1/np.sqrt(2))<1.e-9 and abs(var-2)<1.e-9
    L=4-M
    U=np.diag(np.exp(1j*theta*(M+(L if bad else 0)-2)))
    X=np.vstack([T,U@T])/np.sqrt(2)
    rho=X@X.conj().T
    anc=np.trace(rho.reshape(2,4,2,4),axis1=1,axis2=3)
    chi=2*anc[1,0]
    assert abs(chi-np.trace(T.conj().T@U@T))<1.e-9
    # Optical inverse accepts either original ready label. Other modes remain on the far side.
    optical=2*np.linalg.norm(T.conj().T@U@T)**2
    if endpoints:
        assert abs(chi+1j/np.sqrt(2))<1.e-9 and abs(optical-.5)<1.e-9
    elif not bad and not single:
        assert abs(chi-np.cos(theta))<1.e-9
        assert abs(optical-np.cos(theta)**2-z*z*np.sin(theta)**2)<1.e-9
    return chi, optical

def simulation(chi,p):
    means=[]
    for x in [chi.real,chi.imag]:
        x=np.clip(x,-1,1)
        hits=rng.multinomial(10000,[p*(1+x)/2,p*(1-x)/2,1-p],20000)/10000
        means.append([hits[:,0]-hits[:,1],hits[:,0]+hits[:,1]])
    f=np.array(means)
    upper=np.linalg.norm(abs(f[:,0,:])+.06,axis=0)
    denom=np.maximum(0.,f[:,1,:].max(axis=0)-.03)
    return np.mean(upper<denom)

for label,z,bad,single in [('fixed',0,False,True),('coherent',0,False,False),
                          ('partial',.6,False,False),('label',1,False,False),
                          ('also residual',1,True,False),('endpoints',0,False,False)]:
    chi,ret=phase_test(z,np.pi/4,bad,single,label=='endpoints')
    for p in [1.,.125]:
        trials.append(dict(case=label,p=p,real=chi.real,imag=chi.imag,
                   light_return_at_full_success=ret,visibility=abs(chi),reject=simulation(chi,p)))
v=1/np.sqrt(2)
vlow=v-.06
vhigh=np.hypot(v+.06,.06)/.97
print("nominal",vlow,vhigh,np.sqrt(limits(vhigh,np.pi/2)[0]),np.sqrt(limits(vlow,np.pi/2)[1]))
print("largest corner error",max(t["endpoint_error"] for t in tests))
save("half-turn-data",curves)
save("half-turn-tests",tests)
save("half-turn-probes",trials)
fig,(a,b)=figure("half-turn","The energy spread left open by one phase measurement",size=(10.4,4.0))
for axis,scale,caption in [(a,.5,"Half a turn across the allowed energies"),(b,.75,"Three quarters of a turn")]:
    group=[c for c in curves if c['turns']==scale]
    x=np.array([r['visibility'] for r in group])
    lo=np.sqrt([r['low_variance'] for r in group])
    hi=np.sqrt([r['high_variance'] for r in group])
    axis.fill_between(x,lo,hi,color=blue,alpha=.12)
    axis.plot(x,lo,color=blue,label="Smallest spread")
    axis.plot(x,hi,color=orange,label="Largest spread")
    axis.set(xlabel="Reference visibility",ylabel="Standard deviation in units of Δ",ylim=(0.,2.15),title=caption)
a.plot([v,v],[1.,np.sqrt(2)],'o-',color=green,label="Same visibility")
a.legend(fontsize=8,loc="lower left")
b.axvline(np.sqrt(.5),ls=":",color=gray)
b.text(.69,.25,"Three levels",ha="right",fontsize=9)
b.text(.73,.25,"Two levels",fontsize=9)
finish(fig,"half-turn")
