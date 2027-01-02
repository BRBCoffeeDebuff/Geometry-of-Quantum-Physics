"""91Y. A single fixed level, chosen together with the optical policy."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.optimize import differential_evolution,minimize_scalar
from fractions import Fraction as Q
from math import isqrt
name='commonjump'
rng=np.random.default_rng(91025)
P=np.arange(1,9)/16
w=np.ones(8)/8
L=9/32


def val(x,d,p=P,v=w,l=L):
    r=np.sqrt(np.maximum(0,1-2*x+((1-d)*x)**2))
    avg=sum(t*np.minimum(y,x) for t,y in zip(v,p))
    return (1+l)/2-d*(1-d)*(avg+l*(1+x)/2)-l*d*r/2


def direct(x,d,p=P,v=w,l=L):
    arrival=np.minimum(x,p)
    groups=np.diff(np.r_[0.,arrival])
    early=0.
    for k,prob in enumerate(groups):
        path=np.r_[np.zeros(k),np.full(len(p)+1-k,d)]
        early+=prob*np.r_[v,l]@((path**2+(1-path)**2)/2)
    a=np.array([[np.sqrt(.5-x)]*2,[np.sqrt(.5),-np.sqrt(.5)]])
    def last(t):
        U=np.array([[np.cos(t),np.sin(t)],[-np.sin(t),np.cos(t)]])
        ports=abs(U@a)**2
        return (ports[0]@np.array([(1-d)**2,d*d])+ports[1,0])/2
    angles=np.arange(12)*np.pi/12
    j=np.argmin([last(t) for t in angles])
    rot=minimize_scalar(last,bounds=(angles[j]-.3,angles[j]+.3),method='bounded',
                        options=dict(xatol=1e-13))
    actual=early+(1-x)/2+l*rot.fun
    assert abs(actual-val(x,d,p,v,l))<1e-8
    return actual,rot.x


def cert():
    # Upper bound the amount saved relative to permanent silence.
    # On a rectangle use sqrt(z) <= (s+z/s)/2, s a positive rational.
    # For fixed d this is convex in x between adjacent arrival corners.
    # For fixed x use Bernstein control points of a cubic on [a,b].
    l=Q(9,32)
    def scale(z):
        return Q(isqrt(z.numerator*10**32//z.denominator)+1,10**16)
    def A(x):
        return sum(min(Q(i,16),x) for i in range(1,9))/8+l*(1+x)/2
    x0,d0=Q(5,16),Q(59861,100000)
    lower=d0*(1-d0)*A(x0)+l*d0*(scale(1-2*x0+((1-d0)*x0)**2)-Q(1,10**16))/2
    tol=Q(1,10**10)
    def endpoint(x,a,b,s):
        f=A(x);h=l/(4*s)
        c1=f+h*(s*s+(1-x)**2)
        c2=-f-2*h*x*x
        c3=h*x*x
        def poly(u):
            return u*(c1+u*(c2+u*c3))
        def slope(u):
            return c1+u*(2*c2+3*u*c3)
        return max(poly(a),poly(b),poly(a)+(b-a)*slope(a)/3,
                   poly(b)-(b-a)*slope(b)/3)
    def bound(x,y,a,b):
        m=(x+y)/2
        s=scale(1-2*m+((1-(a+b)/2)*m)**2)
        return max(endpoint(x,a,b,s),endpoint(y,a,b,s))
    records=[]
    for j in range(8):
        stack=[(Q(j,16),Q(j+1,16),Q(0),Q(1),0)]
        leaves=depth=0
        upper=Q(0)
        while stack:
            x,y,a,b,t=stack.pop()
            g=bound(x,y,a,b)
            if g<=lower+tol:
                leaves+=1
                depth=max(depth,t)
                upper=max(upper,g)
                continue
            assert t<70
            if y-x>b-a:
                m=(x+y)/2
                stack.extend([(x,m,a,b,t+1),(m,y,a,b,t+1)])
            else:
                m=(a+b)/2
                stack.extend([(x,y,a,m,t+1),(x,y,m,b,t+1)])
        floor=(1+l)/2-upper
        ceil=(1+l)/2-lower
        assert floor>Q(4873429352,10**10) and ceil<Q(4873429354,10**10)
        records.append(dict(interval=j+1,leaves=leaves,max_depth=depth,
                            lower=str(floor),approx=float(floor),trial_upper=str(ceil)))
    return records


save(name+'-certificate',cert())
rows=[]
for i in range(180):
    if i==0:
        x,d,p,v,l=5/16,.59861,P,w,L
    else:
        n=int(rng.integers(1,16))
        p=.5*np.cumsum(rng.dirichlet(np.ones(n)))
        p[-1]=.5
        v=rng.dirichlet(np.ones(n))
        x=[0,.5,.5-1.e-10,rng.uniform(0,.5)][i%4]
        d=[.5,1,0.,rng.uniform()][(i//4)%4]
        if i>60:
            x,d=rng.uniform(0,.5),rng.uniform()
        l=rng.choice([.01,.2,.4,9/32,.9,1.,1.4])
    obs,angle=direct(x,d,p,v,l)
    rows.append(dict(case=i,n=len(v),terminal=l,x=x,d=d,weighted=sum(v*np.minimum(p,x)),
                     predicted=val(x,d,p,v,l),optical=obs,rotation=angle))
save(name+'-data',rows)

# Keep the failed heuristic. A grid with endpoints is a cross-check only.
scan=[]
for l in [.01,.1,.2,9/32,.4,.5,.7,.9,1,1.2]:
    def objective(t):
        return val(t[0],t[1],l=l)
    opt=differential_evolution(objective,[(0,.5),(0,1)],tol=1e-13,seed=1)
    for N in [40,160,640]:
        x=np.linspace(0,.5,N+1)
        d=np.linspace(0,1,N+1)
        z=val(x[:,None],d[None,:],l=l)
        j,k=np.unravel_index(np.argmin(z),z.shape)
        variable=.5-sum(t*np.minimum(x,y) for t,y in zip(w,P))/4+l*x/(4*(1-x))
        scan.append(dict(terminal=l,mesh=N,trial=opt.fun,trial_x=opt.x[0],trial_d=opt.x[1],
                         wait=.5,grid=z[j,k],x=x[j],d=d[k],adjustable=variable.min()))
save(name+'-mesh',scan)


def power(rate):
    # First four taps, then balanced comparison and continuous posteriors.
    states=[]
    for label,sign in [(1,1),(0,-1)]:
        for k in range(4):
            cost=np.r_[w,L]@((np.r_[np.zeros(k),np.full(9-k,.5)]-label)**2)
            states.append((1/32,cost))
        for port in [1,-1]:
            prob=(.5+sign*port/np.sqrt(2))**2/2
            amount=(.5+port/np.sqrt(2))**2/1.5
            states.append((prob/2,label**2+L*(amount-label)**2))
    law,cost=np.array(states).T
    assert abs(law@cost-.47265625)<1e-8 and abs(law.sum()-1)<1e-8
    N=3000000
    sim=rng.multinomial(N,np.r_[law*(1-rate),rate],size=15000)
    score=sim@np.r_[cost,1+L]/N
    margin=.00075+(1+L)*np.sqrt(np.log(200)/(2*N))
    reject=score+margin<.4873429352
    return dict(missing=rate,N=N,score=score.mean(),margin=margin,
                power=reject.mean(),mc_se=reject.std()/np.sqrt(len(reject)))


save(name+'-power',[power(r) for r in [0,.005,.01,.014,.015,.016,.017,.02,.03]])
fig,(ax,bx)=figure(name,'Can one payment size work for every positive record?',(10.9,4.05))
x=np.linspace(0,.5,601)
d=np.linspace(0,1,1201)
z=val(x[:,None],d[None,:])
ax.plot(d,z.min(axis=0),color=blue,label='Best timing at each size')
ax.axhline(.5,color=gray,ls=':',label='Wait for full information')
ax.axhline(.47265625,color=green,ls='--',label='Variable size')
ax.scatter([.59861],[.487342935323],color=orange,zorder=4)
ax.set(title='Even a fitted size costs accuracy',xlabel='Common positive amount',
       ylabel='Weighted squared error')
ax.legend(fontsize=8)
variable=.5-sum(t*np.minimum(x,y) for t,y in zip(w,P))/4+L*x/(4*(1-x))
bx.plot(x,z.min(axis=1),color=blue,label='Best fixed size at each time cutoff')
bx.plot(x,variable,color=green,label='Variable size')
bx.scatter([.3125,.25],[.487342935323,.47265625],color=orange,zorder=4)
bx.legend(fontsize=8)
bx.set(xlabel='Probability paid before the last sign',ylabel='Weighted squared error',
       title='The preferred stopping point changes too')
finish(fig,name)
