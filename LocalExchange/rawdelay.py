"""Coherent clock test against reference populations with continuous readout."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import roots_legendre

rng=np.random.default_rng(72001)
name='rawdelay'
H,L,delta=2*np.pi,4.,.5
k=np.array([1.,2.])
x=np.ones(2)/np.sqrt(2)
I=np.eye(2)
U=np.array([[3.,1.],[-1.,3.]])/np.sqrt(10)
V=np.linalg.qr(rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)))[0]
f=np.array([.8,1.9,3.,4.6])
cases={'ideal':(k,x,I,k,0.),
       'offset':(k,x,I,k+.55,0.),
       'rotation':(k,x,U,k,0.),
       'jitter':(k,x,U,k,.6),
       'four':(f,np.exp(1j*np.arange(4)**2)/2,V,f+.18,.41)}

def cf(z,length):
    return np.exp(.5j*length*z)*np.sinc(.5*length*z/np.pi)

def exact(case,method,n=60):
    # Integrate only over the continuous readout error. Average delay laws analytically.
    k,x,W,b,h=case
    if method=='reference':
        common=np.eye(len(k))
    elif method=='both':
        common=cf(k[None,:]-k[:,None],H)**2
    else:
        common=np.ones((len(k),len(k)))
    z,w=roots_legendre(n)
    amp=W*x[None,:]
    coef=amp*(amp.conj()@common.T)
    d=b[:,None,None]-k[None,:,None]+h*z
    factor=cf(d,L)
    if method=='single':
        factor=cf(d,H)**2*(1+factor)/2
    p=.5*(1-np.sum(coef*(factor@(w/2))).real)
    return max(0.,p)

def direct(case,method,n):
    # Explicit two flag arms on a tensor product of quadrature nodes.
    k,x,W,b,h=case
    z,w=roots_legendre(n)
    u=L*(1+z)/2
    w=w/2
    if method=='reference':
        X=np.diag(x)
        t,wt,common=u,w,np.zeros(n)
    else:
        X=x[:,None]
        a=H*(z[:,None]+z[None,:]+2)/2
        a=a.reshape(-1)
        wt=np.outer(np.outer(w,w).reshape(-1),w).reshape(-1)
        common=np.repeat(a,n)
        t=np.tile(u,n*n)
        if method=='single':
            t=np.concatenate([common,common+t])
            common=np.zeros_like(t)
            wt=np.tile(wt,2)/2
    result=0.
    for i in range(0,len(t),5000):
        sl=slice(i,i+5000)
        left=np.exp(-1j*common[sl,None]*k)[:,:,None]*X
        right=np.exp(-1j*t[sl,None]*k)[:,:,None]*left
        a,b1=W@left,W@right
        b1*=np.exp(1j*t[sl,None]*b)[:,:,None]
        # exact average over the independent uniform jitter on each reading
        q=(abs(a)**2+abs(b1)**2-2*(a.conj()*b1).real*np.sinc(h*t[sl,None,None]/np.pi))/4
        result+=wt[sl]@q.sum(axis=(1,2))
    return result

def tail(case):
    k,x,W,b,h=case
    d=abs(b[:,None]-k[None,:])
    if h==0:
        fail=d>=delta
    else:
        fail=1-np.maximum(0,np.minimum(d+h,delta)-np.maximum(d-h,-delta))/(2*h)
    return np.sum(abs(W*x)**2*fail)

def sample(case,method,n):
    k,x,W,b,h=case
    shift=rng.uniform(0,H,(2,n)).sum(0)
    wait=rng.uniform(0,L,n)
    if method=='reference':
        start=np.eye(len(k))[rng.choice(len(k),n,p=abs(x)**2)]
    elif method=='both':
        start=x*np.exp(-1j*shift[:,None]*k)
    else:
        start=np.broadcast_to(x,(n,len(x)))
        wait=shift+wait*rng.integers(0,2,n)
    left=start@W.T
    right=(start*np.exp(-1j*wait[:,None]*k))@W.T
    weights=(abs(left)**2+abs(right)**2)/2
    assert max(abs(weights.sum(axis=1)-1))<1e-10
    j=(weights.cumsum(axis=1)<rng.random((n,1))).sum(axis=1)
    ind=np.arange(n),j
    y=b[j]+rng.uniform(-h,h,n)
    p=abs(left[ind]-right[ind]*np.exp(1j*wait*y))**2/(4*weights[ind])
    assert p.max()<1+1e-10
    return np.sum(rng.random(n)<p)

methods={'reference':(4,400),'both':(6,600),'single':(24,2400)}
data=[]
trials=[]
for label,case in cases.items():
    k0,x0,W,b,h=case
    assert np.linalg.norm(W.conj().T@W-np.eye(len(k0)))<1e-10
    prob=tail(case)
    for method,(cost,ncert) in methods.items():
        p=exact(case,method)
        assert abs(exact(case,method,36)-p)<1e-10 and prob<cost*p+1e-10
        lo,hi=[direct(case,method,n) for n in (10,40)]
        assert abs(hi-p)<1e-9
        data.append(dict(case=label,protocol=method,tail=prob,p=p,upper=min(1.,cost*p),
                         quad10=lo,quad40=hi,residual=abs(hi-p)))
        for n in (5000,80000):
            got=sample(case,method,n)
            se=np.sqrt(p*(1-p)/n)
            assert abs(got-n*p)<5*se*n+1
            trials.append(dict(case=label,protocol=method,n=n,failed=got,observed=got/n,p=p,se=se))
save(name+'-data',data)
save(name+'-trials',trials)
risk=[dict(protocol=m,constant=c,n=n,false_pass=(1-.1/c+.0002)**n,
           perfect_miss=1-(1-.0002)**n) for m,(c,n) in methods.items()]
assert sum(row['false_pass'] for row in risk)<.001
save(name+'-risk',risk)
blind=[]
for gap in np.geomspace(1.e-5,1.,101):
    case=(np.array([1.,1.+gap]),x,np.array([[1.,1.],[1.,-1.]])/np.sqrt(2),
          np.array([1.,3.]),0.)
    blind.append(dict(gap=gap,tail=tail(case),**{m:exact(case,m) for m in methods}))
assert blind[0]['single']<1e-7 and blind[0]['tail']>.49
assert abs(np.exp(1j*2*np.pi)-1)<1e-10
save(name+'-gap',blind)
fig,(a,b)=figure(name,'Comparing an energy reading with a clock',(11.,4.25))
pos=np.arange(len(cases))
for j,(m,col,lab) in enumerate(zip(methods,(blue,green,orange),('Known levels','Common wait','Single delay'))):
    v=[r['p'] for r in data if r['protocol']==m]
    a.bar(pos+.23*(j-1),v,.22,color=col,label=lab)
    b.loglog([r['gap'] for r in blind],[r[m] for r in blind],color=col,label=lab)
a.set(xticks=pos,xticklabels=['Ideal','Offset','Tilt','Jitter','Four levels'],ylabel='Failure probability',title='Same meter, different timing protocols')
a.legend(fontsize=8)
a.tick_params(axis='x',labelsize=8)
b.set(xlabel='Actual gap in units of assumed gap',ylabel='Failure probability',title='With the wrong gap, a bad meter can pass')
b.legend(fontsize=8,loc='lower right')
finish(fig,name)
