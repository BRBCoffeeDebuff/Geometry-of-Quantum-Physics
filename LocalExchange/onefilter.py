"""90U. Exact two-setting on/off feasibility, integrated power response."""
from common import np, save, figure, finish, blue, green, gray, orange

rng = np.random.default_rng(90021)
name = 'onefilter'
critical = (np.sqrt(2)-1)**2


def record(t, a, b, f):
    u, v, w = f(np.array([t*abs(a)**2,abs(b)**2,abs(a-b)**2/2]))
    return np.asarray([u*(1-v),v*(1-u),u*v,(1-u)*(1-v),w])


def floor(p):
    a,b,c,d = p[:4]
    return max(0, a-min(b,np.sqrt(c*d)))


def build(t, table, target):
    a,b,c,d = table
    # Components are amplitude pairs, with the indicated probability weights.
    if target>=a:
        f = lambda x: (x>=1).astype(float)
        mix = [(a,2/np.sqrt(t),0)]
        h = (target-a)/(1-a) if a<1 else 0
        for mass, amp in [(b,1.1),(c,1.1/np.sqrt(t)),(d,.85)]:
            mix += [(mass*h,amp,-amp),(mass*(1-h),amp,amp)]
    else:
        z = a-target
        p = z/(d+z)
        top = (1/np.sqrt(t)-.5)**2
        f = lambda x: np.where(x<1, 0., np.where(x<top,p,1.))
        mid = 1/np.sqrt(t)+.1
        high = 1/np.sqrt(t)-.25
        mix = [(target,high/np.sqrt(t),0), (b-z,high,high),
               (c-z*z/d,high/np.sqrt(t),high/np.sqrt(t)),
               ((d+z)**2/d,mid,mid-1)]
    assert min(row[0] for row in mix)>=-1e-9
    return sum(w*record(t,x,y,f) for w,x,y in mix)


tests = []
for i, table in enumerate(rng.dirichlet(np.ones(4),2000)):
    t = [.16,.04,.1715,.001][i%4]
    low = floor(table)
    for w in [low,1.,rng.uniform(low,1.)]:
        made = build(t, table, w)
        err = max(abs(made-np.r_[table,w]))
        assert err < 1e-8, (t,table,w,made)
        tests.append(dict(case=i,t=t, first=table[0],second=table[1],both=table[2],
                          blank=table[3],least=low,wanted=w,actual=made[-1],error=err))
save(name+'-data',tests)
checks = []
for i in range(400):
    t = rng.uniform(.001,critical)
    e,l = np.exp(rng.normal(size=(2,150),scale=3))
    a,b = np.sqrt(e),np.sqrt(l)*np.exp(1j*rng.uniform(0,np.pi,len(l)))
    if i%2:
        cut = np.exp(rng.normal(size=(3,len(l))))
        f = lambda x: (x[:,None,:]>=cut[None,:,:]).mean(axis=1)
    else:
        scale = np.exp(rng.normal(size=len(l)))
        f = lambda x: x/(x+scale)
    p = record(t,a,b,f).mean(axis=1)
    assert p[-1]>=floor(p)-1e-8
    checks.append(dict(test=i, t=t, kind='steps' if i%2 else 'smooth',
                       predicted=floor(p), measured=p[-1]))
save(name+'-check',checks)
controls = []
for t in [.16, critical-1e-6,critical+1e-6,.2,.4,1.]:
    limit = (critical+t)/2
    f = lambda x: (x>=limit).astype(float)
    out = record(t,1,np.sqrt(critical),f)
    controls.append(dict(t=t,threshold=limit,first=out[0],second=out[1],
                         both=out[2],blank=out[3],dark=out[4],required=floor(out)))
save(name+'-control',controls)


def photon(t, eta, h, false=.001, extra=.01):
    def no(w,j):
        q=1-eta*w
        return (1-false)**j * (.09+(.91-extra)*q+extra*q*q)
    d = no((1+t)/2,2)
    a,b = no(.5,1)-d,no(t/2,1)-d
    return np.array([a,b,1-a-b-d,d,1-no(h,1)])


def enumerate_photon(t,eta,h):
    from itertools import product
    out = np.zeros(5)
    f = .001
    for n,pn in enumerate([.09,.90,.01]):
        for weights, direct in [([t/2,.5],True),([h,1-h],False)]:
            per = np.array([1-eta*sum(weights),eta*weights[0],eta*weights[1]])
            for hits in product(range(3),repeat=n):
                for dx,dy in product([0,1],repeat=2):
                    x,y = int(dx or 1 in hits),int(dy or 2 in hits)
                    k = {(1,0):0,(0,1):1,(1,1):2,(0,0):3}[x,y] if direct else 4
                    out[k] += pn*np.prod(per[list(hits)])*f**(dx+dy)*(1-f)**(2-dx-dy)*(1 if direct else x)
    return out


n = 2000000
cut = .003+np.sqrt((121+1)*np.log(200)/(2*n))
coeff = np.array([1,0,-10,-.025])
power = []
for eta in [.25,.5,.8,1]:
    for h in [.001,.01,.03,.1]:
        p = photon(.16,eta,h)
        assert max(abs(p-enumerate_photon(.16,eta,h)))<1e-8
        for miss in [0,.001,.003]:
            val = (1-miss)*(p[:4]@coeff-p[-1])-11*miss
            direct = p[:4]*(1-miss)+np.array([0,0,miss,0])
            diff = p[-1]*(1-miss)+miss
            obs = (rng.multinomial(n,direct,size=12000)@coeff-rng.binomial(n,diff,12000))/n
            power.append(dict(eta=eta,h=h,erasure=miss,first=p[0],second=p[1],both=p[2],
                              blank=p[3],dark=p[4],least=floor(p),score=val,cut=cut,
                              power=np.mean(obs>cut)))
save(name+'-power',power)
fig,(ax,bx) = figure(name,'Dimming one path puts a price on a lone click',(10.8,3.9))
r = np.linspace(0,1,401)
ax.plot(r,r*r,color=blue,label='Unfiltered second arm')
ax.plot(r,(1-r)**2/2,color=orange,label='Difference port, aligned')
ax.axhline(.16,ls='--',color=green,label='Filtered first arm')
ax.scatter([np.sqrt(critical)],[critical],s=50,color=gray,zorder=5)
ax.set(xlabel='Second amplitude / first amplitude',ylabel='Energy relative to first input',ylim=(0,.68))
ax.legend(fontsize=8)
for m,c in [(0,blue),(.001,green),(.003,orange)]:
    h=np.linspace(0,.06,121)
    value=[photon(.16,.8,j) for j in h]
    bx.plot(h,[(1-m)*(p[:4]@coeff-p[-1])-11*m for p in value],label=f'{100*m:g}% missing',color=c)
bx.axhline(cut,color=gray,ls='--',label='Decision level')
bx.set(xlabel='One-photon difference probability', ylabel='Expected score',ylim=(-.054,.043))
bx.legend(fontsize=8)
finish(fig,name)
