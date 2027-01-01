"""Equatorial band obstruction and protocols on either side of the endpoint."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import roots_legendre
from scipy.integrate import quad
from math import ceil
pi=np.pi
name='rim'
rng=np.random.default_rng(80016)
n=240000
def gap(h,m):
    return .32*h**1.5/m**2-h**2/6
h=.04
M=3
r=np.sqrt(5-np.sqrt(24))
K=2**2.5*2/5+np.sqrt(2)*(2*(1-r)-.4*(1-r**5))
shape=lambda y: np.sqrt(1-y)-np.sqrt(max(-1-y,0))
test=quad(lambda y:shape(y)**3,-5,1,points=[-1])[0]
coef=.65*1.8**3/(3*2.1**2*pi)*K
assert abs(K-test)<1e-8 and coef>.32
bands=[]
for m in [2,3,4,6,8,16,32,128]:
    width=min(.04,1/m**4)
    bands.append(dict(M=m,h=width,K=K,constant=coef,
                      gap=gap(width,m),target=.5-width**2/6,
                      sign_ceiling=.5-.32*width**1.5/m**2))
assert min(i['gap'] for i in bands)>0
def bound(x):
    return np.clip(x,-1.,1.)
def angle(z,A):
    return np.arccos(bound(1-z/A))
# Integrate only the stated subregion. First coordinate calculation uses
# u = minimum accessible axial cosine. The second directly uses k = a.x.
def grid(N):
    z,w=roots_legendre(N)
    d=.025*(1+z[:,None])*0.5
    W=.025*w[:,None]*0.5
    v=.5-d
    t=np.sqrt(v)
    rho=np.sqrt(1-v)
    beta=np.arccos(t/rho)
    def k_of(u):
        return t*u+rho*np.sqrt(1-u*u)
    du=dk=lower=0.
    for lo,hi in [(-5*h,-h),(-h,h)]:
        u=(lo+hi)*.5+(hi-lo)*.5*z
        J=t-rho*u/np.sqrt(1-u*u)
        A=t*rho*np.sqrt(1-u*u)-rho**2*u
        spread=angle(h-u,A)-angle(-h-u,A)
        du+=np.sum(W*J*w*(hi-lo)*.5*np.maximum(0,spread-M*beta))
        l,r=k_of(lo),k_of(hi)
        k=.5*(l+r)+.5*(r-l)*z
        scale=rho*np.sqrt(1-k*k)
        arc=np.arccos(bound((t*k-h)/scale))-np.arccos(bound((t*k+h)/scale))
        dk+=np.sum(W*.5*(r-l)*w*np.maximum(0,arc-M*beta))
        # Lower Riemann sum for the simplified product-region inequality.
        e=np.linspace(lo,hi,N+1)
        S=np.sqrt(h-e)-np.sqrt(np.maximum(0,-h-e))
        dmax=.025*(np.arange(1,N+1)/N)[:,None]
        cut=1.8*np.minimum(S[:-1],S[1:])-M*2.1*np.sqrt(dmax)
        lower+=.65*.025*(hi-lo)*np.maximum(cut,0).mean()
    return dict(nodes=N,via_minimum=du/(pi*h),via_height=dk/(pi*h),
                lower_sum=lower/(pi*h),analytic=.32*h**1.5/M**2,
                allowable=h**2/6)
grids=[grid(m) for m in [16,32,64,128,256,512]]
assert abs(grids[-1]['via_minimum']-grids[-1]['via_height'])<1e-8
assert grids[-1]['lower_sum']>h**2/6
def B(L,m):
    return 1-np.cos(L)*m/pi*np.arctan(np.cos(L)*np.tan(pi/m)) if m>2 else 1-np.cos(L)
def size(L):
    m=2
    while B(L,m)<.5-1e-14:  # equality at 60 degrees for two choices
        m+=1
    return m
data=[]
for cap in [45.0001,45.001,45.01,45.1,46,48,55,60,75,90]:
    L=np.radians(cap)
    m=size(L)
    data.append(dict(cap=cap,regular_size=m,possible=B(L,m),
                     preceding=B(L,m-1) if m>2 else .5*(1-np.cos(L))))
def unit():
    x=rng.normal(size=(n,3))
    return x/np.linalg.norm(x,axis=1)[:,None]
def dot(x,y):
    return np.sum(x*y,axis=1)
def tangent(x):
    y=unit()
    y-=dot(x,y)[:,None]*x
    return y/np.linalg.norm(y,axis=1)[:,None]
trials=[]
for height in [1.,.8,.17,.04,0.]:
    s=np.tile([np.sqrt(1-height**2),0.,height],(n,1))
    target=(1-height**2)/2
    v=rng.random((n,1))
    x=np.sqrt(v)*s+np.sqrt(1-v)*tangent(s)
    e=tangent(x)
    f=np.cross(x,e)
    t=dot(x,s)
    az=np.arctan2(dot(f,s),dot(e,s))
    def direction(L,phi):
        p=e*np.cos(phi)[:,None]+f*np.sin(phi)[:,None]
        return np.cos(L)*x+np.sin(L)*p
    for model in ['variable','truncate','finite46']:
        if model=='finite46':
            L=np.radians(46.)
            m=size(L)
            # Evaluate every turn by direct vector signs. An independent
            # sender coin thins the union, using a positive option otherwise.
            sc=np.column_stack([dot(s,direction(L,np.full(n,2*pi*j/m))) for j in range(m)])
            thin=rng.random(n)<target/B(L,m)
            choice=np.where(thin,sc.argmin(axis=1),sc.argmax(axis=1))
            z=direction(L,choice*2*pi/m)
            bits=np.full(n,np.ceil(np.log2(m)))
            truncated=0
        else:
            L=pi/4
            beta=np.arccos(bound(t/np.sqrt(1-t*t)))
            wanted=t*t<target
            j=np.zeros(n,dtype=int)
            j[wanted]=np.floor(np.log2(pi/beta[wanted])).astype(int)+1
            truncated=0
            if model=='truncate':
                truncated=(j>2).mean()
                j=np.minimum(j,2)
            m=2.**j
            phi=np.rint((az+pi)*m/(2*pi))*2*pi/m
            z=np.where(wanted[:,None],direction(L,phi),x)
            bits=2*j+1
        score=(dot(s,z)<0).mean()
        assert min(dot(x,z))>=np.cos(L)-1e-12
        if model!='truncate':
            assert abs(score-target)<.006
        if model=='truncate' and height==0:
            assert score<.46
        trials.append(dict(model=model,height=height,n=n,negative=score,target=target,
                           mean_bits=bits.mean(),peak_bits=bits.max(),truncated=truncated))
effect=gap(h,M)
assert effect>0
risk=[dict(M=M,h=h,analytic_gap=effect,band_target=.5-h*h/6,bias=effect/8,
           threshold=.5-h*h/6-effect/2,n=ceil(np.log(1000)/(2*(3*effect/8)**2)))]
for key,vals in [('data',data),('trials',trials),('grid',grids),('bands',bands),('risk',risk)]:
    save(name+'-'+key,vals)
fig,(a,b)=figure(name,'Why the limiting 45° turn needs an unbounded menu',(11.05,4.15))
H=np.linspace(.00001,.04,200)
a.plot(H,1e6*.32*H**1.5/9,label='unavoidable shortfall, three choices',color=blue)
a.plot(H,1e6*H**2/6,label='allowed by the projection',color=orange)
a.set(xlabel='Half-width of preparation band in axial cosine',ylabel='Shortfall from 1/2 per million trials')
a.legend(fontsize=8)
b.loglog([r['cap']-45 for r in data],[r['regular_size'] for r in data],marker='o',color=green)
b.set(xlabel='Extra degrees permitted above 45°',ylabel='Number of turns in a sufficient regular menu')
finish(fig,name)
print(K,coef,risk,grids[-1])
