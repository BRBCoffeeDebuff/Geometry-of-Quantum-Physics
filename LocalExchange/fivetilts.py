"""A mean-slope test with a randomized last bearing and imperfect repeats."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import quad
from scipy.stats import binom
name='fivetilts'
rng=np.random.default_rng(80021)
pi=np.pi
def height(a):
    return np.sin(a)/np.sqrt(1+np.cos(a)**2)
def F(t):
    return 2/pi*(np.arcsin(t)+t*np.sqrt(1-t*t))
def raw(g,K):
    t=min(1,g/K)
    return g*F(t)-4*K/(3*pi)*(1-(1-t*t)**1.5)
def stats(a,K,rho,g=None,err=0):
    c=height(a) if g is None else g
    p=raw(c,K)/(4*(c+err))
    assert abs(p-quad(lambda t:4/pi*np.sqrt(1-t*t)*(c-K*t)/(4*(c+err)),
                      0,min(c/K,1))[0])<1e-10
    qm=np.sin(a/2)**2
    de=2*np.arcsin(err/2)
    return dict(theta=a,slope=K,g=c,rho=rho,err=err,model=p/(1+rho),
                quantum=qm/(1+rho),qm_upper=(np.sin((a+de)/2)**2+rho*np.sin(de/2)**2)/(1+rho),
                bare_min=raw(c,K)/(1+c),bare_qm=qm)
a=.29
g=.2
err=.002
rho=.5
assert np.sqrt(1-g*g)*np.sin(a)/np.sqrt(2)-g*np.cos(a)>err
assert .4*np.cos(a)-np.sqrt(1-.4**2)*np.sin(a)>err
primary=stats(a,1.,rho,g,err)
rows=[primary]
for K,angle in [(1.,.29),(2.,.18),(2.,.15),(4.,.08),(8.,.04)]:
    rows.append(stats(angle,K,max(.5,(1/height(angle)-3)/4)))
p0=primary['model']-.0005
p1=primary['qm_upper']+.0005
risks=[dict(n=24000,critical=420,model_min=p0,qm_max=p1,
            false_reject=binom.cdf(420,24000,p0),miss=binom.sf(420,24000,p1))]
assert p1<420/24000<p0
# Independently optimize over sampled heights and azimuth. The lower convex
# hull solves the one-moment mixture problem at each possible incoming height.
def grid(N,M):
    w=np.linspace(-1,1,N)
    axes=np.arange(4)*pi/2
    phi=(.417+np.arange(M))*pi/(2*M)
    costs=np.ones(len(w))*9
    for x in phi:
        z=w[:,None]*np.cos(a)+np.sqrt(1-w*w)[:,None]*np.sin(a)*np.cos(x-axes)
        costs=np.minimum(costs,np.mean(z<0,axis=1)+rho*(w<0))
    stack=[]
    for x,y in zip(w,costs):
        while len(stack)>1:
            i,j=stack[-2:]
            if (j[1]-i[1])*(x-j[0])<(y-j[1])*(j[0]-i[0]):
                break
            stack.pop()
        stack.append((x,y))
    xs,ys=np.array(stack).T
    v=quad(lambda t:np.interp(t,xs,ys)*4*np.sqrt(1-t*t)/pi,0,1,
           points=xs[(xs>0)&(xs<1)],epsabs=1e-11)[0]/(1+rho)
    return dict(heights=N,azimuths=M,vertices=len(stack),min_score=v,
                analytic=rows[1]['model'],error=v-rows[1]['model'])
grids=[grid(n,m) for n,m in [(80,8),(320,8),(1280,8),(1280,32),(1280,128),(5120,256)]]
assert abs(grids[-1]['error'])<.0003
# Simulate selected measurements from post-state vectors. Hold out a=.18.
n=620000
z=np.sqrt(rng.random(n))*np.cos(rng.random(n)*2*pi)
t=abs(z)
Y=np.sign(z)
trials=[]
for spec in rows[1:4]:
    K,a,rho,g=[spec[k] for k in ['slope','theta','rho','g']]
    axes=np.column_stack([np.cos(np.arange(4)*pi/2)*np.sin(a),
                          np.sin(np.arange(4)*pi/2)*np.sin(a),np.full(4,np.cos(a))])
    repeat=rng.random(n)<rho/(1+rho)
    selected=axes[rng.integers(0,4,n)]
    selected[repeat]=[0.,0.,1.]
    low=2e-5
    high=g+low
    for model in ['extreme','wrong_sign','cosine','rank']:
        if model=='extreme':
            h=np.minimum(K*t,low)
            use=rng.random(n)<np.clip((K*t-low)/(high-low),0,1)
            w=np.where(use,high,h)
            phi=pi/2*rng.integers(0,4,n)+pi/4*use
        if model=='wrong_sign':
            wrong=rng.random(n)<np.maximum(0,(high-K*t)/(high+1))
            w=np.where(wrong,-1.,high)
            phi=pi/2*rng.integers(0,4,n)+pi/4
        if model in ['cosine','rank']:
            w=np.sqrt(F(t)) if model=='rank' else np.sqrt(rng.random(n))
            phi=rng.random(n)*2*pi
        r=np.sqrt(1-w*w)
        out=np.column_stack([r*np.cos(phi),r*np.sin(phi),w])*Y[:,None]
        mismatch=(np.sign(np.sum(out*selected,axis=1))!=Y)
        rate=mismatch.mean()
        tilted=mismatch[~repeat].mean()
        pred=spec['model'] if model=='extreme' else spec['quantum']
        if model=='wrong_sign':
            pred=raw(high,K)/(1+high)
        assert abs(rate-pred)<.002
        trials.append(dict(theta=a,K=K,model=model,n=n,observed=rate,expected=pred,
                           repeated=mismatch[repeat].mean(),tilted=tilted,
                           se=mismatch.std()/np.sqrt(n)))
for key,vals in [('data',rows),('trials',trials),('grid',grids),('risk',risks)]:
    save(name+'-'+key,vals)
fig,(l,r)=figure(name,'The repeat protects a small-tilt comparison',(11.2,4.2))
t=np.linspace(0,.37,500)
l.plot(t,np.sin(t/2)**2,color=gray,label='projection')
for K,col in [(1,blue),(2,green)]:
    l.plot(t[1:],[raw(height(a),K)/(4*height(a)) for a in t[1:]],
           label=f'minimum at slope {K}',color=col)
l.set(xlabel='Tilt (radians)',ylabel='Tilted disagreement if repeats are exact')
l.legend(fontsize=8)
for i,q in enumerate(trials[4:8]):
    r.bar(i-.15,100*q['tilted'],width=.3,color=blue,label='tilted' if not i else None)
    r.bar(i+.15,100*q['repeated'],width=.3,color=orange,label='repeat' if not i else None)
r.set_xticks(range(4),['limiting rule','flipped pole','redraw','rank'])
r.set(xlabel='Slope-two test at 0.18 radian',ylabel='Disagreement (%)')
r.legend(fontsize=8)
finish(fig,name)
print(primary,risks,grids[-1])
