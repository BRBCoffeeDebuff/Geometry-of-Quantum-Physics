"""Two mean return fractions with a common passive analyzer, Note 74L."""
from common import np, save, figure, finish, blue, orange, green, gray
from scipy.integrate import solve_ivp
from scipy.optimize import linprog

name = "zeroreturn"
rng = np.random.default_rng(74012)
D = np.array([1, 1j, -1j])


def lower(B, A, h=.2):
    c = (1-2*h)**2/2
    a, b = 1-np.clip(B, 0., 1.), np.clip(A, 0., 1.)
    return np.maximum(0., 1-(a+b+2*np.sqrt((1-c)*a*b))/c)


def sweep(X, duration, loss=0., reset=1., tol=1e-10):
    # Physical time. Two independent settings with direct angular force
    # and damping integrals, identical initial waves and programmed X.
    X = np.atleast_1d(X)
    shape = (7, 2, len(X))
    wave = np.zeros(shape, complex)
    wave[0] = 1
    d = np.array([X/(X+.7), (1-X)/(1-X+.3)])[:, None, :]
    gamma = np.array([0.,loss])[:,None,None]
    for back in [False, True]:
        links = .4/np.sqrt(2)*(reset if back else
                                np.array([[1,1j], [1,-1j]])[:,:,None])
        def ode(t, y):
            u = y.reshape(shape)
            out = np.zeros_like(u)
            v = u[1:3]
            s = 1-t/duration if back else t/duration
            b = links*np.sin(np.pi*s)**2
            f = 1j if back else -1j
            out[0] = f*((-.2+1.4*s*s*(3-2*s))*u[0]+(b.conjugate()*v).sum(0))
            out[1:3] = f*(b*u[0]+d*v)-gamma*v
            if not back:
                out[3:5] = 2*(v.conj()*b*u[0]).imag
                out[5:7] = 2*gamma*(v.conj()*v).real
            return out.ravel()
        sol = solve_ivp(ode,(0,duration),wave.ravel(),method="DOP853",
                        rtol=tol, atol=.005*tol,t_eval=[duration])
        assert sol.success
        wave = sol.y[:,-1].reshape(shape)
        if not back:
            q = abs(wave[:3])**2
            J, L = wave[3:5].real, wave[5:7].real
            err = max(abs(q.sum(0)+L.sum(0)-1).max(), abs(q[1:]+L-J).max(),
                      abs(wave[:3,1]-D[:,None]*wave[:3,0]).max(),
                      abs(J.sum(0)+q[0]-1).max())
            assert err < 1e-8
    B, A = (abs(wave[0])**2).mean(1)
    both = (q[1:,0].min(0)>.2).mean()
    bound = lower(B,A)
    assert max(bound,lower(A,B)) <= both+1e-8
    return dict(T=duration, count=len(X), loss=loss, reset=reset, tolerance=tol,
                zero=B, opposite=A, both=both, two_means=bound, ideal_only=lower(1,A),
                survival=q[:,0].sum(0).mean(), left=q[1,0].mean(), right=q[2,0].mean(),
                rotor1=J[0,0].mean(), rotor2=J[1,0].mean(), sink=L[1,0].mean(),
                both_rotors=(J[:,0].min(0)>.2).mean(), max_error=err)


rows = []
for T, n in [(8,64),(8,128),(8,256),(32,1)]:
    X = (np.arange(n)+.5)/n if n>1 else .7
    for loss, reset in [(0.,1.),(0.,.89),(.05,1.),(.05,.89),(0.,0.)]:
        run = sweep(X,T,loss,reset)
        rows.append(run)
        if n in [1,256]:
            fine = sweep(X,T,loss,reset,2e-12)
            assert max(abs(fine[k]-run[k]) for k in ('zero','opposite','right','rotor2'))<1e-7
            rows.append(fine)
            if n == 256 and loss == 0. and reset == 1.:
                design = fine["opposite"]
            if n == 1 and loss == .05 and reset == 1.:
                assert abs(fine['right']-.13599688)<1e-7 and fine['ideal_only']>.68
                assert fine['both']==fine['two_means']==0
save(name+'-data', rows)

# Sample arbitrary complex launch vectors with varying survival and common
# random effects. Include rank-one analyzers and exact zero/one eigenvalues.
checks = []
def record(kind, h, B, A, truth, valid=1):
    P, Q = max(B,A), min(B,A)
    result = lower(P,Q,h)
    assert (truth+1e-8 >= result) == bool(valid)
    checks.append(dict(case=kind, h=h, zero=B, opposite=A, actual=truth,
                       guarantee=result, valid=valid))


def complex_normal(shape):
    return rng.normal(size=shape)+1j*rng.normal(size=shape)


n = 60000
v = complex_normal((n,3))
v /= np.linalg.norm(v, axis=1, keepdims=True)
v[:n//3] *= np.sqrt(rng.uniform(size=(n//3,1)))
U = np.linalg.qr(complex_normal((n,3,3)))[0]
eig = rng.uniform(size=(n,3))
eig[::2] = [1,0,0]
eig[1::4] = [1,1,0]
def read(x):
    return (eig*abs((U@x[:,:,None])[:,:,0])**2).sum(1)


B, A = read(v), read(v*D)
for h in [0,.05,.2,.375,.49]:
    ok = (abs(v[:,1:])**2).min(1)>h
    for m in [1, 4, 25]:
        P, Q = B.reshape(-1,m).mean(1), A.reshape(-1,m).mean(1)
        truth = ok.reshape(-1,m).mean(1)
        diff = truth-lower(np.maximum(P,Q),np.minimum(P,Q),h)
        assert diff.min()>=-1e-8
        k = diff.argmin()
        record("random_%d_worst"%m,h,P[k],Q[k],truth[k])
record("zero survival",.2,0,0,0)
record("only center",.2,1,1,0)
record("only left",.2,.5,.5,0)
record("reset sees setting",.2,1,0,0,0)
record("forward blocked on opposite",.2,1,0,0,0)
record("reset attenuation .9 on opposite",.2,1,.1,0,0)

# Construct actual vectors and read them with a single projection for
# each extremizing failure. Convex combinations include blind outputs.
def boundary(h, q):
    psi = np.sqrt([.5-h,.5,h])
    phi = psi*D
    psi = psi*np.exp(-1j*np.angle(np.vdot(phi,psi)))
    e = psi-phi*np.vdot(phi,psi)
    e /= np.linalg.norm(e)
    detector = np.sqrt(q)*phi+np.sqrt(1-q)*e
    return np.array([abs(np.vdot(detector,z))**2 for z in (psi,phi)])


def attain(h, P, Q):
    c = (1-2*h)**2/2
    t = lower(P,Q,h)
    if t==1:
        return np.array([1.,0.])
    if t>0:
        return t*np.array([1.,0.])+(1-t)*boundary(h,Q/(1-t))
    if Q==1:
        return np.ones(2)
    edge = boundary(h,min(c,Q))
    if Q>c:
        edge = (1-Q)/(1-c)*edge+(Q-c)/(1-c)*np.ones(2)
    mix = (P-Q)/(edge[0]-Q)
    assert -1e-8<=mix<=1+1e-8
    return mix*edge+(1-mix)*np.array([Q,Q])


for h in [0,.2,.45]:
    for P in [0,.1,.5,.8,.95,.999,1.]:
        for Q in [0,.0001,.005,.05,.1,.5,.99,1.]:
            if Q>P:
                continue
            pair = attain(h,P,Q)
            assert abs(pair-[P,Q]).max()<1e-8
            record("attain",h,P,Q,lower(P,Q,h))
            record("attain mirrored",h,Q,P,lower(P,Q,h))
save(name+'-checks',checks)

# Discretize projectors in the real plane independently of the inversion.
# Orthogonal successes allow the four corners. Failures also allow equal
# responses via all-pass or all-stop effects.
lp = []
for h in [0.,.2]:
    for m in [128, 1024, 8192]:
        theta = np.arange(m)*np.pi/m
        alpha = np.arccos((1-2*h)/np.sqrt(2))
        x = np.r_[np.cos(theta)**2,0.,1.,1.,0.]
        y = np.r_[np.cos(theta-alpha)**2,0.,1.,0.,1.]
        cost = np.r_[np.zeros(m+2),1.,1.]
        for P,Q in [(.99,.01),(.97,.03),(.95,.08),(.6,.1),(.011,.975)]:
            fit = linprog(cost,A_eq=[x,y,np.ones_like(x)],b_eq=[P,Q,1.],
                          options={'primal_feasibility_tolerance':1e-10,
                                   'dual_feasibility_tolerance':1e-10})
            assert fit.success
            exact = lower(max(P,Q),min(P,Q),h)
            assert fit.fun-exact>=-1e-8
            if m==8192:
                assert fit.fun-exact<1e-5
            lp.append(dict(h=h,angles=m,B=P,A=Q,lp=fit.fun,analytic=exact,
                           gap=fit.fun-exact))
save(name+'-lp',lp)

trials = []
for n in [32768, 2**18, 2**20]:
    width = .001+np.sqrt(np.log(4000)/(2*n))
    for scenario,a,b,bias in [('sweep',0.,design,.001),('null',.045/(2+2*np.sqrt(.82)),.045/(2+2*np.sqrt(.82)),-.001),
                               ('edge',0.,.045,-.001)]:
        u,v = max(0.,a+bias), max(0.,b+bias)
        est_a,est_b = rng.binomial(n, [u,v], size=(20000,2)).T/n
        result = lower(1-est_a-width,est_b+width)
        trials.append(dict(case=scenario,n=n,repeats=20000,zero=1-a,opposite=b,
                           actual_floor=lower(1-a,b),allowance=width,
                           conservative=lower(1-a-2*width,b+2*width),
                           mean_bound=result.mean(),rejects=(result>.75).sum()))
save(name+'-trials',trials)

fig,(ax,bx) = figure(name,'A second setting checks how much a dark return can tell us',(10.7,4.1))
x = np.linspace(0,.18,401)
for p,col in [(1.,blue),(.99,green),(.95,orange),(.9,gray)]:
    ax.plot(x,lower(p,x),color=col,label=f'{100*p:.0f}% zero-offset return',lw=2)
ax.scatter([design],[lower(1,design)],color=blue,s=36)
ax.set(xlim=(0,.18),ylim=(0,1.02),xlabel="Mean opposite-turn return",
       ylabel="Guaranteed fraction with both arms above 20%")
ax.legend(fontsize=8.2)
subset = [r for r in rows if r["count"]==1 and r["tolerance"]<1e-11
          and (r["reset"]==1 or (r["reset"]==.89 and not r["loss"]))]
k = np.arange(len(subset))
for i,(key,label,col) in enumerate([('zero','Zero offsets',blue),('opposite','Opposite turns',green),
                                   ('two_means','Guaranteed fraction',orange)]):
    bx.bar(k+(i-1)*.25,[r[key] for r in subset],.24,color=col,label=label)
bx.set(xticks=k,xticklabels=['Ideal','Weaker reset','Damping'],ylim=(0,1.3),
       ylabel="Fraction",title="Duration 32 at the tie",yticks=[0,.25,.5,.75,1])
bx.legend(fontsize=8.2,ncol=3,loc='upper center',columnspacing=.9,handlelength=1.)
finish(fig,name)
