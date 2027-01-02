"""Setting changes in a passive two-return experiment. See driftangle.md."""
from common import np, save, figure, finish, blue, orange, green, gray
from scipy.optimize import minimize_scalar

name = 'driftangle'
rng = np.random.default_rng(74013)
nom = .005890084006369   # 74L, n=256, T=8, ideal
D = np.array([1,1j,-1j])


def overlap_square(h,delta):
    a = np.arcsin((1-2*h)/np.sqrt(2))
    return np.sin(np.maximum(a-delta,0.))**2


def floor(a,b,c):
    if c == 0:
        return 0.
    return np.maximum(0.,1-(a+b+2*np.sqrt((1-c)*a*b))/c)


def projector(x):
    return np.outer(x,x.conj())


def prob(E,x):
    return (x.conj()@E@x).real


def norm(E):
    return np.max(np.abs(np.linalg.eigvalsh(E)))


# Basis states and pair superpositions in the physical port basis.
eye = np.eye(3,dtype=complex)
pairs = [(0,1),(0,2),(1,2)]
probes = list(eye)+[(eye[j]+z*eye[k])/np.sqrt(2) for j,k in pairs for z in [1,1j]]


def read(E):
    return np.array([prob(E,x) for x in probes])


def rebuild(p):
    E = np.diag(p[:3].astype(complex))
    for i,(j,k) in enumerate(pairs):
        re, mi = p[3+2*i:5+2*i]-(p[j]+p[k])/2
        E[j,k] = re-1j*mi
        E[k,j] = re+1j*mi
    return E


# Realization with no sharing versus a true balanced input. Each separate
# experiment uses the same marginal distribution over the hidden bit.
fringe = []
for theta in np.linspace(0,2*np.pi,257):
    T = np.array([1,np.exp(1j*theta/2),np.exp(-1j*theta/2)])
    honest = [(eye[1]+s*eye[2])/np.sqrt(2) for s in (1,-1)]
    fake = list(eye[1:])
    detectors = [np.cos(theta/2)*eye[1]+np.sin(theta/2)*eye[2],
                 -np.sin(theta/2)*eye[1]+np.cos(theta/2)*eye[2]]
    def measure(xs,ys):
        U = [projector(T*x) for x in xs]
        E = [projector(y) for y in ys]
        returns = [prob(e,T*x) for x,e in zip(xs,E)]
        return (np.mean(U,axis=0),np.mean(E,axis=0),np.mean(returns),
                np.mean([read(e) for e in E],axis=0),
                np.var([read(e)[1] for e in E]))
    u, e, r, rp, vu = measure(honest,honest)
    v, f, t, tp, vv = measure(fake,detectors)
    errors = [norm(u-v),norm(e-f),abs(r-t),max(abs(rp-tp)),norm(rebuild(tp)-f)]
    assert max(errors)<1e-10
    fringe.append(dict(phase=theta,split=r,one_arm=t,state_error=errors[0],
                       effect_error=errors[1],probe_error=errors[3],reconstruction=errors[4],
                       analog_variance_left_split=vu,analog_variance_left_one_arm=vv))
save(name+'-fringe',fringe)


# Construct a worst failure ray from the actual three modes. Move the second
# ray and rotate its analyzer independently, in the real plane of the rays.
checks = []
for h in [0.,.2,.4]:
    v = np.sqrt([.5-h,.5,h])
    phi = D*v
    phi *= np.exp(-1j*np.angle(np.vdot(v,phi)))
    e = phi-v*np.vdot(v,phi)
    e /= np.linalg.norm(e)
    def ray(t):
        return np.cos(t)*v+np.sin(t)*e
    sep = np.arccos(np.vdot(v,phi).real)
    for delta in [0.,.03,.15,.36,.82]:
        shift = min(delta,np.pi/2-sep)
        alpha = .4*shift
        beta = shift-alpha
        actual = ray(sep+alpha)
        c = overlap_square(h,delta)
        for weight in [.07,.3,.5,.87]:
            def errors(t):
                E,G = projector(ray(-t)),projector(ray(-t-beta))
                return max(0.,1-prob(E,v)),max(0.,prob(G,actual))
            def cost(t):
                a,b = errors(t)
                return weight*a+(1-weight)*b
            result = minimize_scalar(cost,bounds=(0,np.pi/2-sep-shift+1e-15),
                                     method="bounded",options={'xatol':1e-14})
            assert result.success
            a,b = errors(result.x)
            # Independent check of the supporting value of the analytic region.
            benchmark = (1-np.sqrt(1-4*weight*(1-weight)*c))/2
            err = abs(benchmark-result.fun)
            assert err < 1e-8
            assert abs(a+b+2*np.sqrt((1-c)*a*b)-c)<1e-8
            for w in [0.,.21,1.]:
                bound = floor(w*a,w*b,c)
                if c>0:
                    assert abs(bound-(1-w))<1e-6
                assert floor(1-w*a,1-w*b,c) <= 1-w+1e-8
                checks.append(dict(h=h,budget=delta,prep=alpha,analyzer=beta,
                                   weight=weight,minimizer=result.x,c=c,opt_error=err,
                                   poor_fraction=w,zero=1-w*a,opposite=w*b,floor=bound))
save(name+'-checks',checks)


def normal(shape):
    return rng.normal(size=shape)+1j*rng.normal(size=shape)


def unit(x):
    return x/np.linalg.norm(x,axis=-1,keepdims=True)


n = 30000
x = unit(normal((n,3)))
x[n//2:] *= np.sqrt(rng.uniform(size=(n//2,1)))
v = x*D
z = normal(v.shape)
# Vary the normalized direction while retaining survival.
t = unit(v)
perp = unit(z-t*(z*t.conj()).sum(1,keepdims=True))
u = np.linalg.norm(v,axis=-1,keepdims=True)
E = np.linalg.qr(normal((n,3,3)))[0]
E = (E*rng.uniform(size=(n,1,3)))@E.conj().transpose(0,2,1)
p = unit(normal(v.shape))
G = p[:,:,None]*p[:,None,:].conj()
def read_all(es,z):
    return np.real(np.einsum('ni,nij,nj->n',z.conj(),es,z))


tests = []
for alpha,beta in [(0.,0.),(.01,.02),(.08,.06),(.1,.25)]:
    act = np.cos(alpha)*v+np.sin(alpha)*u*perp
    F = E+(G-E)*np.sin(beta)**2
    discrepancies = [norm(F[i]-E[i]-rebuild(read(F[i])-read(E[i]))) for i in range(32)]
    assert max(discrepancies)<1e-10
    P,Q = read_all(E,x),read_all(F,act)
    for h in [0.,.2,.3]:
        c = overlap_square(h,alpha+beta)
        truth = (abs(x[:,1:])**2).min(1)>h
        for k in [1,3,50]:
            def avg(a):
                return a.reshape(-1,k).mean(1)
            a,b = 1-avg(P),avg(Q)
            slack = avg(truth)-np.maximum(floor(a,b,c),floor(1-a,1-b,c))
            assert np.min(slack)>=-1e-8
            tests.append(dict(n=n,preparation=alpha,measurement=beta,h=h,group=k,
                              max_effect_error=max(discrepancies),minimum_slack=min(slack)))
save(name+'-random',tests)

data = []
for delta in np.linspace(0,.46,461):
    c = overlap_square(.2,delta)
    data.append(dict(angle=delta,overlap_square=c,nominal=floor(0.,nom,c),
                     intensity_tolerance=np.sin(delta)**2,projector_tolerance=np.sin(delta)))
save(name+'-data',data)

rows = []
c = overlap_square(.2,.03)
q = .25*c/(2+2*np.sqrt(1-c))
for n in [32768,2**18,2**20]:
    width = .001+np.sqrt(np.log(4000)/(2*n))
    for label,a,b,bias in [('nominal',0.,nom,.001),('boundary',q,q,-.001),
                            ('false fringe',0.,0.,.001)]:
        pa,pb = np.clip([a+bias,b+bias],0,1)
        u,v = rng.binomial(n,[pa,pb],size=(20000,2)).T/n
        r = floor(np.minimum(1.,u+width),np.minimum(1.,v+width),c)
        rows.append(dict(case=label,within_budget=int(label!='false fringe'),n=n,zero=1-a,
                         opposite=b,allowance=width,worst=floor(a+2*width,b+2*width,c),
                         mean_result=r.mean(),rejects=(r>.75).sum(),repeats=len(r)))
save(name+'-trials',rows)
fig,(a,b) = figure(name,'One return fringe can have two very different causes',(10.6,4.2))
x = np.array([r['phase']/np.pi for r in fringe])
a.plot(x,[r['split'] for r in fringe],lw=3,label='Two arms, fixed for each input',color=blue)
a.plot(x[::16],[r['one_arm'] for r in fringe[::16]],'o',ms=6,mfc='white',
       mec=orange,mew=1.6,label='One arm, reset follows setting')
a.set(xlabel='Relative phase in units of π',ylabel='Mean central return',xlim=(0,2),
      ylim=(-.04,1.25),yticks=np.linspace(0,1,5))
a.legend(loc='upper center',fontsize=8.5,ncol=1)
b.plot([r['angle'] for r in data],[r['nominal'] for r in data],lw=2.8,color=green)
b.axhline(.75,ls=':',color=gray)
b.scatter([.03],[floor(0,nom,c)],color=blue,zorder=4)
b.annotate('0.03 rad allowance',(.03,floor(0,nom,c)),(.055,.85),fontsize=9)
b.set(xlabel='Maximum combined change in angle (rad)',ylabel='Guaranteed fraction above 20% in each arm',
      xlim=(0,.46),ylim=(-.04,1.04),title='Duration 8 with the ideal mean returns')
finish(fig,name)
