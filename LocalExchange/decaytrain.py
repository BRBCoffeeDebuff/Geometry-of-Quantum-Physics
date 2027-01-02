"""67B. Optimize identical prefixes on a fixed pair of optical arms."""
from common import np,save,figure,finish,blue,orange,green,gray
from fractions import Fraction as F
from scipy.optimize import minimize_scalar,linprog
rng=np.random.default_rng(67002)
pairs=[(0,1),(0,2),(1,2)]


def tail(n,s):
    if s==1:
        return F(1,n) if isinstance(s,F) else 1/n
    return s**(n-1)/sum(s**i for i in range(n))


def value(n,s):
    return opt(s,tail(n,s))


def opt(s,r):
    v=1-r
    return 2*s*v*v/(2*s*v+r+np.sqrt(r*r+4*s*v)) if s else 0.


def passes(n,s,r,J):
    # Strictly better than J is possible on that relaxed pair of parameters.
    return 1-r>J and s*(1-r-J)**2>J*(J+r)


def certify(n,s):
    # Exact rational feasibility at grid point and upper bound on whole intervals.
    v=F(int(value(n,float(s))*10**8)-1,10**8)
    assert passes(n,s,tail(n,s),v)
    ceiling=v+F(1,50000)
    stack=[(F(0),1/v)]
    cells=0
    while stack:
        x,y=stack.pop()
        r=tail(n,x)
        if passes(n,y,r,ceiling):
            assert y-x>F(1,10**12)
            m=(x+y)/2
            stack.extend([(x,m),(m,y)])
        else:
            cells+=1
    return float((1+v)*F(2,3)),float((1+ceiling)*F(2,3)),cells


def controls(n,s):
    J=value(n,s)
    k=np.sqrt(s)
    t=np.sqrt(J/(J+tail(n,s)))
    a=1/(1+2*k*t+t*t)
    z=2*k*t*a
    weights=s**np.arange(n,dtype=float)
    return a,z,weights/sum(weights)


def propagate(a,z,w):
    g=np.sqrt(w)
    first=np.sqrt(a)*np.r_[g,0.]
    second=np.r_[0.,g]
    # Compute no-tap amplitudes, then set late phases to the selected field's angle.
    mix=np.array([[1,1,0],[1,-1,0],[0,0,np.sqrt(2)]])/np.sqrt(2)
    ref=mix@np.vstack([first,1j*np.sqrt(1-a)*second,first*0])
    # Reach the required magnitude with the relative phase, then rotate both.
    transmitted=np.sqrt(1-a-z)*second
    ca=z*second[1:-1]/(2*np.sqrt(1-a-z)*first[1:-1])
    assert np.max(ca)<=1+1e-12
    ca=np.where(abs(ca-1)<1e-13,1.,ca)
    phasor=np.exp(1j*np.r_[0.,np.arccos(ca),0.])
    poses=[ref]
    for j in range(2):
        shift=np.exp(1j*(np.angle(ref[j])-np.angle(first+transmitted*phasor)))
        sign=(-1)**j
        poses.append(mix@np.vstack([first*shift,sign*transmitted*phasor*shift,
                                    np.sqrt(z)*np.r_[g,0.]]))
    mismatch=max(np.max(abs(poses[i][j,:-1]-ref[j,:-1])) for j,i in [(0,1),(1,2)])
    weights=np.array([np.sum(abs(p[:,:-1])**2,axis=1) for p in poses])
    assert max(abs(np.sum(abs(v)**2)-1) for v in poses)<1e-10
    ideal=np.mean([weights[i,j]+weights[i,k] for i,(j,k) in enumerate(pairs)])
    return weights,ideal,mismatch


def verify_lp(n,s):
    mat=s*np.eye(n)[:-1]-np.eye(n)[1:]
    b=linprog(np.eye(n)[-1],A_ub=mat,b_ub=np.zeros(n-1),A_eq=np.ones((1,n)),b_eq=[1.],
              bounds=(0.,None),method='highs')
    assert b.success
    return b.fun


def prediction(w):
    def quiet(f,l):
        t=1-.85*f
        return .9999**l*(.03+.96*t+.01*t*t)
    return np.mean([quiet(p[j],1)+quiet(p[k],1)-2*quiet(p[j]+p[k],2)
                    for p,(j,k) in zip(w,pairs)])


data,checks,trials=[],[],[]
fig,(a,b)=figure('decaytrain','Fading the pulse reduces the price of deciding early')
for n in [2,3,4,5,8,16,32]:
    result=minimize_scalar(lambda z:-value(n,z),bounds=(.001,5.),method='bounded',
                           options={'xatol':1e-12})
    s=round(result.x,7)
    lo,hi,count=certify(n,F(str(s)))
    h,z,w=controls(n,s)
    lp=verify_lp(n,s)
    assert abs(lp-w[-1])<1e-8
    p,goal,err=propagate(h,z,w)
    assert err<1e-8 and lo<=goal<=hi
    uniform,baseline,dev=propagate(.25,.5,np.ones(n)/n)
    assert abs(baseline-(1-1/(2*n)))<1e-8 and dev<1e-8
    sine=2/(n+1)*np.sin(np.pi*np.arange(1,n+1)/(n+1))**2
    fixed=[]
    for dist in [np.ones(n)/n,sine]:
        cap=min(dist[1:]/dist[:-1])
        peak=opt(cap,dist[-1])
        t=np.sqrt(peak/(peak+dist[-1]))
        a0=1/(1+2*np.sqrt(cap)*t+t*t)
        _,rate,dev=propagate(a0,2*np.sqrt(cap)*t*a0,dist)
        assert dev<1e-8 and abs(rate-(1+peak)*2/3)<1e-8 and rate<=hi
        fixed.append(rate)
    # No tap gives a nonpositive gain. A fully blocked arm cannot match slot 2.
    no_tap=-(1-h)*w[-1]
    feasible=(1-h)*np.sqrt(w[0])<=2*np.sqrt(h*(1-h-(1-h))*w[1])
    assert no_tap<0 and not feasible
    checks.append(dict(n=n,uniform_retuned=fixed[0],sine_retuned=fixed[1],cells=count,score_min=lo,score_max=hi,tail_lp=lp,
                  mismatch=err,sine_violation=max(0.,max(s*sine[:-1]-sine[1:])),
                  zero_tap_gain=no_tap,blocked_arm_feasible=int(feasible)))
    data.append(dict(n=n,a=h,z=z,ratio=s,last=w[-1],ideal=goal,uniform=baseline,
                     noisy=prediction(p),noisy_uniform=prediction(uniform)))
    if n==8:
        a.bar(range(1,9),w,color=blue,label='Optimized')
        a.axhline(1/8,c=orange,ls='--',label='Uniform')
    if n!=3:
        continue
    for label,P in [('optimized',p),('uniform',uniform)]:
        contexts=rng.integers(0,3,30000)
        photons=rng.choice([0,1,2],size=len(contexts),p=[.03,.96,.01])
        for i,(j,k) in enumerate(pairs):
            selected=photons[contexts==i]
            mask=rng.random((len(selected),4))<[.0001,.0001,.0001,0.]
            for m in range(2):
                hit=np.flatnonzero((selected>m)&(rng.random(len(selected))<.85))
                mask[hit,rng.choice(4,size=len(hit),p=np.r_[P[i],1-sum(P[i])])]=True
            hist=np.bincount(mask@[8,4,2,1],minlength=16)
            trials.append(dict(case=label,setting=i,N=len(selected),points=sum(mask[:,j]^mask[:,k]),
                               late=sum(mask[:,3]),**{f'p{l:04b}':v for l,v in enumerate(hist)}))
save('decaytrain-data',data)
save('decaytrain-check',checks)
save('decaytrain-trials',trials)
a.set(xlabel='Slot in an eight-slot train',ylabel='Fraction of input action')
a.legend(fontsize=8)
for name,label,c in [('noisy','Optimized',blue),('noisy_uniform','Uniform',orange)]:
    b.semilogx([r['n'] for r in data],[r[name] for r in data],c=c,marker='o',label=label)
b.axhline(2/3,c=gray,ls=':',label='Local ceiling')
b.set(xlabel='Number of slots',ylabel='Mean disagreement with losses')
b.legend(fontsize=8)
finish(fig,'decaytrain')
