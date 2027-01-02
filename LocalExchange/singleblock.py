"""92I. Localize the binary advantage inside the one-photon sector."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.stats import beta
name='singleblock'
rng=np.random.default_rng(92009)


def bounds(p,c,h=.1,K=16,e=.02):
    c2=h*(2-h)
    a=c2/(1-(1-h)**K-c2)
    R=c2/(1-a+(1/a-1)*e*e)
    s=np.maximum(0,(R*(2*p-1-a)-c)/(c2-h))
    T=e*e*np.maximum(0,1-s)+np.maximum(0,c-h*s)/(1-(1-h)**(K+1))
    return s,T,np.maximum(0,s-2*(np.sqrt(1-p)+np.sqrt(T))**2)


def advantage(rho,sign):
    diff=rho-rho*np.outer(sign,sign)
    return np.linalg.eigvalsh(diff).clip(min=0).sum()


def sample(k,rank):
    n=np.array([0,1,1,1,1,2,2,3,7,8,11,15,16,17,18,32,33,1001])
    sign=np.array([1,1,1,-1,-1,1,-1,-1,1,-1,-1,1,-1,-1,-1,1,1,-1])
    i=np.flatnonzero(n==1)
    B=rng.normal(size=(len(n),rank))+1j*rng.normal(size=(len(n),rank))
    if k%3==1:
        B[1:5]*=rng.uniform(8,200)
    elif k%3==2:
        B[1]*=60
        B[13]*=rng.uniform(2,50)
    B/=np.linalg.norm(B)
    rho=B@B.conj().T
    w=np.diag(rho).real
    c=w@(1-.9**n)
    phases=np.arange(16)*2*np.pi/16
    probs=.98/16+.02*rng.dirichlet(np.ones(16))
    mixed=np.zeros_like(rho)
    for t,v in zip(phases,probs):
        u=np.exp(1j*t*n)
        mixed+=v*rho*np.outer(u,u.conj())
    D=advantage(mixed,sign)
    truth=advantage(rho[np.ix_(i,i)],sign[i])
    block=2*np.linalg.svd(rho[1:3,3:5],compute_uv=False).sum()
    s=w[i].sum()
    T=w@(abs(probs@np.exp(1j*np.outer(phases,n-1)))**2)-s
    assert abs(np.trace(mixed)-1)<1e-10 and 0<=D<=1+1e-10
    low,tail,cert=bounds((1+D)/2,c)
    assert abs(truth-block)<1e-8 and cert<=truth+1e-8 and low<=s+1e-8 and T<=tail+1e-8,(k,rank,D,truth,block,cert,low,s,T,tail)
    actual=np.maximum(0,s-2*(np.sqrt(max(0,(1-D)/2))+np.sqrt(max(0,T)))**2)
    assert actual<=truth+1e-8
    return dict(k=k,rank=rank,single=s,D=D,C=c,T=T,tail=tail,joint=truth,
                actual_bound=actual,certified=cert,naive=max(0,D-1+s))


save(name+'-data',[sample(k,r) for r in [1,2,4] for k in range(120)])


def tags(x):
    # Tensor order path, memory. Erase the phase of the optical marginal
    # with a classical tag or a coherent copy of the occupied path.
    a,b=np.sqrt([1-x,x])
    psi=np.array([a,b])
    no=np.kron(psi,[1,0])
    plus=np.kron(psi,[1,0])
    minus=np.kron([a,-b],[0,1])
    ent=np.array([a,0,0,b])
    def pure(v):
        return np.outer(v,v)
    for key,rho in [('untagged',pure(no)),('classical',(pure(plus)+pure(minus))/2),
                    ('entangled',pure(ent)),('dephased',np.diag(ent*ent))]:
        reduced=np.trace(rho.reshape(2,2,2,2),axis1=1,axis2=3)
        full=advantage(rho,np.array([1,1,-1,-1]))
        light=advantage(reduced,np.array([1,-1]))
        assert abs(full-(0 if key=='dephased' else 2*a*b))<1e-8
        assert abs(light-(full if key=='untagged' else 0))<1e-8
        yield dict(x=x,tag=key,pulse=light,joint=full,click=.1)


scan=[item for x in np.linspace(0,1,101) for item in tags(x)]
save(name+'-memory',scan)
# A superposition of total number 1 (empty shifted path) and 17 (one shifted).
v=np.sqrt([.99,.01])
U=np.exp(2j*np.pi*np.outer(np.arange(16),[1,17])/16)
rho=np.outer(v,v)*(U.T@U.conj()/16)
assert abs(advantage(rho,np.array([1,-1]))-2*np.sqrt(.0099))<1e-8


def proposal(missing):
    N=2000000; reps=10000
    pri=np.array([.005,.994,.001])
    u=.98*(.5+np.array([1.,-1.])*.998*np.sqrt(.43*.57))
    q=(1-1e-5)*((1-u[:,None])**np.arange(3))@pri
    p=.5+(q[1]-q[0])/2
    c=1-(1-1e-5)*(.9**np.arange(3))@pri
    a=rng.binomial(N,p*(1-missing),size=reps)
    b=rng.binomial(N,c*(1-missing)+missing,size=reps)
    y=beta.ppf(.0025,a,N+1-a)-.001
    z=beta.ppf(.9975,b+1,N-b)+.001
    s,t,l=bounds(y,z)
    hit=l>.65
    return dict(N=N,missing=missing,P=p,C=c,nominal=bounds(p,c)[2],
                mean_s=s.mean(),mean_tail=t.mean(),mean_bound=l.mean(),
                q05=np.quantile(l,.05),q95=np.quantile(l,.95),
                power=hit.mean(),mc_se=hit.std()/np.sqrt(reps))


fore=[proposal(t) for t in [0,.0005,.001,.0015,.002,.0025,.003,.004,.005,.01]]
save(name+'-power',fore)
fig,(ax,bx)=figure(name,'Where is the information about the sign?',(10.8,4.15))
cells=[r for r in scan if r['x']==.5]
xx=np.arange(4)
ax.bar(xx-.17,[r['joint'] for r in cells],.34,color=blue,label='With memory')
ax.bar(xx+.17,[r['pulse'] for r in cells],.34,color=orange,label='Pulse alone')
ax.set_xticks(xx,['No tag','Classical tag','Entangled','Dephased'])
ax.set(title='One photon shared equally',ylabel='Sign advantage',ylim=(0,1.28))
ax.legend(fontsize=8,ncol=2)
for key,c,lab in [('mean_s',blue,'One excitation'),('mean_bound',green,'Its joint sign advantage')]:
    bx.plot([100*r['missing'] for r in fore],[r[key] for r in fore],color=c,marker='o',label=lab)
bx.axhline(.65,ls='--',color=gray,label='Registered level')
bx.set(title='Two million launches per arm',xlabel='Lost logs (%)',ylabel='Mean lower confidence bound')
bx.legend(fontsize=8)
finish(fig,name)
