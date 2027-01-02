"""92K. Calibrating phase in the presence of an unrestricted memory."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linprog
from scipy.stats import beta
name='freshplus'
rng=np.random.default_rng(92011)
I=np.eye(2)
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1.])
plus=(I+X)/2


def optical(rho,E,swap=False):
    m=len(E)//2
    xgate=np.kron(X,np.eye(m))
    zgate=np.kron(Z,np.eye(m))
    tau=np.trace(rho.reshape(2,m,2,m),axis1=0,axis2=2)
    def score(state):
        return np.trace(E@state+(np.eye(m*2)-E)@zgate@state@zgate).real-1
    x=np.trace(xgate@rho).real
    if swap:
        rho=.5*(rho+xgate@rho@xgate)
    return x,score(rho),score(np.kron(plus,tau))


def gram(a,d,sign=-1):
    return a*d+sign*np.sqrt(np.maximum(0,1-a*a)*np.maximum(0,1-d*d))


def check(m,k):
    n=2*m
    def complex_array(shape):
        return rng.normal(size=shape)+1j*rng.normal(size=shape)
    v=complex_array((n,1+k%n))
    rho=v@v.conj().T
    rho/=np.trace(rho)
    U=np.linalg.qr(complex_array((n,n)))[0]
    w=rng.random(n)
    if k%3==1:
        w=np.round(w)
    E=(U*w)@U.conj().T
    x,d,a=optical(rho,E)
    xx,j,b=optical(rho,E,True)
    assert abs(xx-x)+abs(b-a)<1e-9
    assert gram(a,d)-1e-9<=x<=gram(a,d,1)+1e-9
    assert abs(a+j)-1-1e-9<=x<=1-abs(a-j)+1e-9
    return dict(memory=m,index=k,x=x,calibration=a,plain=d,swapped=j,
                gram_margin=x-gram(a,d),count_margin=x+1-abs(a+j))

save(name+'-data',[check(m,k) for m in (1,2,4,9) for k in range(100)])


def equator(t):
    return (I+X*np.cos(t)+Y*np.sin(t))/2


def mirrored(theta,phi):
    r=np.kron(equator(theta),np.diag([1,0]))+np.kron(equator(-theta),np.diag([0,1]))
    E=np.kron(equator(phi),np.diag([1,0]))+np.kron(equator(-phi),np.diag([0,1]))
    return r/2,E


def edge(a,d):
    phi=np.arccos(a)
    theta=phi+np.arccos(d)
    r,E=mirrored(theta,phi)
    x,z,b=optical(r,E)
    _,t,_=optical(r,E,True)
    assert abs(x-gram(a,d))+abs(z-d)+abs(b-a)+abs(t-a*x)<1e-9
    # Four independent classical atoms labelled by input sign and response sign.
    i,j=np.array([[1,1,-1,-1],[1,-1,1,-1]])
    M=np.array([np.ones(4),j,i*j])
    results=[]
    for s in [1,-1]:
        result=linprog(s*i,A_eq=M,b_eq=[1,a,d],bounds=(0,None))
        assert result.success
        r=sum(p*np.kron((I+u*X)/2,np.diag(np.eye(4)[k]))
              for k,(u,p) in enumerate(zip(i,result.x)))
        E=sum(np.kron((I+v*X)/2,np.diag(np.eye(4)[k])) for k,v in enumerate(j))
        xx,zz,bb=optical(r,E,True)
        assert abs(zz-d)+abs(bb-a)+abs(xx-s*result.fun)<1e-9
        results.append(xx)
    assert abs(results[0]+1-abs(a+d))+abs(results[1]-1+abs(a-d))<1e-9
    return dict(a=a,d=d,plain_low=x,after_swap_on_same_state=t,
                swapped_low=results[0],swapped_high=results[1])


save(name+'-edges',[edge(a,d) for a in np.linspace(-1,1,17) for d in np.linspace(-1,1,17)])
x,d,a=optical((I+.94*X)/2,(I+.98*X)/2,True)
r,E=mirrored(np.pi/2,np.pi/4)
y,z,b=optical(r,E)
save(name+'-controls',[
    dict(model='honest',x=x,d=d,a=a,wrong_ratio=d/a),
    dict(model='correlated_no_swap',x=y,d=z,a=b,wrong_ratio=z/b),
    dict(model='correlated_swap',x=y,d=optical(r,E,True)[1],a=b,wrong_ratio=0),
    dict(model='discard_tag',x=y,d=0,a=b,wrong_ratio=0),
    dict(model='leaked_switch',x=0,d=1,a=1,wrong_ratio=1)])
P=(1+d)/2
Q=(1+a)/2
def test(missing):
    n=50000
    def lower(rate):
        k=rng.binomial(n,rate*(1-missing),size=12000)
        return 2*(beta.ppf(.0025,k,n+1-k)-.001)-1
    u,v=lower(P),lower(Q)
    l=u+v-1
    j=gram(u,v)
    return dict(n=n,missing=missing,P=P,Q=Q,swapped=d+a-1,plain=gram(a,d),
                mean_lower=l.mean(),q05=np.quantile(l,.05),q95=np.quantile(l,.95),
                power=(l>.88).mean(),mean_plain=j.mean(),power_plain=(j>.88).mean())

fore=[test(m) for m in [0,.0005,.001,.0015,.002,.0025,.003,.0035,.004,.005,.01]]
save(name+'-power',fore)
fig,(ax,bx)=figure(name,'What a hidden exchange adds to the calibration',(10.1,3.8))
t=np.linspace(.55,1,201)
ax.plot(t,gram(t,t),color=blue,label='Without exchange')
ax.plot(t,2*t-1,color=orange,label='With fair exchange')
ax.axhline(0,color=gray,lw=.8)
ax.set(xlabel='Equal contrasts on both tests',ylabel='Least real coherence')
ax.legend(fontsize=8)
for field,lab,col in [('mean_plain','Without exchange',blue),('mean_lower','With fair exchange',orange)]:
    bx.plot([100*r['missing'] for r in fore],[r[field] for r in fore],marker='o',label=lab,color=col)
bx.axhline(.88,color=green,ls='--',label='Registered level')
bx.set(xlabel='Missing records (%)',ylabel='Mean lower confidence limit')
bx.legend(fontsize=8)
finish(fig,name)
